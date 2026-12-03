"""Pakiet wtyczek paneli TUC. Importuje i rejestruje dostępne panele."""

from .base import BasePanel
from .registry import PanelRegistry, register_panel

# Auto-rejestracja wbudowanych paneli:
from . import panel_35 as _panel_35  # noqa: F401
from . import panel_36b as _panel_36b  # noqa: F401
from . import panel_36d as _panel_36d  # noqa: F401
from . import panel_36w as _panel_36w  # noqa: F401
from . import panel_37 as _panel_37  # noqa: F401
from . import panel_38 as _panel_38  # noqa: F401
from . import panel_44c as _panel_44c  # noqa: F401
from . import panel_47a as _panel_47a  # noqa: F401
from . import panel_47b as _panel_47b  # noqa: F401

__all__ = ["BasePanel", "PanelRegistry", "register_panel"]
