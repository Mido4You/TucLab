"""Rejestr typów paneli laboratoryjnych TUC — punkt rozszerzalności dla nowych paneli."""

from __future__ import annotations

from typing import Callable, Dict, List, Type, TYPE_CHECKING

if TYPE_CHECKING:
    from ..core.schema import PanelConfig
    from .base import BasePanel


class PanelRegistry:
    """Centralny rejestr klas paneli indeksowany po `panel_type`."""

    _registry: Dict[str, Type["BasePanel"]] = {}

    @classmethod
    def register(cls, panel_type: str, panel_cls: Type["BasePanel"]) -> None:
        cls._registry[panel_type] = panel_cls

    @classmethod
    def get_panel_class(cls, panel_type: str) -> Type["BasePanel"]:
        if panel_type not in cls._registry:
            known = ", ".join(sorted(cls._registry)) or "(brak)"
            raise KeyError(
                f"Nieznany typ panelu '{panel_type}'. Zarejestrowane panele: {known}"
            )
        return cls._registry[panel_type]

    @classmethod
    def create_panel(cls, config: "PanelConfig", x: float = 0.0, y: float = 0.0) -> "BasePanel":
        panel_cls = cls.get_panel_class(config.panel_type)
        return panel_cls(config=config, x=x, y=y)

    @classmethod
    def list_panel_types(cls) -> List[str]:
        return sorted(cls._registry.keys())


def register_panel(panel_type: str) -> Callable[[Type["BasePanel"]], Type["BasePanel"]]:
    """Dekorator rejestrujący nową klasę panelu w `PanelRegistry`."""

    def decorator(panel_cls: Type["BasePanel"]) -> Type["BasePanel"]:
        panel_cls.PANEL_TYPE = panel_type
        PanelRegistry.register(panel_type, panel_cls)
        return panel_cls

    return decorator
