"""Klasa bazowa dla paneli laboratoryjnych TUC oraz współdzielone prymitywy SVG."""

from __future__ import annotations

from abc import ABC, abstractmethod
from html import escape
from typing import Dict, List, Optional, Tuple

from ..core.schema import ComponentInstance, LogicVal, PanelConfig, PinSpec


class BasePanel(ABC):
    """Abstrakcyjny panel laboratoryjny (domyślnie 220x360 px) — baza pod wtyczki paneli."""

    PANEL_TYPE: str = "BASE"
    DEFAULT_WIDTH: float = 220.0
    DEFAULT_HEIGHT: float = 360.0
    HEADER_COLOR: str = "#334155"
    FOOTER_TITLE: str = "PANEL"
    SHOW_CLOSE_BTN: bool = True

    def __init__(self, config: PanelConfig, x: float = 0.0, y: float = 0.0) -> None:
        self.config = config
        self.id = config.id
        self.x = x
        self.y = y
        self.width = self.DEFAULT_WIDTH
        self.height = self.DEFAULT_HEIGHT
        self.components: List[ComponentInstance] = []
        self._build_and_offset()

    def _build_and_offset(self) -> None:
        raw_comps = self.build_components()
        for comp in raw_comps:
            for pin in comp.pins.values():
                pin.sockets = [(self.x + sx, self.y + sy) for (sx, sy) in pin.sockets]
                if pin.led_pos is not None:
                    pin.led_pos = (self.x + pin.led_pos[0], self.y + pin.led_pos[1])
        self.components = raw_comps

    @abstractmethod
    def build_components(self) -> List[ComponentInstance]:
        """Zwraca listę komponentów z lokalnymi współrzędnymi gniazd i diod LED."""

    @abstractmethod
    def render_body_svg(self, pin_values: Dict[str, LogicVal]) -> str:
        """Renderuje zawartość wnętrza panelu (w układzie globalnym przez translate(x,y) lub bezp.)."""

    def render_svg(self, pin_values: Dict[str, LogicVal]) -> str:
        badge = self.config.title_badge or self.id
        footer = self.config.footer_title or self.FOOTER_TITLE
        body = self.render_body_svg(pin_values)
        return (
            f'<g class="tuc-panel" data-panel-id="{escape(self.id)}" data-panel-type="{escape(self.PANEL_TYPE)}">\n'
            f'  {self.render_chassis(badge, footer)}\n'
            f'  {body}\n'
            f'</g>'
        )

    # ------------------------------------------------------------------
    # Współdzielone prymitywy SVG
    # ------------------------------------------------------------------

    def render_chassis(self, badge_text: str, footer_text: str) -> str:
        x, y, w, h = self.x, self.y, self.width, self.height
        parts = [
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="#dbd9d4" stroke="#262128" stroke-width="1.5"/>',
            # Górny pasek biały/jasny
            f'<rect x="{x+1}" y="{y+1}" width="{w-2}" height="26" fill="#ebe9e4" stroke="#b9b6ae" stroke-width="0.6"/>',
            # Kolorowa plakietka identyfikatora panelu (np. "36W #1")
            f'<rect x="{x}" y="{y}" width="84" height="25" fill="{self.HEADER_COLOR}"/>',
            f'<text x="{x+10}" y="{y+17}" fill="#ffffff" font-size="14" font-weight="800" '
            f'font-family="Segoe UI, Arial, sans-serif">{escape(badge_text)}</text>',
            self.render_screw(x + w / 2.0, y + 13),
        ]
        if self.SHOW_CLOSE_BTN:
            parts.append(self.render_close_btn(x + w - 21, y + 5))
        # Dolna stopka
        parts.extend([
            f'<rect x="{x}" y="{y+h-20}" width="{w}" height="20" fill="{self.HEADER_COLOR}"/>',
            f'<text x="{x+w/2.0}" y="{y+h-6}" text-anchor="middle" fill="#f1f5f9" font-size="8.5" '
            f'font-weight="700" letter-spacing="0.4" font-family="Segoe UI, Arial, sans-serif">{escape(footer_text)}</text>',
        ])
        return "\n  ".join(parts)

    @staticmethod
    def render_screw(cx: float, cy: float) -> str:
        return (
            f'<g>'
            f'<circle cx="{cx}" cy="{cy}" r="6.5" fill="url(#screwGrad)" stroke="#64625d" stroke-width="0.8"/>'
            f'<line x1="{cx-3.2}" y1="{cy}" x2="{cx+3.2}" y2="{cy}" stroke="#4b4945" stroke-width="1.1"/>'
            f'<line x1="{cx}" y1="{cy-2.4}" x2="{cx}" y2="{cy+2.4}" stroke="#4b4945" stroke-width="0.9"/>'
            f'</g>'
        )

    @staticmethod
    def render_close_btn(x: float, y: float) -> str:
        return (
            f'<g>'
            f'<rect x="{x}" y="{y}" width="15" height="15" rx="2" fill="#b43b38" stroke="#7f1d1d" stroke-width="0.8"/>'
            f'<path d="M{x+4},{y+4} L{x+11},{y+11} M{x+11},{y+4} L{x+4},{y+11}" '
            f'stroke="#ffffff" stroke-width="1.6" stroke-linecap="round"/>'
            f'</g>'
        )

    @staticmethod
    def render_overline_text(
        x: float,
        y: float,
        text: str,
        overline: bool = False,
        size: float = 9.5,
        color: str = "#18181b",
        anchor: str = "middle",
        weight: str = "700",
    ) -> str:
        """Renderuje tekst z kreską negacji jako ostrą linię SVG (bez Unicode combining macron)."""
        elems = [
            f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{color}" font-size="{size}" '
            f'font-weight="{weight}" font-family="Segoe UI, Arial, sans-serif">{escape(text)}</text>'
        ]
        if overline:
            w_approx = max(6.0, len(text) * size * 0.62)
            if anchor == "middle":
                lx1, lx2 = x - w_approx / 2.0, x + w_approx / 2.0
            elif anchor == "end":
                lx1, lx2 = x - w_approx, x
            else:
                lx1, lx2 = x, x + w_approx
            ly = y - size * 0.88
            elems.append(
                f'<line x1="{lx1:.1f}" y1="{ly:.1f}" x2="{lx2:.1f}" y2="{ly:.1f}" '
                f'stroke="{color}" stroke-width="1.2"/>'
            )
        return "".join(elems)

    @staticmethod
    def render_socket(
        cx: float,
        cy: float,
        ring_tint: str = "neutral",
        pin_id: str = "",
        sock_idx: int = 0,
        radius: float = 5.3,
    ) -> str:
        """Renderuje gniazdo bananowe z metalicznym pierścieniem i otworem."""
        if ring_tint == "red":
            outer = "#dc2626"
            inner_ring = "#fca5a5"
        elif ring_tint == "green":
            outer = "#16a34a"
            inner_ring = "#86efac"
        else:
            outer = "#474540"
            inner_ring = "#a8a59e"
        r_mid = radius * 0.68
        r_hole = radius * 0.415
        return (
            f'<g class="tuc-socket" data-pin="{escape(pin_id)}" data-sock="{sock_idx}">'
            f'<circle cx="{cx}" cy="{cy}" r="{radius:.1f}" fill="{outer}" stroke="#1c1917" stroke-width="0.85"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r_mid:.1f}" fill="{inner_ring}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r_hole:.1f}" fill="#18181b"/>'
            f'</g>'
        )

    @staticmethod
    def render_led(cx: float, cy: float, val: LogicVal, pin_id: str = "", radius: float = 2.9) -> str:
        """Renderuje diodę LED: 1 = czerwona, 0 = zielona, X = szara."""
        if val == 1:
            fill = "#ef4444"
            stroke = "#991b1b"
            glow_fill = "url(#ledRedGlow)"
            glow_op = "0.85"
        elif val == 0:
            fill = "#22c55e"
            stroke = "#166534"
            glow_fill = "url(#ledGreenGlow)"
            glow_op = "0.85"
        else:
            fill = "#94a3b8"
            stroke = "#475569"
            glow_fill = "url(#ledGreenGlow)"
            glow_op = "0"
        r_glow = radius * 2.2
        glow = f'<circle class="tuc-led-glow" cx="{cx}" cy="{cy}" r="{r_glow:.1f}" fill="{glow_fill}" opacity="{glow_op}"/>'
        return (
            f'<g class="tuc-led-wrap" data-led-pin="{escape(pin_id)}">'
            f'{glow}'
            f'<circle class="tuc-led" data-pin="{escape(pin_id)}" cx="{cx}" cy="{cy}" r="{radius:.1f}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="0.7"/>'
            f'</g>'
        )

    def render_power_rail(
        self,
        v5_pin: PinSpec,
        gnd_pin: PinSpec,
        v5_id: str,
        gnd_id: str,
        socket_radius: float = 5.3,
        box_y_offset: float = 190.0,
    ) -> str:
        """Renderuje pionową szynę zasilania po lewej stronie panelu."""
        px, py = self.x, self.y
        parts: List[str] = []
        zx, zy = px + 8, py + box_y_offset
        if v5_pin.sockets:
            xs = v5_pin.sockets[0][0]
            y_top = v5_pin.sockets[0][1]
            parts.append(f'<line x1="{xs}" y1="{y_top}" x2="{xs}" y2="{zy+8}" stroke="#3f3f46" stroke-width="1.3"/>')
        if gnd_pin.sockets:
            xs = gnd_pin.sockets[0][0]
            y_bot = gnd_pin.sockets[-1][1]
            parts.append(f'<line x1="{xs}" y1="{zy+28}" x2="{xs}" y2="{y_bot+8}" stroke="#3f3f46" stroke-width="1.3"/>')
            # Symbol masy na samym dole szyny
            parts.append(f'<line x1="{xs-5}" y1="{y_bot+8}" x2="{xs+5}" y2="{y_bot+8}" stroke="#3f3f46" stroke-width="1.4"/>')

        # Blok ZASILANIE +5V / 0V
        parts.extend([
            f'<rect x="{zx}" y="{zy}" width="44" height="34" rx="3" fill="#c7c5bf" stroke="#57534e" stroke-width="1"/>',
            f'<polygon points="{zx},{zy+7} {zx+6},{zy+17} {zx},{zy+27}" fill="#b91c1c"/>',
            f'<circle cx="{zx+12}" cy="{zy+9.5}" r="3.1" fill="#262626" stroke="#78716c" stroke-width="0.8"/>',
            f'<circle cx="{zx+12}" cy="{zy+24.5}" r="3.1" fill="#262626" stroke="#78716c" stroke-width="0.8"/>',
            f'<text x="{zx+30}" y="{zy+12.5}" text-anchor="middle" fill="#b91c1c" font-size="6.6" font-weight="800">+5V</text>',
            f'<text x="{zx+25}" y="{zy+20}" text-anchor="middle" fill="#27272a" font-size="4.8" font-weight="700">ZASILANIE</text>',
            f'<text x="{zx+30}" y="{zy+28}" text-anchor="middle" fill="#15803d" font-size="6.6" font-weight="800">0V</text>',
        ])

        for idx, (sx, sy) in enumerate(v5_pin.sockets):
            parts.append(self.render_socket(sx, sy, "red", v5_id, idx, radius=socket_radius))
        if v5_pin.led_pos:
            parts.append(self.render_led(v5_pin.led_pos[0], v5_pin.led_pos[1], 1, v5_id, radius=min(2.9, socket_radius * 0.6)))
            parts.append(
                f'<text x="{v5_pin.led_pos[0]+5.5}" y="{v5_pin.led_pos[1]+3}" fill="#18181b" '
                f'font-size="8" font-weight="700">1</text>'
            )

        for idx, (sx, sy) in enumerate(gnd_pin.sockets):
            parts.append(self.render_socket(sx, sy, "green", gnd_id, idx, radius=socket_radius))
        if gnd_pin.led_pos:
            parts.append(self.render_led(gnd_pin.led_pos[0], gnd_pin.led_pos[1], 0, gnd_id, radius=min(2.9, socket_radius * 0.6)))
            parts.append(
                f'<text x="{gnd_pin.led_pos[0]+5.5}" y="{gnd_pin.led_pos[1]+3}" fill="#18181b" '
                f'font-size="8" font-weight="700">0</text>'
            )
        return "\n  ".join(parts)

    def render_pin_track(
        self,
        pin: PinSpec,
        comp_id: str,
        val: LogicVal,
        body_edge_x: float,
        ring_tint: str = "neutral",
        socket_radius: float = 5.3,
    ) -> str:
        """Renderuje ścieżkę + 2 gniazda + LED dla jednego pinu bramki/przerzutnika."""
        if not pin.sockets:
            return ""
        xs = [s[0] for s in pin.sockets]
        y = pin.sockets[0][1]
        x_min = min(min(xs), body_edge_x)
        x_max = max(max(xs), body_edge_x)
        full_pin = pin.full_id(comp_id)
        parts = [f'<line x1="{x_min}" y1="{y}" x2="{x_max}" y2="{y}" stroke="#27272a" stroke-width="1.25"/>']
        for idx, (sx, sy) in enumerate(pin.sockets):
            parts.append(self.render_socket(sx, sy, ring_tint, full_pin, idx, radius=socket_radius))
        if pin.led_pos is not None:
            parts.append(self.render_led(pin.led_pos[0], pin.led_pos[1], val, full_pin, radius=min(2.9, socket_radius * 0.65)))
        return "\n  ".join(parts)

    @staticmethod
    def render_gate_symbol(
        cx: float,
        cy: float,
        gate_kind: str,
        width: float = 30.0,
        height: Optional[float] = None,
    ) -> str:
        """Rysuje żółty symbol bramki logicznej (obsługuje też bramki 4-wejściowe)."""
        kind = gate_kind.upper()
        is_neg = kind.startswith("NAND") or kind.startswith("NOR") or kind == "NOT"
        fill = "#d4c373"
        stroke = "#18181b"

        if kind == "NOT":
            hw = width * 0.34
            hh = (height * 0.45) if height else 9.0
            pts = f"{cx-hw},{cy-hh} {cx+hw*0.7},{cy} {cx-hw},{cy+hh}"
            return (
                f'<g>'
                f'<polygon points="{pts}" fill="{fill}" stroke="{stroke}" stroke-width="1.35"/>'
                f'<circle cx="{cx+hw*0.7+3.2}" cy="{cy}" r="3.0" fill="#f8fafc" stroke="{stroke}" stroke-width="1.15"/>'
                f'</g>'
            )

        w = width
        if height is not None:
            h = height
        elif kind.endswith("4"):
            h = 34.0
        elif kind.endswith("3"):
            h = 30.0
        else:
            h = 24.0
        x0 = cx - w / 2.0
        y0 = cy - h / 2.0

        if "AND" in kind:
            d = (
                f"M {x0},{y0} L {x0+w*0.52},{y0} "
                f"A {w*0.48},{h/2.0} 0 0 1 {x0+w*0.52},{y0+h} "
                f"L {x0},{y0+h} Z"
            )
            label = "NAND" if is_neg else "AND"
        elif "XOR" in kind:
            d = (
                f"M {x0+5},{y0} Q {x0+11},{cy} {x0+5},{y0+h} "
                f"Q {x0+w*0.65},{y0+h} {x0+w},{cy} "
                f"Q {x0+w*0.65},{y0} {x0+5},{y0} Z"
            )
            extra = (
                f'<path d="M {x0},{y0} Q {x0+6},{cy} {x0},{y0+h}" '
                f'fill="none" stroke="{stroke}" stroke-width="1.35"/>'
            )
            return (
                f'<g>'
                f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="1.35"/>'
                f'{extra}'
                f'<text x="{cx+2}" y="{cy+3}" text-anchor="middle" fill="#18181b" '
                f'font-size="6.8" font-weight="800">XOR</text>'
                f'</g>'
            )
        else:
            d = (
                f"M {x0},{y0} Q {x0+7},{cy} {x0},{y0+h} "
                f"Q {x0+w*0.62},{y0+h} {x0+w},{cy} "
                f"Q {x0+w*0.62},{y0} {x0},{y0} Z"
            )
            label = "NOR" if is_neg else "OR"

        bubble = ""
        if is_neg:
            bubble = f'<circle cx="{x0+w+3.1}" cy="{cy}" r="3.0" fill="#f8fafc" stroke="{stroke}" stroke-width="1.15"/>'

        return (
            f'<g>'
            f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="1.35"/>'
            f'{bubble}'
            f'<text x="{cx-1}" y="{cy+2.6}" text-anchor="middle" fill="#18181b" '
            f'font-size="6.6" font-weight="800" font-family="Segoe UI, Arial, sans-serif">{label}</text>'
            f'</g>'
        )
