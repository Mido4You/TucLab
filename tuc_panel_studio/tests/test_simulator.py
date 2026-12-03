"""Testy symulatora trójwartościowego oraz pełnych cykli dla układów Lab 4."""

import unittest
from pathlib import Path

from tuc_panel_studio.core.board import Board
from tuc_panel_studio.core.schema import CircuitSpec
from tuc_panel_studio.core.simulator import LogicSimulator, eval_gate, run_testbench

CIRCUITS_DIR = Path(__file__).resolve().parent.parent / "circuits"


class TestSimulator(unittest.TestCase):
    def test_kleene_3state_gates(self) -> None:
        self.assertEqual(eval_gate("NAND2", [0, "X"]), 1)
        self.assertEqual(eval_gate("NAND2", [1, "X"]), "X")
        self.assertEqual(eval_gate("AND2", [0, "X"]), 0)
        self.assertEqual(eval_gate("NOR2", [1, "X"]), 0)
        self.assertEqual(eval_gate("OR2", [1, "X"]), 1)
        self.assertEqual(eval_gate("XOR2", [1, 0]), 1)
        self.assertEqual(eval_gate("XOR2", [1, "X"]), "X")
        self.assertEqual(eval_gate("NOT", ["X"]), "X")

    def test_zad1_dff_sr_full_cycle(self) -> None:
        circuit = CircuitSpec.from_json_file(CIRCUITS_DIR / "lab4_zad1_dff_sr.json")
        board = Board.from_circuit(circuit)
        report = run_testbench(board, circuit)
        self.assertTrue(report.passed, report.summary_text())

    def test_zad1_nand_only_full_cycle(self) -> None:
        circuit = CircuitSpec.from_json_file(CIRCUITS_DIR / "lab4_zad1_nand_only.json")
        board = Board.from_circuit(circuit)
        report = run_testbench(board, circuit)
        self.assertTrue(report.passed, report.summary_text())

    def test_zad2_dff_sr_full_cycle(self) -> None:
        circuit = CircuitSpec.from_json_file(CIRCUITS_DIR / "lab4_zad2_dff_sr.json")
        board = Board.from_circuit(circuit)
        report = run_testbench(board, circuit)
        self.assertTrue(report.passed, report.summary_text())

    def test_zad3_motor_nor_interlock(self) -> None:
        circuit = CircuitSpec.from_json_file(CIRCUITS_DIR / "lab4_zad3_motor_nor.json")
        board = Board.from_circuit(circuit)
        report = run_testbench(board, circuit)
        self.assertTrue(report.passed, report.summary_text())

    def test_dff_edge_trigger_and_async_override(self) -> None:
        # Test zbocza C (0->1) przy S̄=1, R̄=1 oraz priorytetu R̄=0
        circuit = CircuitSpec.from_dict(
            {
                "title": "DFF Edge test",
                "inputs": {"d": "Z1", "c": "Z2", "rb": "Z3"},
                "outputs": {"Q": "FF1.Q", "Qb": "FF1.Q_bar"},
                "panels": [
                    {"panel_type": "35", "id": "35"},
                    {"panel_type": "38", "id": "38#1"},
                ],
                "nets": [
                    {"name": "d", "from": "Z1.Z", "to": ["FF1.D"]},
                    {"name": "c", "from": "Z2.Z", "to": ["FF1.C"]},
                    {"name": "rb", "from": "Z3.Z", "to": ["FF1.R_bar"]},
                ],
            }
        )
        board = Board.from_circuit(circuit)
        sim = LogicSimulator(board, circuit)
        sim.step({"d": 1, "c": 0, "rb": 1})
        self.assertEqual(sim.read_outputs(sim.last_pin_values)["Q"], 0)
        sim.step({"c": 1})  # Zbocze 0->1 zatrzaskuje D=1
        self.assertEqual(sim.read_outputs(sim.last_pin_values)["Q"], 1)
        sim.step({"d": 0})  # Zmiana D przy C=1 bez zbocza nie zmienia Q
        self.assertEqual(sim.read_outputs(sim.last_pin_values)["Q"], 1)
        sim.step({"rb": 0})  # Asynchroniczny R̄=0 zeruje natychmiast
        self.assertEqual(sim.read_outputs(sim.last_pin_values)["Q"], 0)


if __name__ == "__main__":
    unittest.main()
