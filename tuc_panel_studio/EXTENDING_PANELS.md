# Jak dodać nowy typ panelu do TUC Panel Studio

Architektura katalogu `tuc_panel_studio/panels/` została zaprojektowana jako system wtyczek. Dodanie nowego panelu (np. **Panelu 37 — Przerzutniki JK-MS**, panelu multiplekserów z Ćw. 11/12 lub stałego panelu bramek `36`) nie wymaga modyfikowania routera przewodów, symulatora ani renderera interaktywnego HTML.

## Kroki utworzenia nowego panelu

1. Utwórz nowy plik w `tuc_panel_studio/panels/`, np. `panel_37.py`.
2. Utwórz klasę dziedziczącą po `BasePanel` i udekoruj ją `@register_panel("37")`.
3. Zaimplementuj dwie metody:
   * `build_components()` — zwraca listę `ComponentInstance` z **lokalnymi** współrzędnymi gniazd bananowych (`(x, y)` wewnątrz prostokąta `220 × 360`) oraz diod LED. `BasePanel` automatycznie przelicza je na współrzędne globalne stołu.
   * `render_body_svg(pin_values)` — rysuje wnętrze panelu korzystając z gotowych pomocników w `BasePanel`: `render_power_rail()`, `render_pin_track()`, `render_gate_symbol()`, `render_socket()`, `render_led()`, `render_overline_text()`.
4. Jeśli nowy panel zawiera nowy typ układu (np. przerzutnik `JK`), dodaj jego obsługę w `core/simulator.py` (oraz w symulatorze JS w `render/html_interactive.py`).
5. Zaimportuj nowy moduł w `tuc_panel_studio/panels/__init__.py`.

## Szablon nowego panelu

```python
from typing import Dict, List
from ..core.schema import ComponentInstance, LogicVal, PinSpec
from .base import BasePanel
from .registry import register_panel


@register_panel("37")
class Panel37(BasePanel):
    PANEL_TYPE = "37"
    HEADER_COLOR = "#3b4252"
    FOOTER_TITLE = "PRZERZUTNIKI JK-MS"

    def build_components(self) -> List[ComponentInstance]:
        # Zdefiniuj piny V5, GND oraz elementy wewnętrzne w lokalnym układzie (0..220, 0..360)
        return [...]

    def render_body_svg(self, pin_values: Dict[str, LogicVal]) -> str:
        # Narysuj szyny, obudowy przerzutników oraz piny z aktualnymi stanami LED
        return "..."
```

Po zaimportowaniu modułu panel automatycznie pojawi się w `python3 -m tuc_panel_studio panels` i będzie dostępny w plikach `.json` pod `"panel_type": "37"`.
