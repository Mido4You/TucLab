"""Implementacja Panelu 47B - KOMPARATOR 4-BITOWY (komparator 4-bitowy typu 7485 z wejściami kaskadowymi)."""

from __future__ import annotations

from html import escape
from typing import Dict, List

from ..core.schema import ComponentInstance, LogicVal, PinSpec
from .base import BasePanel
from .registry import register_panel


@register_panel("47B")
class Panel47B(BasePanel):
    """Panel 47B: szyna zasilania po lewej oraz 4-bitowy komparator cyfrowy (COMP4)."""

    PANEL_TYPE = "47B"
    DEFAULT_WIDTH = 256.0
    HEADER_COLOR = "#7a1f5c"
    FOOTER_TITLE = "KOMPARATOR 4-BITOWY"

    def build_components(self) -> List[ComponentInstance]:
        comps: List[ComponentInstance] = []

        # Szyna zasilania po lewej (5 gniazd +5V, 5 gniazd 0V jak na zdjęciu Panelu 47B)
        v5_ys = [96.0 + i * 16.0 for i in range(5)]
        gnd_ys = [232.0 + i * 16.0 for i in range(5)]
        p_v5 = PinSpec(
            name="OUT",
            direction="pwr",
            sockets=[(20.0, yy) for yy in v5_ys],
            led_pos=(31.0, 128.0),
            constant_val=1,
            label="+5V",
        )
        p_gnd = PinSpec(
            name="OUT",
            direction="pwr",
            sockets=[(20.0, yy) for yy in gnd_ys],
            led_pos=(31.0, 264.0),
            constant_val=0,
            label="0V",
        )
        comps.append(ComponentInstance(id=f"{self.id}.V5", kind="PWR", panel_id=self.id, pins={"OUT": p_v5}))
        comps.append(ComponentInstance(id=f"{self.id}.GND", kind="PWR", panel_id=self.id, pins={"OUT": p_gnd}))

        alias = "CMP1"
        if self.config.slots and "id" in self.config.slots[0]:
            alias = str(self.config.slots[0]["id"])

        pins: Dict[str, PinSpec] = {}

        # Wejścia A0..A3 (lewa górna grupa)
        for i, yy in enumerate([102.0, 120.0, 138.0, 156.0]):
            pins[f"A{i}"] = PinSpec(
                name=f"A{i}",
                direction="in",
                sockets=[(84.0, yy), (100.0, yy)],
                default_val="X",
                label=f"A{i}",
            )

        # Wejścia B0..B3 (lewa dolna grupa)
        for i, yy in enumerate([196.0, 214.0, 232.0, 250.0]):
            pins[f"B{i}"] = PinSpec(
                name=f"B{i}",
                direction="in",
                sockets=[(84.0, yy), (100.0, yy)],
                default_val="X",
                label=f"B{i}",
            )

        # Wejścia kaskadowe (prawa górna grupa)
        for pname, lbl, yy in [("I_GT", "A>B", 110.0), ("I_EQ", "A=B", 128.0), ("I_LT", "A<B", 146.0)]:
            pins[pname] = PinSpec(
                name=pname,
                direction="in",
                sockets=[(196.0, yy), (212.0, yy)],
                default_val="X",
                label=lbl,
            )

        # Wyjścia komparatora (prawa dolna grupa)
        for pname, lbl, yy in [("O_GT", "A>B", 204.0), ("O_EQ", "A=B", 222.0), ("O_LT", "A<B", 240.0)]:
            pins[pname] = PinSpec(
                name=pname,
                direction="out",
                sockets=[(196.0, yy), (212.0, yy)],
                led_pos=(185.0, yy),
                default_val="X",
                label=lbl,
            )

        comps.append(
            ComponentInstance(
                id=f"{self.id}.{alias}",
                kind="COMP4",
                panel_id=self.id,
                slot=1,
                pins=pins,
                meta={"alias": alias},
                local_aliases=[alias],
            )
        )
        return comps

    def render_body_svg(self, pin_values: Dict[str, LogicVal]) -> str:
        px, py = self.x, self.y
        parts: List[str] = []

        v5_comp = next(c for c in self.components if c.id.endswith(".V5"))
        gnd_comp = next(c for c in self.components if c.id.endswith(".GND"))
        parts.append(
            self.render_power_rail(
                v5_comp.get_pin("OUT"),
                gnd_comp.get_pin("OUT"),
                f"{v5_comp.id}.OUT",
                f"{gnd_comp.id}.OUT",
                socket_radius=4.1,
                box_y_offset=180.0,
            )
        )

        cmp = next(c for c in self.components if c.kind == "COMP4")
        bx, bw = px + 122.0, 54.0
        by, bh = py + 84.0, 192.0
        cx_mid = bx + bw / 2.0
        cy_mid = by + bh / 2.0

        # Wejścia A0..A3 i B0..B3 po lewej
        for prefix in ("A", "B"):
            for i in range(4):
                pin = cmp.get_pin(f"{prefix}{i}")
                sx0, sy = pin.sockets[0]
                sx1, _ = pin.sockets[1]
                parts.extend([
                    f'<line x1="{sx0}" y1="{sy}" x2="{bx}" y2="{sy}" stroke="#27272a" stroke-width="1.15"/>',
                    f'<text x="{sx0-10}" y="{sy+3}" text-anchor="end" fill="#18181b" font-size="8.2" font-weight="700">{prefix}{i}</text>',
                    self.render_socket(sx0, sy, "neutral", pin.full_id(cmp.id), 0, radius=4.0),
                    self.render_socket(sx1, sy, "neutral", pin.full_id(cmp.id), 1, radius=4.0),
                ])

        # Wejścia kaskadowe (prawa góra)
        for pname in ("I_GT", "I_EQ", "I_LT"):
            pin = cmp.get_pin(pname)
            sx0, sy = pin.sockets[0]
            sx1, _ = pin.sockets[1]
            parts.extend([
                f'<line x1="{bx+bw}" y1="{sy}" x2="{sx1}" y2="{sy}" stroke="#27272a" stroke-width="1.15"/>',
                self.render_socket(sx0, sy, "neutral", pin.full_id(cmp.id), 0, radius=4.0),
                self.render_socket(sx1, sy, "neutral", pin.full_id(cmp.id), 1, radius=4.0),
                f'<text x="{sx1+10}" y="{sy+3}" text-anchor="start" fill="#18181b" font-size="8.0" font-weight="700">{escape(pin.label)}</text>',
            ])

        # Wyjścia komparatora (prawa dół)
        for pname in ("O_GT", "O_EQ", "O_LT"):
            pin = cmp.get_pin(pname)
            ov = pin_values.get(pin.full_id(cmp.id), "X")
            sx0, sy = pin.sockets[0]
            sx1, _ = pin.sockets[1]
            parts.extend([
                f'<line x1="{bx+bw}" y1="{sy}" x2="{sx1}" y2="{sy}" stroke="#27272a" stroke-width="1.15"/>',
                self.render_led(pin.led_pos[0], pin.led_pos[1], ov, pin.full_id(cmp.id), radius=2.6),
                self.render_socket(sx0, sy, "neutral", pin.full_id(cmp.id), 0, radius=4.0),
                self.render_socket(sx1, sy, "neutral", pin.full_id(cmp.id), 1, radius=4.0),
                f'<text x="{sx1+10}" y="{sy+3}" text-anchor="start" fill="#18181b" font-size="8.0" font-weight="800">{escape(pin.label)}</text>',
            ])

        # Żółta obudowa komparatora
        parts.extend([
            f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="#d4c373" stroke="#18181b" stroke-width="1.4"/>',
            f'<text x="{bx+8}" y="{py+129}" text-anchor="middle" fill="#18181b" font-size="5.3" font-weight="700" transform="rotate(-90 {bx+8} {py+129})">WEJŚCIA A</text>',
            f'<text x="{bx+8}" y="{py+223}" text-anchor="middle" fill="#18181b" font-size="5.3" font-weight="700" transform="rotate(-90 {bx+8} {py+223})">WEJŚCIA B</text>',
            f'<text x="{bx+bw-7}" y="{py+128}" text-anchor="middle" fill="#18181b" font-size="4.6" font-weight="700" transform="rotate(-90 {bx+bw-7} {py+128})">WEJŚCIA KASKADOWE</text>',
            f'<text x="{bx+bw-7}" y="{py+222}" text-anchor="middle" fill="#18181b" font-size="5.3" font-weight="700" transform="rotate(-90 {bx+bw-7} {py+222})">WYJŚCIA</text>',
            f'<text x="{cx_mid}" y="{cy_mid}" text-anchor="middle" fill="#18181b" font-size="7.3" font-weight="800" transform="rotate(-90 {cx_mid} {cy_mid})">KOMPARATOR 4-bitowy</text>',
        ])

        return "\n  ".join(parts)
