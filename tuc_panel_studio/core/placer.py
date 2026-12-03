"""Automatyczne rozmieszczanie zsyntezowanych bramek na panelach 35 + 36W i generacja CircuitSpec."""

from __future__ import annotations

from collections import defaultdict
from typing import Dict, List

from .dsl_parser import ParsedProgram, parse_eq_program
from .schema import CircuitSpec, NetSpec, PanelConfig
from .tech_mapper import MappedDesign, MappedGate, TechMapper


def place_and_build_circuit(design: MappedDesign) -> CircuitSpec:
    """Pakuje bramki z MappedDesign na panele 36W warstwami, minimalizując krzyżowania kabli."""
    prog = design.program

    # Panel 35 zawsze jako pierwszy (z lewej)
    panels: List[PanelConfig] = [PanelConfig(panel_type="35", id="35", title_badge="35 Z/Z")]

    # Grupuj bramki wg warstw topologicznych
    by_layer: Dict[int, List[MappedGate]] = defaultdict(list)
    for g in design.gates.values():
        by_layer[g.layer].append(g)

    # Sortuj bramki w każdej warstwie heurystyką barycentryczną (minimalizacja krzyżowań)
    y_order: Dict[str, float] = {}
    for var, sw in prog.inputs.items():
        slot_num = int(sw.lstrip("Z")) if sw.startswith("Z") and sw[1:].isdigit() else 1
        y_order[f"{sw}.Z"] = float(slot_num)
        y_order[f"{sw}.Z_bar"] = float(slot_num) + 0.2

    ordered_gates: List[MappedGate] = []
    panel_idx = 0
    layer_keys = sorted(by_layer.keys())

    # Łącz sąsiednie małe warstwy lub pakuj po max 4 bramki na panel 36W, zachowując kolejność warstw
    for layer in layer_keys:
        layer_gates = by_layer[layer]

        def barycenter(gate: MappedGate) -> float:
            coords = [y_order.get(inp[:-2] if inp.endswith(".Y") else inp, 2.5) for inp in gate.inputs]
            return sum(coords) / len(coords) if coords else 2.5

        layer_gates.sort(key=lambda g: (barycenter(g), g.id))

        # Pakuj w paczki max 4 slotów na panel 36W
        for chunk_start in range(0, len(layer_gates), 4):
            chunk = layer_gates[chunk_start : chunk_start + 4]
            panel_idx += 1
            pid = f"36W#{panel_idx}"
            slots_cfg = []
            for s_idx, g in enumerate(chunk, start=1):
                slots_cfg.append(
                    {
                        "slot": s_idx,
                        "id": g.id,
                        "gate": g.kind,
                        "label": g.label or g.id,
                    }
                )
                y_order[g.id] = float(s_idx)
            panels.append(
                PanelConfig(
                    panel_type="36W",
                    id=pid,
                    title_badge=f"36W #{panel_idx}",
                    footer_title=f"PANEL WŁASNY BRAMEK (#{panel_idx})",
                    slots=slots_cfg,
                )
            )
            ordered_gates.extend(chunk)

    # Zbierz wszystkie połączenia jako NetSpec (grupowanie po źródle!)
    driver_to_sinks: Dict[str, List[str]] = defaultdict(list)
    gate_pin_names_by_arity = {
        1: ["A"],
        2: ["A", "B"],
        3: ["A", "B", "C"],
    }

    # Przekonwertuj wejścia bramek na nazwy pinów (A, B, C)
    for g in ordered_gates:
        pnames = gate_pin_names_by_arity[len(g.inputs)]
        for pname, src_ep in zip(pnames, g.inputs):
            sink_ep = f"{g.id}.{pname}"
            driver_to_sinks[src_ep].append(sink_ep)

    nets: List[NetSpec] = []
    for src_ep, sinks in driver_to_sinks.items():
        net_name = src_ep
        stage = "wejscia" if any(src_ep.startswith(f"{sw}.") for sw in prog.inputs.values()) else "logika"
        nets.append(NetSpec(name=net_name, driver=src_ep, sinks=sinks, stage=stage))

    outputs_map = {
        out_name: design.signal_drivers[out_name]
        for out_name in prog.outputs
        if out_name in design.signal_drivers
    }

    init_state_mapped: Dict[str, int] = {}
    for k, v in prog.initial_state.items():
        if k in design.signal_drivers:
            init_state_mapped[design.signal_drivers[k]] = int(v)

    return CircuitSpec(
        title=prog.title,
        description="Układ wygenerowany automatycznie z równań logicznych.",
        panels=panels,
        nets=nets,
        inputs=dict(prog.inputs),
        outputs=outputs_map,
        initial_switches=dict(prog.initial_switches),
        initial_state=init_state_mapped,
        test_sequence=list(prog.test_sequence),
    )


def compile_eq_to_circuit(
    source: str,
    target: str = "nand",
    allow_3_input: bool = True,
    allow_nor: bool = True,
) -> CircuitSpec:
    """Kompletny kompilator równań .eq -> CircuitSpec gotowy do symulacji i renderu."""
    prog: ParsedProgram = parse_eq_program(source)
    mapper = TechMapper(target=target, allow_3_input=allow_3_input, allow_nor=allow_nor)
    design = mapper.map_program(prog)
    return place_and_build_circuit(design)
