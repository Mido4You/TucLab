"""3-stanowy (0/1/X) zdarzeniowy symulator układów kombinacyjnych i sekwencyjnych TUC."""

from __future__ import annotations

from typing import Any, Dict, List, Optional, Tuple

from .board import Board
from .schema import (
    CircuitSpec,
    ComponentInstance,
    LogicVal,
    SimulationResult,
    TestReport,
    TestStepResult,
    normalize_logic,
)


def _eval_and(vals: List[LogicVal]) -> LogicVal:
    if any(v == 0 for v in vals):
        return 0
    if any(v == "X" for v in vals):
        return "X"
    return 1


def _eval_or(vals: List[LogicVal]) -> LogicVal:
    if any(v == 1 for v in vals):
        return 1
    if any(v == "X" for v in vals):
        return "X"
    return 0


def _eval_not(val: LogicVal) -> LogicVal:
    if val == 0:
        return 1
    if val == 1:
        return 0
    return "X"


def _eval_xor(vals: List[LogicVal]) -> LogicVal:
    if any(v == "X" for v in vals):
        return "X"
    return int(vals[0]) ^ int(vals[1])


def eval_gate(kind: str, inputs: List[LogicVal]) -> LogicVal:
    """Oblicza wartość wyjściową bramki w logice trójwartościowej Kleene'a (0, 1, 'X')."""
    k = kind.upper()
    if k == "NOT":
        return _eval_not(inputs[0])
    if k.startswith("NAND"):
        return _eval_not(_eval_and(inputs))
    if k.startswith("AND"):
        return _eval_and(inputs)
    if k.startswith("NOR"):
        return _eval_not(_eval_or(inputs))
    if k.startswith("OR"):
        return _eval_or(inputs)
    if k.startswith("XOR"):
        return _eval_xor(inputs)
    raise ValueError(f"Nieznany typ bramki w symulatorze: '{kind}'")


def eval_jk_master(j_val: LogicVal, k_val: LogicVal, slave_q: LogicVal) -> LogicVal:
    """Oblicza stan stopnia Master przerzutnika JK przy aktywnym zegarze C=1."""
    if j_val == 0 and k_val == 0:
        return slave_q
    if j_val == 1 and k_val == 0:
        return 1
    if j_val == 0 and k_val == 1:
        return 0
    if j_val == 1 and k_val == 1:
        return _eval_not(slave_q)
    return "X"


def eval_mux16(pins: Dict[str, LogicVal], comp_id: str) -> LogicVal:
    """Oblicza wyjście Ȳ multipleksera 16:1 (typ 74150 z aktywnym w zerze Ē)."""
    e_bar = pins.get(f"{comp_id}.E_bar", 1)
    if e_bar == 1:
        return 1
    if e_bar == "X":
        return "X"
    a = pins.get(f"{comp_id}.A", "X")
    b = pins.get(f"{comp_id}.B", "X")
    c = pins.get(f"{comp_id}.C", "X")
    d = pins.get(f"{comp_id}.D", "X")
    if any(v == "X" for v in (a, b, c, d)):
        return "X"
    idx = int(a) + 2 * int(b) + 4 * int(c) + 8 * int(d)
    return _eval_not(pins.get(f"{comp_id}.I{idx}", "X"))


def eval_adder4(pins: Dict[str, LogicVal], comp_id: str) -> Dict[str, LogicVal]:
    """Oblicza wyjścia S0..S3 oraz C4 dla 4-bitowego sumatora binarnego bez znaku (NKB)."""
    carry: LogicVal = pins.get(f"{comp_id}.C0", "X")
    out: Dict[str, LogicVal] = {}
    for i in range(4):
        a = pins.get(f"{comp_id}.A{i}", "X")
        b = pins.get(f"{comp_id}.B{i}", "X")
        if a == "X" or b == "X" or carry == "X":
            out[f"S{i}"] = "X"
            known = [v for v in (a, b, carry) if v != "X"]
            if sum(int(v) for v in known) >= 2:
                carry = 1
            elif sum(1 for v in known if v == 0) >= 2:
                carry = 0
            else:
                carry = "X"
        else:
            tot = int(a) + int(b) + int(carry)
            out[f"S{i}"] = tot & 1
            carry = (tot >> 1) & 1
    out["C4"] = carry
    return out


def eval_comp4(pins: Dict[str, LogicVal], comp_id: str) -> Dict[str, LogicVal]:
    """Oblicza wyjścia O_GT, O_EQ, O_LT dla 4-bitowego komparatora bez znaku (typu 7485)."""
    for i in (3, 2, 1, 0):
        a = pins.get(f"{comp_id}.A{i}", "X")
        b = pins.get(f"{comp_id}.B{i}", "X")
        if a == "X" or b == "X":
            return {"O_GT": "X", "O_EQ": "X", "O_LT": "X"}
        if int(a) > int(b):
            return {"O_GT": 1, "O_EQ": 0, "O_LT": 0}
        if int(a) < int(b):
            return {"O_GT": 0, "O_EQ": 0, "O_LT": 1}

    i_gt = pins.get(f"{comp_id}.I_GT", "X")
    i_eq = pins.get(f"{comp_id}.I_EQ", "X")
    i_lt = pins.get(f"{comp_id}.I_LT", "X")
    if i_gt == "X" or i_eq == "X" or i_lt == "X":
        return {"O_GT": "X", "O_EQ": "X", "O_LT": "X"}
    if i_eq == 1:
        return {"O_GT": 0, "O_EQ": 1, "O_LT": 0}
    if i_gt == 1 and i_lt == 0:
        return {"O_GT": 1, "O_EQ": 0, "O_LT": 0}
    if i_gt == 0 and i_lt == 1:
        return {"O_GT": 0, "O_EQ": 0, "O_LT": 1}
    if i_gt == 0 and i_lt == 0:
        return {"O_GT": 1, "O_EQ": 0, "O_LT": 1}
    return {"O_GT": 0, "O_EQ": 0, "O_LT": 0}


class LogicSimulator:
    """Weryfikuje działanie dowolnego okablowanego układu i oblicza stany wszystkich pinów i LED."""

    def __init__(self, board: Board, circuit: CircuitSpec) -> None:
        self.board = board
        self.circuit = circuit
        # Mapa: sink_full_pin -> driver_full_pin
        self.net_driver_of_sink: Dict[str, str] = {}
        for net in circuit.nets:
            drv_c, drv_p = board.resolve_endpoint(net.driver)
            drv_fid = drv_p.full_id(drv_c.id)
            for sref in net.sinks:
                s_c, s_p = board.resolve_endpoint(sref)
                self.net_driver_of_sink[s_p.full_id(s_c.id)] = drv_fid

        # Aktualny stan wewnętrzny (wyjścia przerzutników oraz ewentualne sprzężenia bramek)
        self.dff_state: Dict[str, Tuple[LogicVal, LogicVal]] = {}
        self.jk_master: Dict[str, LogicVal] = {}
        self.prev_clk: Dict[str, LogicVal] = {}
        self.gate_memory: Dict[str, LogicVal] = {}
        self.switch_values: Dict[str, int] = {
            c.id: 0 for c in board.components.values() if c.kind == "SWITCH"
        }
        self.clock_val: int = 0
        self.last_pin_values: Dict[str, LogicVal] = {}

        self.reset(circuit.initial_switches, circuit.initial_state)

    def reset(
        self,
        initial_switches: Optional[Dict[str, int]] = None,
        initial_state: Optional[Dict[str, int]] = None,
    ) -> None:
        self.switch_values = {
            c.id: 0 for c in self.board.components.values() if c.kind == "SWITCH"
        }
        if initial_switches:
            for k, v in initial_switches.items():
                self.set_switch_by_alias(k, int(v))

        self.dff_state.clear()
        self.jk_master.clear()
        self.prev_clk.clear()
        self.gate_memory.clear()

        for comp in self.board.components.values():
            if comp.kind == "DFF":
                self.dff_state[comp.id] = (0, 1)
                self.prev_clk[comp.id] = 0
            elif comp.kind == "JKMS":
                self.dff_state[comp.id] = (0, 1)
                self.jk_master[comp.id] = 0
                self.prev_clk[comp.id] = 0
            elif comp.kind == "MUX16":
                self.gate_memory[f"{comp.id}.Y_bar"] = "X"
            elif comp.kind == "ADDER4":
                for pname in ("S0", "S1", "S2", "S3", "C4"):
                    self.gate_memory[f"{comp.id}.{pname}"] = "X"
            elif comp.kind == "COMP4":
                for pname in ("O_GT", "O_EQ", "O_LT"):
                    self.gate_memory[f"{comp.id}.{pname}"] = "X"
            elif comp.kind not in ("PWR", "SWITCH", "CLOCK"):
                self.gate_memory[f"{comp.id}.Y"] = "X"

        if initial_state:
            clamped_pins: set[str] = set()
            for ref, raw_val in initial_state.items():
                val = normalize_logic(raw_val)
                comp, pin = self.board.resolve_endpoint(ref)
                if comp.kind in ("DFF", "JKMS"):
                    q, qb = self.dff_state.get(comp.id, (0, 1))
                    if pin.name == "Q":
                        q = val
                        qb = _eval_not(val) if f"{comp.id}.Q_bar" not in initial_state else qb
                        if comp.kind == "JKMS":
                            self.jk_master[comp.id] = val
                    elif pin.name == "Q_bar":
                        qb = val
                    self.dff_state[comp.id] = (q, qb)
                else:
                    fid = pin.full_id(comp.id)
                    self.gate_memory[fid] = val
                    clamped_pins.add(fid)

            if clamped_pins:
                # Rozgrzej bramki pośrednie przy zamrożonych wyjściach ze stanu początkowego
                pins = self._seed_pins()
                for _ in range(30):
                    changed = False
                    for sink_fid, drv_fid in self.net_driver_of_sink.items():
                        drv_val = pins.get(drv_fid, "X")
                        if pins.get(sink_fid) != drv_val:
                            pins[sink_fid] = drv_val
                            changed = True
                    for comp in self.board.components.values():
                        if comp.kind in ("PWR", "SWITCH", "CLOCK", "DFF", "JKMS"):
                            continue
                        if comp.kind == "MUX16":
                            out_fid = f"{comp.id}.Y_bar"
                            if out_fid in clamped_pins:
                                continue
                            new_y = eval_mux16(pins, comp.id)
                            if pins.get(out_fid) != new_y:
                                pins[out_fid] = new_y
                                self.gate_memory[out_fid] = new_y
                                changed = True
                        elif comp.kind == "ADDER4":
                            for pname, val_out in eval_adder4(pins, comp.id).items():
                                out_fid = f"{comp.id}.{pname}"
                                if out_fid in clamped_pins:
                                    continue
                                if pins.get(out_fid) != val_out:
                                    pins[out_fid] = val_out
                                    self.gate_memory[out_fid] = val_out
                                    changed = True
                        elif comp.kind == "COMP4":
                            for pname, val_out in eval_comp4(pins, comp.id).items():
                                out_fid = f"{comp.id}.{pname}"
                                if out_fid in clamped_pins:
                                    continue
                                if pins.get(out_fid) != val_out:
                                    pins[out_fid] = val_out
                                    self.gate_memory[out_fid] = val_out
                                    changed = True
                        else:
                            out_fid = f"{comp.id}.Y"
                            if out_fid in clamped_pins:
                                continue
                            in_pins = [pins[p.full_id(comp.id)] for p in comp.pins.values() if p.direction == "in"]
                            new_y = eval_gate(comp.kind, in_pins)
                            if pins.get(out_fid) != new_y:
                                pins[out_fid] = new_y
                                self.gate_memory[out_fid] = new_y
                                changed = True
                    if not changed:
                        break

    def set_switch_by_alias(self, name: str, val: int) -> None:
        """Ustawia zadajnik po nazwie 'Z1', '35.Z1', '35#1.Z1' lub aliasie wejścia (np. 'x1' -> 'Z1')."""
        target = self.circuit.inputs.get(name, name)
        if target.upper() == "CLK":
            self.clock_val = 1 if val else 0
            return
        comp = self.board.resolve_component(target)
        if comp.kind != "SWITCH":
            raise ValueError(f"'{name}' (rozwiązane na '{comp.id}') nie jest zadajnikiem.")
        self.switch_values[comp.id] = 1 if val else 0

    def _seed_pins(self) -> Dict[str, LogicVal]:
        pins: Dict[str, LogicVal] = {}
        for comp in self.board.components.values():
            if comp.kind == "PWR":
                out_pin = comp.get_pin("OUT")
                pins[out_pin.full_id(comp.id)] = out_pin.constant_val if out_pin.constant_val is not None else "X"
            elif comp.kind == "SWITCH":
                v = 1 if self.switch_values.get(comp.id, 0) else 0
                pins[f"{comp.id}.Z"] = v
                pins[f"{comp.id}.Z_bar"] = 1 - v
            elif comp.kind == "CLOCK":
                pins[f"{comp.id}.Y"] = self.clock_val
            elif comp.kind in ("DFF", "JKMS"):
                q, qb = self.dff_state.get(comp.id, (0, 1))
                pins[f"{comp.id}.Q"] = q
                pins[f"{comp.id}.Q_bar"] = qb
                for pname, pin in comp.pins.items():
                    if pin.direction == "in":
                        pins[f"{comp.id}.{pname}"] = pin.default_val
            elif comp.kind == "MUX16":
                out_fid = f"{comp.id}.Y_bar"
                pins[out_fid] = self.gate_memory.get(out_fid, "X")
                for pname, pin in comp.pins.items():
                    if pin.direction == "in":
                        pins[pin.full_id(comp.id)] = pin.default_val
            elif comp.kind in ("ADDER4", "COMP4"):
                for pname, pin in comp.pins.items():
                    fid = pin.full_id(comp.id)
                    if pin.direction == "out":
                        pins[fid] = self.gate_memory.get(fid, "X")
                    else:
                        pins[fid] = pin.default_val
            else:
                out_fid = f"{comp.id}.Y"
                pins[out_fid] = self.gate_memory.get(out_fid, "X")
                for pname, pin in comp.pins.items():
                    if pin.direction == "in":
                        pins[pin.full_id(comp.id)] = pin.default_val
        return pins

    def step(
        self,
        input_updates: Optional[Dict[str, int]] = None,
        max_iter: int = 200,
    ) -> SimulationResult:
        """Aplikuje zadane zmiany wejść i propaguje sygnały aż do ustabilizowania układu."""
        if input_updates:
            for k, v in input_updates.items():
                self.set_switch_by_alias(k, int(v))

        pins = self._seed_pins()
        warnings: List[str] = []
        edge_clock_latched: set[str] = set()
        step_jk_master: Dict[str, LogicVal] = dict(self.jk_master)
        start_slave_q: Dict[str, LogicVal] = {
            cid: vals[0] for cid, vals in self.dff_state.items()
        }
        converged = False
        iters = 0

        for iters in range(1, max_iter + 1):
            changed = False

            # 1. Przepisz wartości po wszystkich podłączonych sieciach
            for sink_fid, drv_fid in self.net_driver_of_sink.items():
                drv_val = pins.get(drv_fid, "X")
                if pins.get(sink_fid) != drv_val:
                    pins[sink_fid] = drv_val
                    changed = True

            # 2. Oblicz wszystkie bramki, MUX i przerzutniki
            for comp in self.board.components.values():
                if comp.kind in ("PWR", "SWITCH", "CLOCK"):
                    continue
                if comp.kind == "DFF":
                    s_bar = pins.get(f"{comp.id}.S_bar", 1)
                    r_bar = pins.get(f"{comp.id}.R_bar", 1)
                    d_val = pins.get(f"{comp.id}.D", "X")
                    c_val = pins.get(f"{comp.id}.C", 0)
                    prev_q, prev_qb = pins.get(f"{comp.id}.Q", 0), pins.get(f"{comp.id}.Q_bar", 1)
                    new_q, new_qb = prev_q, prev_qb

                    if s_bar == 0 and r_bar == 0:
                        new_q, new_qb = 1, 1
                        msg = f"Stan zabroniony (S̄=0, R̄=0) na przerzutniku {comp.id}"
                        if msg not in warnings:
                            warnings.append(msg)
                    elif s_bar == 0:
                        new_q, new_qb = 1, 0
                    elif r_bar == 0:
                        new_q, new_qb = 0, 1
                    elif comp.id not in edge_clock_latched:
                        # Priorytet wejść S̄/R̄=1: sprawdź narastające zbocze zegara C względem poprzedniego kroku
                        if self.prev_clk.get(comp.id, 0) == 0 and c_val == 1:
                            new_q = d_val
                            new_qb = _eval_not(d_val)
                            edge_clock_latched.add(comp.id)

                    if new_q != prev_q or new_qb != prev_qb:
                        pins[f"{comp.id}.Q"] = new_q
                        pins[f"{comp.id}.Q_bar"] = new_qb
                        changed = True
                elif comp.kind == "JKMS":
                    s_bar = pins.get(f"{comp.id}.S_bar", 1)
                    r_bar = pins.get(f"{comp.id}.R_bar", 1)
                    j_val = pins.get(f"{comp.id}.J", "X")
                    k_val = pins.get(f"{comp.id}.K", "X")
                    c_val = pins.get(f"{comp.id}.C", 0)
                    prev_q, prev_qb = pins.get(f"{comp.id}.Q", 0), pins.get(f"{comp.id}.Q_bar", 1)
                    new_q, new_qb = prev_q, prev_qb

                    if s_bar == 0 and r_bar == 0:
                        new_q, new_qb = 1, 1
                        step_jk_master[comp.id] = 1
                        msg = f"Stan zabroniony (S̄=0, R̄=0) na przerzutniku {comp.id}"
                        if msg not in warnings:
                            warnings.append(msg)
                    elif s_bar == 0:
                        new_q, new_qb = 1, 0
                        step_jk_master[comp.id] = 1
                    elif r_bar == 0:
                        new_q, new_qb = 0, 1
                        step_jk_master[comp.id] = 0
                    elif self.prev_clk.get(comp.id, 0) == 1 and c_val == 0 and comp.id not in edge_clock_latched:
                        # Zbocze opadające C (1->0): Slave przejmuje stan z Master
                        m_val = self.jk_master.get(comp.id, 0)
                        new_q = m_val
                        new_qb = _eval_not(m_val)
                        step_jk_master[comp.id] = m_val
                        edge_clock_latched.add(comp.id)
                    elif c_val == 1 and comp.id not in edge_clock_latched:
                        # Podczas C=1 stopień Master próbkuje J i K względem aktualnego Q Slave
                        sq = start_slave_q.get(comp.id, prev_q)
                        step_jk_master[comp.id] = eval_jk_master(j_val, k_val, sq)

                    if new_q != prev_q or new_qb != prev_qb:
                        pins[f"{comp.id}.Q"] = new_q
                        pins[f"{comp.id}.Q_bar"] = new_qb
                        changed = True
                elif comp.kind == "MUX16":
                    new_y = eval_mux16(pins, comp.id)
                    out_fid = f"{comp.id}.Y_bar"
                    if pins.get(out_fid) != new_y:
                        pins[out_fid] = new_y
                        changed = True
                elif comp.kind == "ADDER4":
                    for pname, val_out in eval_adder4(pins, comp.id).items():
                        out_fid = f"{comp.id}.{pname}"
                        if pins.get(out_fid) != val_out:
                            pins[out_fid] = val_out
                            changed = True
                elif comp.kind == "COMP4":
                    for pname, val_out in eval_comp4(pins, comp.id).items():
                        out_fid = f"{comp.id}.{pname}"
                        if pins.get(out_fid) != val_out:
                            pins[out_fid] = val_out
                            changed = True
                else:
                    # Bramka kombinacyjna
                    in_pins = [pins[p.full_id(comp.id)] for p in comp.pins.values() if p.direction == "in"]
                    new_y = eval_gate(comp.kind, in_pins)
                    out_fid = f"{comp.id}.Y"
                    if pins.get(out_fid) != new_y:
                        pins[out_fid] = new_y
                        changed = True

            if not changed:
                converged = True
                break

        if not converged:
            warnings.append(
                f"Układ nie osiągnął stanu ustalonego po {max_iter} iteracjach (możliwa oscylacja lub wyścig krytyczny)."
            )

        # Zapisz stan do kolejnych kroków
        snapshot_state: Dict[str, LogicVal] = {}
        for comp in self.board.components.values():
            if comp.kind in ("DFF", "JKMS"):
                q_v = pins.get(f"{comp.id}.Q", 0)
                qb_v = pins.get(f"{comp.id}.Q_bar", 1)
                self.dff_state[comp.id] = (q_v, qb_v)
                if comp.kind == "JKMS":
                    self.jk_master[comp.id] = step_jk_master.get(comp.id, q_v)
                self.prev_clk[comp.id] = pins.get(f"{comp.id}.C", 0)
                snapshot_state[f"{comp.id}.Q"] = q_v
                snapshot_state[f"{comp.id}.Q_bar"] = qb_v
            elif comp.kind == "MUX16":
                out_fid = f"{comp.id}.Y_bar"
                self.gate_memory[out_fid] = pins.get(out_fid, "X")
                snapshot_state[out_fid] = pins.get(out_fid, "X")
            elif comp.kind == "ADDER4":
                for pname in ("S0", "S1", "S2", "S3", "C4"):
                    out_fid = f"{comp.id}.{pname}"
                    self.gate_memory[out_fid] = pins.get(out_fid, "X")
                    snapshot_state[out_fid] = pins.get(out_fid, "X")
            elif comp.kind == "COMP4":
                for pname in ("O_GT", "O_EQ", "O_LT"):
                    out_fid = f"{comp.id}.{pname}"
                    self.gate_memory[out_fid] = pins.get(out_fid, "X")
                    snapshot_state[out_fid] = pins.get(out_fid, "X")
            elif comp.kind not in ("PWR", "SWITCH", "CLOCK"):
                out_fid = f"{comp.id}.Y"
                self.gate_memory[out_fid] = pins.get(out_fid, "X")
                snapshot_state[out_fid] = pins.get(out_fid, "X")

        self.last_pin_values = pins
        return SimulationResult(
            pin_values=pins,
            state=snapshot_state,
            iterations=iters,
            converged=converged,
            warnings=warnings,
        )

    def read_outputs(self, pin_values: Dict[str, LogicVal]) -> Dict[str, LogicVal]:
        res: Dict[str, LogicVal] = {}
        for out_name, ref in self.circuit.outputs.items():
            res[out_name] = self.board.resolve_probe_value(ref, pin_values)
        return res


def run_testbench(board: Board, circuit: CircuitSpec) -> TestReport:
    """Przechodzi całą sekwencję testową z definicji układu i sprawdza oczekiwane wyjścia."""
    sim = LogicSimulator(board, circuit)
    # Pierwsze ustalenie po stanie początkowym
    initial_sim = sim.step()
    steps: List[TestStepResult] = []
    all_ok = initial_sim.converged

    reserved_keys = {"expect", "label", "comment", "note"}
    for idx, raw_step in enumerate(circuit.test_sequence, start=1):
        label = str(raw_step.get("label") or raw_step.get("comment") or f"Krok {idx}")
        expected = {str(k): int(v) for k, v in raw_step.get("expect", {}).items()}
        applied = {str(k): int(v) for k, v in raw_step.items() if k not in reserved_keys}

        res = sim.step(applied)
        actual = sim.read_outputs(res.pin_values)
        step_passed = res.converged and all(actual.get(k) == expected[k] for k in expected)
        if not step_passed:
            all_ok = False

        steps.append(
            TestStepResult(
                step_idx=idx,
                label=label,
                applied_inputs=applied,
                expected=expected,
                actual=actual,
                passed=step_passed,
                warnings=res.warnings,
                pin_values=res.pin_values,
            )
        )

    return TestReport(circuit_title=circuit.title, passed=all_ok, steps=steps)
