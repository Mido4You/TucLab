"""Renderer realistycznych kabli bananowych (krzywe Béziera ze zwisem, cieniem i połyskiem)."""

from __future__ import annotations

from html import escape
from typing import List

from ..core.schema import WireSegment


def wire_bezier_path(w: WireSegment) -> str:
    x1, y1 = w.from_xy
    x2, y2 = w.to_xy
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)

    if dx < 28.0 and dy > 10.0:
        # Krótki kabel pionowy (np. mostek na szynie 0V) wygięty łagodnie w lewo
        cx = min(x1, x2) - abs(w.sag)
        c1y = y1 + (y2 - y1) * 0.3
        c2y = y1 + (y2 - y1) * 0.7
        return f"M {x1:.1f},{y1:.1f} C {cx:.1f},{c1y:.1f} {cx:.1f},{c2y:.1f} {x2:.1f},{y2:.1f}"

    c1x = x1 + (x2 - x1) * 0.30
    c2x = x1 + (x2 - x1) * 0.70
    c1y = y1 + abs(w.sag)
    c2y = y2 + abs(w.sag)
    return f"M {x1:.1f},{y1:.1f} C {c1x:.1f},{c1y:.1f} {c2x:.1f},{c2y:.1f} {x2:.1f},{y2:.1f}"


def render_wires_svg(wires: List[WireSegment]) -> str:
    """Renderuje warstwę przewodów z podziałem na cień, izolację i wtyki."""
    parts: List[str] = ['<g class="tuc-wires-layer">']
    for w in wires:
        d = wire_bezier_path(w)
        x1, y1 = w.from_xy
        x2, y2 = w.to_xy
        parts.append(
            f'<g class="tuc-wire" data-wire-idx="{w.index}" data-net="{escape(w.net_name)}" '
            f'data-from="{escape(w.from_pin)}" data-to="{escape(w.to_pin)}" '
            f'data-stage="{escape(w.stage)}">\n'
            f'  <path d="{d}" transform="translate(1.5, 3.5)" fill="none" stroke="rgba(0,0,0,0.34)" stroke-width="4.4" stroke-linecap="round"/>\n'
            f'  <path d="{d}" fill="none" stroke="#18181b" stroke-width="5.2" stroke-linecap="round"/>\n'
            f'  <path class="tuc-wire-core" d="{d}" fill="none" stroke="{w.color}" stroke-width="3.6" stroke-linecap="round"/>\n'
            f'  <path d="{d}" transform="translate(0, -0.9)" fill="none" stroke="rgba(255,255,255,0.28)" stroke-width="1.0" stroke-linecap="round"/>\n'
            f'  <circle cx="{x1:.1f}" cy="{y1:.1f}" r="3.4" fill="#3f3f46" stroke="{w.color}" stroke-width="1.3"/>\n'
            f'  <circle cx="{x2:.1f}" cy="{y2:.1f}" r="3.4" fill="#3f3f46" stroke="{w.color}" stroke-width="1.3"/>\n'
            f'</g>'
        )
    parts.append("</g>")
    return "\n".join(parts)
