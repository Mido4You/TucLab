"""Testy nowych paneli ze zdjęć (37 JK-MS, 36B NAND, 36D NOR, 44C MUX16)."""

import unittest
from pathlib import Path

from tuc_panel_studio.core.board import Board
from tuc_panel_studio.core.schema import CircuitSpec
from tuc_panel_studio.core.simulator import LogicSimulator, eval_gate, run_testbench
from tuc_panel_studio.core.socket_router import route_circuit

CIRCUITS_DIR = Path(__file__).resolve().parent.parent / "circuits"


class TestNewPanels(unittest.TestCase):
    def test_4input_gates_kleene_logic(self) -> None:
        self.assertEqual(eval_gate("NAND4", [1, 1, 1, 1]), 0)
        self.assertEqual(eval_gate("NAND4", [1, 0, "X", "X"]), 1)
        self.assertEqual(eval_gate("NAND4", [1, 1, 1, "X"]), "X")
        self.assertEqual(eval_gate("NOR4", [0, 0, 0, 0]), 1)
        self.assertEqual(eval_gate("NOR4", [0, 1, "X", "X"]), 0)
        self.assertEqual(eval_gate("NOR4", [0, 0, 0, "X"]), "X")

    def test_jkms_master_slave_and_async(self) -> None:
        circuit = CircuitSpec.from_dict(
            {
                "title": "JKMS Unit",
                "inputs": {"j": "Z1", "k": "Z2", "c": "Z3", "sb": "Z4", "rb": "Z5"},
                "outputs": {"Q": "JK1.Q", "Qb": "JK1.Q_bar"},
                "panels": [
                    {"panel_type": "35", "id": "35"},
                    {"panel_type": "37", "id": "37#1"},
                ],
                "nets": [
                    {"name": "j", "from": "Z1.Z", "to": ["JK1.J"]},
                    {"name": "k", "from": "Z2.Z", "to": ["JK1.K"]},
                    {"name": "c", "from": "Z3.Z", "to": ["JK1.C"]},
                    {"name": "sb", "from": "Z4.Z", "to": ["JK1.S_bar"]},
                    {"name": "rb", "from": "Z5.Z", "to": ["JK1.R_bar"]},
                ],
                "initial_switches": {"j": 1, "k": 0, "c": 0, "sb": 1, "rb": 1},
            }
        )
        board = Board.from_circuit(circuit)
        sim = LogicSimulator(board, circuit)
        sim.step()
        self.assertEqual(sim.read_outputs(sim.last_pin_values)["Q"], 0)
        # C=1 ładuje Master=1 (J=1,K=0), ale Q pozostaje 0
        sim.step({"c": 1})
        self.assertEqual(sim.read_outputs(sim.last_pin_values)["Q"], 0)
        # C=0 (opadające) przerzuca Master->Slave (Q=1)
        sim.step({"c": 0})
        self.assertEqual(sim.read_outputs(sim.last_pin_values)["Q"], 1)
        # Stan zabroniony S̄=0, R̄=0 daje ostrzeżenie oraz Q=1, Q̄=1
        res = sim.step({"sb": 0, "rb": 0})
        self.assertTrue(any("zabroniony" in w for w in res.warnings))
        self.assertEqual(res.pin_values["37#1.JK1.Q"], 1)
        self.assertEqual(res.pin_values["37#1.JK1.Q_bar"], 1)

    def test_demo_panel37_jk_ms(self) -> None:
        circuit = CircuitSpec.from_json_file(CIRCUITS_DIR / "demo_panel37_jk_ms.json")
        board = Board.from_circuit(circuit)
        wires = route_circuit(board, circuit)
        self.assertGreater(len(wires), 4)
        report = run_testbench(board, circuit)
        self.assertTrue(report.passed, report.summary_text())

    def test_demo_panel36b_36d_gates(self) -> None:
        circuit = CircuitSpec.from_json_file(CIRCUITS_DIR / "demo_panel36b_36d_gates.json")
        board = Board.from_circuit(circuit)
        wires = route_circuit(board, circuit)
        self.assertEqual(len(wires), 9)
        report = run_testbench(board, circuit)
        self.assertTrue(report.passed, report.summary_text())

    def test_demo_panel44c_mux16(self) -> None:
        circuit = CircuitSpec.from_json_file(CIRCUITS_DIR / "demo_panel44c_mux16.json")
        board = Board.from_circuit(circuit)
        wires = route_circuit(board, circuit)
        self.assertEqual(len(wires), 22)
        report = run_testbench(board, circuit)
        self.assertTrue(report.passed, report.summary_text())


if __name__ == "__main__":
    unittest.main()
