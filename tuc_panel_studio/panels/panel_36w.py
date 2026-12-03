"""Implementacja Panelu 36W — Panel własny bramek logicznych (4 konfigurowalne sloty)."""

from __future__ import annotations

from typing import Dict, List

from ..core.schema import ComponentInstance, LogicVal, PinSpec
from .base import BasePanel
from .registry import register_panel


SUPPORTED_GATES = {
    "NAND2": ["A", "B"],
    "NAND3": ["A", "B", "C"],
    "NOR2": ["A", "B"],
    "NOR3": ["A", "B", "C"],
    "AND2": ["A", "B"],
    "AND3": ["A", "B", "C"],
    "OR2": ["A", "B"],
    "OR3": ["A", "B", "C"],
    "XOR2": ["A", "B"],
    "NOT": ["A"],
}


@register_panel("36W")
class Panel36W(BasePanel):
    """Panel 36W: szyna zasilania po lewej oraz do 4 bramek konfigurowanych w slotach 1..4."""

    PANEL_TYPE = "36W"
    HEADER_COLOR = "#614524"
    FOOTER_TITLE = "PANEL WŁASNY BRAMEK"
    SLOT_Y = {1: 68.0, 2: 128.0, 3: 188.0, 4: 248.0}

    def build_components(self) -> List[ComponentInstance]:
        comps: List[ComponentInstance] = []

        # Pionowa szyna zasilania z lewej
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

        # Konfigurowalne sloty bramek
        for slot_cfg in self.config.slots:
            slot_num = int(slot_cfg["slot"])
            if slot_num not in self.SLOT_Y:
                raise ValueError(f"Panel '{self.id}': nieprawidłowy numer slotu {slot_num} (dozwolone 1..4).")
            gate_kind = str(slot_cfg["gate"]).upper()
            if gate_kind not in SUPPORTED_GATES:
                raise ValueError(f"Panel '{self.id}': nieobsługiwany typ bramki '{gate_kind}'.")
            alias = str(slot_cfg.get("id") or f"G{slot_num}")
            comp_id = f"{self.id}.{alias}"
            yc = self.SLOT_Y[slot_num]
            in_names = SUPPORTED_GATES[gate_kind]

            if len(in_names) == 1:
                y_offsets = [0.0]
            elif len(in_names) == 2:
                y_offsets = [-9.0, 9.0]
            else:
                y_offsets = [-13.0, 0.0, 13.0]

            pins: Dict[str, PinSpec] = {}
            for pname, dy in zip(in_names, y_offsets):
                py = yc + dy
                pins[pname] = PinSpec(
                    name=pname,
                    direction="in",
                    sockets=[(72.0, py), (88.0, py)],
                    led_pos=(101.0, py),
                    default_val="X",
                    label=pname,
                )

            pins["Y"] = PinSpec(
                name="Y",
                direction="out",
                sockets=[(173.0, yc), (190.0, yc)],
                led_pos=(159.0, yc),
                default_val="X",
                label="Y",
            )
            comps.append(
                ComponentInstance(
                    id=comp_id,
                    kind=gate_kind,
                    panel_id=self.id,
                    slot=slot_num,
                    pins=pins,
                    meta={"yc": yc, "alias": alias, "label": str(slot_cfg.get("label", alias))},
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
            self.render_power_rail(v5_comp.get_pin("OUT"), gnd_comp.get_pin("OUT"), f"{v5_comp.id}.OUT", f"{gnd_comp.id}.OUT")
        )

        # Rysuj wszystkie obsadzone bramki
        for comp in self.components:
            if comp.kind == "PWR":
                continue
            yc = py + float(comp.meta["yc"])
            gate_cx = px + 131.0
            body_left = px + 114.0
            body_right = px + 149.0

            for pname, pin in comp.pins.items():
                val = pin_values.get(pin.full_id(comp.id), "X")
                edge = body_left if pin.direction == "in" else body_right
                parts.append(self.render_pin_track(pin, comp.id, val, edge))

            parts.append(self.render_gate_symbol(gate_cx, yc, comp.kind))
            # Drobna etykieta identyfikatora slotu pod bramką + ikona (x) z prawej
            parts.append(
                f'<text x="{gate_cx}" y="{yc+23}" text-anchor="middle" fill="#57534e" '
                f'font-size="7.5" font-weight="700">{comp.meta["label"]}</text>'
            )
            parts.append(
                f'<circle cx="{px+205}" cy="{yc}" r="5.5" fill="none" stroke="#9ca3af" stroke-width="0.9"/>'
                f'<text x="{px+205}" y="{yc+2.6}" text-anchor="middle" fill="#78716c" font-size="7.5">×</text>'
            )

        return "\n  ".join(parts)
