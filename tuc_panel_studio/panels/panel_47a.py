"""Implementacja Panelu 47A - SUMATOR 4-BITOWY (sumator binarny równoległy 4-bitowy z C0, A0..A3, B0..B3, S0..S3, C4)."""

from __future__ import annotations

from typing import Dict, List

from ..core.schema import ComponentInstance, LogicVal, PinSpec
from .base import BasePanel
from .registry import register_panel


@register_panel("47A")
class Panel47A(BasePanel):
    """Panel 47A: szyna zasilania po lewej oraz 4-bitowy sumator binarny równoległy (ADDER4)."""

    PANEL_TYPE = "47A"
    DEFAULT_WIDTH = 248.0
    HEADER_COLOR = "#1f4558"
    FOOTER_TITLE = "SUMATOR 4-BITOWY"

    def build_components(self) -> List[ComponentInstance]:
        comps: List[ComponentInstance] = []

        # Szyna zasilania po lewej (5 gniazd +5V, 5 gniazd 0V jak na zdjęciu Panelu 47A)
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

        alias = "ADD1"
        if self.config.slots and "id" in self.config.slots[0]:
            alias = str(self.config.slots[0]["id"])

        pins: Dict[str, PinSpec] = {}

        # Przeniesienie wyjściowe C4 (góra) i wejściowe C0 (dół)
        pins["C4"] = PinSpec(
            name="C4",
            direction="out",
            sockets=[(154.0, 50.0), (154.0, 64.0)],
            led_pos=(154.0, 75.0),
            default_val="X",
            label="C4",
        )
        pins["C0"] = PinSpec(
            name="C0",
            direction="in",
            sockets=[(154.0, 294.0), (154.0, 308.0)],
            default_val="X",
            label="C0",
        )

        # Wejścia A0..A3 (lewa górna grupa)
        for i, yy in enumerate([102.0, 120.0, 138.0, 156.0]):
            pins[f"A{i}"] = PinSpec(
                name=f"A{i}",
                direction="in",
                sockets=[(88.0, yy), (104.0, yy)],
                default_val="X",
                label=f"A{i}",
            )

        # Wejścia B0..B3 (lewa dolna grupa)
        for i, yy in enumerate([196.0, 214.0, 232.0, 250.0]):
            pins[f"B{i}"] = PinSpec(
                name=f"B{i}",
                direction="in",
                sockets=[(88.0, yy), (104.0, yy)],
                default_val="X",
                label=f"B{i}",
            )

        # Wyjścia S0..S3 (prawa strona)
        for i, yy in enumerate([146.0, 166.0, 186.0, 206.0]):
            pins[f"S{i}"] = PinSpec(
                name=f"S{i}",
                direction="out",
                sockets=[(204.0, yy), (220.0, yy)],
                led_pos=(192.0, yy),
                default_val="X",
                label=f"S{i}",
            )

        comps.append(
            ComponentInstance(
                id=f"{self.id}.{alias}",
                kind="ADDER4",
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

        adder = next(c for c in self.components if c.kind == "ADDER4")
        bx, bw = px + 126.0, 56.0
        by, bh = py + 84.0, 192.0
        cx_mid = bx + bw / 2.0
        cy_mid = by + bh / 2.0

        # Przeniesienie C4 u góry
        c4_pin = adder.get_pin("C4")
        c4_val = pin_values.get(c4_pin.full_id(adder.id), "X")
        parts.extend([
            f'<line x1="{cx_mid}" y1="{by}" x2="{cx_mid}" y2="{c4_pin.sockets[0][1]}" stroke="#27272a" stroke-width="1.2"/>',
            self.render_led(c4_pin.led_pos[0], c4_pin.led_pos[1], c4_val, c4_pin.full_id(adder.id), radius=2.6),
            self.render_socket(c4_pin.sockets[0][0], c4_pin.sockets[0][1], "neutral", c4_pin.full_id(adder.id), 0, radius=4.1),
            self.render_socket(c4_pin.sockets[1][0], c4_pin.sockets[1][1], "neutral", c4_pin.full_id(adder.id), 1, radius=4.1),
            f'<text x="{cx_mid}" y="{py+40}" text-anchor="middle" fill="#18181b" font-size="8.5" font-weight="800">C4</text>',
        ])

        # Przeniesienie C0 u dołu
        c0_pin = adder.get_pin("C0")
        parts.extend([
            f'<line x1="{cx_mid}" y1="{by+bh}" x2="{cx_mid}" y2="{c0_pin.sockets[1][1]}" stroke="#27272a" stroke-width="1.2"/>',
            self.render_socket(c0_pin.sockets[0][0], c0_pin.sockets[0][1], "neutral", c0_pin.full_id(adder.id), 0, radius=4.1),
            self.render_socket(c0_pin.sockets[1][0], c0_pin.sockets[1][1], "neutral", c0_pin.full_id(adder.id), 1, radius=4.1),
            f'<text x="{cx_mid}" y="{py+323}" text-anchor="middle" fill="#18181b" font-size="8.5" font-weight="800">C0</text>',
        ])

        # Wejścia A0..A3 i B0..B3 po lewej
        for prefix in ("A", "B"):
            for i in range(4):
                pin = adder.get_pin(f"{prefix}{i}")
                sx0, sy = pin.sockets[0]
                sx1, _ = pin.sockets[1]
                parts.extend([
                    f'<line x1="{sx0}" y1="{sy}" x2="{bx}" y2="{sy}" stroke="#27272a" stroke-width="1.15"/>',
                    f'<text x="{sx0-10}" y="{sy+3}" text-anchor="end" fill="#18181b" font-size="8.2" font-weight="700">{prefix}{i}</text>',
                    self.render_socket(sx0, sy, "neutral", pin.full_id(adder.id), 0, radius=4.0),
                    self.render_socket(sx1, sy, "neutral", pin.full_id(adder.id), 1, radius=4.0),
                ])

        # Wyjścia S0..S3 po prawej
        for i in range(4):
            pin = adder.get_pin(f"S{i}")
            sv = pin_values.get(pin.full_id(adder.id), "X")
            sx0, sy = pin.sockets[0]
            sx1, _ = pin.sockets[1]
            parts.extend([
                f'<line x1="{bx+bw}" y1="{sy}" x2="{sx1}" y2="{sy}" stroke="#27272a" stroke-width="1.15"/>',
                self.render_led(pin.led_pos[0], pin.led_pos[1], sv, pin.full_id(adder.id), radius=2.6),
                self.render_socket(sx0, sy, "neutral", pin.full_id(adder.id), 0, radius=4.0),
                self.render_socket(sx1, sy, "neutral", pin.full_id(adder.id), 1, radius=4.0),
                f'<text x="{sx1+10}" y="{sy+3}" text-anchor="start" fill="#18181b" font-size="8.2" font-weight="800">S{i}</text>',
            ])

        # Żółta obudowa sumatora z opisami wewnątrz (identycznie jak na zdjęciu 47A)
        parts.extend([
            f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="#d4c373" stroke="#18181b" stroke-width="1.4"/>',
            f'<text x="{cx_mid}" y="{by+10}" text-anchor="middle" fill="#18181b" font-size="4.6" font-weight="700">PRZENIESIENIE WY</text>',
            f'<text x="{cx_mid}" y="{by+bh-5}" text-anchor="middle" fill="#18181b" font-size="4.6" font-weight="700">PRZENIESIENIE WE</text>',
            f'<text x="{bx+8}" y="{py+129}" text-anchor="middle" fill="#18181b" font-size="5.3" font-weight="700" transform="rotate(-90 {bx+8} {py+129})">WEJŚCIA A</text>',
            f'<text x="{bx+8}" y="{py+223}" text-anchor="middle" fill="#18181b" font-size="5.3" font-weight="700" transform="rotate(-90 {bx+8} {py+223})">WEJŚCIA B</text>',
            f'<text x="{bx+bw-6}" y="{py+176}" text-anchor="middle" fill="#18181b" font-size="5.3" font-weight="700" transform="rotate(-90 {bx+bw-6} {py+176})">WYJŚCIA S</text>',
            f'<text x="{cx_mid-3}" y="{cy_mid}" text-anchor="middle" fill="#18181b" font-size="7.4" font-weight="800" transform="rotate(-90 {cx_mid-3} {cy_mid})">SUMATOR BINARNY</text>',
            f'<text x="{cx_mid+7}" y="{cy_mid}" text-anchor="middle" fill="#18181b" font-size="6.4" font-weight="700" transform="rotate(-90 {cx_mid+7} {cy_mid})">RÓWNOLEGŁY 4-bitowy</text>',
        ])

        return "\n  ".join(parts)
