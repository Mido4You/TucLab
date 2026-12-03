import os

def svg_header(w, h):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="{h}" style="background:#ffffff; font-family: 'Segoe UI', -apple-system, Arial, sans-serif;">
<defs>
  <style>
    .wire {{ stroke: #2b2d42; stroke-width: 2; fill: none; stroke-linecap: round; stroke-linejoin: round; }}
    .wire-thin {{ stroke: #4a5568; stroke-width: 1.5; fill: none; }}
    .rail-vcc {{ stroke: #e63946; stroke-width: 2.5; fill: none; }}
    .rail-gnd {{ stroke: #1d3557; stroke-width: 2.5; fill: none; }}
    .rail-sig {{ stroke: #2a9d8f; stroke-width: 2; fill: none; }}
    .rail-sig-inv {{ stroke: #e76f51; stroke-width: 2; fill: none; }}
    .bus {{ stroke: #8d99ae; stroke-width: 1.5; stroke-dasharray: 4,4; fill: none; }}
    .chip {{ stroke: #1d3557; stroke-width: 2.5; fill: #f8fafc; rx: 8; ry: 8; }}
    .chip-hdr {{ fill: #1d3557; font-size: 15px; font-weight: bold; text-anchor: middle; }}
    .chip-sub {{ fill: #64748b; font-size: 11px; text-anchor: middle; }}
    .pin-label {{ font-size: 11px; font-weight: 600; fill: #334155; }}
    .pin-label-r {{ font-size: 11px; font-weight: 600; fill: #334155; text-anchor: end; }}
    .gate {{ stroke: #1d3557; stroke-width: 2.2; fill: #f1faee; }}
    .bubble {{ stroke: #1d3557; stroke-width: 2; fill: #ffffff; }}
    .gate-label {{ font-size: 11px; font-weight: bold; fill: #1d3557; }}
    .title {{ font-size: 16px; font-weight: bold; fill: #1d3557; }}
    .subtitle {{ font-size: 12px; fill: #64748b; }}
    .dot {{ fill: #1d3557; }}
    .dot-vcc {{ fill: #e63946; }}
    .dot-gnd {{ fill: #1d3557; }}
    .dot-sig {{ fill: #2a9d8f; }}
    .out-label {{ font-size: 14px; font-weight: bold; fill: #e63946; }}
    .tag {{ font-size: 11px; font-weight: bold; fill: white; }}
  </style>
</defs>
'''

# ==================== SCHEMAT 1 ====================
# MUX 16:1 jako komparator 2-bitowy
# Adresy: S3=A1, S2=A0, S1=B1, S0=B0
# D0, D5, D10, D15 -> GND (0)
# Pozostałe Di -> VCC (1)
def gen_svg_zad1():
    w, h = 840, 580
    svg = svg_header(w, h)
    svg += '<text x="25" y="32" class="title">Zadanie 1: Komparator dwóch liczb 2-bitowych (A == B &rarr; Y=0, A &ne; B &rarr; Y=1)</text>\n'
    svg += '<text x="25" y="52" class="subtitle">Realizacja na multiplekserze 16-bitowym (MUX 16:1). Adresy: S3=A1, S2=A0, S1=B1, S0=B0</text>\n'

    # Vertical power rails on the left:
    # VCC at x=100 (red), GND at x=140 (dark blue)
    svg += '<line x1="90" y1="80" x2="90" y2="480" class="rail-vcc"/>\n'
    svg += '<rect x="70" y="65" width="40" height="18" rx="3" fill="#e63946"/>\n'
    svg += '<text x="90" y="78" class="tag" text-anchor="middle">1 (Vcc)</text>\n'

    svg += '<line x1="140" y1="80" x2="140" y2="480" class="rail-gnd"/>\n'
    svg += '<rect x="120" y="65" width="40" height="18" rx="3" fill="#1d3557"/>\n'
    svg += '<text x="140" y="78" class="tag" text-anchor="middle">0 (GND)</text>\n'

    # MUX chip box at x=260, y=80, w=220, h=450
    cx, cy, cw, ch = 260, 80, 220, 450
    svg += f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" class="chip"/>\n'
    svg += f'<text x="{cx+cw//2}" y="{cy+28}" class="chip-hdr">MUX 16:1</text>\n'
    svg += f'<text x="{cx+cw//2}" y="{cy+44}" class="chip-sub">(Multiplekser 16-bitowy)</text>\n'

    # 16 Data Inputs D0..D15 on left side of MUX:
    y_start = cy + 70
    dy = 21
    zeros = [0, 5, 10, 15]

    for i in range(16):
        py = y_start + i * dy
        # pin stub
        svg += f'<line x1="{cx-15}" y1="{py}" x2="{cx}" y2="{py}" class="wire-thin"/>\n'
        svg += f'<text x="{cx+8}" y="{py+4}" class="pin-label">D{i}</text>\n'

        if i in zeros:
            # connect to GND rail (x=140)
            svg += f'<line x1="140" y1="{py}" x2="{cx-15}" y2="{py}" class="wire"/>\n'
            svg += f'<circle cx="140" cy="{py}" r="3" class="dot-gnd"/>\n'
        else:
            # connect to VCC rail (x=90)
            # small bridge over GND rail if needed, or straight
            svg += f'<line x1="90" y1="{py}" x2="{cx-15}" y2="{py}" class="wire"/>\n'
            svg += f'<circle cx="90" cy="{py}" r="3" class="dot-vcc"/>\n'

    # Address inputs S3, S2, S1, S0 on bottom or side
    # Let's place them on the bottom of the chip:
    addr_pins = [("S3", "A1", 300), ("S2", "A0", 340), ("S1", "B1", 380), ("S0", "B0", 420)]
    for pin, sig, px in addr_pins:
        svg += f'<line x1="{px}" y1="{cy+ch}" x2="{px}" y2="{cy+ch+40}" class="wire"/>\n'
        svg += f'<text x="{px}" y="{cy+ch-8}" class="pin-label" text-anchor="middle">{pin}</text>\n'
        svg += f'<circle cx="{px}" cy="{cy+ch+40}" r="3.5" class="dot"/>\n'
        svg += f'<text x="{px}" y="{cy+ch+56}" class="out-label" text-anchor="middle" style="fill:#1d3557; font-size:13px;">{sig}</text>\n'

    # Strobe / Enable on left bottom: ~E tied to GND
    ey = cy + ch - 25
    svg += f'<line x1="{cx-25}" y1="{ey}" x2="{cx}" y2="{ey}" class="wire-thin"/>\n'
    svg += f'<circle cx="{cx-5}" cy="{ey}" r="3" class="bubble"/>\n'
    svg += f'<text x="{cx+8}" y="{ey+4}" class="pin-label">E (strob)</text>\n'
    svg += f'<line x1="140" y1="{ey}" x2="{cx-25}" y2="{ey}" class="wire"/>\n'
    svg += f'<circle cx="140" cy="{ey}" r="3" class="dot-gnd"/>\n'

    # Output Y on right side at middle
    out_y = cy + ch // 2
    svg += f'<line x1="{cx+cw}" y1="{out_y}" x2="{cx+cw+90}" y2="{out_y}" class="wire" style="stroke-width:2.5; stroke:#e63946;"/>\n'
    svg += f'<text x="{cx+cw-8}" y="{out_y+4}" class="pin-label-r">Y</text>\n'
    svg += f'<circle cx="{cx+cw+90}" cy="{out_y}" r="4" class="dot" style="fill:#e63946;"/>\n'
    svg += f'<text x="{cx+cw+105}" y="{out_y+5}" class="out-label">Y = (A &ne; B)</text>\n'

    # Info card on right side
    svg += f'<rect x="580" y="110" width="235" height="180" rx="6" fill="#f1f5f9" stroke="#cbd5e1"/>\n'
    svg += f'<text x="595" y="135" style="font-size:12px; font-weight:bold; fill:#1d3557;">Logika działania układu:</text>\n'
    svg += f'<text x="595" y="158" style="font-size:11px; fill:#334155;">&bull; Liczby równe: A1A0 = B1B0</text>\n'
    svg += f'<text x="595" y="178" style="font-size:11px; fill:#334155;">  Kombinacje: 0, 5, 10, 15</text>\n'
    svg += f'<text x="595" y="198" style="font-size:11px; fill:#e63946; font-weight:600;">  &rarr; D0, D5, D10, D15 = 0 (GND)</text>\n'
    svg += f'<text x="595" y="224" style="font-size:11px; fill:#334155;">&bull; Liczby różne: A1A0 &ne; B1B0</text>\n'
    svg += f'<text x="595" y="244" style="font-size:11px; fill:#334155;">  Pozostałe 12 mintermów</text>\n'
    svg += f'<text x="595" y="264" style="font-size:11px; fill:#1b4332; font-weight:600;">  &rarr; D_i = 1 (Vcc)</text>\n'

    svg += '</svg>'
    return svg

# ==================== SCHEMAT 2 ====================
# DMUX 16-bitowy dla układu wielowyjściowego Z1, Z2, Z3, Z4
# Adresy: S3=x1, S2=x2, S1=x3, S0=x4
# Wyjścia aktywne w stanie niskim (standard 74154) + 4 bramki NAND
# lub wyjścia aktywne w stanie wysokim + 4 bramki OR
def gen_svg_zad2():
    w, h = 920, 680
    svg = svg_header(w, h)
    svg += '<text x="25" y="32" class="title">Zadanie 2: Układ wielowyjściowy (Z1, Z2, Z3, Z4) na demultiplekserze 16-bitowym</text>\n'
    svg += '<text x="25" y="52" class="subtitle">DMUX 1:16 (dekoder 4:16) z wyjściami aktywnymi w stanie niskim (~Yi) i bramkami NAND (standard MSI 74154)</text>\n'

    # DMUX Chip at x=140, y=80, w=190, h=540
    cx, cy, cw, ch = 140, 80, 190, 540
    svg += f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" class="chip"/>\n'
    svg += f'<text x="{cx+cw//2}" y="{cy+26}" class="chip-hdr">DMUX 1:16</text>\n'
    svg += f'<text x="{cx+cw//2}" y="{cy+42}" class="chip-sub">(Demultiplekser 16-bitowy)</text>\n'

    # Address inputs on left side of DMUX:
    addrs = [("S3", "x1", cy+100), ("S2", "x2", cy+140), ("S1", "x3", cy+180), ("S0", "x4", cy+220)]
    for pin, sig, py in addrs:
        svg += f'<line x1="50" y1="{py}" x2="{cx}" y2="{py}" class="wire"/>\n'
        svg += f'<circle cx="50" cy="{py}" r="3" class="dot"/>\n'
        svg += f'<text x="20" y="{py+4}" class="pin-label" style="font-size:13px; font-weight:bold;">{sig}</text>\n'
        svg += f'<text x="{cx+8}" y="{py+4}" class="pin-label">{pin}</text>\n'

    # Data/Strobe input E on left:
    ey = cy + 280
    svg += f'<line x1="50" y1="{ey}" x2="{cx}" y2="{ey}" class="wire"/>\n'
    svg += f'<circle cx="50" cy="{ey}" r="3" class="dot"/>\n'
    svg += f'<text x="25" y="{ey+4}" class="pin-label" style="font-size:12px;">E=0</text>\n'
    svg += f'<text x="{cx+8}" y="{ey+4}" class="pin-label">E (strob)</text>\n'

    # 16 outputs on right of DMUX (y=cy+70 .. cy+70+15*28)
    # y_out goes from 150 to 570
    y_start = cy + 70
    dy = 28
    out_y = {}
    for i in range(16):
        py = y_start + i * dy
        out_y[i] = py
        # inverted output bubble
        svg += f'<line x1="{cx+cw}" y1="{py}" x2="{cx+cw+15}" y2="{py}" class="wire-thin"/>\n'
        svg += f'<circle cx="{cx+cw+15}" cy="{py}" r="3" class="bubble"/>\n'
        svg += f'<text x="{cx+cw-8}" y="{py+4}" class="pin-label-r">~Y{i}</text>\n'

    # 4 NAND gates on the right side:
    # Z1: NAND(~Y6, ~Y8, ~Y10, ~Y11, ~Y12) -> y_center = 170
    # Z2: NAND(~Y1, ~Y6, ~Y12, ~Y13, ~Y14, ~Y15) -> y_center = 300
    # Z3: NAND(~Y8, ~Y10, ~Y11, ~Y12, ~Y14) -> y_center = 430
    # Z4: NAND(~Y2, ~Y6, ~Y7, ~Y13) -> y_center = 550
    gate_x = 720
    gates_info = [
        ("Z1", 170, [6, 8, 10, 11, 12], "#1d3557"),
        ("Z2", 295, [1, 6, 12, 13, 14, 15], "#2a9d8f"),
        ("Z3", 425, [8, 10, 11, 12, 14], "#e76f51"),
        ("Z4", 550, [2, 6, 7, 13], "#9b5de5")
    ]

    # Draw vertical distribution bus lines at x = 380, 410, 440, ...
    # We route lines from each output Yi to a vertical bus trunk, then to the gate
    # Even simpler: draw horizontal lines from Yi up to x=400+i*15, then branch to gates
    bus_x_base = 380

    for name, gy, mins, color in gates_info:
        # draw NAND gate symbol at (gate_x, gy)
        # inputs span gy-20 to gy+20
        # NAND body
        n_in = len(mins)
        gw, gh = 45, 50
        gx, top_y = gate_x, gy - gh//2
        svg += f'''
        <g>
          <path d="M {gx} {top_y} h 22 a 25 25 0 0 1 0 50 h -22 z" class="gate"/>
          <circle cx="{gx+49}" cy="{gy}" r="3.5" class="bubble"/>
          <text x="{gx+12}" y="{gy+4}" class="gate-label">NAND</text>
          <line x1="{gx+53}" y1="{gy}" x2="{gx+85}" y2="{gy}" class="wire" style="stroke:{color}; stroke-width:2.5;"/>
          <circle cx="{gx+85}" cy="{gy}" r="3.5" style="fill:{color};"/>
          <text x="{gx+95}" y="{gy+5}" class="out-label" style="fill:{color}; font-size:15px;">{name}</text>
        </g>'''

    # Connect outputs to gates:
    # Trace tracks: for each gate, draw polyline from each required minterm
    # To keep SVG readable, let's draw trunk lines for each output that is used
    used_mins = sorted(list(set([6, 8, 10, 11, 12, 1, 13, 14, 15, 2, 7])))
    trunk_x = {}
    for idx, m in enumerate(used_mins):
        trunk_x[m] = bus_x_base + idx * 24

    for m in used_mins:
        tx = trunk_x[m]
        my = out_y[m]
        # horizontal stub from DMUX output to trunk
        svg += f'<line x1="{cx+cw+18}" y1="{my}" x2="{tx}" y2="{my}" class="wire-thin"/>\n'
        svg += f'<circle cx="{tx}" cy="{my}" r="2.5" class="dot"/>\n'

    # Now from trunk to each gate:
    for name, gy, mins, color in gates_info:
        for idx, m in enumerate(mins):
            tx = trunk_x[m]
            # input pin y on gate
            in_py = gy - 18 + idx * (36 / max(1, len(mins)-1))
            # line from trunk to gate input
            svg += f'<polyline points="{tx},{out_y[m]} {tx},{in_py} {gate_x},{in_py}" class="wire-thin" style="stroke:{color}; stroke-width:1.3;"/>\n'
            svg += f'<circle cx="{tx}" cy="{in_py}" r="2" style="fill:{color};"/>\n'

    # Summary box on top right
    svg += f'<rect x="680" y="70" width="220" height="60" rx="5" fill="#f8fafc" stroke="#cbd5e1"/>\n'
    svg += f'<text x="690" y="88" style="font-size:10.5px; font-weight:bold; fill:#1d3557;">Równania mintermów:</text>\n'
    svg += f'<text x="690" y="104" style="font-size:9.5px; fill:#334155;">Z1 = &Sigma;m(6, 8, 10, 11, 12)</text>\n'
    svg += f'<text x="690" y="118" style="font-size:9.5px; fill:#334155;">Z2 = &Sigma;m(1, 6, 12, 13, 14, 15)</text>\n'

    svg += '</svg>'
    return svg

# ==================== SCHEMAT 3 ====================
# MUX 16:1 dla funkcji 5-zmiennej Z(x1, x2, x3, x4, x5)
# Adresy: S3=x1, S2=x2, S1=x3, S0=x4
# Wejścia danych:
# D0, D1, D4, D7, D8, D9, D12, D13, D14, D15 -> GND (0)
# D5, D10, D11 -> VCC (1)
# D2, D3 -> x5
# D6 -> ~x5
def gen_svg_zad3():
    w, h = 880, 620
    svg = svg_header(w, h)
    svg += '<text x="25" y="32" class="title">Zadanie 3: Realizacja funkcji 5 zmiennych Z(x1, x2, x3, x4, x5) na MUX 16:1</text>\n'
    svg += '<text x="25" y="52" class="subtitle">Adresy: S3=x1, S2=x2, S1=x3, S0=x4 | Wejścia danych sterowane zmienną x5: Di &isin; {0, 1, x5, ~x5}</text>\n'

    # 4 vertical source rails on the left:
    # x5 at x=70 (teal), ~x5 at x=110 (coral), VCC at x=150 (red), GND at x=190 (navy)
    rails = [
        (70, "x5", "rail-sig", "dot-sig", "#2a9d8f"),
        (110, "~x5", "rail-sig-inv", "dot-sig", "#e76f51"),
        (150, "1 (Vcc)", "rail-vcc", "dot-vcc", "#e63946"),
        (190, "0 (GND)", "rail-gnd", "dot-gnd", "#1d3557")
    ]
    for rx, rlabel, rcls, dcls, rcolor in rails:
        svg += f'<line x1="{rx}" y1="80" x2="{rx}" y2="520" class="{rcls}"/>\n'
        svg += f'<rect x="{rx-20}" y="65" width="40" height="18" rx="3" fill="{rcolor}"/>\n'
        svg += f'<text x="{rx}" y="78" class="tag" text-anchor="middle">{rlabel}</text>\n'

    # MUX Chip at x=310, y=80, w=220, h=480
    cx, cy, cw, ch = 310, 80, 220, 480
    svg += f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" class="chip"/>\n'
    svg += f'<text x="{cx+cw//2}" y="{cy+28}" class="chip-hdr">MUX 16:1</text>\n'
    svg += f'<text x="{cx+cw//2}" y="{cy+44}" class="chip-sub">(Multiplekser 16-bitowy)</text>\n'

    # Mapping of Di:
    # 0 -> GND (rx=190)
    # 1 -> VCC (rx=150)
    # x5 -> rx=70
    # ~x5 -> rx=110
    di_map = {
        0: (190, "0", "#1d3557"),
        1: (190, "0", "#1d3557"),
        2: (70, "x5", "#2a9d8f"),
        3: (70, "x5", "#2a9d8f"),
        4: (190, "0", "#1d3557"),
        5: (150, "1", "#e63946"),
        6: (110, "~x5", "#e76f51"),
        7: (190, "0", "#1d3557"),
        8: (190, "0", "#1d3557"),
        9: (190, "0", "#1d3557"),
        10: (150, "1", "#e63946"),
        11: (150, "1", "#e63946"),
        12: (190, "0", "#1d3557"),
        13: (190, "0", "#1d3557"),
        14: (190, "0", "#1d3557"),
        15: (190, "0", "#1d3557")
    }

    y_start = cy + 70
    dy = 22
    for i in range(16):
        py = y_start + i * dy
        rx, val, col = di_map[i]
        # pin stub
        svg += f'<line x1="{cx-15}" y1="{py}" x2="{cx}" y2="{py}" class="wire-thin"/>\n'
        svg += f'<text x="{cx+8}" y="{py+4}" class="pin-label">D{i}</text>\n'

        # wire from rail to pin
        svg += f'<line x1="{rx}" y1="{py}" x2="{cx-15}" y2="{py}" class="wire" style="stroke:{col}; stroke-width:1.6;"/>\n'
        svg += f'<circle cx="{rx}" cy="{py}" r="3" style="fill:{col};"/>\n'
        # label near pin
        svg += f'<text x="{cx-22}" y="{py-2}" style="font-size:9px; fill:{col}; font-weight:bold; text-anchor:end;">{val}</text>\n'

    # Address inputs on bottom:
    addr_pins = [("S3", "x1", 350), ("S2", "x2", 390), ("S1", "x3", 430), ("S0", "x4", 470)]
    for pin, sig, px in addr_pins:
        svg += f'<line x1="{px}" y1="{cy+ch}" x2="{px}" y2="{cy+ch+40}" class="wire"/>\n'
        svg += f'<text x="{px}" y="{cy+ch-8}" class="pin-label" text-anchor="middle">{pin}</text>\n'
        svg += f'<circle cx="{px}" cy="{cy+ch+40}" r="3.5" class="dot"/>\n'
        svg += f'<text x="{px}" y="{cy+ch+56}" class="out-label" text-anchor="middle" style="fill:#1d3557; font-size:13px;">{sig}</text>\n'

    # Strobe / Enable ~E tied to GND
    ey = cy + ch - 22
    svg += f'<line x1="{cx-25}" y1="{ey}" x2="{cx}" y2="{ey}" class="wire-thin"/>\n'
    svg += f'<circle cx="{cx-5}" cy="{ey}" r="3" class="bubble"/>\n'
    svg += f'<text x="{cx+8}" y="{ey+4}" class="pin-label">E (strob)</text>\n'
    svg += f'<line x1="190" y1="{ey}" x2="{cx-25}" y2="{ey}" class="wire"/>\n'
    svg += f'<circle cx="190" cy="{ey}" r="3" class="dot-gnd"/>\n'

    # Output Y on right side:
    out_y = cy + ch // 2
    svg += f'<line x1="{cx+cw}" y1="{out_y}" x2="{cx+cw+100}" y2="{out_y}" class="wire" style="stroke-width:2.8; stroke:#e63946;"/>\n'
    svg += f'<text x="{cx+cw-8}" y="{out_y+4}" class="pin-label-r">Y</text>\n'
    svg += f'<circle cx="{cx+cw+100}" cy="{out_y}" r="4" class="dot" style="fill:#e63946;"/>\n'
    svg += f'<text x="{cx+cw+115}" y="{out_y+5}" class="out-label" style="font-size:16px;">Z (Wyjście)</text>\n'

    # Table breakdown box on the right:
    svg += f'<rect x="630" y="100" width="225" height="340" rx="6" fill="#f8fafc" stroke="#cbd5e1"/>\n'
    svg += f'<text x="645" y="125" style="font-size:12px; font-weight:bold; fill:#1d3557;">Tabela pobudzeń wejść Di:</text>\n'
    svg += f'<text x="645" y="148" style="font-size:11px; fill:#334155;">&bull; D2 = x5,  D3 = x5</text>\n'
    svg += f'<text x="645" y="168" style="font-size:11px; fill:#334155;">&bull; D5 = 1,  D10 = 1,  D11 = 1</text>\n'
    svg += f'<text x="645" y="188" style="font-size:11px; fill:#334155;">&bull; D6 = ~x5</text>\n'
    svg += f'<text x="645" y="208" style="font-size:11px; fill:#334155;">&bull; Pozostałe 10 wejść Di = 0</text>\n'
    svg += f'<line x1="645" y1="225" x2="840" y2="225" stroke="#cbd5e1"/>\n'
    svg += f'<text x="645" y="248" style="font-size:11px; font-weight:bold; fill:#1d3557;">Zalety rozwiązania:</text>\n'
    svg += f'<text x="645" y="270" style="font-size:10.5px; fill:#475569;">1. Dokładnie 1 scalak MUX.</text>\n'
    svg += f'<text x="645" y="290" style="font-size:10.5px; fill:#475569;">2. Zero dodatkowych bramek!</text>\n'
    svg += f'<text x="645" y="310" style="font-size:10.5px; fill:#475569;">3. ~x5 pobrane bezpośrednio</text>\n'
    svg += f'<text x="645" y="328" style="font-size:10.5px; fill:#475569;">   z zadajnika wejściowego.</text>\n'

    svg += '</svg>'
    return svg

files = {
    'lab11/schematy/zad1.svg': gen_svg_zad1(),
    'lab11/schematy/zad2.svg': gen_svg_zad2(),
    'lab11/schematy/zad3.svg': gen_svg_zad3()
}

for path, content in files.items():
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f'Wrote {path}')
