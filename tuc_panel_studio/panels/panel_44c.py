"""Implementacja Panelu 44C — MULTIPLEKSER 16:1 (odwracający typu 74150 z wejściem Ē)."""

from __future__ import annotations

from typing import Dict, List

from ..core.schema import ComponentInstance, LogicVal, PinSpec
from .base import BasePanel
from .registry import register_panel


@register_panel("44C")
class Panel44C(BasePanel):
    """Panel 44C: multiplekser 16->1 (Ē, I0..I15, adresy A..D, wyjście zanegowane Ȳ)."""

    PANEL_TYPE = "44C"
    DEFAULT_WIDTH = 248.0
    HEADER_COLOR = "#21534a"
    FOOTER_TITLE = "MULTIPLEKSER"

    def build_components(self) -> List[ComponentInstance]:
        comps: List[ComponentInstance] = []

        # Szyna zasilania po lewej (7 gniazd +5V, 7 gniazd 0V jak na zdjęciu)
        v5_ys = [66.0 + i * 16.0 for i in range(7)]
        gnd_ys = [220.0 + i * 16.0 for i in range(7)]
        p_v5 = PinSpec(
            name="OUT",
            direction="pwr",
            sockets=[(20.0, yy) for yy in v5_ys],
            led_pos=(31.0, 98.0),
            constant_val=1,
            label="+5V",
        )
        p_gnd = PinSpec(
            name="OUT",
            direction="pwr",
            sockets=[(20.0, yy) for yy in gnd_ys],
            led_pos=(31.0, 268.0),
            constant_val=0,
            label="0V",
        )
        comps.append(ComponentInstance(id=f"{self.id}.V5", kind="PWR", panel_id=self.id, pins={"OUT": p_v5}))
        comps.append(ComponentInstance(id=f"{self.id}.GND", kind="PWR", panel_id=self.id, pins={"OUT": p_gnd}))

        alias = "MUX1"
        if self.config.slots and "id" in self.config.slots[0]:
            alias = str(self.config.slots[0]["id"])

        pins: Dict[str, PinSpec] = {}
        # Strob E_bar u góry
        pins["E_bar"] = PinSpec(
            name="E_bar",
            direction="in",
            sockets=[(100.0, 44.0), (114.0, 44.0)],
            led_pos=(126.0, 44.0),
            default_val=1,
            label="E",
            overline=True,
        )

        # 16 wejść danych I0..I15 ułożonych naprzemiennie (schodek lewo/prawo dla maksymalnej czytelności)
        for i in range(16):
            iy = 74.0 + i * 13.0
            sx0 = 96.0 if (i % 2 == 0) else 76.0
            sx1 = sx0 + 14.0
            pins[f"I{i}"] = PinSpec(
                name=f"I{i}",
                direction="in",
                sockets=[(sx0, iy), (sx1, iy)],
                default_val="X",
                label=f"I{i}",
            )

        # 4 wejścia adresowe A, B, C, D na dole (kolumny pionowe pod blokiem MUX)
        for idx_s, sname in enumerate(["A", "B", "C", "D"]):
            cx = 142.0 + idx_s * 14.0
            pins[sname] = PinSpec(
                name=sname,
                direction="in",
                sockets=[(cx, 294.0), (cx, 309.0)],
                led_pos=(cx, 282.0),
                default_val="X",
                label=sname,
            )

        # Wyjście zanegowane Y_bar po prawej
        pins["Y_bar"] = PinSpec(
            name="Y_bar",
            direction="out",
            sockets=[(214.0, 172.0), (229.0, 172.0)],
            led_pos=(201.0, 172.0),
            default_val="X",
            label="Y",
            overline=True,
        )

        comps.append(
            ComponentInstance(
                id=f"{self.id}.{alias}",
                kind="MUX16",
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
                socket_radius=3.9,
                box_y_offset=174.0,
            )
        )

        mux = next(c for c in self.components if c.kind == "MUX16")
        bx, bw = px + 136.0, 56.0
        by, bh = py + 64.0, 212.0
        yc = by + bh / 2.0

        # Wejście E_bar u góry
        epin = mux.get_pin("E_bar")
        ev = pin_values.get(epin.full_id(mux.id), 1)
        ex_mid = px + 164.0
        parts.extend([
            f'<path d="M{px+100},{py+44} H{ex_mid} V{by}" fill="none" stroke="#27272a" stroke-width="1.2"/>',
            self.render_overline_text(px + 89, py + 47, "E", overline=True, size=8.5, anchor="end"),
            self.render_socket(epin.sockets[0][0], epin.sockets[0][1], "neutral", epin.full_id(mux.id), 0, radius=3.9),
            self.render_socket(epin.sockets[1][0], epin.sockets[1][1], "neutral", epin.full_id(mux.id), 1, radius=3.9),
            self.render_led(epin.led_pos[0], epin.led_pos[1], ev, epin.full_id(mux.id), radius=2.4),
        ])

        # 16 wejść I0..I15 po lewej (z naprzemiennymi etykietami)
        for i in range(16):
            ipin = mux.get_pin(f"I{i}")
            sx0, sy = ipin.sockets[0]
            sx1, _ = ipin.sockets[1]
            parts.append(f'<line x1="{sx0}" y1="{sy}" x2="{bx}" y2="{sy}" stroke="#27272a" stroke-width="1.05"/>')
            parts.append(
                f'<text x="{sx0-6}" y="{sy+2.8}" text-anchor="end" fill="#18181b" '
                f'font-size="7.2" font-weight="700">I{i}</text>'
            )
            parts.append(self.render_socket(sx0, sy, "neutral", ipin.full_id(mux.id), 0, radius=3.8))
            parts.append(self.render_socket(sx1, sy, "neutral", ipin.full_id(mux.id), 1, radius=3.8))

        # 4 wejścia adresowe A, B, C, D na dole
        for sname in ("A", "B", "C", "D"):
            spin = mux.get_pin(sname)
            cx = spin.sockets[0][0]
            sv = pin_values.get(spin.full_id(mux.id), "X")
            parts.extend([
                f'<line x1="{cx}" y1="{by+bh}" x2="{cx}" y2="{spin.sockets[1][1]}" stroke="#27272a" stroke-width="1.15"/>',
                # Strzałka wejściowa pod blokiem MUX
                f'<polyline points="{cx-2.5},{by+bh+4} {cx},{by+bh+0.5} {cx+2.5},{by+bh+4}" fill="none" stroke="#18181b" stroke-width="1.1"/>',
                self.render_led(spin.led_pos[0], spin.led_pos[1], sv, spin.full_id(mux.id), radius=2.3),
                self.render_socket(cx, spin.sockets[0][1], "neutral", spin.full_id(mux.id), 0, radius=3.8),
                self.render_socket(cx, spin.sockets[1][1], "neutral", spin.full_id(mux.id), 1, radius=3.8),
                f'<text x="{cx}" y="{py+326}" text-anchor="middle" fill="#18181b" font-size="8.2" font-weight="800">{sname}</text>',
            ])

        # Wyjście Y_bar po prawej
        ypin = mux.get_pin("Y_bar")
        yv = pin_values.get(ypin.full_id(mux.id), "X")
        parts.extend([
            self.render_pin_track(ypin, mux.id, yv, bx + bw, socket_radius=4.1),
            self.render_overline_text(px + 239, yc + 3, "Y", overline=True, size=9, anchor="start"),
        ])

        # Żółta obudowa multipleksera z symbolem '>' oraz kółkami negacji Ē i Ȳ
        parts.extend([
            f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="#d4c373" stroke="#18181b" stroke-width="1.4"/>',
            f'<line x1="{bx}" y1="{by}" x2="{bx+bw}" y2="{yc}" stroke="#18181b" stroke-width="1.05"/>',
            f'<line x1="{bx+bw}" y1="{yc}" x2="{bx}" y2="{by+bh}" stroke="#18181b" stroke-width="1.05"/>',
            f'<circle cx="{ex_mid}" cy="{by-2.8}" r="2.7" fill="#f8fafc" stroke="#18181b" stroke-width="1.1"/>',
            f'<circle cx="{bx+bw+2.8}" cy="{yc}" r="2.8" fill="#f8fafc" stroke="#18181b" stroke-width="1.1"/>',
        ])

        return "\n  ".join(parts)
