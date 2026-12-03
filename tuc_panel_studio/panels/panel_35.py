"""Implementacja Panelu 35 Z/Z — Zadajniki stanów logicznych, generator 1Hz i zasilacz 5VDC."""

from __future__ import annotations

from typing import Dict, List

from ..core.schema import ComponentInstance, LogicVal, PinSpec
from .base import BasePanel
from .registry import register_panel


@register_panel("35")
class Panel35(BasePanel):
    """Panel 35 Z/Z: 8 zadajników Z/Z̄, generator 1Hz oraz blok zasilania +5V / 0V."""

    PANEL_TYPE = "35"
    HEADER_COLOR = "#155734"
    FOOTER_TITLE = "ZADAJNIKI STANÓW LOGICZNYCH"
    SHOW_CLOSE_BTN = False

    def build_components(self) -> List[ComponentInstance]:
        comps: List[ComponentInstance] = []

        # 8 zadajników Z1..Z8 po prawej stronie
        for i in range(8):
            row_y = 44.0 + i * 35.0
            zid = f"Z{i+1}"
            p_z = PinSpec(
                name="Z",
                direction="out",
                sockets=[(158.0, row_y - 5.0), (176.0, row_y - 5.0)],
                led_pos=(142.0, row_y - 5.0),
                default_val=0,
                label="Z",
            )
            p_zbar = PinSpec(
                name="Z_bar",
                direction="out",
                sockets=[(158.0, row_y + 7.0), (176.0, row_y + 7.0)],
                led_pos=(142.0, row_y + 7.0),
                default_val=1,
                label="Z",
                overline=True,
            )
            comps.append(
                ComponentInstance(
                    id=f"{self.id}.{zid}",
                    kind="SWITCH",
                    panel_id=self.id,
                    slot=i + 1,
                    pins={"Z": p_z, "Z_bar": p_zbar},
                    meta={"row_y": row_y, "switch_name": zid},
                    local_aliases=[zid],
                )
            )

        # Generator 1Hz po lewej u góry
        p_clk = PinSpec(
            name="Y",
            direction="out",
            sockets=[(54.0, 95.0), (70.0, 95.0)],
            led_pos=(42.0, 106.0),
            default_val=0,
            label="CLK",
        )
        comps.append(
            ComponentInstance(
                id=f"{self.id}.CLK",
                kind="CLOCK",
                panel_id=self.id,
                slot=0,
                pins={"Y": p_clk},
                local_aliases=["CLK"],
            )
        )

        # Zasilacz 5VDC/6A: +5V oraz 0V
        p_v5 = PinSpec(
            name="OUT",
            direction="pwr",
            sockets=[(38.0, 191.0), (54.0, 191.0), (70.0, 191.0)],
            constant_val=1,
            label="+5V",
        )
        p_gnd = PinSpec(
            name="OUT",
            direction="pwr",
            sockets=[(38.0, 239.0), (54.0, 239.0), (70.0, 239.0)],
            constant_val=0,
            label="0V",
        )
        comps.append(
            ComponentInstance(
                id=f"{self.id}.V5",
                kind="PWR",
                panel_id=self.id,
                pins={"OUT": p_v5},
                local_aliases=["V5", "+5V"],
            )
        )
        comps.append(
            ComponentInstance(
                id=f"{self.id}.GND",
                kind="PWR",
                panel_id=self.id,
                pins={"OUT": p_gnd},
                local_aliases=["GND", "0V"],
            )
        )
        return comps

    def render_body_svg(self, pin_values: Dict[str, LogicVal]) -> str:
        px, py = self.x, self.y
        parts: List[str] = []

        # Blok generatora f = 1Hz
        parts.extend([
            f'<rect x="{px+10}" y="{py+82}" width="26" height="24" rx="2" fill="#9ca3af" stroke="#4b5563" stroke-width="1"/>',
            f'<rect x="{px+12}" y="{py+94}" width="22" height="10" rx="1" fill="#d1d5db"/>',
            f'<line x1="{px+36}" y1="{py+95}" x2="{px+76}" y2="{py+95}" stroke="#27272a" stroke-width="1.2"/>',
            # Przebieg prostokątny f=1Hz
            f'<path d="M{px+38},{py+116} h5 v-6 h5 v6 h5 v-6 h5 v6 h5 v-6 h4" fill="none" stroke="#18181b" stroke-width="1.2"/>',
            f'<text x="{px+52}" y="{py+127}" text-anchor="middle" fill="#18181b" font-size="8" font-weight="700">f = 1Hz</text>',
        ])

        # Czerwony blok zasilacza
        parts.extend([
            f'<rect x="{px+10}" y="{py+178}" width="84" height="72" rx="4" fill="#b43b38" stroke="#7f1d1d" stroke-width="1.2"/>',
            f'<text x="{px+52}" y="{py+208}" text-anchor="middle" fill="#fecaca" font-size="6.4" font-weight="700">ZASILACZ PANELI</text>',
            f'<text x="{px+52}" y="{py+216}" text-anchor="middle" fill="#fecaca" font-size="6.4" font-weight="700">CYFROWYCH</text>',
            f'<text x="{px+52}" y="{py+224}" text-anchor="middle" fill="#fecaca" font-size="6.4" font-weight="700">5VDC/6A</text>',
            f'<text x="{px+86}" y="{py+194}" text-anchor="middle" fill="#ffffff" font-size="6.8" font-weight="800">+5V</text>',
            f'<text x="{px+86}" y="{py+242}" text-anchor="middle" fill="#ffffff" font-size="6.8" font-weight="800">0V</text>',
        ])

        for comp in self.components:
            if comp.kind == "SWITCH":
                row_y = py + float(comp.meta["row_y"])
                idx = comp.slot
                sw_name = str(comp.meta["switch_name"])
                v_z = pin_values.get(comp.get_pin("Z").full_id(comp.id), 0)
                v_zbar = pin_values.get(comp.get_pin("Z_bar").full_id(comp.id), 1)
                is_on = v_z == 1
                btn_fill = "#228b4e" if is_on else "#165c33"
                btn_stroke = "#facc15" if is_on else "#0f3d21"

                parts.extend([
                    f'<text x="{px+102}" y="{row_y+4}" text-anchor="end" fill="#18181b" font-size="11" font-weight="700">{idx}</text>',
                    # Interaktywny przycisk zadajnika
                    f'<g class="tuc-switch" data-switch="{comp.id}" style="cursor:pointer;">',
                    f'  <rect x="{px+107}" y="{row_y-11}" width="22" height="22" rx="2" fill="{btn_fill}" stroke="{btn_stroke}" stroke-width="1.4"/>',
                    f'  <text x="{px+118}" y="{row_y+5}" text-anchor="middle" fill="#ffffff" font-size="13" font-weight="800">Z</text>',
                    f'</g>',
                    self.render_pin_track(comp.get_pin("Z"), comp.id, v_z, px + 130, "neutral"),
                    self.render_overline_text(px + 190, row_y - 2, "Z", overline=False, size=9, anchor="start"),
                    self.render_pin_track(comp.get_pin("Z_bar"), comp.id, v_zbar, px + 130, "neutral"),
                    self.render_overline_text(px + 190, row_y + 10, "Z", overline=True, size=9, anchor="start"),
                ])
            elif comp.kind == "CLOCK":
                pin = comp.get_pin("Y")
                v_clk = pin_values.get(pin.full_id(comp.id), 0)
                for s_idx, (sx, sy) in enumerate(pin.sockets):
                    parts.append(self.render_socket(sx, sy, "neutral", pin.full_id(comp.id), s_idx))
                if pin.led_pos:
                    parts.append(self.render_led(pin.led_pos[0], pin.led_pos[1], v_clk, pin.full_id(comp.id)))
            elif comp.kind == "PWR":
                pin = comp.get_pin("OUT")
                tint = "red" if pin.constant_val == 1 else "green"
                for s_idx, (sx, sy) in enumerate(pin.sockets):
                    parts.append(self.render_socket(sx, sy, tint, pin.full_id(comp.id), s_idx))

        return "\n  ".join(parts)
