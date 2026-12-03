"""Implementacja Panelu 37 — Przerzutniki JK-MS (2x JKMS wyzwalane opadającym zboczem C + NOT)."""

from __future__ import annotations

from typing import Dict, List

from ..core.schema import ComponentInstance, LogicVal, PinSpec
from .base import BasePanel
from .registry import register_panel


@register_panel("37")
class Panel37(BasePanel):
    """Panel 37: szyna zasilania (3x +5V, 3x 0V), dwa przerzutniki JK-MS oraz inwerter NOT."""

    PANEL_TYPE = "37"
    HEADER_COLOR = "#243b63"
    FOOTER_TITLE = "PRZERZUTNIKI JK-MS"

    def build_components(self) -> List[ComponentInstance]:
        comps: List[ComponentInstance] = []

        p_v5 = PinSpec(
            name="OUT",
            direction="pwr",
            sockets=[(24.0, 122.0), (24.0, 142.0), (24.0, 162.0)],
            led_pos=(36.0, 122.0),
            constant_val=1,
            label="+5V",
        )
        p_gnd = PinSpec(
            name="OUT",
            direction="pwr",
            sockets=[(24.0, 228.0), (24.0, 248.0), (24.0, 268.0)],
            led_pos=(36.0, 248.0),
            constant_val=0,
            label="0V",
        )
        comps.append(ComponentInstance(id=f"{self.id}.V5", kind="PWR", panel_id=self.id, pins={"OUT": p_v5}))
        comps.append(ComponentInstance(id=f"{self.id}.GND", kind="PWR", panel_id=self.id, pins={"OUT": p_gnd}))

        slot_aliases: Dict[int, str] = {}
        for sc in self.config.slots:
            if "slot" in sc and "id" in sc:
                slot_aliases[int(sc["slot"])] = str(sc["id"])

        for idx, (default_name, box_top) in enumerate(
            [(slot_aliases.get(1, "JK1"), 72.0), (slot_aliases.get(2, "JK2"), 218.0)], start=1
        ):
            y_j = box_top + 14.0
            y_c = box_top + 34.0
            y_k = box_top + 54.0
            y_s = box_top - 14.0
            y_r = box_top + 68.0 + 14.0

            pins = {
                "J": PinSpec("J", "in", [(76.0, y_j), (92.0, y_j)], led_pos=(104.0, y_j), default_val="X", label="J"),
                "C": PinSpec("C", "in", [(68.0, y_c), (84.0, y_c)], led_pos=(96.0, y_c), default_val="X", label="C"),
                "K": PinSpec("K", "in", [(76.0, y_k), (92.0, y_k)], led_pos=(104.0, y_k), default_val="X", label="K"),
                "S_bar": PinSpec("S_bar", "in", [(110.0, y_s), (126.0, y_s)], led_pos=(146.0, box_top - 7.0), default_val=1, label="S", overline=True),
                "R_bar": PinSpec("R_bar", "in", [(110.0, y_r), (126.0, y_r)], led_pos=(146.0, box_top + 68.0 + 7.0), default_val=1, label="R", overline=True),
                "Q": PinSpec("Q", "out", [(178.0, y_j), (195.0, y_j)], led_pos=(166.0, y_j), default_val=0, label="Q"),
                "Q_bar": PinSpec("Q_bar", "out", [(178.0, y_k), (195.0, y_k)], led_pos=(166.0, y_k), default_val=1, label="Q", overline=True),
            }
            comps.append(
                ComponentInstance(
                    id=f"{self.id}.{default_name}",
                    kind="JKMS",
                    panel_id=self.id,
                    slot=idx,
                    pins=pins,
                    meta={"box_top": box_top, "label": default_name},
                    local_aliases=[default_name],
                )
            )

        inv_name = slot_aliases.get(3, "INV_37")
        p_in = PinSpec("A", "in", [(96.0, 178.0), (110.0, 178.0)], led_pos=(120.0, 178.0), default_val="X", label="A")
        p_out = PinSpec("Y", "out", [(178.0, 178.0), (195.0, 178.0)], led_pos=(166.0, 178.0), default_val="X", label="Y")
        comps.append(
            ComponentInstance(
                id=f"{self.id}.{inv_name}",
                kind="NOT",
                panel_id=self.id,
                slot=3,
                pins={"A": p_in, "Y": p_out},
                meta={"yc": 178.0},
                local_aliases=[inv_name],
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
                socket_radius=4.8,
                box_y_offset=178.0,
            )
        )

        for comp in self.components:
            if comp.kind == "JKMS":
                box_top = py + float(comp.meta["box_top"])
                bx, bw, bh = px + 114.0, 44.0, 68.0
                bcx = bx + bw / 2.0

                parts.append(self.render_pin_track(comp.get_pin("J"), comp.id, pin_values.get(f"{comp.id}.J", "X"), bx))
                parts.append(self.render_pin_track(comp.get_pin("C"), comp.id, pin_values.get(f"{comp.id}.C", "X"), bx))
                parts.append(self.render_pin_track(comp.get_pin("K"), comp.id, pin_values.get(f"{comp.id}.K", "X"), bx))
                parts.append(self.render_pin_track(comp.get_pin("Q"), comp.id, pin_values.get(f"{comp.id}.Q", 0), bx + bw))
                parts.append(self.render_pin_track(comp.get_pin("Q_bar"), comp.id, pin_values.get(f"{comp.id}.Q_bar", 1), bx + bw))

                s_pin = comp.get_pin("S_bar")
                r_pin = comp.get_pin("R_bar")
                v_s = pin_values.get(s_pin.full_id(comp.id), 1)
                v_r = pin_values.get(r_pin.full_id(comp.id), 1)
                parts.extend([
                    f'<path d="M{px+110},{box_top-14} H{bcx} V{box_top}" fill="none" stroke="#27272a" stroke-width="1.3"/>',
                    f'<path d="M{px+110},{box_top+bh+14} H{bcx} V{box_top+bh}" fill="none" stroke="#27272a" stroke-width="1.3"/>',
                ])
                for s_idx, (sx, sy) in enumerate(s_pin.sockets):
                    parts.append(self.render_socket(sx, sy, "neutral", s_pin.full_id(comp.id), s_idx))
                if s_pin.led_pos:
                    parts.append(self.render_led(s_pin.led_pos[0], s_pin.led_pos[1], v_s, s_pin.full_id(comp.id)))
                for s_idx, (sx, sy) in enumerate(r_pin.sockets):
                    parts.append(self.render_socket(sx, sy, "neutral", r_pin.full_id(comp.id), s_idx))
                if r_pin.led_pos:
                    parts.append(self.render_led(r_pin.led_pos[0], r_pin.led_pos[1], v_r, r_pin.full_id(comp.id)))

                y_c_abs = box_top + 34.0
                parts.extend([
                    f'<rect x="{bx}" y="{box_top}" width="{bw}" height="{bh}" fill="#d4c373" stroke="#18181b" stroke-width="1.4"/>',
                    # Kółka negacji S̄, R̄ oraz dynamicznego wejścia C (opadające zbocze JK-MS!)
                    f'<circle cx="{bcx}" cy="{box_top-2.5}" r="2.8" fill="#f8fafc" stroke="#18181b" stroke-width="1.1"/>',
                    f'<circle cx="{bcx}" cy="{box_top+bh+2.5}" r="2.8" fill="#f8fafc" stroke="#18181b" stroke-width="1.1"/>',
                    f'<circle cx="{bx-2.8}" cy="{y_c_abs}" r="2.8" fill="#f8fafc" stroke="#18181b" stroke-width="1.1"/>',
                    f'<polyline points="{bx},{y_c_abs-5} {bx+6},{y_c_abs} {bx},{y_c_abs+5}" fill="none" stroke="#18181b" stroke-width="1.2"/>',
                    self.render_overline_text(px + 99, box_top - 11, "S", overline=True, size=9, anchor="end"),
                    self.render_overline_text(px + 99, box_top + bh + 17, "R", overline=True, size=9, anchor="end"),
                    self.render_overline_text(bx + 8, box_top + 17, "J", overline=False, size=9, anchor="start"),
                    self.render_overline_text(bx + 11, y_c_abs + 3, "C", overline=False, size=9, anchor="start"),
                    self.render_overline_text(bx + 8, box_top + 57, "K", overline=False, size=9, anchor="start"),
                    self.render_overline_text(bx + bw - 6, box_top + 17, "Q", overline=False, size=9, anchor="end"),
                    self.render_overline_text(bx + bw - 6, box_top + 57, "Q", overline=True, size=9, anchor="end"),
                ])
            elif comp.kind == "NOT":
                yc = py + float(comp.meta["yc"])
                parts.append(self.render_pin_track(comp.get_pin("A"), comp.id, pin_values.get(f"{comp.id}.A", "X"), px + 132))
                parts.append(self.render_pin_track(comp.get_pin("Y"), comp.id, pin_values.get(f"{comp.id}.Y", "X"), px + 150))
                parts.append(self.render_gate_symbol(px + 141, yc, "NOT"))

        return "\n  ".join(parts)
