"""Wspólny szablon dla stałych 7-bramkowych paneli logicznych (36B: NAND, 36D: NOR) oraz Panel 36B."""

from __future__ import annotations

from typing import Dict, List, Tuple

from ..core.schema import ComponentInstance, LogicVal, PinSpec
from .base import BasePanel
from .registry import register_panel


class _FixedSevenGatePanel(BasePanel):
    """Wspólna klasa bazowa dla paneli 36B (NAND) i 36D (NOR): 2x NOT + 3x 2-wej + 2x 4-wej."""

    GATE_PREFIX: str = "NAND"  # nadpisywane na "NOR" w 36D

    # Stałe pozycje pinów wejściowych i środków bramek (wewnątrz 220x360)
    GATE_SPECS: List[Tuple[int, str, List[Tuple[str, float]], float]] = [
        (1, "NOT", [("A", 43.0)], 43.0),
        (2, "NOT", [("A", 68.0)], 68.0),
        (3, "G2", [("A", 94.0), ("B", 108.0)], 101.0),
        (4, "G2", [("A", 130.0), ("B", 144.0)], 137.0),
        (5, "G2", [("A", 166.0), ("B", 180.0)], 173.0),
        (6, "G4", [("A", 204.0), ("B", 218.0), ("C", 232.0), ("D", 246.0)], 225.0),
        (7, "G4", [("A", 272.0), ("B", 286.0), ("C", 300.0), ("D", 314.0)], 293.0),
    ]

    def build_components(self) -> List[ComponentInstance]:
        comps: List[ComponentInstance] = []

        # Szyna zasilania: 5 gniazd +5V oraz 5 gniazd 0V (jak na zdjęciach 36B i 36D)
        p_v5 = PinSpec(
            name="OUT",
            direction="pwr",
            sockets=[(22.0, 102.0), (22.0, 118.0), (22.0, 134.0), (22.0, 150.0), (22.0, 166.0)],
            led_pos=(33.0, 134.0),
            constant_val=1,
            label="+5V",
        )
        p_gnd = PinSpec(
            name="OUT",
            direction="pwr",
            sockets=[(22.0, 232.0), (22.0, 248.0), (22.0, 264.0), (22.0, 280.0), (22.0, 296.0)],
            led_pos=(33.0, 264.0),
            constant_val=0,
            label="0V",
        )
        comps.append(ComponentInstance(id=f"{self.id}.V5", kind="PWR", panel_id=self.id, pins={"OUT": p_v5}))
        comps.append(ComponentInstance(id=f"{self.id}.GND", kind="PWR", panel_id=self.id, pins={"OUT": p_gnd}))

        slot_aliases: Dict[int, str] = {}
        for sc in self.config.slots:
            if "slot" in sc and "id" in sc:
                slot_aliases[int(sc["slot"])] = str(sc["id"])

        not_idx = 0
        fam_idx = 0
        for slot_num, shape, in_list, yc in self.GATE_SPECS:
            if shape == "NOT":
                not_idx += 1
                kind = "NOT"
                default_alias = f"NOT{not_idx}"
            elif shape == "G2":
                fam_idx += 1
                kind = f"{self.GATE_PREFIX}2"
                default_alias = f"{self.GATE_PREFIX}{fam_idx}"
            else:
                fam_idx += 1
                kind = f"{self.GATE_PREFIX}4"
                default_alias = f"{self.GATE_PREFIX}{fam_idx}"

            alias = slot_aliases.get(slot_num, default_alias)
            pins: Dict[str, PinSpec] = {}
            for pname, py in in_list:
                pins[pname] = PinSpec(
                    name=pname,
                    direction="in",
                    sockets=[(72.0, py), (87.0, py)],
                    default_val="X",
                    label=pname,
                )
            pins["Y"] = PinSpec(
                name="Y",
                direction="out",
                sockets=[(169.0, yc), (186.0, yc)],
                led_pos=(154.0, yc),
                default_val="X",
                label="Y",
            )
            comps.append(
                ComponentInstance(
                    id=f"{self.id}.{alias}",
                    kind=kind,
                    panel_id=self.id,
                    slot=slot_num,
                    pins=pins,
                    meta={"yc": yc, "shape": shape, "alias": alias},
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
                box_y_offset=182.0,
            )
        )

        gate_cx = px + 123.0
        body_left = px + 109.0
        body_right = px + 137.0

        for comp in self.components:
            if comp.kind == "PWR":
                continue
            yc = py + float(comp.meta["yc"])
            shape = comp.meta["shape"]

            if shape == "G4":
                # 4 wejścia ze schodkowymi doprowadzeniami do krawędzi bramki (jak na zdjęciu!)
                target_dys = [-9.5, -3.5, 3.5, 9.5]
                in_pins = [p for p in comp.pins.values() if p.direction == "in"]
                for (pin, dy) in zip(in_pins, target_dys):
                    sy = pin.sockets[0][1]
                    tx = body_left if self.GATE_PREFIX == "NAND" else body_left + 3.0
                    ty = yc + dy
                    elbow_x = px + 99.0
                    parts.append(
                        f'<path d="M{pin.sockets[0][0]},{sy} H{elbow_x} L{tx},{ty}" '
                        f'fill="none" stroke="#27272a" stroke-width="1.15"/>'
                    )
                    for idx_s, (sx, spy) in enumerate(pin.sockets):
                        parts.append(self.render_socket(sx, spy, "neutral", pin.full_id(comp.id), idx_s, radius=4.1))
            else:
                edge = (px + 114.0) if shape == "NOT" else (body_left if self.GATE_PREFIX == "NAND" else body_left + 3.0)
                for pin in comp.pins.values():
                    if pin.direction == "in":
                        parts.append(self.render_pin_track(pin, comp.id, "X", edge, socket_radius=4.1))

            # Wyjście Y (ścieżka + LED + 2 gniazda)
            out_pin = comp.get_pin("Y")
            out_edge = (px + 132.0) if shape == "NOT" else body_right
            parts.append(
                self.render_pin_track(
                    out_pin,
                    comp.id,
                    pin_values.get(out_pin.full_id(comp.id), "X"),
                    out_edge,
                    socket_radius=4.1,
                )
            )

            # Symbol bramki
            if shape == "NOT":
                parts.append(self.render_gate_symbol(gate_cx, yc, "NOT", width=25.0, height=16.0))
            elif shape == "G2":
                parts.append(self.render_gate_symbol(gate_cx, yc, comp.kind, width=26.0, height=22.0))
            else:
                parts.append(self.render_gate_symbol(gate_cx, yc, comp.kind, width=26.0, height=28.0))

        return "\n  ".join(parts)


@register_panel("36B")
class Panel36B(_FixedSevenGatePanel):
    """Panel 36B: BRAMKI LOGICZNE I (2x NOT, 3x NAND2, 2x NAND4)."""

    PANEL_TYPE = "36B"
    HEADER_COLOR = "#333a7b"
    FOOTER_TITLE = "BRAMKI LOGICZNE I"
    GATE_PREFIX = "NAND"
