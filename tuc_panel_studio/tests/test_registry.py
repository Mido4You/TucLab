"""Testy rozszerzalności i rejestru wtyczek paneli."""

import unittest
from typing import Dict, List

from tuc_panel_studio.core.board import Board
from tuc_panel_studio.core.schema import ComponentInstance, LogicVal, PanelConfig, PinSpec
from tuc_panel_studio.panels import BasePanel, PanelRegistry, register_panel


class TestPanelRegistry(unittest.TestCase):
    def test_builtin_panels_registered(self) -> None:
        types = PanelRegistry.list_panel_types()
        for expected in ("35", "36B", "36D", "36W", "37", "38", "44C"):
            self.assertIn(expected, types)

    def test_custom_panel_plugin_extension(self) -> None:
        @register_panel("TEST_37")
        class DummyPanel37(BasePanel):
            HEADER_COLOR = "#3b4252"
            FOOTER_TITLE = "TEST JK"

            def build_components(self) -> List[ComponentInstance]:
                pin = PinSpec("Y", "out", [(50.0, 50.0)], led_pos=(40.0, 50.0), default_val=0)
                return [
                    ComponentInstance(
                        id=f"{self.id}.JK1",
                        kind="NOT",
                        panel_id=self.id,
                        pins={"A": PinSpec("A", "in", [(20.0, 50.0)], default_val=1), "Y": pin},
                        local_aliases=["JK1"],
                    )
                ]

            def render_body_svg(self, pin_values: Dict[str, LogicVal]) -> str:
                return f'<circle cx="{self.x+50}" cy="{self.y+50}" r="5" fill="#fff"/>'

        try:
            board = Board([PanelConfig(panel_type="TEST_37", id="37#1")])
            self.assertEqual(len(board.panels), 1)
            comp, pin = board.resolve_endpoint("JK1.Y")
            self.assertEqual(comp.id, "37#1.JK1")
            self.assertEqual(pin.sockets[0], (board.margin + 50.0, board.margin + 50.0))
            svg = board.panels[0].render_svg({})
            self.assertIn("TEST JK", svg)
        finally:
            PanelRegistry._registry.pop("TEST_37", None)


if __name__ == "__main__":
    unittest.main()
