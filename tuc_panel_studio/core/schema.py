"""Modele danych (schema) dla układów, paneli, pinów, sieci, przewodów i wyników symulacji."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Literal, Optional, Tuple, Union

LogicVal = Union[int, str]  # 0, 1, or "X"


def normalize_logic(val: Any) -> LogicVal:
    """Normalizuje wartość logiczną do 0, 1 lub 'X'."""
    if val in (0, "0", False):
        return 0
    if val in (1, "1", True):
        return 1
    return "X"


@dataclass
class PinSpec:
    """Opis pojedynczego pinu komponentu wraz z pozycjami 1 lub 2 gniazd bananowych i diody LED."""

    name: str
    direction: Literal["in", "out", "pwr"]
    sockets: List[Tuple[float, float]]  # globalne (x, y) lub lokalne (x, y) przed przesunięciem
    led_pos: Optional[Tuple[float, float]] = None
    default_val: LogicVal = "X"
    constant_val: Optional[LogicVal] = None  # ustawiane dla pinów zasilania V5=1, GND=0
    label: str = ""
    overline: bool = False

    def full_id(self, component_id: str) -> str:
        return f"{component_id}.{self.name}"


@dataclass
class ComponentInstance:
    """Instancja elementu na panelu (bramka, przerzutnik, zadajnik, szyna zasilania, zegar)."""

    id: str  # unikalne ID na stole, np. "35.Z1", "G1", "FF1", "36W#1.GND"
    kind: str  # np. "SWITCH", "CLOCK", "PWR", "NAND2", "NOR2", "AND2", "OR2", "XOR2", "NOT", "DFF"
    panel_id: str
    slot: int = 0
    pins: Dict[str, PinSpec] = field(default_factory=dict)
    meta: Dict[str, Any] = field(default_factory=dict)
    local_aliases: List[str] = field(default_factory=list)  # krótkie nazwy, np. "G1", "Z1", "FF1"

    def get_pin(self, pin_name: str) -> PinSpec:
        if pin_name in self.pins:
            return self.pins[pin_name]
        raise KeyError(f"Komponent '{self.id}' nie ma pinu '{pin_name}'. Dostępne: {list(self.pins)}")


@dataclass
class PanelConfig:
    """Konfiguracja pojedynczego panelu umieszczanego na stole laboratoryjnym."""

    panel_type: str  # np. "35", "36W", "38"
    id: str  # np. "35", "36W#1", "38#1"
    title_badge: Optional[str] = None
    footer_title: Optional[str] = None
    slots: List[Dict[str, Any]] = field(default_factory=list)
    meta: Dict[str, Any] = field(default_factory=dict)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "PanelConfig":
        return cls(
            panel_type=str(data["panel_type"]),
            id=str(data["id"]),
            title_badge=data.get("title_badge"),
            footer_title=data.get("footer_title"),
            slots=list(data.get("slots", [])),
            meta=dict(data.get("meta", {})),
        )

    def to_dict(self) -> Dict[str, Any]:
        out: Dict[str, Any] = {"panel_type": self.panel_type, "id": self.id}
        if self.title_badge is not None:
            out["title_badge"] = self.title_badge
        if self.footer_title is not None:
            out["footer_title"] = self.footer_title
        if self.slots:
            out["slots"] = self.slots
        if self.meta:
            out["meta"] = self.meta
        return out


@dataclass
class NetSpec:
    """Sieć połączeń elektrycznych: jedno źródło (driver) i co najmniej jeden odbiornik."""

    name: str
    driver: str  # np. "Z1.Z", "G1.Y", "36W#1.GND.OUT"
    sinks: List[str]
    color: Optional[str] = None
    stage: Optional[str] = None  # opcjonalna kategoria w instrukcji: "zasilanie", "wejscia", "logika", "wyjscia"

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "NetSpec":
        driver = data.get("driver") or data.get("from")
        if not driver:
            raise ValueError(f"Sieć '{data.get('name', '?')}' musi posiadać pole 'driver' lub 'from'.")
        sinks = data.get("sinks") if "sinks" in data else data.get("to", [])
        if isinstance(sinks, str):
            sinks = [sinks]
        return cls(
            name=str(data["name"]),
            driver=str(driver),
            sinks=list(sinks),
            color=data.get("color"),
            stage=data.get("stage"),
        )

    def to_dict(self) -> Dict[str, Any]:
        out: Dict[str, Any] = {
            "name": self.name,
            "from": self.driver,
            "to": self.sinks,
        }
        if self.color:
            out["color"] = self.color
        if self.stage:
            out["stage"] = self.stage
        return out


@dataclass
class WireSegment:
    """Fizyczny przewód bananowy łączący konkretne gniazdo źródłowe z docelowym."""

    index: int
    net_name: str
    color: str
    from_pin: str  # pełne ID "comp_id.pin_name"
    from_socket_idx: int
    from_xy: Tuple[float, float]
    to_pin: str
    to_socket_idx: int
    to_xy: Tuple[float, float]
    sag: float
    stage: str = "logika"
    human_from: str = ""
    human_to: str = ""


@dataclass
class CircuitSpec:
    """Pełna definicja układu laboratoryjnego: panele, połączenia, stan początkowy i testy."""

    title: str
    panels: List[PanelConfig]
    nets: List[NetSpec]
    inputs: Dict[str, str] = field(default_factory=dict)  # np. {"x1": "Z1", "x2": "Z2"}
    outputs: Dict[str, str] = field(default_factory=dict)  # np. {"P1": "INV1.Y", "P2": "INV2.Y"}
    initial_switches: Dict[str, int] = field(default_factory=dict)  # np. {"Z1": 0, "Z2": 0}
    initial_state: Dict[str, int] = field(default_factory=dict)  # np. {"FF1.Q": 0, "FF2.Q": 0}
    test_sequence: List[Dict[str, Any]] = field(default_factory=list)
    description: str = ""

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "CircuitSpec":
        return cls(
            title=str(data.get("title", "Układ TUC")),
            panels=[PanelConfig.from_dict(p) for p in data.get("panels", [])],
            nets=[NetSpec.from_dict(n) for n in data.get("nets", [])],
            inputs={str(k): str(v) for k, v in data.get("inputs", {}).items()},
            outputs={str(k): str(v) for k, v in data.get("outputs", {}).items()},
            initial_switches={str(k): int(v) for k, v in data.get("initial_switches", {}).items()},
            initial_state={str(k): int(v) for k, v in data.get("initial_state", {}).items()},
            test_sequence=list(data.get("test_sequence", [])),
            description=str(data.get("description", "")),
        )

    @classmethod
    def from_json_file(cls, path: Union[str, Path]) -> "CircuitSpec":
        with open(path, "r", encoding="utf-8") as f:
            return cls.from_dict(json.load(f))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "title": self.title,
            "description": self.description,
            "inputs": self.inputs,
            "outputs": self.outputs,
            "panels": [p.to_dict() for p in self.panels],
            "nets": [n.to_dict() for n in self.nets],
            "initial_switches": self.initial_switches,
            "initial_state": self.initial_state,
            "test_sequence": self.test_sequence,
        }


@dataclass
class SimulationResult:
    """Wynik pojedynczego kroku ustalonego symulacji układu."""

    pin_values: Dict[str, LogicVal]
    state: Dict[str, LogicVal]  # aktualne stany wyjść przerzutników / bramek
    iterations: int
    converged: bool
    warnings: List[str] = field(default_factory=list)


@dataclass
class TestStepResult:
    step_idx: int
    label: str
    applied_inputs: Dict[str, int]
    expected: Dict[str, int]
    actual: Dict[str, LogicVal]
    passed: bool
    warnings: List[str] = field(default_factory=list)
    pin_values: Dict[str, LogicVal] = field(default_factory=dict)


@dataclass
class TestReport:
    circuit_title: str
    passed: bool
    steps: List[TestStepResult]

    def summary_text(self) -> str:
        ok = sum(1 for s in self.steps if s.passed)
        total = len(self.steps)
        status = "PASS" if self.passed else "FAIL"
        lines = [f"[{status}] {self.circuit_title}: {ok}/{total} kroków testowych zaliczonych"]
        for s in self.steps:
            mark = "OK" if s.passed else "BŁĄD"
            lines.append(
                f"  Krok {s.step_idx} ({s.label}): {mark} | wejścia={s.applied_inputs} "
                f"| oczekiwano={s.expected} | otrzymano={s.actual}"
            )
            for w in s.warnings:
                lines.append(f"    ! Ostrzeżenie: {w}")
        return "\n".join(lines)
