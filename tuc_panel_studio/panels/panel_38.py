"""Implementacja Panelu 38 — Przerzutniki D (2x DFF z wejściami D, C, S̄, R̄) oraz inwerter NOT."""

from __future__ import annotations

from typing import Dict, List

from ..core.schema import ComponentInstance, LogicVal, PinSpec
from .base import BasePanel
from .registry import register_panel


@register_panel("38")
class Panel38(BasePanel):
    """Panel 38: szyna zasilania, dwa przerzutniki D (FF1, FF2) oraz pomocniczy inwerter (INV1)."""

    PANEL_TYPE = "38"
    HEADER_COLOR = "#26585a"
    FOOTER_TITLE = "PRZERZUTNIKI D"

    FF_TOP_Y = {"FF1": 74.0, "FF2": 218.0}

    def build_components(self) -> List[ComponentInstance]:
        comps: List[ComponentInstance] = []

        # Pionowa szyna zasilania po lewej
        p_v5 = PinSpec(
            name="OUT",
            direction="pwr",
            sockets=[(24.0, 114.0), (24.0, 134.0), (24.0, 154.0), (24.0, 174.0)],
            led_pos=(36.0, 154.0),
            constant_val=1,
            label="+5V",
        )
        p_gnd = PinSpec(
            name="OUT",
            direction="pwr",
            sockets=[(24.0, 242.0), (24.0, 262.0), (24.0, 282.0), (24.0, 302.0)],
            led_pos=(36.0, 282.0),
            constant_val=0,
            label="0V",
        )
        comps.append(ComponentInstance(id=f"{self.id}.V5", kind="PWR", panel_id=self.id, pins={"OUT": p_v5}))
        comps.append(ComponentInstance(id=f"{self.id}.GND", kind="PWR", panel_id=self.id, pins={"OUT": p_gnd}))

        # Opcjonalne aliasy ze slotów
        slot_aliases: Dict[int, str] = {}
        for sc in self.config.slots:
            if "slot" in sc and "id" in sc:
                slot_aliases[int(sc["slot"])] = str(sc["id"])

        for idx, (default_name, box_top) in enumerate([(slot_aliases.get(1, "FF1"), 74.0), (slot_aliases.get(2, "FF2"), 218.0)], start=1):
            y_d = box_top + 18.0
            y_c = box_top + 48.0
            y_s = box_top - 14.0
            y_r = box_top + 66.0 + 14.0

            pins = {
                "D": PinSpec("D", "in", [(76.0, y_d), (92.0, y_d)], led_pos=(104.0, y_d), default_val="X", label="D"),
                "C": PinSpec("C", "in", [(76.0, y_c), (92.0, y_c)], led_pos=(104.0, y_c), default_val="X", label="C"),
                "S_bar": PinSpec("S_bar", "in", [(110.0, y_s), (126.0, y_s)], led_pos=(145.0, box_top - 7.0), default_val=1, label="S", overline=True),
                "R_bar": PinSpec("R_bar", "in", [(110.0, y_r), (126.0, y_r)], led_pos=(145.0, box_top + 66.0 + 7.0), default_val=1, label="R", overline=True),
                "Q": PinSpec("Q", "out", [(178.0, y_d), (195.0, y_d)], led_pos=(166.0, y_d), default_val=0, label="Q"),
                "Q_bar": PinSpec("Q_bar", "out", [(178.0, y_c), (195.0, y_c)], led_pos=(166.0, y_c), default_val=1, label="Q", overline=True),
            }
            comps.append(
                ComponentInstance(
                    id=f"{self.id}.{default_name}",
                    kind="DFF",
                    panel_id=self.id,
                    slot=idx,
                    pins=pins,
                    meta={"box_top": box_top, "label": default_name},
                    local_aliases=[default_name],
                )
            )

        # Wbudowany inwerter pośrodku (y=180)
        inv_name = slot_aliases.get(3, "INV_38")
        p_in = PinSpec("A", "in", [(96.0, 180.0), (110.0, 180.0)], led_pos=(120.0, 180.0), default_val="X", label="A")
        p_out = PinSpec("Y", "out", [(178.0, 180.0), (195.0, 180.0)], led_pos=(166.0, 180.0), default_val="X", label="Y")
        comps.append(
            ComponentInstance(
                id=f"{self.id}.{inv_name}",
                kind="NOT",
                panel_id=self.id,
                slot=3,
                pins={"A": p_in, "Y": p_out},
                meta={"yc": 180.0},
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
            self.render_power_rail(v5_comp.get_pin("OUT"), gnd_comp.get_pin("OUT"), f"{v5_comp.id}.OUT", f"{gnd_comp.id}.OUT")
        )

        for comp in self.components:
            if comp.kind == "DFF":
                box_top = py + float(comp.meta["box_top"])
                bx, bw, bh = px + 114.0, 44.0, 66.0
                bcx = bx + bw / 2.0

                # Piny D, C, Q, Q_bar
                parts.append(self.render_pin_track(comp.get_pin("D"), comp.id, pin_values.get(f"{comp.id}.D", "X"), bx))
                parts.append(self.render_pin_track(comp.get_pin("C"), comp.id, pin_values.get(f"{comp.id}.C", "X"), bx))
                parts.append(self.render_pin_track(comp.get_pin("Q"), comp.id, pin_values.get(f"{comp.id}.Q", 0), bx + bw))
                parts.append(self.render_pin_track(comp.get_pin("Q_bar"), comp.id, pin_values.get(f"{comp.id}.Q_bar", 1), bx + bw))

                # Piny pionowe S_bar (góra) oraz R_bar (dół)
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

                # Żółty blok przerzutnika
                parts.extend([
                    f'<rect x="{bx}" y="{box_top}" width="{bw}" height="{bh}" fill="#d4c373" stroke="#18181b" stroke-width="1.4"/>',
                    # Kółka negacji dla S̄ i R̄
                    f'<circle cx="{bcx}" cy="{box_top-2.5}" r="2.8" fill="#f8fafc" stroke="#18181b" stroke-width="1.1"/>',
                    f'<circle cx="{bcx}" cy="{box_top+bh+2.5}" r="2.8" fill="#f8fafc" stroke="#18181b" stroke-width="1.1"/>',
                    # Trójkącik zbocza zegara C
                    f'<polyline points="{bx},{box_top+43} {bx+6},{box_top+48} {bx},{box_top+53}" fill="none" stroke="#18181b" stroke-width="1.2"/>',
                    # Etykiety wewnątrz i na zewnątrz
                    self.render_overline_text(px + 65, box_top + 21, "D", overline=False, size=8.5, anchor="end"),
                    self.render_overline_text(px + 65, box_top + 51, "C", overline=False, size=8.5, anchor="end"),
                    self.render_overline_text(px + 99, box_top - 11, "S", overline=True, size=9, anchor="end"),
                    self.render_overline_text(px + 99, box_top + bh + 17, "R", overline=True, size=9, anchor="end"),
                    self.render_overline_text(bx + 8, box_top + 21, "D", overline=False, size=9, anchor="start"),
                    self.render_overline_text(bx + 11, box_top + 51, "C", overline=False, size=9, anchor="start"),
                    self.render_overline_text(bx + bw - 6, box_top + 21, "Q", overline=False, size=9, anchor="end"),
                    self.render_overline_text(bx + bw - 6, box_top + 51, "Q", overline=True, size=9, anchor="end"),
                ])
            elif comp.kind == "NOT":
                yc = py + float(comp.meta["yc"])
                parts.append(self.render_pin_track(comp.get_pin("A"), comp.id, pin_values.get(f"{comp.id}.A", "X"), px + 132))
                parts.append(self.render_pin_track(comp.get_pin("Y"), comp.id, pin_values.get(f"{comp.id}.Y", "X"), px + 150))
                parts.append(self.render_gate_symbol(px + 141, yc, "NOT"))

        return "\n  ".join(parts)
