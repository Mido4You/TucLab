"""Implementacja Panelu 36D — BRAMKI LOGICZNE III (2x NOT, 3x NOR2, 2x NOR4)."""

from __future__ import annotations

from .panel_36b import _FixedSevenGatePanel
from .registry import register_panel


@register_panel("36D")
class Panel36D(_FixedSevenGatePanel):
    """Panel 36D: BRAMKI LOGICZNE III — symetryczny odpowiednik 36B na bramkach NOR."""

    PANEL_TYPE = "36D"
    HEADER_COLOR = "#005ba8"
    FOOTER_TITLE = "BRAMKI LOGICZNE III"
    GATE_PREFIX = "NOR"
