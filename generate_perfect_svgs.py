import os
import subprocess

def svg_header(w, h):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="{h}" style="background:#ffffff; font-family: 'Segoe UI', -apple-system, Arial, sans-serif;">
<defs>
  <style>
    .wire {{ stroke: #2b2d42; stroke-width: 2; fill: none; stroke-linecap: round; stroke-linejoin: round; }}
    .wire-thin {{ stroke: #4a5568; stroke-width: 1.5; fill: none; stroke-linecap: round; stroke-linejoin: round; }}
    .wire-z1 {{ stroke: #1d3557; stroke-width: 1.8; fill: none; stroke-linecap: round; stroke-linejoin: round; }}
    .wire-z2 {{ stroke: #2a9d8f; stroke-width: 1.8; fill: none; stroke-linecap: round; stroke-linejoin: round; }}
    .wire-z3 {{ stroke: #e76f51; stroke-width: 1.8; fill: none; stroke-linecap: round; stroke-linejoin: round; }}
    .wire-z4 {{ stroke: #9b5de5; stroke-width: 1.8; fill: none; stroke-linecap: round; stroke-linejoin: round; }}
    .rail-vcc {{ stroke: #e63946; stroke-width: 2.5; fill: none; }}
    .rail-gnd {{ stroke: #1d3557; stroke-width: 2.5; fill: none; }}
    .rail-sig {{ stroke: #2a9d8f; stroke-width: 2; fill: none; }}
    .rail-sig-inv {{ stroke: #e76f51; stroke-width: 2; fill: none; }}
    .chip {{ stroke: #1d3557; stroke-width: 2.5; fill: #f8fafc; rx: 8; ry: 8; }}
    .chip-hdr {{ fill: #1d3557; font-size: 15px; font-weight: bold; text-anchor: middle; }}
    .chip-sub {{ fill: #64748b; font-size: 11px; text-anchor: middle; }}
    .pin-label {{ font-size: 11px; font-weight: 600; fill: #334155; }}
    .pin-label-r {{ font-size: 11px; font-weight: 600; fill: #334155; text-anchor: end; }}
    .gate {{ stroke: #1d3557; stroke-width: 2.2; fill: #f1faee; }}
    .gate-xor {{ stroke: #457b9d; stroke-width: 2.2; fill: #f1faee; }}
    .bubble {{ stroke: #1d3557; stroke-width: 2; fill: #ffffff; }}
    .gate-label {{ font-size: 10px; font-weight: bold; fill: #1d3557; }}
    .title {{ font-size: 17px; font-weight: bold; fill: #1d3557; }}
    .subtitle {{ font-size: 12px; fill: #64748b; }}
    .dot {{ fill: #1d3557; }}
    .dot-z1 {{ fill: #1d3557; }}
    .dot-z2 {{ fill: #2a9d8f; }}
    .dot-z3 {{ fill: #e76f51; }}
    .dot-z4 {{ fill: #9b5de5; }}
    .out-label {{ font-size: 15px; font-weight: bold; fill: #e63946; }}
    .tag {{ font-size: 11px; font-weight: bold; fill: white; }}
    .box-title {{ font-size: 12.5px; font-weight: bold; }}
    .pin-tag {{ font-size: 9.5px; font-weight: bold; fill: #475569; }}
  </style>
</defs>
'''

def draw_nand2(x, y, label="NAND"):
    # inputs at (x, y+15), (x, y+35). output at (x+56, y+25)
    return f'''
    <g>
      <path d="M {x} {y} h 25 a 25 25 0 0 1 0 50 h -25 z" class="gate"/>
      <circle cx="{x+54}" cy="{y+25}" r="3.5" class="bubble"/>
      <text x="{x+13}" y="{y+29}" class="gate-label">{label}</text>
    </g>'''

def draw_nand_multi(x, y, h, label="NAND"):
    # height h, center at y+h/2. output at (x+56, y+h/2)
    r = h / 2.0
    return f'''
    <g>
      <path d="M {x} {y} h 25 a {r} {r} 0 0 1 0 {h} h -25 z" class="gate"/>
      <circle cx="{x+54}" cy="{y+r}" r="3.5" class="bubble"/>
      <text x="{x+10}" y="{y+r+4}" class="gate-label">{label}</text>
    </g>'''

def draw_xor2(x, y, label="XOR"):
    return f'''
    <g>
      <path d="M {x-7} {y} Q {x+5} {y+25} {x-7} {y+50}" class="wire"/>
      <path d="M {x} {y} Q {x+12} {y+25} {x} {y+50} Q {x+35} {y+48} {x+52} {y+25} Q {x+35} {y+2} {x} {y} Z" class="gate-xor"/>
      <text x="{x+18}" y="{y+29}" class="gate-label">{label}</text>
    </g>'''

# =========================================================================
# 1. ZADANIE 2: WARIANT NA SAMYCH BRAMKACH NAND 2-WEJŚCIOWYCH (zad2_nand2.svg)
# =========================================================================
def build_zad2_nand2():
    w, h = 1260, 1100
    svg = svg_header(w, h)
    svg += '<text x="25" y="32" class="title">Zadanie 2: Wariant na WYŁĄCZNIE 2-wejściowych bramkach NAND (NAND-2)</text>\n'
    svg += '<text x="25" y="52" class="subtitle">DMUX 1:16 (dekoder 74154 z wyjściami aktywnymi w zerze) + drzewa sumujące mintermów Z1..Z4 zbudowane z bramek NAND-2</text>\n'

    # DMUX Chip on the left: x=70, y=90, w=170, h=970
    cx, cy, cw, ch = 70, 90, 170, 970
    svg += f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" class="chip"/>\n'
    svg += f'<text x="{cx+cw//2}" y="{cy+26}" class="chip-hdr">DMUX 1:16</text>\n'
    svg += f'<text x="{cx+cw//2}" y="{cy+42}" class="chip-sub">(Dekoder 74154)</text>\n'

    # Address inputs
    addrs = [("S3", "x1", cy+140), ("S2", "x2", cy+220), ("S1", "x3", cy+300), ("S0", "x4", cy+380)]
    for pin, sig, py in addrs:
        svg += f'<line x1="20" y1="{py}" x2="{cx}" y2="{py}" class="wire"/>\n'
        svg += f'<circle cx="20" cy="{py}" r="3" class="dot"/>\n'
        svg += f'<text x="8" y="{py+4}" class="pin-label" style="font-size:12px; font-weight:bold;">{sig}</text>\n'
        svg += f'<text x="{cx+8}" y="{py+4}" class="pin-label">{pin}</text>\n'

    # Strobe E on left
    ey = cy + 460
    svg += f'<line x1="20" y1="{ey}" x2="{cx}" y2="{ey}" class="wire"/>\n'
    svg += f'<circle cx="20" cy="{ey}" r="3" class="dot"/>\n'
    svg += f'<text x="8" y="{ey+4}" class="pin-label" style="font-size:10px;">E=0</text>\n'
    svg += f'<text x="{cx+8}" y="{ey+4}" class="pin-label">E (strob)</text>\n'

    # 16 outputs on right: y from cy+70 to cy+70 + 15*58
    y_start = cy + 70
    dy = 56
    out_y = {}
    for i in range(16):
        py = y_start + i * dy
        out_y[i] = py
        svg += f'<line x1="{cx+cw}" y1="{py}" x2="{cx+cw+12}" y2="{py}" class="wire-thin"/>\n'
        svg += f'<circle cx="{cx+cw+12}" cy="{py}" r="2.5" class="bubble"/>\n'
        svg += f'<text x="{cx+cw-6}" y="{py+4}" class="pin-label-r">~Y{i}</text>\n'

    # Trunk rails x positions between DMUX and boxes:
    # Used minterms: 1, 2, 6, 7, 8, 10, 11, 12, 13, 14, 15
    used_mins = [1, 2, 6, 7, 8, 10, 11, 12, 13, 14, 15]
    rail_x = {}
    for idx, m in enumerate(used_mins):
        rx = 265 + idx * 16
        rail_x[m] = rx
        # horizontal stub from DMUX bubble (cx+cw+14.5 = 254.5) to rail_x[m]
        svg += f'<line x1="254.5" y1="{out_y[m]}" x2="{rx}" y2="{out_y[m]}" class="wire-thin"/>\n'
        svg += f'<circle cx="{rx}" cy="{out_y[m]}" r="2" class="dot"/>\n'

    # ----------------------------------------------------
    # BOX 1: Z4 = m2 + m6 + m7 + m13 (4 minterms, 5 gates)
    # y = 80 .. 295
    # ----------------------------------------------------
    b1_y = 80
    svg += f'<rect x="470" y="{b1_y}" width="760" height="210" rx="8" fill="#fdf4ff" stroke="#d8b4fe" stroke-width="1.5"/>\n'
    svg += f'<text x="490" y="{b1_y+24}" class="box-title" style="fill:#9b5de5;">Wyjście Z4 = m2 + m6 + m7 + m13 (5 bramek NAND-2):</text>\n'

    # Gates in Box 1:
    # G4_1 at (560, 120), G4_2 at (560, 200)
    # G4_3 at (700, 120), G4_4 at (700, 200)
    # G4_5 at (840, 160)
    svg += draw_nand2(560, 120, "G4.1")
    svg += draw_nand2(560, 200, "G4.2")
    svg += draw_nand2(700, 120, "G4.3")
    svg += draw_nand2(700, 200, "G4.4")
    svg += draw_nand2(840, 160, "G4.5")

    # Inputs to G4.1: ~Y2 and ~Y6
    svg += f'<polyline points="{rail_x[2]},{out_y[2]} {rail_x[2]},135 560,135" class="wire-z4"/>\n'
    svg += f'<circle cx="{rail_x[2]}" cy="135" r="2.5" class="dot-z4"/>\n'
    svg += '<text x="500" y="132" class="pin-tag">~Y2</text>\n'

    svg += f'<polyline points="{rail_x[6]},{out_y[6]} {rail_x[6]},155 560,155" class="wire-z4"/>\n'
    svg += f'<circle cx="{rail_x[6]}" cy="155" r="2.5" class="dot-z4"/>\n'
    svg += '<text x="500" y="152" class="pin-tag">~Y6</text>\n'

    # Inputs to G4.2: ~Y7 and ~Y13
    svg += f'<polyline points="{rail_x[7]},{out_y[7]} {rail_x[7]},215 560,215" class="wire-z4"/>\n'
    svg += f'<circle cx="{rail_x[7]}" cy="215" r="2.5" class="dot-z4"/>\n'
    svg += '<text x="500" y="212" class="pin-tag">~Y7</text>\n'

    svg += f'<polyline points="{rail_x[13]},{out_y[13]} {rail_x[13]},235 560,235" class="wire-z4"/>\n'
    svg += f'<circle cx="{rail_x[13]}" cy="235" r="2.5" class="dot-z4"/>\n'
    svg += '<text x="500" y="232" class="pin-tag">~Y13</text>\n'

    # G4.1 out (617.5, 145) -> G4.3 (700, 135 & 155)
    svg += '<line x1="617.5" y1="145" x2="650" y2="145" class="wire-z4"/>\n'
    svg += '<polyline points="650,145 650,135 700,135" class="wire-z4"/>\n'
    svg += '<polyline points="650,145 650,155 700,155" class="wire-z4"/>\n'
    svg += '<circle cx="650" cy="145" r="2.5" class="dot-z4"/>\n'
    svg += '<text x="630" y="130" style="font-size:9.5px; fill:#9b5de5;">m2+m6</text>\n'

    # G4.2 out (617.5, 225) -> G4.4 (700, 215 & 235)
    svg += '<line x1="617.5" y1="225" x2="650" y2="225" class="wire-z4"/>\n'
    svg += '<polyline points="650,225 650,215 700,215" class="wire-z4"/>\n'
    svg += '<polyline points="650,225 650,235 700,235" class="wire-z4"/>\n'
    svg += '<circle cx="650" cy="225" r="2.5" class="dot-z4"/>\n'
    svg += '<text x="630" y="210" style="font-size:9.5px; fill:#9b5de5;">m7+m13</text>\n'

    # G4.3 out (757.5, 145) and G4.4 out (757.5, 225) -> G4.5 (840, 175 & 195)
    svg += '<polyline points="757.5,145 795,145 795,175 840,175" class="wire-z4"/>\n'
    svg += '<polyline points="757.5,225 795,225 795,195 840,195" class="wire-z4"/>\n'

    # G4.5 out -> Z4
    svg += '<line x1="897.5" y1="185" x2="980" y2="185" class="wire-z4" style="stroke-width:2.5;"/>\n'
    svg += '<circle cx="980" cy="185" r="4" class="dot-z4"/>\n'
    svg += '<text x="995" y="190" class="out-label" style="fill:#9b5de5;">Z4</text>\n'

    # ----------------------------------------------------
    # BOX 2: Z1 = m6 + m8 + m10 + m11 + m12 (5 minterms, 7 gates)
    # y = 310 .. 535
    # ----------------------------------------------------
    b2_y = 310
    svg += f'<rect x="470" y="{b2_y}" width="760" height="225" rx="8" fill="#f0f9ff" stroke="#bae6fd" stroke-width="1.5"/>\n'
    svg += f'<text x="490" y="{b2_y+24}" class="box-title" style="fill:#1d3557;">Wyjście Z1 = m6 + m8 + m10 + m11 + m12 (7 bramek NAND-2):</text>\n'

    # Gates: G1_1 at (560, 350), G1_2 at (560, 430)
    # G1_3 at (690, 350), G1_4 at (690, 430)
    # G1_5 at (810, 390)
    # G1_6 at (920, 390)
    # G1_7 at (1030, 410) -> Z1
    svg += draw_nand2(560, 350, "G1.1")
    svg += draw_nand2(560, 430, "G1.2")
    svg += draw_nand2(690, 350, "G1.3")
    svg += draw_nand2(690, 430, "G1.4")
    svg += draw_nand2(810, 390, "G1.5")
    svg += draw_nand2(930, 390, "G1.6")
    svg += draw_nand2(1050, 410, "G1.7")

    # Inputs to G1.1: ~Y6 and ~Y8
    svg += f'<polyline points="{rail_x[6]},{out_y[6]} {rail_x[6]},365 560,365" class="wire-z1"/>\n'
    svg += f'<circle cx="{rail_x[6]}" cy="365" r="2.5" class="dot-z1"/>\n'
    svg += '<text x="500" y="362" class="pin-tag">~Y6</text>\n'

    svg += f'<polyline points="{rail_x[8]},{out_y[8]} {rail_x[8]},385 560,385" class="wire-z1"/>\n'
    svg += f'<circle cx="{rail_x[8]}" cy="385" r="2.5" class="dot-z1"/>\n'
    svg += '<text x="500" y="382" class="pin-tag">~Y8</text>\n'

    # Inputs to G1.2: ~Y10 and ~Y11
    svg += f'<polyline points="{rail_x[10]},{out_y[10]} {rail_x[10]},445 560,445" class="wire-z1"/>\n'
    svg += f'<circle cx="{rail_x[10]}" cy="445" r="2.5" class="dot-z1"/>\n'
    svg += '<text x="500" y="442" class="pin-tag">~Y10</text>\n'

    svg += f'<polyline points="{rail_x[11]},{out_y[11]} {rail_x[11]},465 560,465" class="wire-z1"/>\n'
    svg += f'<circle cx="{rail_x[11]}" cy="465" r="2.5" class="dot-z1"/>\n'
    svg += '<text x="500" y="462" class="pin-tag">~Y11</text>\n'

    # G1.1 -> G1.3
    svg += '<line x1="617.5" y1="375" x2="650" y2="375" class="wire-z1"/>\n'
    svg += '<polyline points="650,375 650,365 690,365" class="wire-z1"/>\n'
    svg += '<polyline points="650,375 650,375 690,375" class="wire-z1"/>\n'
    svg += '<circle cx="650" cy="375" r="2.5" class="dot-z1"/>\n'

    # G1.2 -> G1.4
    svg += '<line x1="617.5" y1="455" x2="650" y2="455" class="wire-z1"/>\n'
    svg += '<polyline points="650,455 650,445 690,445" class="wire-z1"/>\n'
    svg += '<polyline points="650,455 650,455 690,455" class="wire-z1"/>\n'
    svg += '<circle cx="650" cy="455" r="2.5" class="dot-z1"/>\n'

    # G1.3 and G1.4 -> G1.5
    svg += '<polyline points="747.5,375 780,375 780,405 810,405" class="wire-z1"/>\n'
    svg += '<polyline points="747.5,455 780,455 780,425 810,425" class="wire-z1"/>\n'

    # G1.5 out -> G1.6 (inverter)
    svg += '<line x1="867.5" y1="415" x2="895" y2="415" class="wire-z1"/>\n'
    svg += '<polyline points="895,415 895,405 930,405" class="wire-z1"/>\n'
    svg += '<polyline points="895,415 895,415 930,415" class="wire-z1"/>\n'
    svg += '<circle cx="895" cy="415" r="2.5" class="dot-z1"/>\n'

    # G1.6 out -> G1.7 pin 1 (1050, 425)
    svg += '<polyline points="987.5,415 1020,415 1020,425 1050,425" class="wire-z1"/>\n'

    # ~Y12 directly into G1.7 pin 2 (1050, 445)!
    svg += f'<polyline points="{rail_x[12]},{out_y[12]} {rail_x[12]},495 1020,495 1020,445 1050,445" class="wire-z1"/>\n'
    svg += f'<circle cx="{rail_x[12]}" cy="495" r="2.5" class="dot-z1"/>\n'
    svg += '<text x="965" y="508" class="pin-tag" style="fill:#1d3557;">~Y12 (bezpośrednio)</text>\n'

    # G1.7 out -> Z1
    svg += '<line x1="1107.5" y1="435" x2="1190" y2="435" class="wire-z1" style="stroke-width:2.5;"/>\n'
    svg += '<circle cx="1190" cy="435" r="4" class="dot-z1"/>\n'
    svg += '<text x="1205" y="440" class="out-label" style="fill:#1d3557;">Z1</text>\n'

    # ----------------------------------------------------
    # BOX 3: Z3 = m8 + m10 + m11 + m12 + m14 (5 minterms, 7 gates)
    # y = 550 .. 775
    # ----------------------------------------------------
    b3_y = 550
    svg += f'<rect x="470" y="{b3_y}" width="760" height="225" rx="8" fill="#fff7ed" stroke="#fed7aa" stroke-width="1.5"/>\n'
    svg += f'<text x="490" y="{b3_y+24}" class="box-title" style="fill:#e76f51;">Wyjście Z3 = m8 + m10 + m11 + m12 + m14 (7 bramek NAND-2):</text>\n'

    svg += draw_nand2(560, 590, "G3.1")
    svg += draw_nand2(560, 670, "G3.2")
    svg += draw_nand2(690, 590, "G3.3")
    svg += draw_nand2(690, 670, "G3.4")
    svg += draw_nand2(810, 630, "G3.5")
    svg += draw_nand2(930, 630, "G3.6")
    svg += draw_nand2(1050, 650, "G3.7")

    # Inputs to G3.1: ~Y8 and ~Y10
    svg += f'<polyline points="{rail_x[8]},{out_y[8]} {rail_x[8]},605 560,605" class="wire-z3"/>\n'
    svg += f'<circle cx="{rail_x[8]}" cy="605" r="2.5" class="dot-z3"/>\n'
    svg += '<text x="500" y="602" class="pin-tag">~Y8</text>\n'

    svg += f'<polyline points="{rail_x[10]},{out_y[10]} {rail_x[10]},625 560,625" class="wire-z3"/>\n'
    svg += f'<circle cx="{rail_x[10]}" cy="625" r="2.5" class="dot-z3"/>\n'
    svg += '<text x="500" y="622" class="pin-tag">~Y10</text>\n'

    # Inputs to G3.2: ~Y11 and ~Y12
    svg += f'<polyline points="{rail_x[11]},{out_y[11]} {rail_x[11]},685 560,685" class="wire-z3"/>\n'
    svg += f'<circle cx="{rail_x[11]}" cy="685" r="2.5" class="dot-z3"/>\n'
    svg += '<text x="500" y="682" class="pin-tag">~Y11</text>\n'

    svg += f'<polyline points="{rail_x[12]},{out_y[12]} {rail_x[12]},705 560,705" class="wire-z3"/>\n'
    svg += f'<circle cx="{rail_x[12]}" cy="705" r="2.5" class="dot-z3"/>\n'
    svg += '<text x="500" y="702" class="pin-tag">~Y12</text>\n'

    # G3.1 -> G3.3
    svg += '<line x1="617.5" y1="615" x2="650" y2="615" class="wire-z3"/>\n'
    svg += '<polyline points="650,615 650,605 690,605" class="wire-z3"/>\n'
    svg += '<polyline points="650,615 650,615 690,615" class="wire-z3"/>\n'
    svg += '<circle cx="650" cy="615" r="2.5" class="dot-z3"/>\n'

    # G3.2 -> G3.4
    svg += '<line x1="617.5" y1="695" x2="650" y2="695" class="wire-z3"/>\n'
    svg += '<polyline points="650,695 650,685 690,685" class="wire-z3"/>\n'
    svg += '<polyline points="650,695 650,695 690,695" class="wire-z3"/>\n'
    svg += '<circle cx="650" cy="695" r="2.5" class="dot-z3"/>\n'

    # G3.3 and G3.4 -> G3.5
    svg += '<polyline points="747.5,615 780,615 780,645 810,645" class="wire-z3"/>\n'
    svg += '<polyline points="747.5,695 780,695 780,665 810,665" class="wire-z3"/>\n'

    # G3.5 -> G3.6
    svg += '<line x1="867.5" y1="655" x2="895" y2="655" class="wire-z3"/>\n'
    svg += '<polyline points="895,655 895,645 930,645" class="wire-z3"/>\n'
    svg += '<polyline points="895,655 895,655 930,655" class="wire-z3"/>\n'
    svg += '<circle cx="895" cy="655" r="2.5" class="dot-z3"/>\n'

    # G3.6 -> G3.7 pin 1
    svg += '<polyline points="987.5,655 1020,655 1020,665 1050,665" class="wire-z3"/>\n'

    # ~Y14 directly into G3.7 pin 2
    svg += f'<polyline points="{rail_x[14]},{out_y[14]} {rail_x[14]},735 1020,735 1020,685 1050,685" class="wire-z3"/>\n'
    svg += f'<circle cx="{rail_x[14]}" cy="735" r="2.5" class="dot-z3"/>\n'
    svg += '<text x="965" y="748" class="pin-tag" style="fill:#e76f51;">~Y14 (bezpośrednio)</text>\n'

    # G3.7 out -> Z3
    svg += '<line x1="1107.5" y1="675" x2="1190" y2="675" class="wire-z3" style="stroke-width:2.5;"/>\n'
    svg += '<circle cx="1190" cy="675" r="4" class="dot-z3"/>\n'
    svg += '<text x="1205" y="680" class="out-label" style="fill:#e76f51;">Z3</text>\n'

    # ----------------------------------------------------
    # BOX 4: Z2 = m1 + m6 + m12 + m13 + m14 + m15 (6 minterms, 9 gates)
    # y = 790 .. 1060
    # ----------------------------------------------------
    b4_y = 790
    svg += f'<rect x="470" y="{b4_y}" width="760" height="270" rx="8" fill="#f0fdfa" stroke="#99f6e4" stroke-width="1.5"/>\n'
    svg += f'<text x="490" y="{b4_y+24}" class="box-title" style="fill:#2a9d8f;">Wyjście Z2 = m1 + m6 + m12 + m13 + m14 + m15 (9 bramek NAND-2):</text>\n'

    # Level 1: G2.1 (550, 825), G2.2 (550, 905), G2.3 (550, 985)
    # Level 2: G2.4 (660, 825), G2.5 (660, 905), G2.8 (660, 985)
    # Level 3: G2.6 (770, 865)
    # Level 4: G2.7 (890, 865)
    # Level 5: G2.9 (1010, 925) -> Z2
    svg += draw_nand2(550, 825, "G2.1")
    svg += draw_nand2(550, 905, "G2.2")
    svg += draw_nand2(550, 985, "G2.3")
    svg += draw_nand2(660, 825, "G2.4")
    svg += draw_nand2(660, 905, "G2.5")
    svg += draw_nand2(660, 985, "G2.8")
    svg += draw_nand2(770, 865, "G2.6")
    svg += draw_nand2(890, 865, "G2.7")
    svg += draw_nand2(1010, 925, "G2.9")

    # Inputs to G2.1: ~Y1 and ~Y6
    svg += f'<polyline points="{rail_x[1]},{out_y[1]} {rail_x[1]},840 550,840" class="wire-z2"/>\n'
    svg += f'<circle cx="{rail_x[1]}" cy="840" r="2.5" class="dot-z2"/>\n'
    svg += '<text x="500" y="837" class="pin-tag">~Y1</text>\n'

    svg += f'<polyline points="{rail_x[6]},{out_y[6]} {rail_x[6]},860 550,860" class="wire-z2"/>\n'
    svg += f'<circle cx="{rail_x[6]}" cy="860" r="2.5" class="dot-z2"/>\n'
    svg += '<text x="500" y="857" class="pin-tag">~Y6</text>\n'

    # Inputs to G2.2: ~Y12 and ~Y13
    svg += f'<polyline points="{rail_x[12]},{out_y[12]} {rail_x[12]},920 550,920" class="wire-z2"/>\n'
    svg += f'<circle cx="{rail_x[12]}" cy="920" r="2.5" class="dot-z2"/>\n'
    svg += '<text x="500" y="917" class="pin-tag">~Y12</text>\n'

    svg += f'<polyline points="{rail_x[13]},{out_y[13]} {rail_x[13]},940 550,940" class="wire-z2"/>\n'
    svg += f'<circle cx="{rail_x[13]}" cy="940" r="2.5" class="dot-z2"/>\n'
    svg += '<text x="500" y="937" class="pin-tag">~Y13</text>\n'

    # Inputs to G2.3: ~Y14 and ~Y15
    svg += f'<polyline points="{rail_x[14]},{out_y[14]} {rail_x[14]},1000 550,1000" class="wire-z2"/>\n'
    svg += f'<circle cx="{rail_x[14]}" cy="1000" r="2.5" class="dot-z2"/>\n'
    svg += '<text x="500" y="997" class="pin-tag">~Y14</text>\n'

    svg += f'<polyline points="{rail_x[15]},{out_y[15]} {rail_x[15]},1020 550,1020" class="wire-z2"/>\n'
    svg += f'<circle cx="{rail_x[15]}" cy="1020" r="2.5" class="dot-z2"/>\n'
    svg += '<text x="500" y="1017" class="pin-tag">~Y15</text>\n'

    # G2.1 -> G2.4
    svg += '<line x1="607.5" y1="850" x2="630" y2="850" class="wire-z2"/>\n'
    svg += '<polyline points="630,850 630,840 660,840" class="wire-z2"/>\n'
    svg += '<polyline points="630,850 630,850 660,850" class="wire-z2"/>\n'
    svg += '<circle cx="630" cy="850" r="2.5" class="dot-z2"/>\n'

    # G2.2 -> G2.5
    svg += '<line x1="607.5" y1="930" x2="630" y2="930" class="wire-z2"/>\n'
    svg += '<polyline points="630,930 630,920 660,920" class="wire-z2"/>\n'
    svg += '<polyline points="630,930 630,930 660,930" class="wire-z2"/>\n'
    svg += '<circle cx="630" cy="930" r="2.5" class="dot-z2"/>\n'

    # G2.3 -> G2.8
    svg += '<line x1="607.5" y1="1010" x2="630" y2="1010" class="wire-z2"/>\n'
    svg += '<polyline points="630,1010 630,1000 660,1000" class="wire-z2"/>\n'
    svg += '<polyline points="630,1010 630,1010 660,1010" class="wire-z2"/>\n'
    svg += '<circle cx="630" cy="1010" r="2.5" class="dot-z2"/>\n'

    # G2.4 and G2.5 -> G2.6
    svg += '<polyline points="717.5,850 740,850 740,880 770,880" class="wire-z2"/>\n'
    svg += '<polyline points="717.5,930 740,930 740,900 770,900" class="wire-z2"/>\n'

    # G2.6 -> G2.7 (inverter)
    svg += '<line x1="827.5" y1="890" x2="855" y2="890" class="wire-z2"/>\n'
    svg += '<polyline points="855,890 855,880 890,880" class="wire-z2"/>\n'
    svg += '<polyline points="855,890 855,890 890,890" class="wire-z2"/>\n'
    svg += '<circle cx="855" cy="890" r="2.5" class="dot-z2"/>\n'

    # G2.7 out -> G2.9 pin 1
    svg += '<polyline points="947.5,890 980,890 980,940 1010,940" class="wire-z2"/>\n'

    # G2.8 out -> G2.9 pin 2
    svg += '<polyline points="717.5,1010 980,1010 980,960 1010,960" class="wire-z2"/>\n'

    # G2.9 out -> Z2
    svg += '<line x1="1067.5" y1="950" x2="1160" y2="950" class="wire-z2" style="stroke-width:2.5;"/>\n'
    svg += '<circle cx="1160" cy="950" r="4" class="dot-z2"/>\n'
    svg += '<text x="1175" y="955" class="out-label" style="fill:#2a9d8f;">Z2</text>\n'

    svg += '</svg>'
    return svg

# =========================================================================
# 2. ZADANIE 2: WARIANT STANDARDOWY (BRAMKI WIELOWEJŚCIOWE) (zad2.svg)
# =========================================================================
def build_zad2_standard():
    w, h = 980, 680
    svg = svg_header(w, h)
    svg += '<text x="25" y="32" class="title">Zadanie 2: Układ wielowyjściowy (Z1, Z2, Z3, Z4) na demultiplekserze 16-bitowym</text>\n'
    svg += '<text x="25" y="52" class="subtitle">DMUX 1:16 (dekoder 74154 z wyjściami aktywnymi w zerze) + bramki NAND wielowejściowe</text>\n'

    # DMUX chip
    cx, cy, cw, ch = 80, 80, 180, 560
    svg += f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" class="chip"/>\n'
    svg += f'<text x="{cx+cw//2}" y="{cy+26}" class="chip-hdr">DMUX 1:16</text>\n'
    svg += f'<text x="{cx+cw//2}" y="{cy+42}" class="chip-sub">(Dekoder 74154)</text>\n'

    # Address inputs
    addrs = [("S3", "x1", cy+110), ("S2", "x2", cy+160), ("S1", "x3", cy+210), ("S0", "x4", cy+260)]
    for pin, sig, py in addrs:
        svg += f'<line x1="20" y1="{py}" x2="{cx}" y2="{py}" class="wire"/>\n'
        svg += f'<circle cx="20" cy="{py}" r="3" class="dot"/>\n'
        svg += f'<text x="8" y="{py+4}" class="pin-label" style="font-size:12px; font-weight:bold;">{sig}</text>\n'
        svg += f'<text x="{cx+8}" y="{py+4}" class="pin-label">{pin}</text>\n'

    # 16 outputs on right
    y_start = cy + 65
    dy = 29
    out_y = {}
    for i in range(16):
        py = y_start + i * dy
        out_y[i] = py
        svg += f'<line x1="{cx+cw}" y1="{py}" x2="{cx+cw+12}" y2="{py}" class="wire-thin"/>\n'
        svg += f'<circle cx="{cx+cw+12}" cy="{py}" r="2.5" class="bubble"/>\n'
        svg += f'<text x="{cx+cw-6}" y="{py+4}" class="pin-label-r">~Y{i}</text>\n'

    # Gates on right:
    # Z1: NAND5 at y=150
    # Z2: NAND6 at y=280
    # Z3: NAND5 at y=410
    # Z4: NAND4 at y=540
    gates_data = [
        ("Z1", 150, 50, "NAND5", [6, 8, 10, 11, 12], "#1d3557", "wire-z1", "dot-z1"),
        ("Z2", 280, 60, "NAND6", [1, 6, 12, 13, 14, 15], "#2a9d8f", "wire-z2", "dot-z2"),
        ("Z3", 410, 50, "NAND5", [8, 10, 11, 12, 14], "#e76f51", "wire-z3", "dot-z3"),
        ("Z4", 540, 44, "NAND4", [2, 6, 7, 13], "#9b5de5", "wire-z4", "dot-z4")
    ]

    used_mins = [1, 2, 6, 7, 8, 10, 11, 12, 13, 14, 15]
    rail_x = {}
    for idx, m in enumerate(used_mins):
        rx = 290 + idx * 16
        rail_x[m] = rx
        svg += f'<line x1="274.5" y1="{out_y[m]}" x2="{rx}" y2="{out_y[m]}" class="wire-thin"/>\n'
        svg += f'<circle cx="{rx}" cy="{out_y[m]}" r="2" class="dot"/>\n'

    for name, gy, gh, glabel, mins, color, wcls, dcls in gates_data:
        gx = 640
        top_y = gy - gh//2
        r = gh / 2.0
        svg += f'''
        <g>
          <path d="M {gx} {top_y} h 25 a {r} {r} 0 0 1 0 {gh} h -25 z" class="gate"/>
          <circle cx="{gx+54}" cy="{gy}" r="3.5" class="bubble"/>
          <text x="{gx+8}" y="{gy+4}" class="gate-label">{glabel}</text>
          <line x1="{gx+57.5}" y1="{gy}" x2="{gx+110}" y2="{gy}" class="{wcls}" style="stroke-width:2.5;"/>
          <circle cx="{gx+110}" cy="{gy}" r="4" class="{dcls}"/>
          <text x="{gx+125}" y="{gy+5}" class="out-label" style="fill:{color};">{name}</text>
        </g>'''

        # Connect minterm rails to gate inputs
        n_inputs = len(mins)
        step = (gh - 14) / (n_inputs - 1)
        for idx, m in enumerate(mins):
            pin_y = (gy - gh//2 + 7) + idx * step
            rx = rail_x[m]
            svg += f'<polyline points="{rx},{out_y[m]} {rx},{pin_y} {gx},{pin_y}" class="{wcls}"/>\n'
            svg += f'<circle cx="{rx}" cy="{pin_y}" r="2" class="{dcls}"/>\n'

    svg += '</svg>'
    return svg

# Build all and write
with open('lab11/schematy/zad2_nand2.svg', 'w', encoding='utf-8') as f:
    f.write(build_zad2_nand2())
print("Wrote lab11/schematy/zad2_nand2.svg")

with open('lab11/schematy/zad2.svg', 'w', encoding='utf-8') as f:
    f.write(build_zad2_standard())
print("Wrote lab11/schematy/zad2.svg")

def test_svg(svg_path, png_path):
    import subprocess
    res = subprocess.run(['rsvg-convert', '-o', png_path, svg_path], capture_output=True, text=True)
    if res.returncode == 0:
        print(f"OK: {svg_path} -> {png_path}")
    else:
        print(f"ERROR converting {svg_path}: {res.stderr}")

# Test rendering with rsvg-convert
test_svg('lab11/schematy/zad2_nand2.svg', 'test_zad2_nand2.png')
test_svg('lab11/schematy/zad2.svg', 'test_zad2.png')
test_svg('lab11/schematy/zad1.svg', 'test_zad1.png')
test_svg('lab11/schematy/zad1_nand2.svg', 'test_zad1_nand2.png')
test_svg('lab11/schematy/zad3.svg', 'test_zad3.png')
