"""Generator bezbłędnej checklisty okablowania krok po kroku w formacie Markdown."""

from __future__ import annotations

from collections import defaultdict
from typing import Dict, List

from ..core.board import Board
from ..core.schema import CircuitSpec, WireSegment
from .svg_theme import describe_wire_color

STAGE_TITLES = {
    "zasilanie": "Etap 1: Zasilanie i masa (połączenia bazowe 0V / +5V)",
    "wejscia": "Etap 2: Sygnały wejściowe z Panelu 35 (Zadajniki)",
    "logika": "Etap 3: Logika wewnętrzna i pętle sprzężeń",
    "wyjscia": "Etap 4: Wyjścia końcowe i sygnalizacja LED",
}

STAGE_ORDER = ["zasilanie", "wejscia", "logika", "wyjscia"]


def export_wiring_guide_md(circuit: CircuitSpec, board: Board, wires: List[WireSegment]) -> str:
    """Generuje listę kontrolną połączeń wywiedzioną wprost z fizycznych obiektów WireSegment."""
    lines: List[str] = [
        f"# Instrukcja okablowania: {circuit.title}",
        "",
        f"Liczba paneli: **{len(board.panels)}** | Liczba przewodów: **{len(wires)}**",
        "",
    ]
    if circuit.description:
        lines.extend([circuit.description, ""])

    if circuit.inputs:
        in_desc = ", ".join(
            f"`{k}` -> `{v}`" if "." in str(v) else f"`{k}` -> Panel 35 `{v}`"
            for k, v in circuit.inputs.items()
        )
        lines.append(f"**Mapowanie wejść:** {in_desc}")
    if circuit.outputs:
        out_desc = ", ".join(f"`{k}` ← `{v}`" for k, v in circuit.outputs.items())
        lines.append(f"**Sygnały wyjściowe:** {out_desc}")
    lines.append("")

    grouped: Dict[str, List[WireSegment]] = defaultdict(list)
    for w in wires:
        grouped[w.stage if w.stage in STAGE_TITLES else "logika"].append(w)

    for stage in STAGE_ORDER:
        items = grouped.get(stage)
        if not items:
            continue
        lines.append(f"## {STAGE_TITLES[stage]}")
        lines.append("")
        lines.append("| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |")
        lines.append("|:---:|:---|:---|:---|:---|")
        for w in items:
            cname = describe_wire_color(w.color)
            lines.append(
                f"| **{w.index}** | `{w.net_name}` | {cname} | {w.human_from} | {w.human_to} |"
            )
        lines.append("")

    return "\n".join(lines)
