"""Testy alokatora gniazd, daisy-chainingu oraz walidacji zwarć."""

import unittest

from tuc_panel_studio.core.board import Board
from tuc_panel_studio.core.schema import CircuitSpec, NetSpec, PanelConfig
from tuc_panel_studio.core.socket_router import (
    ShortCircuitError,
    SocketCapacityError,
    route_circuit,
)


class TestSocketRouter(unittest.TestCase):
    def _sample_board(self) -> Board:
        return Board(
            [
                PanelConfig(panel_type="35", id="35"),
                PanelConfig(
                    panel_type="36W",
                    id="36W#1",
                    slots=[
                        {"slot": 1, "id": "G1", "gate": "NAND2"},
                        {"slot": 2, "id": "G2", "gate": "NAND2"},
                        {"slot": 3, "id": "G3", "gate": "NAND2"},
                        {"slot": 4, "id": "G4", "gate": "NAND2"},
                    ],
                ),
            ]
        )

    def test_daisy_chain_for_high_fanout(self) -> None:
        board = self._sample_board()
        # Z1.Z ma tylko 2 gniazda, a zasila 4 wejścia -> musi użyć daisy-chainu!
        circuit = CircuitSpec(
            title="Fanout 4 test",
            panels=[p.config for p in board.panels],
            nets=[NetSpec(name="x1", driver="Z1.Z", sinks=["G1.A", "G2.A", "G3.A", "G4.A"])],
        )
        wires = route_circuit(board, circuit)
        self.assertEqual(len(wires), 4)
        # Żadne gniazdo (pin, sock_idx) nie może zostać użyte dwukrotnie
        used = [(w.from_pin, w.from_socket_idx) for w in wires] + [
            (w.to_pin, w.to_socket_idx) for w in wires
        ]
        self.assertEqual(len(used), len(set(used)))

    def test_detects_short_circuit_bus_contention(self) -> None:
        board = self._sample_board()
        circuit = CircuitSpec(
            title="Short circuit test",
            panels=[p.config for p in board.panels],
            nets=[
                NetSpec(name="n1", driver="Z1.Z", sinks=["G1.A"]),
                NetSpec(name="n2", driver="Z2.Z", sinks=["G1.A"]),
            ],
        )
        with self.assertRaises(ShortCircuitError):
            route_circuit(board, circuit)

    def test_detects_socket_capacity_overflow(self) -> None:
        board = Board(
            [
                PanelConfig(panel_type="35", id="35"),
                PanelConfig(
                    panel_type="36W",
                    id="36W#1",
                    slots=[
                        {"slot": 1, "id": "G1", "gate": "NAND2"},
                        {"slot": 2, "id": "G2", "gate": "NAND2"},
                        {"slot": 3, "id": "G3", "gate": "NAND2"},
                        {"slot": 4, "id": "G4", "gate": "NAND2"},
                    ],
                ),
                PanelConfig(panel_type="38", id="38#1"),
            ]
        )
        # Zbyt wiele gałęzi w sytuacji wyczerpania gniazd: test na pinie CLOCK (2 gniazda) + pojedynczym wejściu?
        # Każdy normalny pin ma 2 gniazda (stopień <= 2 w łańcuchu ma zawsze pojemność, chyba że końcówek brak;
        # sprawdzamy brak błędu dla 4 i wywołujemy błąd dla duplikatu na jednym wejściu albo braku gniazd).
        # Wymuśmy przepełnienie: wyczerpiemy wszystkie 2 gniazda na G1.B? Duplikat na sinku wywoła ShortCircuitError,
        # natomiast łańcuch 2-gniazdowy dla 1 pinu nigdy nie zabraknie, dopóki liczba odbiorników nie jest pusta;
        # zasymulujmy ręcznie pin z 1 gniazdem próbujący obsłużyć 2 odbiorniki w układzie z 1-gniazdowymi sinkami:
        board.resolve_endpoint("G1.Y")[1].sockets.pop()
        board.resolve_endpoint("G2.A")[1].sockets.pop()
        board.resolve_endpoint("G3.A")[1].sockets.pop()
        circuit = CircuitSpec(
            title="Capacity overflow",
            panels=[p.config for p in board.panels],
            nets=[NetSpec(name="ovf", driver="G1.Y", sinks=["G2.A", "G3.A"])],
        )
        with self.assertRaises(SocketCapacityError):
            route_circuit(board, circuit)


if __name__ == "__main__":
    unittest.main()
