import os

def svg_header(w, h):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="{h}" style="background:#ffffff; font-family: 'Segoe UI', -apple-system, Arial, sans-serif;">
<defs>
  <style>
    .wire {{ stroke: #2b2d42; stroke-width: 2; fill: none; stroke-linecap: round; stroke-linejoin: round; }}
    .wire-thin {{ stroke: #4a5568; stroke-width: 1.5; fill: none; }}
    .chip {{ stroke: #1d3557; stroke-width: 2.5; fill: #f8fafc; rx: 8; ry: 8; }}
    .chip-hdr {{ fill: #1d3557; font-size: 15px; font-weight: bold; text-anchor: middle; }}
    .chip-sub {{ fill: #64748b; font-size: 11px; text-anchor: middle; }}
    .pin-label {{ font-size: 11px; font-weight: 600; fill: #334155; }}
    .pin-label-r {{ font-size: 11px; font-weight: 600; fill: #334155; text-anchor: end; }}
    .gate {{ stroke: #1d3557; stroke-width: 2.2; fill: #f1faee; }}
    .gate-xor {{ stroke: #457b9d; stroke-width: 2.2; fill: #f1faee; }}
    .bubble {{ stroke: #1d3557; stroke-width: 2; fill: #ffffff; }}
    .gate-label {{ font-size: 10px; font-weight: bold; fill: #1d3557; }}
    .title {{ font-size: 16px; font-weight: bold; fill: #1d3557; }}
    .subtitle {{ font-size: 12px; fill: #64748b; }}
    .dot {{ fill: #1d3557; }}
    .out-label {{ font-size: 14px; font-weight: bold; fill: #e63946; }}
  </style>
</defs>
'''

def draw_nand2(x, y, label="NAND"):
    # inputs at (x, y+15), (x, y+35). output at (x+56, y+25)
    return f'''
    <g>
      <path d="M {x} {y} h 25 a 25 25 0 0 1 0 50 h -25 z" class="gate"/>
      <circle cx="{x+54}" cy="{y+25}" r="3.5" class="bubble"/>
      <text x="{x+15}" y="{y+29}" class="gate-label">{label}</text>
    </g>'''

def draw_xor2(x, y, label="XOR"):
    return f'''
    <g>
      <path d="M {x-7} {y} Q {x+5} {y+25} {x-7} {y+50}" class="wire"/>
      <path d="M {x} {y} Q {x+12} {y+25} {x} {y+50} Q {x+35} {y+48} {x+52} {y+25} Q {x+35} {y+2} {x} {y} Z" class="gate-xor"/>
      <text x="{x+18}" y="{y+29}" class="gate-label">{label}</text>
    </g>'''

# ==================== SCHEMAT ZAD 2 NAND2 ====================
# DMUX 1:16 + Drzewo bramek NAND 2-wejściowych dla Z4, Z1, Z3, Z2
def gen_svg_zad2_nand2():
    w, h = 980, 720
    svg = svg_header(w, h)
    svg += '<text x="25" y="32" class="title">Zadanie 2: Wariant na WYŁĄCZNIE 2-wejściowych bramkach NAND (NAND-2)</text>\n'
    svg += '<text x="25" y="52" class="subtitle">DMUX 1:16 z wyjściami aktywnymi w zerze (~Yi) + drzewa bramek NAND-2 realizujące sumy mintermów Z1..Z4</text>\n'

    # DMUX Chip at x=100, y=80, w=170, h=580
    cx, cy, cw, ch = 100, 80, 170, 580
    svg += f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" class="chip"/>\n'
    svg += f'<text x="{cx+cw//2}" y="{cy+26}" class="chip-hdr">DMUX 1:16</text>\n'
    svg += f'<text x="{cx+cw//2}" y="{cy+42}" class="chip-sub">(Dekoder 74154)</text>\n'

    # Address inputs
    addrs = [("S3", "x1", cy+110), ("S2", "x2", cy+160), ("S1", "x3", cy+210), ("S0", "x4", cy+260)]
    for pin, sig, py in addrs:
        svg += f'<line x1="30" y1="{py}" x2="{cx}" y2="{py}" class="wire"/>\n'
        svg += f'<circle cx="30" cy="{py}" r="3" class="dot"/>\n'
        svg += f'<text x="12" y="{py+4}" class="pin-label" style="font-size:12px; font-weight:bold;">{sig}</text>\n'
        svg += f'<text x="{cx+8}" y="{py+4}" class="pin-label">{pin}</text>\n'

    # 16 outputs on right
    y_start = cy + 70
    dy = 30
    out_y = {}
    for i in range(16):
        py = y_start + i * dy
        out_y[i] = py
        svg += f'<line x1="{cx+cw}" y1="{py}" x2="{cx+cw+12}" y2="{py}" class="wire-thin"/>\n'
        svg += f'<circle cx="{cx+cw+12}" cy="{py}" r="2.5" class="bubble"/>\n'
        svg += f'<text x="{cx+cw-6}" y="{py+4}" class="pin-label-r">~Y{i}</text>\n'

    # Show NAND-2 trees for Z4 (top) and Z1 (middle-top)
    # Z4 = m2 + m6 + m7 + m13 (4 minterms -> 5 NAND2)
    # Z1 = m6 + m8 + m10 + m11 + m12 (5 minterms -> 6 NAND2)
    # Z3 = m8 + m10 + m11 + m12 + m14 (5 minterms -> 6 NAND2)
    # Z2 = m1 + m6 + m12 + m13 + m14 + m15 (6 minterms -> 9 NAND2)

    # Let's draw detailed gates for Z4 and Z1, and structured boxes for Z3 and Z2
    # Z4 section at y=90..210:
    svg += '<rect x="360" y="80" width="580" height="135" rx="6" fill="#f8fafc" stroke="#cbd5e1"/>\n'
    svg += '<text x="375" y="100" style="font-size:12px; font-weight:bold; fill:#9b5de5;">Wyjście Z4 = m2 + m6 + m7 + m13 (5 bramek NAND-2):</text>\n'
    # Gate 1: NAND(~Y2, ~Y6) at (450, 110)
    svg += draw_nand2(460, 110, "G1")
    # Gate 2: NAND(~Y7, ~Y13) at (460, 155)
    svg += draw_nand2(460, 155, "G2")
    # Gate 3: NOT(G1) at (570, 110)
    svg += draw_nand2(570, 110, "G3")
    # Gate 4: NOT(G2) at (570, 155)
    svg += draw_nand2(570, 155, "G4")
    # Gate 5: NAND(G3, G4) at (690, 132) -> Z4
    svg += draw_nand2(690, 132, "G5")

    # Wires for Z4:
    # ~Y2 -> G1 in1, ~Y6 -> G1 in2
    svg += f'<polyline points="{cx+cw+15},{out_y[2]} 380,{out_y[2]} 380,125 460,125" class="wire-thin" style="stroke:#9b5de5;"/>\n'
    svg += f'<polyline points="{cx+cw+15},{out_y[6]} 400,{out_y[6]} 400,145 460,145" class="wire-thin" style="stroke:#9b5de5;"/>\n'
    # ~Y7 -> G2 in1, ~Y13 -> G2 in2
    svg += f'<polyline points="{cx+cw+15},{out_y[7]} 420,{out_y[7]} 420,170 460,170" class="wire-thin" style="stroke:#9b5de5;"/>\n'
    svg += f'<polyline points="{cx+cw+15},{out_y[13]} 440,{out_y[13]} 440,190 460,190" class="wire-thin" style="stroke:#9b5de5;"/>\n'
    # G1 out -> G3 in1 & in2
    svg += '<line x1="518" y1="135" x2="540" y2="135" class="wire"/>\n'
    svg += '<polyline points="540,135 540,125 570,125" class="wire"/>\n'
    svg += '<polyline points="540,135 540,145 570,145" class="wire"/>\n'
    # G2 out -> G4 in1 & in2
    svg += '<line x1="518" y1="180" x2="540" y2="180" class="wire"/>\n'
    svg += '<polyline points="540,180 540,170 570,170" class="wire"/>\n'
    svg += '<polyline points="540,180 540,190 570,190" class="wire"/>\n'
    # G3 out -> G5 in1, G4 out -> G5 in2
    svg += '<polyline points="628,135 660,135 660,147 690,147" class="wire"/>\n'
    svg += '<polyline points="628,180 660,180 660,167 690,167" class="wire"/>\n'
    # G5 out -> Z4
    svg += '<line x1="748" y1="157" x2="840" y2="157" class="wire" style="stroke:#9b5de5; stroke-width:2.5;"/>\n'
    svg += '<circle cx="840" cy="157" r="4" style="fill:#9b5de5;"/>\n'
    svg += '<text x="855" y="162" class="out-label" style="fill:#9b5de5;">Z4</text>\n'

    # Z1 section at y=230..365:
    svg += '<rect x="360" y="230" width="580" height="135" rx="6" fill="#f8fafc" stroke="#cbd5e1"/>\n'
    svg += '<text x="375" y="250" style="font-size:12px; font-weight:bold; fill:#1d3557;">Wyjście Z1 = m6 + m8 + m10 + m11 + m12 (6 bramek NAND-2):</text>\n'
    svg += draw_nand2(460, 260, "U1")
    svg += draw_nand2(460, 305, "U2")
    svg += draw_nand2(570, 260, "U3")
    svg += draw_nand2(570, 305, "U4")
    svg += draw_nand2(680, 282, "U5")
    svg += draw_nand2(790, 295, "U6")
    # label U6 out -> Z1
    svg += '<line x1="848" y1="320" x2="900" y2="320" class="wire" style="stroke:#1d3557; stroke-width:2.5;"/>\n'
    svg += '<circle cx="900" cy="320" r="4" style="fill:#1d3557;"/>\n'
    svg += '<text x="915" y="325" class="out-label" style="fill:#1d3557;">Z1</text>\n'
    svg += '<text x="740" y="340" style="font-size:10px; fill:#64748b;">+ wejście ~Y12 bezpośrednio do U6</text>\n'

    # Z3 section summary at y=380..510:
    svg += '<rect x="360" y="380" width="580" height="130" rx="6" fill="#f8fafc" stroke="#cbd5e1"/>\n'
    svg += '<text x="375" y="402" style="font-size:12px; font-weight:bold; fill:#e76f51;">Wyjście Z3 = m8 + m10 + m11 + m12 + m14 (6 bramek NAND-2):</text>\n'
    svg += '<text x="375" y="425" style="font-size:11px; fill:#334155;">&bull; Struktura symetryczna do Z1: 2 pary wejść w I stopniu + sumator cząstkowy + dodanie ~Y14</text>\n'
    svg += draw_nand2(460, 435, "V1")
    svg += draw_nand2(460, 475, "V2")
    svg += draw_nand2(610, 455, "V3-5")
    svg += draw_nand2(760, 455, "V6")
    svg += '<line x1="818" y1="480" x2="900" y2="480" class="wire" style="stroke:#e76f51; stroke-width:2.5;"/>\n'
    svg += '<circle cx="900" cy="480" r="4" style="fill:#e76f51;"/>\n'
    svg += '<text x="915" y="485" class="out-label" style="fill:#e76f51;">Z3</text>\n'

    # Z2 section summary at y=525..660:
    svg += '<rect x="360" y="525" width="580" height="135" rx="6" fill="#f8fafc" stroke="#cbd5e1"/>\n'
    svg += '<text x="375" y="547" style="font-size:12px; font-weight:bold; fill:#2a9d8f;">Wyjście Z2 = m1 + m6 + m12 + m13 + m14 + m15 (9 bramek NAND-2):</text>\n'
    svg += '<text x="375" y="570" style="font-size:11px; fill:#334155;">&bull; 3 pary mintermów w I stopniu: (~Y1,~Y6), (~Y12,~Y13), (~Y14,~Y15) &rarr; drzewo 3-wejściowe</text>\n'
    svg += draw_nand2(460, 580, "W1")
    svg += draw_nand2(460, 620, "W2")
    svg += draw_nand2(610, 600, "W3..8")
    svg += draw_nand2(760, 600, "W9")
    svg += '<line x1="818" y1="625" x2="900" y2="625" class="wire" style="stroke:#2a9d8f; stroke-width:2.5;"/>\n'
    svg += '<circle cx="900" cy="625" r="4" style="fill:#2a9d8f;"/>\n'
    svg += '<text x="915" y="630" class="out-label" style="fill:#2a9d8f;">Z2</text>\n'

    svg += '</svg>'
    return svg

# ==================== SCHEMAT ZAD 1 NAND2 ====================
# Komparator 2-bitowy na 1x XOR + bramkach NAND-2 (lub wyłącznie NAND-2)
def gen_svg_zad1_nand2():
    w, h = 840, 420
    svg = svg_header(w, h)
    svg += '<text x="25" y="32" class="title">Zadanie 1: Wariant alternatywny na bramkach logicznych (1x XOR + NAND-2)</text>\n'
    svg += '<text x="25" y="52" class="subtitle">Detekcja nierówności: Y = (A1 &ne; B1) + (A0 &ne; B0) = (A1 &oplus; B1) + (A0 &oplus; B0)</text>\n'

    # Inputs on left:
    # A1, B1 -> XOR gate U1
    svg += '<text x="40" y="105" class="pin-label" style="font-size:13px;">A1</text>\n'
    svg += '<text x="40" y="125" class="pin-label" style="font-size:13px;">B1</text>\n'
    svg += '<line x1="70" y1="100" x2="140" y2="100" class="wire"/>\n'
    svg += '<line x1="70" y1="120" x2="140" y2="120" class="wire"/>\n'
    svg += '<circle cx="70" cy="100" r="3" class="dot"/>\n'
    svg += '<circle cx="70" cy="120" r="3" class="dot"/>\n'
    svg += draw_xor2(140, 85, "XOR1")
    # Output of XOR1 = u = A1 ^ B1 at (196, 110)
    svg += '<line x1="196" y1="110" x2="380" y2="110" class="wire" style="stroke:#457b9d; stroke-width:2.2;"/>\n'
    svg += '<text x="240" y="102" style="font-size:11px; fill:#457b9d; font-weight:bold;">u = A1 &oplus; B1</text>\n'

    # For A0 ^ B0: built from 3 NAND-2 gates using A0, ~A0, B0, ~B0
    # g1 = NAND2(A0, ~B0) at (140, 200)
    # g2 = NAND2(~A0, B0) at (140, 260)
    # v = NAND2(g1, g2) at (250, 230)
    svg += '<text x="40" y="215" class="pin-label" style="font-size:13px;">A0</text>\n'
    svg += '<text x="40" y="235" class="pin-label" style="font-size:13px;">~B0</text>\n'
    svg += '<line x1="70" y1="215" x2="140" y2="215" class="wire"/>\n'
    svg += '<line x1="70" y1="235" x2="140" y2="235" class="wire"/>\n'
    svg += '<circle cx="70" cy="215" r="3" class="dot"/>\n'
    svg += '<circle cx="70" cy="235" r="3" class="dot"/>\n'
    svg += draw_nand2(140, 200, "U2")

    svg += '<text x="40" y="275" class="pin-label" style="font-size:13px;">~A0</text>\n'
    svg += '<text x="40" y="295" class="pin-label" style="font-size:13px;">B0</text>\n'
    svg += '<line x1="70" y1="275" x2="140" y2="275" class="wire"/>\n'
    svg += '<line x1="70" y1="295" x2="140" y2="295" class="wire"/>\n'
    svg += '<circle cx="70" cy="275" r="3" class="dot"/>\n'
    svg += '<circle cx="70" cy="295" r="3" class="dot"/>\n'
    svg += draw_nand2(140, 260, "U3")

    # Combine into v = A0 ^ B0
    svg += draw_nand2(250, 230, "U4")
    svg += '<polyline points="198,225 220,225 220,245 250,245" class="wire"/>\n'
    svg += '<polyline points="198,285 220,285 220,265 250,265" class="wire"/>\n'
    svg += '<line x1="308" y1="255" x2="380" y2="255" class="wire" style="stroke:#2a9d8f; stroke-width:2.2;"/>\n'
    svg += '<text x="315" y="248" style="font-size:11px; fill:#2a9d8f; font-weight:bold;">v = A0 &oplus; B0</text>\n'

    # Now OR u and v using 3 NAND-2 gates:
    # ~u = NAND2(u, u) at (400, 85)
    # ~v = NAND2(v, v) at (400, 230)
    # Y = NAND2(~u, ~v) at (530, 155)
    svg += draw_nand2(400, 85, "U5")
    svg += '<polyline points="380,110 390,110 390,100 400,100" class="wire"/>\n'
    svg += '<polyline points="380,110 390,110 390,120 400,120" class="wire"/>\n'

    svg += draw_nand2(400, 230, "U6")
    svg += '<polyline points="380,255 390,255 390,245 400,245" class="wire"/>\n'
    svg += '<polyline points="380,255 390,255 390,265 400,265" class="wire"/>\n'

    svg += draw_nand2(530, 155, "U7")
    svg += '<polyline points="458,110 490,110 490,170 530,170" class="wire"/>\n'
    svg += '<polyline points="458,255 490,255 490,190 530,190" class="wire"/>\n'

    # Output Y
    svg += '<line x1="588" y1="180" x2="680" y2="180" class="wire" style="stroke:#e63946; stroke-width:2.5;"/>\n'
    svg += '<circle cx="680" cy="180" r="4" style="fill:#e63946;"/>\n'
    svg += '<text x="695" y="185" class="out-label">Y = u + v = (A &ne; B)</text>\n'

    # Summary box on the right
    svg += '<rect x="530" y="260" width="280" height="110" rx="6" fill="#f8fafc" stroke="#cbd5e1"/>\n'
    svg += '<text x="545" y="285" style="font-size:12px; font-weight:bold; fill:#1d3557;">Podsumowanie elementów:</text>\n'
    svg += '<text x="545" y="308" style="font-size:11px; fill:#334155;">&bull; 1x bramka XOR (dla bitu starszego A1 &oplus; B1)</text>\n'
    svg += '<text x="545" y="328" style="font-size:11px; fill:#334155;">&bull; 6x bramka NAND 2-wejściowa (7400)</text>\n'
    svg += '<text x="545" y="348" style="font-size:11px; fill:#e63946; font-weight:bold;">&bull; Dokładnie zgodne z ograniczeniami zestawu!</text>\n'

    svg += '</svg>'
    return svg

with open('lab11/schematy/zad2_nand2.svg', 'w', encoding='utf-8') as f:
    f.write(gen_svg_zad2_nand2())
print('Wrote lab11/schematy/zad2_nand2.svg')

with open('lab11/schematy/zad1_nand2.svg', 'w', encoding='utf-8') as f:
    f.write(gen_svg_zad1_nand2())
print('Wrote lab11/schematy/zad1_nand2.svg')
