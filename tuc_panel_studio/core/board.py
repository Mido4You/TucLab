"""Składanie stołu paneli (Board), indeksowanie komponentów oraz rozwiązywanie referencji pinów."""

from __future__ import annotations

import math
from typing import Dict, List, Optional, Tuple

from ..panels import BasePanel, PanelRegistry
from .schema import CircuitSpec, ComponentInstance, PanelConfig, PinSpec


class EndpointResolutionError(KeyError):
    """Błąd przy próbie rozwiązania identyfikatora pinu lub komponentu."""


class Board:
    """Reprezentuje fizyczny stół z ułożonymi obok siebie panelami TUC."""

    def __init__(
        self,
        panels_cfg: List[PanelConfig],
        gap: float = 12.0,
        margin: float = 14.0,
    ) -> None:
        self.gap = gap
        self.margin = margin
        self.panels: List[BasePanel] = []
        self.panel_map: Dict[str, BasePanel] = {}
        self.components: Dict[str, ComponentInstance] = {}
        self._alias_map: Dict[str, List[ComponentInstance]] = {}
        self._build_panels(panels_cfg)

    @classmethod
    def from_circuit(cls, circuit: CircuitSpec, gap: float = 12.0, margin: float = 14.0) -> "Board":
        return cls(circuit.panels, gap=gap, margin=margin)

    def _build_panels(self, panels_cfg: List[PanelConfig]) -> None:
        cur_x = self.margin
        max_h = 0.0
        for cfg in panels_cfg:
            panel = PanelRegistry.create_panel(cfg, x=cur_x, y=self.margin)
            if panel.id in self.panel_map:
                raise ValueError(f"Duplikat identyfikatora panelu: '{panel.id}'")
            self.panels.append(panel)
            self.panel_map[panel.id] = panel

            for comp in panel.components:
                if comp.id in self.components:
                    raise ValueError(f"Duplikat identyfikatora komponentu: '{comp.id}'")
                self.components[comp.id] = comp
                for alias in comp.local_aliases:
                    self._alias_map.setdefault(alias, []).append(comp)

            cur_x += panel.width + self.gap
            max_h = max(max_h, panel.height)

        self.width = (cur_x - self.gap + self.margin) if self.panels else (2 * self.margin + 220.0)
        self.height = max_h + 2 * self.margin

    def resolve_component(self, comp_ref: str) -> ComponentInstance:
        if comp_ref in self.components:
            return self.components[comp_ref]
        matches = self._alias_map.get(comp_ref, [])
        if len(matches) == 1:
            return matches[0]
        if len(matches) > 1:
            ids = ", ".join(c.id for c in matches)
            raise EndpointResolutionError(
                f"Niejednoznaczna nazwa komponentu '{comp_ref}' (pasuje do: {ids}). Podaj pełne ID z panelem."
            )
        raise EndpointResolutionError(f"Nie znaleziono komponentu '{comp_ref}'.")

    def resolve_endpoint(self, ref: str) -> Tuple[ComponentInstance, PinSpec]:
        """Rozwiązuje napis typu 'G1.A', '36W#1.G1.A', '35.Z1.Z', '38#1.GND', 'P1'."""
        ref = ref.strip()
        if "." not in ref:
            # Może być referencją typu '38#1.GND' nieposiadającą kropki? Bez kropki sprawdzamy alias pojedynczy (np. CLK)
            comp = self.resolve_component(ref)
            for auto_pin in ("OUT", "Y", "Y_bar", "Q", "Z"):
                if auto_pin in comp.pins:
                    return comp, comp.pins[auto_pin]
            raise EndpointResolutionError(f"Referencja '{ref}' wymaga podania nazwy pinu po kropce.")

        # Próbujemy najpierw traktować część przed ostatnią kropką jako pełne ID komponentu
        comp_part, pin_part = ref.rsplit(".", 1)
        if comp_part in self.components:
            comp = self.components[comp_part]
            return comp, comp.get_pin(pin_part)

        # Może to skrócony alias + pin: np. "G1.A", "Z1.Z_bar", "FF1.S_bar"
        if comp_part in self._alias_map:
            comp = self.resolve_component(comp_part)
            return comp, comp.get_pin(pin_part)

        # Może podano "panel_id.comp_alias" bez pinu (np. "38#1.GND" lub "35.V5")
        if ref in self.components:
            comp = self.components[ref]
            for auto_pin in ("OUT", "Y", "Y_bar", "Q", "Z"):
                if auto_pin in comp.pins:
                    return comp, comp.pins[auto_pin]

        # Sprawdź pierwszą kropkę na wypadek gdyby brakowało nazwy pinu dla komponentu złożonego
        raise EndpointResolutionError(
            f"Nie udało się rozwiązać punktu połączenia '{ref}'. Sprawdź ID panelu/komponentu i nazwę pinu."
        )

    def resolve_probe_value(self, ref: str, pin_values: Dict[str, object]) -> object:
        comp, pin = self.resolve_endpoint(ref)
        return pin_values.get(pin.full_id(comp.id), "X")

    def all_pins(self) -> List[Tuple[ComponentInstance, PinSpec]]:
        res: List[Tuple[ComponentInstance, PinSpec]] = []
        for comp in self.components.values():
            for pin in comp.pins.values():
                res.append((comp, pin))
        return res

    def describe_pin(self, comp: ComponentInstance, pin: PinSpec) -> str:
        """Czytelny po polsku opis miejsca fizycznego gniazda (do checklisty laboratoryjnej)."""
        p_label = f"Panel {comp.panel_id}"
        if comp.kind == "SWITCH":
            pin_txt = "wyjście Z" if pin.name == "Z" else "wyjście Z̄"
            return f"{p_label} [Zadajnik {comp.slot}, {pin_txt}]"
        if comp.kind == "PWR":
            val_txt = "+5V (1)" if pin.constant_val == 1 else "0V / masa (0)"
            return f"{p_label} [Szyna {val_txt}]"
        if comp.kind == "CLOCK":
            return f"{p_label} [Generator f=1Hz]"
        if comp.kind in ("DFF", "JKMS"):
            pin_map = {
                "D": "wejście D",
                "J": "wejście J",
                "K": "wejście K",
                "C": "wejście zegarowe C",
                "S_bar": "wejście ustawiające S̄",
                "R_bar": "wejście zerujące R̄",
                "Q": "wyjście Q",
                "Q_bar": "wyjście Q̄",
            }
            ff_name = comp.meta.get("label", comp.id)
            return f"{p_label} [Przerzutnik {ff_name}, {pin_map.get(pin.name, pin.name)}]"
        if comp.kind == "MUX16":
            mux_map = {"E_bar": "strob zezwolenia Ē", "Y_bar": "wyjście zanegowane Ȳ"}
            return f"{p_label} [Multiplekser, {mux_map.get(pin.name, f'pin {pin.name}')}]"
        if comp.kind == "ADDER4":
            adder_map = {
                "C0": "przeniesienie wejściowe C0",
                "C4": "przeniesienie wyjściowe C4",
            }
            alias = comp.meta.get("alias", comp.id)
            if pin.name in adder_map:
                desc = adder_map[pin.name]
            elif pin.direction == "in":
                desc = f"wejście {pin.name}"
            else:
                desc = f"wyjście {pin.name}"
            return f"{p_label} [Sumator 4-bitowy {alias}, {desc}]"
        if comp.kind == "COMP4":
            comp_map = {
                "I_GT": "wejście kaskadowe A>B",
                "I_EQ": "wejście kaskadowe A=B",
                "I_LT": "wejście kaskadowe A<B",
                "O_GT": "wyjście A>B",
                "O_EQ": "wyjście A=B",
                "O_LT": "wyjście A<B",
            }
            alias = comp.meta.get("alias", comp.id)
            desc = comp_map.get(pin.name, f"wejście {pin.name}")
            return f"{p_label} [Komparator 4-bitowy {alias}, {desc}]"
        if comp.kind == "NOT" and (comp.panel_id.startswith("38") or comp.panel_id.startswith("37")):
            dir_txt = "wejście" if pin.direction == "in" else "wyjście"
            return f"{p_label} [Wbudowany inwerter NOT, {dir_txt} {pin.name}]"

        gate_desc = f"Slot {comp.slot} ({comp.kind} {comp.meta.get('alias', '')})".strip()
        dir_txt = "wejście" if pin.direction == "in" else "wyjście"
        return f"{p_label} [{gate_desc}, {dir_txt} {pin.name}]"

    @staticmethod
    def socket_distance(a: Tuple[float, float], b: Tuple[float, float]) -> float:
        return math.hypot(b[0] - a[0], b[1] - a[1])
