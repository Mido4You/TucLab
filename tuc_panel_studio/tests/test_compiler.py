"""Testy kompilatora równań Boole'a (.eq) -> bramki NAND/NOR -> panele 35+36W -> symulacja."""

import unittest
from pathlib import Path

from tuc_panel_studio.core.board import Board
from tuc_panel_studio.core.placer import compile_eq_to_circuit
from tuc_panel_studio.core.simulator import run_testbench
from tuc_panel_studio.core.socket_router import route_circuit

CIRCUITS_DIR = Path(__file__).resolve().parent.parent / "circuits"


class TestEqCompiler(unittest.TestCase):
    def test_compile_zad1_nand_3in(self) -> None:
        src = (CIRCUITS_DIR / "lab4_zad1_equations.eq").read_text(encoding="utf-8")
        circuit = compile_eq_to_circuit(src, target="nand", allow_3_input=True, allow_nor=True)
        board = Board.from_circuit(circuit)
        wires = route_circuit(board, circuit)
        self.assertGreater(len(wires), 8)
        report = run_testbench(board, circuit)
        self.assertTrue(report.passed, report.summary_text())

    def test_compile_zad1_nand2_only(self) -> None:
        src = (CIRCUITS_DIR / "lab4_zad1_equations.eq").read_text(encoding="utf-8")
        circuit = compile_eq_to_circuit(src, target="nand", allow_3_input=False, allow_nor=False)
        board = Board.from_circuit(circuit)
        wires = route_circuit(board, circuit)
        self.assertGreater(len(wires), 10)
        for p in board.panels:
            for c in p.components:
                self.assertNotIn("3", c.kind)
                self.assertNotIn("NOR", c.kind)
        report = run_testbench(board, circuit)
        self.assertTrue(report.passed, report.summary_text())

    def test_compile_zad1_gates_and_or(self) -> None:
        src = (CIRCUITS_DIR / "lab4_zad1_equations.eq").read_text(encoding="utf-8")
        circuit = compile_eq_to_circuit(src, target="gates", allow_3_input=True, allow_nor=True)
        board = Board.from_circuit(circuit)
        route_circuit(board, circuit)
        report = run_testbench(board, circuit)
        self.assertTrue(report.passed, report.summary_text())


if __name__ == "__main__":
    unittest.main()
