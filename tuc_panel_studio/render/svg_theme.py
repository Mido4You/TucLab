"""Definicje motywów SVG, gradientów LED i stylów wspólnych dla stołu TUC."""

SVG_DEFS = """<defs>
  <radialGradient id="screwGrad" cx="35%" cy="35%" r="65%">
    <stop offset="0%" stop-color="#f5f5f4"/>
    <stop offset="55%" stop-color="#a8a29e"/>
    <stop offset="100%" stop-color="#57534e"/>
  </radialGradient>
  <radialGradient id="ledRedGlow" cx="50%" cy="50%" r="50%">
    <stop offset="0%" stop-color="#ef4444" stop-opacity="0.95"/>
    <stop offset="55%" stop-color="#ef4444" stop-opacity="0.35"/>
    <stop offset="100%" stop-color="#ef4444" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="ledGreenGlow" cx="50%" cy="50%" r="50%">
    <stop offset="0%" stop-color="#22c55e" stop-opacity="0.95"/>
    <stop offset="55%" stop-color="#22c55e" stop-opacity="0.35"/>
    <stop offset="100%" stop-color="#22c55e" stop-opacity="0"/>
  </radialGradient>
</defs>"""

COLOR_NAMES_PL = {
    "#d94e3b": "czerwony",
    "#c0392b": "czerwony (+5V)",
    "#b91c1c": "ciemnoczerwony (+5V)",
    "#2e86de": "niebieski",
    "#2980b9": "niebieski",
    "#e07a24": "pomarańczowy",
    "#16a085": "turkusowy",
    "#8e44ad": "fioletowy",
    "#27ae60": "zielony",
    "#d4ac0d": "żółty",
    "#7f8c8d": "szary (0V / masa)",
    "#f1f5f9": "biały",
    "#e84393": "magentowy",
}


def describe_wire_color(hex_color: str) -> str:
    return COLOR_NAMES_PL.get(hex_color.lower(), hex_color)
