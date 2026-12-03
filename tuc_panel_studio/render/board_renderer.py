"""Składanie całego stołu paneli (panele + przewody) do SVG oraz eksport do PNG przez rsvg-convert."""

from __future__ import annotations

import subprocess
from pathlib import Path
from typing import Dict, List, Union

from ..core.board import Board
from ..core.schema import LogicVal, WireSegment
from .cable_renderer import render_wires_svg
from .svg_theme import SVG_DEFS


def render_board_svg(
    board: Board,
    wires: List[WireSegment],
    pin_values: Dict[str, LogicVal],
    extra_bottom_pad: float = 38.0,
) -> str:
    """Renderuje kompletny dokument SVG przedstawiający panele i przewody bananowe."""
    w = board.width
    h = board.height + extra_bottom_pad
    panel_svgs = "\n".join(p.render_svg(pin_values) for p in board.panels)
    wire_svg = render_wires_svg(wires)

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" '
        f'width="{w:.0f}" height="{h:.0f}" style="background:#151016; font-family: Segoe UI, Arial, sans-serif;">\n'
        f'{SVG_DEFS}\n'
        f'<rect x="0" y="0" width="{w:.0f}" height="{h:.0f}" fill="#151016"/>\n'
        f'<g class="tuc-panels-layer">\n{panel_svgs}\n</g>\n'
        f'{wire_svg}\n'
        f'</svg>\n'
    )


def export_png(svg_path: Union[str, Path], png_path: Union[str, Path], zoom: float = 2.0) -> Path:
    """Konwertuje plik SVG na ostry PNG za pomocą `rsvg-convert`."""
    svg_p = Path(svg_path)
    png_p = Path(png_path)
    png_p.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["rsvg-convert", "-z", str(zoom), "-o", str(png_p), str(svg_p)]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"rsvg-convert nie powiódł się: {res.stderr.strip()}")
    return png_p
