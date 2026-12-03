"""Testy nowych paneli 47A/47B oraz wszystkich 12 układów arytmetycznych z Ćwiczenia 6."""

import unittest
from pathlib import Path

from tuc_panel_studio.core.board import Board
from tuc_panel_studio.core.schema import CircuitSpec
from tuc_panel_studio.core.simulator import LogicSimulator, eval_adder4, eval_comp4, run_testbench
from tuc_panel_studio.core.socket_router import route_circuit
from tuc_panel_studio.panels import PanelRegistry

CIRCUITS_DIR = Path(__file__).resolve().parent.parent / "circuits"


class TestLab6Circuits(unittest.TestCase):
    LAB6_FILES = [
        "lab6_zad1_sumator4.json",
        "lab6_zad2_komparator4.json",
        "lab6_zad3_full_adder.json",
        "lab6_zad4_full_subtractor.json",
        "lab6_zad5_comp1_lsb.json",
        "lab6_zad6_comp1_msb.json",
        "lab6_zad7_serial_adder.json",
        "lab6_zad8_serial_comp_lsb.json",
        "lab6_zad9_serial_comp_msb.json",
        "lab6_zad10a_sumator5_sm.json",
        "lab6_zad10b_sumator5_u1.json",
        "lab6_zad10c_sumator5_u2.json",
    ]

    def test_panels_47a_and_47b_registered(self) -> None:
        types = PanelRegistry.list_panel_types()
        self.assertIn("47A", types)
        self.assertIn("47B", types)

    def test_eval_adder4_logic_and_x(self) -> None:
        pins = {
            "ADD1.C0": 1,
            "ADD1.A0": 1, "ADD1.A1": 0, "ADD1.A2": 1, "ADD1.A3": 0,  # 5
            "ADD1.B0": 1, "ADD1.B1": 1, "ADD1.B2": 0, "ADD1.B3": 1,  # 11
        }
        # 5 + 11 + 1 = 17 = 1_0001
        self.assertEqual(
            eval_adder4(pins, "ADD1"),
            {"S0": 1, "S1": 0, "S2": 0, "S3": 0, "C4": 1},
        )
        # Propagacja X na A0
        pins_x = dict(pins)
        pins_x["ADD1.A0"] = "X"
        res_x = eval_adder4(pins_x, "ADD1")
        self.assertEqual(res_x["S0"], "X")
        # B0=1 i C0=1 jednoznacznie generują przeniesienie c1=1 mimo A0=X
        self.assertEqual(res_x["S1"], 0)
        self.assertEqual(res_x["C4"], 1)

    def test_eval_comp4_cascade_and_x(self) -> None:
        base = {
            "CMP1.A0": 1, "CMP1.A1": 0, "CMP1.A2": 1, "CMP1.A3": 0,
            "CMP1.B0": 1, "CMP1.B1": 0, "CMP1.B2": 1, "CMP1.B3": 0,
            "CMP1.I_GT": 0, "CMP1.I_EQ": 1, "CMP1.I_LT": 0,
        }
        self.assertEqual(eval_comp4(base, "CMP1"), {"O_GT": 0, "O_EQ": 1, "O_LT": 0})
        # Tryby kaskadowe 7485 przy A==B
        for igt, ieq, ilt, exp in [
            (1, 0, 0, (1, 0, 0)),
            (0, 0, 1, (0, 0, 1)),
            (0, 0, 0, (1, 0, 1)),
            (1, 0, 1, (0, 0, 0)),
            (1, 1, 1, (0, 1, 0)),
        ]:
            p = dict(base)
            p["CMP1.I_GT"], p["CMP1.I_EQ"], p["CMP1.I_LT"] = igt, ieq, ilt
            self.assertEqual(
                eval_comp4(p, "CMP1"),
                {"O_GT": exp[0], "O_EQ": exp[1], "O_LT": exp[2]},
            )
        # Rozstrzygnięcie na MSB przy niższym bicie X
        p_msb = dict(base)
        p_msb["CMP1.A3"] = 1
        p_msb["CMP1.A0"] = "X"
        self.assertEqual(eval_comp4(p_msb, "CMP1"), {"O_GT": 1, "O_EQ": 0, "O_LT": 0})
        # X na tym samym MSB daje X
        p_x = dict(base)
        p_x["CMP1.A3"] = "X"
        self.assertEqual(eval_comp4(p_x, "CMP1"), {"O_GT": "X", "O_EQ": "X", "O_LT": "X"})

    def test_all_lab6_circuits_route_and_pass(self) -> None:
        for fname in self.LAB6_FILES:
            with self.subTest(circuit=fname):
                circuit = CircuitSpec.from_json_file(CIRCUITS_DIR / fname)
                board = Board.from_circuit(circuit)
                wires = route_circuit(board, circuit)
                self.assertGreater(len(wires), 0)
                report = run_testbench(board, circuit)
                self.assertTrue(report.passed, report.summary_text())

    def test_zad10_exhaustive_arithmetic_sm_u1_u2(self) -> None:
        # Sprawdź wyczerpująco dla wybranych reprezentatywnych par (wszystkie kombinacje znaków i brzegów)
        # oraz losowej/pełnej siatki dla U2, U1, SM.
        c_sm = CircuitSpec.from_json_file(CIRCUITS_DIR / "lab6_zad10a_sumator5_sm.json")
        sim_sm = LogicSimulator(Board.from_circuit(c_sm), c_sm)

        c_u1 = CircuitSpec.from_json_file(CIRCUITS_DIR / "lab6_zad10b_sumator5_u1.json")
        sim_u1 = LogicSimulator(Board.from_circuit(c_u1), c_u1)

        c_u2 = CircuitSpec.from_json_file(CIRCUITS_DIR / "lab6_zad10c_sumator5_u2.json")
        sim_u2 = LogicSimulator(Board.from_circuit(c_u2), c_u2)

        def bits_dict(a: int, b: int) -> dict:
            return {
                "A4": (a >> 4) & 1, "A3": (a >> 3) & 1, "A2": (a >> 2) & 1, "A1": (a >> 1) & 1, "A0": a & 1,
                "B4": (b >> 4) & 1, "B3": (b >> 3) & 1, "B2": (b >> 2) & 1, "B1": (b >> 1) & 1, "B0": b & 1,
            }

        def out_val_bits(out: dict) -> int:
            return (int(out["S4"]) << 4) | (int(out["S3"]) << 3) | (int(out["S2"]) << 2) | (int(out["S1"]) << 1) | int(out["S0"])

        # Test pełny dla U2 (1024 pary)
        for a in range(32):
            for b in range(32):
                upd = bits_dict(a, b)
                res_u2 = sim_u2.read_outputs(sim_u2.step(upd).pin_values)
                sa = a - 32 if (a & 16) else a
                sb = b - 32 if (b & 16) else b
                ss = sa + sb
                exp_v = 1 if (ss < -16 or ss > 15) else 0
                self.assertEqual(res_u2["V"], exp_v)
                if exp_v == 0:
                    got_s = out_val_bits(res_u2)
                    got_signed = got_s - 32 if (got_s & 16) else got_s
                    self.assertEqual(got_signed, ss)

        # Test pełny dla SM i U1 (1024 pary)
        for a in range(32):
            for b in range(32):
                upd = bits_dict(a, b)
                # SM
                res_sm = sim_sm.read_outputs(sim_sm.step(upd).pin_values)
                sa_sm = -(a & 15) if (a & 16) else (a & 15)
                sb_sm = -(b & 15) if (b & 16) else (b & 15)
                ss_sm = sa_sm + sb_sm
                exp_v_sm = 1 if (ss_sm < -15 or ss_sm > 15) else 0
                self.assertEqual(res_sm["V"], exp_v_sm)
                if exp_v_sm == 0:
                    got = out_val_bits(res_sm)
                    got_sm = -(got & 15) if (got & 16) else (got & 15)
                    self.assertEqual(got_sm, ss_sm)

                # U1
                res_u1 = sim_u1.read_outputs(sim_u1.step(upd).pin_values)
                sa_u1 = -(15 - (a & 15)) if (a & 16) else (a & 15)
                sb_u1 = -(15 - (b & 15)) if (b & 16) else (b & 15)
                ss_u1 = sa_u1 + sb_u1
                exp_v_u1 = 1 if (ss_u1 < -15 or ss_u1 > 15) else 0
                self.assertEqual(res_u1["V"], exp_v_u1)
                if exp_v_u1 == 0:
                    got = out_val_bits(res_u1)
                    got_u1 = -(15 - (got & 15)) if (got & 16) else (got & 15)
                    self.assertEqual(got_u1, ss_u1)


if __name__ == "__main__":
    unittest.main()
