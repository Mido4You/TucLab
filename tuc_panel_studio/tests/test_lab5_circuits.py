"""Testy wszystkich 7 układów synchronicznych z Ćwiczenia 5."""

import unittest
from pathlib import Path

from tuc_panel_studio.core.board import Board
from tuc_panel_studio.core.schema import CircuitSpec
from tuc_panel_studio.core.simulator import run_testbench
from tuc_panel_studio.core.socket_router import route_circuit

CIRCUITS_DIR = Path(__file__).resolve().parent.parent / "circuits"


class TestLab5Circuits(unittest.TestCase):
    LAB5_FILES = [
        "lab5_zad1_parzystosc.json",
        "lab5_zad1_d_bramki.json",
        "lab5_zad2_nieparzysta_msb.json",
        "lab5_zad2_d_bramki.json",
        "lab5_zad3_nieparzysta_lsb.json",
        "lab5_zad3_d_bramki.json",
        "lab5_zad4_dzielnik_50.json",
        "lab5_zad4_d_bramki.json",
        "lab5_zad5_dzielnik_min.json",
        "lab5_zad5_d_bramki.json",
        "lab5_zad6_dzielnik_max.json",
        "lab5_zad6_d_bramki.json",
        "lab5_zad7_mnozenie_2.json",
        "lab5_zad7_d_bramki.json",
    ]

    def test_all_lab5_circuits_route_and_pass(self) -> None:
        for fname in self.LAB5_FILES:
            with self.subTest(circuit=fname):
                circuit = CircuitSpec.from_json_file(CIRCUITS_DIR / fname)
                board = Board.from_circuit(circuit)
                wires = route_circuit(board, circuit)
                self.assertGreater(len(wires), 0)
                report = run_testbench(board, circuit)
                self.assertTrue(report.passed, report.summary_text())


if __name__ == "__main__":
    unittest.main()
