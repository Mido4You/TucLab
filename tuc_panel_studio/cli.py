"""Interfejs wiersza poleceń (CLI) dla TUC Panel Studio."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import List, Optional

from .core.board import Board
from .core.placer import compile_eq_to_circuit
from .core.schema import CircuitSpec
from .core.simulator import LogicSimulator, run_testbench
from .core.socket_router import route_circuit
from .panels import PanelRegistry
from .render import export_interactive_html, export_png, export_wiring_guide_md, render_board_svg


def _render_artifacts(
    circuit: CircuitSpec,
    out_dir: Path,
    do_png: bool,
    do_html: bool,
    do_guide: bool,
    do_verify: bool,
    zoom: float,
) -> int:
    out_dir.mkdir(parents=True, exist_ok=True)
    board = Board.from_circuit(circuit)
    wires = route_circuit(board, circuit)
    sim = LogicSimulator(board, circuit)
    initial_res = sim.step()

    svg_text = render_board_svg(board, wires, initial_res.pin_values)
    svg_path = out_dir / "board.svg"
    svg_path.write_text(svg_text, encoding="utf-8")
    print(f"Zapisano SVG:  {svg_path}")

    if do_png:
        png_path = out_dir / "board.png"
        export_png(svg_path, png_path, zoom=zoom)
        print(f"Zapisano PNG:  {png_path}")

    if do_html:
        html_path = out_dir / "interactive.html"
        html_path.write_text(
            export_interactive_html(circuit, board, wires, initial_res.pin_values),
            encoding="utf-8",
        )
        print(f"Zapisano HTML: {html_path}")

    if do_guide:
        guide_path = out_dir / "wiring_guide.md"
        guide_path.write_text(export_wiring_guide_md(circuit, board, wires), encoding="utf-8")
        print(f"Zapisano MD:   {guide_path}")

    if do_verify and circuit.test_sequence:
        report = run_testbench(board, circuit)
        print(report.summary_text())
        if not report.passed:
            return 2

    return 0


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        prog="tuc_panel_studio",
        description="Generator, symulator i renderer paneli laboratoryjnych TUC.",
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    # render
    p_render = sub.add_parser("render", help="Renderuje układ JSON do SVG/PNG/HTML/instrukcji.")
    p_render.add_argument("circuit", type=Path, help="Ścieżka do pliku .json układu.")
    p_render.add_argument("-o", "--out", type=Path, required=True, help="Katalog wyjściowy.")
    p_render.add_argument("--png", action="store_true", help="Eksportuj PNG przez rsvg-convert.")
    p_render.add_argument("--html", action="store_true", help="Eksportuj interaktywny plik HTML.")
    p_render.add_argument("--guide", action="store_true", help="Eksportuj checklistę okablowania (.md).")
    p_render.add_argument("--verify", action="store_true", help="Uruchom test_sequence i sprawdź wyjścia.")
    p_render.add_argument("--zoom", type=float, default=2.0, help="Skala PNG (domyślnie 2.0).")

    # compile
    p_comp = sub.add_parser("compile", help="Kompiluje równania Boole'a (.eq) na panele 35+36W.")
    p_comp.add_argument("equations", type=Path, help="Ścieżka do pliku równań .eq.")
    p_comp.add_argument("-o", "--out", type=Path, required=True, help="Katalog wyjściowy.")
    p_comp.add_argument("--target", choices=["nand", "gates"], default="nand", help="Baza bramek.")
    p_comp.add_argument("--no-3in", action="store_true", help="Tylko bramki maks. 2-wejściowe.")
    p_comp.add_argument("--no-nor", action="store_true", help="Wyłącz automatyczne rozpoznawanie NOR.")
    p_comp.add_argument("--render", action="store_true", help="Od razu wygeneruj SVG/PNG/HTML/MD i uruchom testy.")
    p_comp.add_argument("--zoom", type=float, default=2.0, help="Skala PNG.")

    # verify
    p_ver = sub.add_parser("verify", help="Weryfikuje poprawność logiczną i połączenia pliku .json.")
    p_ver.add_argument("circuit", type=Path, help="Ścieżka do pliku .json.")

    # panels
    sub.add_parser("panels", help="Wypisuje listę zarejestrowanych typów paneli.")

    args = parser.parse_args(argv)

    if args.cmd == "panels":
        print("Zarejestrowane typy paneli:")
        for pt in PanelRegistry.list_panel_types():
            cls = PanelRegistry.get_panel_class(pt)
            print(f"  - {pt:6s} | {cls.FOOTER_TITLE} ({cls.__name__})")
        return 0

    if args.cmd == "verify":
        circuit = CircuitSpec.from_json_file(args.circuit)
        board = Board.from_circuit(circuit)
        wires = route_circuit(board, circuit)
        print(f"Okablowanie poprawne: {len(board.panels)} paneli, {len(wires)} przewodów.")
        if circuit.test_sequence:
            report = run_testbench(board, circuit)
            print(report.summary_text())
            return 0 if report.passed else 2
        return 0

    if args.cmd == "render":
        circuit = CircuitSpec.from_json_file(args.circuit)
        return _render_artifacts(
            circuit,
            args.out,
            do_png=args.png,
            do_html=args.html,
            do_guide=args.guide,
            do_verify=args.verify,
            zoom=args.zoom,
        )

    if args.cmd == "compile":
        src = args.equations.read_text(encoding="utf-8")
        circuit = compile_eq_to_circuit(
            src,
            target=args.target,
            allow_3_input=not args.no_3in,
            allow_nor=not args.no_nor,
        )
        args.out.mkdir(parents=True, exist_ok=True)
        json_path = args.out / "circuit.json"
        json_path.write_text(json.dumps(circuit.to_dict(), indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"Skompilowano JSON: {json_path}")
        if args.render:
            return _render_artifacts(
                circuit,
                args.out,
                do_png=True,
                do_html=True,
                do_guide=True,
                do_verify=bool(circuit.test_sequence),
                zoom=args.zoom,
            )
        return 0

    return 1
