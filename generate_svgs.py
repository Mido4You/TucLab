import os

def svg_header(w, h, title=""):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="{h}" style="background:#ffffff; font-family: 'Segoe UI', Arial, sans-serif;">
<defs>
  <style>
    .wire {{ stroke: #2b2d42; stroke-width: 2; fill: none; stroke-linecap: round; stroke-linejoin: round; }}
    .bus {{ stroke: #8d99ae; stroke-width: 1.5; stroke-dasharray: 4,4; fill: none; }}
    .gate {{ stroke: #1d3557; stroke-width: 2.2; fill: #f1faee; }}
    .gate-xor {{ stroke: #457b9d; stroke-width: 2.2; fill: #f1faee; }}
    .bubble {{ stroke: #1d3557; stroke-width: 2.2; fill: #f1faee; }}
    .pin-label {{ font-size: 13px; font-weight: bold; fill: #1d3557; }}
    .gate-label {{ font-size: 11px; font-weight: 600; fill: #457b9d; }}
    .title {{ font-size: 16px; font-weight: bold; fill: #1d3557; }}
    .subtitle {{ font-size: 12px; fill: #6c757d; }}
    .dot {{ fill: #1d3557; }}
    .out-label {{ font-size: 14px; font-weight: bold; fill: #e63946; }}
  </style>
</defs>
'''

def draw_nand2(x, y, label="NAND"):
    # inputs at (x, y+15), (x, y+35). output at (x+60, y+25)
    return f'''
    <g>
      <path d="M {x} {y} h 25 a 25 25 0 0 1 0 50 h -25 z" class="gate"/>
      <circle cx="{x+54}" cy="{y+25}" r="4" class="bubble"/>
      <text x="{x+18}" y="{y+29}" class="gate-label">{label}</text>
    </g>'''

def draw_nand3(x, y, label="NAND"):
    # inputs at (x, y+15), (x, y+30), (x, y+45). output at (x+68, y+30)
    return f'''
    <g>
      <path d="M {x} {y} h 28 a 30 30 0 0 1 0 60 h -28 z" class="gate"/>
      <circle cx="{x+62}" cy="{y+30}" r="4" class="bubble"/>
      <text x="{x+18}" y="{y+34}" class="gate-label">{label}</text>
    </g>'''

def draw_nand4(x, y, label="NAND"):
    # inputs at (x, y+15), (x, y+30), (x, y+45), (x, y+60). output at (x+78, y+37.5)
    return f'''
    <g>
      <path d="M {x} {y} h 35 a 37.5 37.5 0 0 1 0 75 h -35 z" class="gate"/>
      <circle cx="{x+76}" cy="{y+37.5}" r="4.5" class="bubble"/>
      <text x="{x+22}" y="{y+42}" class="gate-label">{label}</text>
    </g>'''

def draw_nor2(x, y, label="NOR"):
    # inputs at (x, y+15), (x, y+35). output at (x+62, y+25)
    return f'''
    <g>
      <path d="M {x} {y} Q {x+12} {y+25} {x} {y+50} Q {x+35} {y+48} {x+52} {y+25} Q {x+35} {y+2} {x} {y} Z" class="gate"/>
      <circle cx="{x+56}" cy="{y+25}" r="4" class="bubble"/>
      <text x="{x+18}" y="{y+29}" class="gate-label">{label}</text>
    </g>'''

def draw_nor3(x, y, label="NOR"):
    # inputs at (x, y+15), (x, y+30), (x, y+45). output at (x+70, y+30)
    return f'''
    <g>
      <path d="M {x} {y} Q {x+14} {y+30} {x} {y+60} Q {x+42} {y+58} {x+60} {y+30} Q {x+42} {y+2} {x} {y} Z" class="gate"/>
      <circle cx="{x+65}" cy="{y+30}" r="4.5" class="bubble"/>
      <text x="{x+20}" y="{y+34}" class="gate-label">{label}</text>
    </g>'''

def draw_xor2(x, y, label="XOR"):
    # inputs at (x, y+15), (x, y+35). output at (x+56, y+25)
    return f'''
    <g>
      <path d="M {x-7} {y} Q {x+5} {y+25} {x-7} {y+50}" class="wire"/>
      <path d="M {x} {y} Q {x+12} {y+25} {x} {y+50} Q {x+35} {y+48} {x+52} {y+25} Q {x+35} {y+2} {x} {y} Z" class="gate-xor"/>
      <text x="{x+18}" y="{y+29}" class="gate-label">{label}</text>
    </g>'''

def draw_not(x, y, label="NOT"):
    # input at (x, y+20). output at (x+45, y+20)
    return f'''
    <g>
      <path d="M {x} {y+5} L {x+30} {y+20} L {x} {y+35} Z" class="gate"/>
      <circle cx="{x+34}" cy="{y+20}" r="4" class="bubble"/>
      <text x="{x+8}" y="{y+23}" style="font-size:9px; fill:#457b9d; font-weight:bold;">{label}</text>
    </g>'''

# ----------------- ZADANIE 1 -----------------
# Y = ~A0~B0 + A0B0 + ~A1B1 + A1~B1
# 4 NAND2 gates into 1 NAND4 gate
def gen_zad1():
    svg = svg_header(680, 320, "Zadanie 1")
    svg += '<text x="20" y="30" class="title">Zadanie 1: Suma wielokrotnością 2 lub 3 (NAND-NAND)</text>\n'
    svg += '<text x="20" y="50" class="subtitle">Funkcja: Y = ~A0·~B0 + A0·B0 + ~A1·B1 + A1·~B1 = ~( ~(~A0·~B0) · ~(A0·B0) · ~(~A1·B1) · ~(A1·~B1) )</text>\n'
    
    # 4 NAND gates at x=220, y=70, 130, 190, 250
    ys = [70, 130, 190, 250]
    in_labels = [
        ("~A0", "~B0"),
        ("A0", "B0"),
        ("~A1", "B1"),
        ("A1", "~B1")
    ]
    for i, y in enumerate(ys):
        svg += draw_nand2(220, y, f"U{i+1}")
        # input wires
        l1, l2 = in_labels[i]
        svg += f'<line x1="120" y1="{y+15}" x2="220" y2="{y+15}" class="wire"/>\n'
        svg += f'<line x1="120" y1="{y+35}" x2="220" y2="{y+35}" class="wire"/>\n'
        svg += f'<text x="80" y="{y+19}" class="pin-label">{l1}</text>\n'
        svg += f'<text x="80" y="{y+39}" class="pin-label">{l2}</text>\n'
        svg += f'<circle cx="120" cy="{y+15}" r="3" class="dot"/>\n'
        svg += f'<circle cx="120" cy="{y+35}" r="3" class="dot"/>\n'
    
    # Output NAND4 at x=440, y=130
    # Inputs: (440, 145), (440, 160), (440, 175), (440, 190)
    svg += draw_nand4(440, 130, "U5")
    # connect U1 out (220+58=278, 95) to (440, 145)
    svg += f'<polyline points="278,95 380,95 380,145 440,145" class="wire"/>\n'
    # U2 out (278, 155) to (440, 160)
    svg += f'<polyline points="278,155 360,155 360,160 440,160" class="wire"/>\n'
    # U3 out (278, 215) to (440, 175)
    svg += f'<polyline points="278,215 360,215 360,175 440,175" class="wire"/>\n'
    # U4 out (278, 275) to (440, 190)
    svg += f'<polyline points="278,275 380,275 380,190 440,190" class="wire"/>\n'
    
    # Output wire Y
    svg += f'<line x1="520" y1="167.5" x2="600" y2="167.5" class="wire"/>\n'
    svg += f'<text x="610" y="172" class="out-label">Y (Wielokrotność 2 lub 3)</text>\n'
    svg += '</svg>'
    return svg

# ----------------- ZADANIE 2 -----------------
# Y = ~A0~B0 + A0B0 + A1B1
# 3 NAND2 gates into 1 NAND3 gate
def gen_zad2():
    svg = svg_header(680, 280, "Zadanie 2")
    svg += '<text x="20" y="30" class="title">Zadanie 2: Suma jest potęgą 3 (Y=0 gdy S∈{1,3}, w p.p. Y=1)</text>\n'
    svg += '<text x="20" y="50" class="subtitle">Funkcja: Y = ~A0·~B0 + A0·B0 + A1·B1 = ~( ~(~A0·~B0) · ~(A0·B0) · ~(A1·B1) )</text>\n'
    
    ys = [75, 135, 195]
    in_labels = [
        ("~A0", "~B0"),
        ("A0", "B0"),
        ("A1", "B1")
    ]
    for i, y in enumerate(ys):
        svg += draw_nand2(220, y, f"U{i+1}")
        l1, l2 = in_labels[i]
        svg += f'<line x1="120" y1="{y+15}" x2="220" y2="{y+15}" class="wire"/>\n'
        svg += f'<line x1="120" y1="{y+35}" x2="220" y2="{y+35}" class="wire"/>\n'
        svg += f'<text x="80" y="{y+19}" class="pin-label">{l1}</text>\n'
        svg += f'<text x="80" y="{y+39}" class="pin-label">{l2}</text>\n'
        svg += f'<circle cx="120" cy="{y+15}" r="3" class="dot"/>\n'
        svg += f'<circle cx="120" cy="{y+35}" r="3" class="dot"/>\n'
        
    # Output NAND3 at x=440, y=120
    # inputs at (440, 135), (440, 150), (440, 165)
    svg += draw_nand3(440, 120, "U4")
    svg += f'<polyline points="278,100 370,100 370,135 440,135" class="wire"/>\n'
    svg += f'<line x1="278" y1="160" x2="440" y2="160" class="wire"/>\n'
    svg += f'<polyline points="278,220 370,220 370,165 440,165" class="wire"/>\n'
    
    svg += f'<line x1="508" y1="150" x2="590" y2="150" class="wire"/>\n'
    svg += f'<text x="600" y="155" class="out-label">Y</text>\n'
    svg += '</svg>'
    return svg

# ----------------- ZADANIE 3 -----------------
# Y = ~( ~A1 · A0 · ~B1 · B0 ) = NAND4(~A1, A0, ~B1, B0)
def gen_zad3():
    svg = svg_header(680, 240, "Zadanie 3")
    svg += '<text x="20" y="30" class="title">Zadanie 3: Iloczyn wielokrotnością 2 lub 3 (0 uwzględnione)</text>\n'
    svg += '<text x="20" y="50" class="subtitle">Iloczyn NIE jest wielokrotnością 2 lub 3 tylko dla P=1 (A=1, B=1). Wyjście: Y = ~(~A1 · A0 · ~B1 · B0)</text>\n'
    
    # 1 NAND4 gate at x=300, y=85
    svg += draw_nand4(300, 85, "U1")
    labels = ["~A1", "A0", "~B1", "B0"]
    y_in = [100, 115, 130, 145]
    for i, y in enumerate(y_in):
        svg += f'<line x1="160" y1="{y}" x2="300" y2="{y}" class="wire"/>\n'
        svg += f'<text x="120" y="{y+4}" class="pin-label">{labels[i]}</text>\n'
        svg += f'<circle cx="160" cy="{y}" r="3" class="dot"/>\n'
        
    svg += f'<line x1="382" y1="122.5" x2="480" y2="122.5" class="wire"/>\n'
    svg += f'<text x="490" y="127" class="out-label">Y (Wielokrotność 2 lub 3)</text>\n'
    
    svg += '<text x="20" y="210" style="font-size:12px; fill:#555;">Uwaga: W wariancie wykluczającym 0 z wielokrotności układ przyjmuje postać Y = A0·B1 + A1·B0 + A1·B1 (3x NAND2 + 1x NAND3).</text>\n'
    svg += '</svg>'
    return svg

# ----------------- ZADANIE 4 -----------------
# Y = ~A1~A0 + A1A0 + ~B1~B0 + B1B0
# 4 NAND2 gates into 1 NAND4 gate
def gen_zad4():
    svg = svg_header(680, 320, "Zadanie 4")
    svg += '<text x="20" y="30" class="title">Zadanie 4: Iloczyn potęgą 2 (Y=0 gdy P∈{1,2,4}, w p.p. Y=1)</text>\n'
    svg += '<text x="20" y="50" class="subtitle">Funkcja: Y = ~A1·~A0 + A1·A0 + ~B1·~B0 + B1·B0 = ~( ~(~A1·~A0) · ~(A1·A0) · ~(~B1·~B0) · ~(B1·B0) )</text>\n'
    
    ys = [70, 130, 190, 250]
    in_labels = [
        ("~A1", "~A0"),
        ("A1", "A0"),
        ("~B1", "~B0"),
        ("B1", "B0")
    ]
    for i, y in enumerate(ys):
        svg += draw_nand2(220, y, f"U{i+1}")
        l1, l2 = in_labels[i]
        svg += f'<line x1="120" y1="{y+15}" x2="220" y2="{y+15}" class="wire"/>\n'
        svg += f'<line x1="120" y1="{y+35}" x2="220" y2="{y+35}" class="wire"/>\n'
        svg += f'<text x="80" y="{y+19}" class="pin-label">{l1}</text>\n'
        svg += f'<text x="80" y="{y+39}" class="pin-label">{l2}</text>\n'
        svg += f'<circle cx="120" cy="{y+15}" r="3" class="dot"/>\n'
        svg += f'<circle cx="120" cy="{y+35}" r="3" class="dot"/>\n'
        
    svg += draw_nand4(440, 130, "U5")
    svg += f'<polyline points="278,95 380,95 380,145 440,145" class="wire"/>\n'
    svg += f'<polyline points="278,155 360,155 360,160 440,160" class="wire"/>\n'
    svg += f'<polyline points="278,215 360,215 360,175 440,175" class="wire"/>\n'
    svg += f'<polyline points="278,275 380,275 380,190 440,190" class="wire"/>\n'
    
    svg += f'<line x1="520" y1="167.5" x2="600" y2="167.5" class="wire"/>\n'
    svg += f'<text x="610" y="172" class="out-label">Y</text>\n'
    svg += '</svg>'
    return svg

# ----------------- ZADANIE 5 -----------------
# Gray+3 -> Watts
# W3 = G3 (direct)
# W2 = NOR(G1, G0) = ~G1·~G0
# W1 = NAND(G1, ~G0) = ~G1 + G0
# W0 = NOR(~G2, ~G1) = G2·G1
def gen_zad5():
    svg = svg_header(680, 320, "Zadanie 5")
    svg += '<text x="20" y="30" class="title">Zadanie 5: Translator Gray+3 na Wattsa</text>\n'
    svg += '<text x="20" y="50" class="subtitle">W3 = G3,   W2 = NOR(G1, G0),   W1 = NAND(G1, ~G0),   W0 = NOR(~G2, ~G1)</text>\n'
    
    # W3 wire
    svg += f'<line x1="120" y1="80" x2="520" y2="80" class="wire"/>\n'
    svg += f'<text x="70" y="84" class="pin-label">G3</text>\n'
    svg += f'<circle cx="120" cy="80" r="3" class="dot"/>\n'
    svg += f'<text x="530" y="84" class="out-label">W3</text>\n'
    
    # W2: NOR(G1, G0)
    svg += draw_nor2(280, 110, "U1")
    svg += f'<line x1="120" y1="125" x2="280" y2="125" class="wire"/>\n'
    svg += f'<line x1="120" y1="145" x2="280" y2="145" class="wire"/>\n'
    svg += f'<text x="70" y="129" class="pin-label">G1</text>\n'
    svg += f'<text x="70" y="149" class="pin-label">G0</text>\n'
    svg += f'<circle cx="120" cy="125" r="3" class="dot"/>\n'
    svg += f'<circle cx="120" cy="145" r="3" class="dot"/>\n'
    svg += f'<line x1="340" y1="135" x2="520" y2="135" class="wire"/>\n'
    svg += f'<text x="530" y="139" class="out-label">W2</text>\n'
    
    # W1: NAND(G1, ~G0)
    svg += draw_nand2(280, 175, "U2")
    svg += f'<line x1="120" y1="190" x2="280" y2="190" class="wire"/>\n'
    svg += f'<line x1="120" y1="210" x2="280" y2="210" class="wire"/>\n'
    svg += f'<text x="70" y="194" class="pin-label">G1</text>\n'
    svg += f'<text x="70" y="214" class="pin-label">~G0</text>\n'
    svg += f'<circle cx="120" cy="190" r="3" class="dot"/>\n'
    svg += f'<circle cx="120" cy="210" r="3" class="dot"/>\n'
    svg += f'<line x1="338" y1="200" x2="520" y2="200" class="wire"/>\n'
    svg += f'<text x="530" y="204" class="out-label">W1</text>\n'
    
    # W0: NOR(~G2, ~G1)
    svg += draw_nor2(280, 240, "U3")
    svg += f'<line x1="120" y1="255" x2="280" y2="255" class="wire"/>\n'
    svg += f'<line x1="120" y1="275" x2="280" y2="275" class="wire"/>\n'
    svg += f'<text x="70" y="259" class="pin-label">~G2</text>\n'
    svg += f'<text x="70" y="279" class="pin-label">~G1</text>\n'
    svg += f'<circle cx="120" cy="255" r="3" class="dot"/>\n'
    svg += f'<circle cx="120" cy="275" r="3" class="dot"/>\n'
    svg += f'<line x1="340" y1="265" x2="520" y2="265" class="wire"/>\n'
    svg += f'<text x="530" y="269" class="out-label">W0</text>\n'
    
    svg += '</svg>'
    return svg

# ----------------- ZADANIE 6 -----------------
# Watts -> Gray+3
# G3 = W3
# G2 = NAND(~W1, ~W0) = W1 + W0
# G1 = NAND(W1, ~W0) = ~W1 + W0
# G0 = NOR(W2, ~W1) = ~W2·W1
def gen_zad6():
    svg = svg_header(680, 320, "Zadanie 6")
    svg += '<text x="20" y="30" class="title">Zadanie 6: Translator Wattsa na Gray+3</text>\n'
    svg += '<text x="20" y="50" class="subtitle">G3 = W3,   G2 = NAND(~W1, ~W0),   G1 = NAND(W1, ~W0),   G0 = NOR(W2, ~W1)</text>\n'
    
    # G3 wire
    svg += f'<line x1="120" y1="80" x2="520" y2="80" class="wire"/>\n'
    svg += f'<text x="70" y="84" class="pin-label">W3</text>\n'
    svg += f'<circle cx="120" cy="80" r="3" class="dot"/>\n'
    svg += f'<text x="530" y="84" class="out-label">G3</text>\n'
    
    # G2: NAND(~W1, ~W0)
    svg += draw_nand2(280, 110, "U1")
    svg += f'<line x1="120" y1="125" x2="280" y2="125" class="wire"/>\n'
    svg += f'<line x1="120" y1="145" x2="280" y2="145" class="wire"/>\n'
    svg += f'<text x="70" y="129" class="pin-label">~W1</text>\n'
    svg += f'<text x="70" y="149" class="pin-label">~W0</text>\n'
    svg += f'<circle cx="120" cy="125" r="3" class="dot"/>\n'
    svg += f'<circle cx="120" cy="145" r="3" class="dot"/>\n'
    svg += f'<line x1="338" y1="135" x2="520" y2="135" class="wire"/>\n'
    svg += f'<text x="530" y="139" class="out-label">G2</text>\n'
    
    # G1: NAND(W1, ~W0)
    svg += draw_nand2(280, 175, "U2")
    svg += f'<line x1="120" y1="190" x2="280" y2="190" class="wire"/>\n'
    svg += f'<line x1="120" y1="210" x2="280" y2="210" class="wire"/>\n'
    svg += f'<text x="70" y="194" class="pin-label">W1</text>\n'
    svg += f'<text x="70" y="214" class="pin-label">~W0</text>\n'
    svg += f'<circle cx="120" cy="190" r="3" class="dot"/>\n'
    svg += f'<circle cx="120" cy="210" r="3" class="dot"/>\n'
    svg += f'<line x1="338" y1="200" x2="520" y2="200" class="wire"/>\n'
    svg += f'<text x="530" y="204" class="out-label">G1</text>\n'
    
    # G0: NOR(W2, ~W1)
    svg += draw_nor2(280, 240, "U3")
    svg += f'<line x1="120" y1="255" x2="280" y2="255" class="wire"/>\n'
    svg += f'<line x1="120" y1="275" x2="280" y2="275" class="wire"/>\n'
    svg += f'<text x="70" y="259" class="pin-label">W2</text>\n'
    svg += f'<text x="70" y="279" class="pin-label">~W1</text>\n'
    svg += f'<circle cx="120" cy="255" r="3" class="dot"/>\n'
    svg += f'<circle cx="120" cy="275" r="3" class="dot"/>\n'
    svg += f'<line x1="340" y1="265" x2="520" y2="265" class="wire"/>\n'
    svg += f'<text x="530" y="269" class="out-label">G0</text>\n'
    
    svg += '</svg>'
    return svg

# ----------------- ZADANIE 7 -----------------
# 1 XOR gate + 3 NAND2 + 1 NAND3
# eq = ~p ^ q  (XOR between ~p and q)
# Y = ~( ~(eq·a) · ~(eq·b) · ~(a·b) )
def gen_zad7():
    svg = svg_header(680, 320, "Zadanie 7")
    svg += '<text x="20" y="30" class="title">Zadanie 7: Układ programowalny (p=q -> OR(a,b), p!=q -> AND(a,b))</text>\n'
    svg += '<text x="20" y="50" class="subtitle">Sygnał równości eq = ~p ⊕ q (1 bramka XOR). Realizacja wyjścia: Y = NAND3( NAND(eq,a), NAND(eq,b), NAND(a,b) )</text>\n'
    
    # XOR gate at x=140, y=80
    svg += draw_xor2(140, 80, "U1")
    svg += f'<line x1="50" y1="95" x2="140" y2="95" class="wire"/>\n'
    svg += f'<line x1="50" y1="115" x2="140" y2="115" class="wire"/>\n'
    svg += f'<text x="20" y="99" class="pin-label">~p</text>\n'
    svg += f'<text x="25" y="119" class="pin-label">q</text>\n'
    svg += f'<circle cx="50" cy="95" r="3" class="dot"/>\n'
    svg += f'<circle cx="50" cy="115" r="3" class="dot"/>\n'
    
    # eq wire from (196, 105) branching down
    svg += f'<line x1="196" y1="105" x2="250" y2="105" class="wire"/>\n'
    svg += f'<text x="210" y="100" style="font-size:11px; fill:#e63946; font-weight:bold;">eq</text>\n'
    svg += f'<polyline points="250,105 250,205" class="wire"/>\n'
    svg += f'<circle cx="250" cy="105" r="3" class="dot"/>\n'
    svg += f'<circle cx="250" cy="155" r="3" class="dot"/>\n'
    svg += f'<circle cx="250" cy="205" r="3" class="dot"/>\n'
    
    # 3 NAND2 gates at x=310, y=140, 190, 240
    # U2: NAND(eq, a)
    svg += draw_nand2(310, 140, "U2")
    svg += f'<line x1="250" y1="155" x2="310" y2="155" class="wire"/>\n'
    svg += f'<line x1="180" y1="175" x2="310" y2="175" class="wire"/>\n'
    svg += f'<text x="160" y="179" class="pin-label">a</text>\n'
    svg += f'<circle cx="180" cy="175" r="3" class="dot"/>\n'
    
    # U3: NAND(eq, b)
    svg += draw_nand2(310, 195, "U3")
    svg += f'<line x1="250" y1="205" x2="310" y2="205" class="wire"/>\n'
    svg += f'<line x1="180" y1="230" x2="310" y2="230" class="wire"/>\n'
    svg += f'<text x="160" y="234" class="pin-label">b</text>\n'
    svg += f'<circle cx="180" cy="230" r="3" class="dot"/>\n'
    
    # U4: NAND(a, b)
    svg += draw_nand2(310, 250, "U4")
    # tap a and b
    svg += f'<polyline points="180,175 180,265 310,265" class="wire"/>\n'
    svg += f'<polyline points="180,230 190,230 190,285 310,285" class="wire"/>\n'
    svg += f'<circle cx="180" cy="230" r="3" class="dot"/>\n'
    
    # Output NAND3 at x=490, y=190
    svg += draw_nand3(490, 190, "U5")
    svg += f'<polyline points="368,165 440,165 440,205 490,205" class="wire"/>\n'
    svg += f'<line x1="368" y1="220" x2="490" y2="220" class="wire"/>\n'
    svg += f'<polyline points="368,275 440,275 440,235 490,235" class="wire"/>\n'
    
    svg += f'<line x1="558" y1="220" x2="620" y2="220" class="wire"/>\n'
    svg += f'<text x="630" y="225" class="out-label">Y</text>\n'
    
    svg += '</svg>'
    return svg

# ----------------- ZADANIE 8 -----------------
# BCD 8421 -> U9 (9's complement)
# Y3 = NOR(A, B, C)
# Y2 = XOR(B, C)
# Y1 = C (wire)
# Y0 = ~D (wire from inverted D)
def gen_zad8():
    svg = svg_header(680, 320, "Zadanie 8")
    svg += '<text x="20" y="30" class="title">Zadanie 8: Translator BCD 8421 na kod uzupełnienia do 9</text>\n'
    svg += '<text x="20" y="50" class="subtitle">Y3 = NOR3(A, B, C),   Y2 = XOR(B, C),   Y1 = C (bezpośrednio),   Y0 = ~D (z wejścia zanegowanego)</text>\n'
    
    # Y3: NOR3(A, B, C) at x=280, y=70
    svg += draw_nor3(280, 70, "U1")
    svg += f'<line x1="120" y1="85" x2="280" y2="85" class="wire"/>\n'
    svg += f'<line x1="120" y1="100" x2="280" y2="100" class="wire"/>\n'
    svg += f'<line x1="120" y1="115" x2="280" y2="115" class="wire"/>\n'
    svg += f'<text x="80" y="89" class="pin-label">A</text>\n'
    svg += f'<text x="80" y="104" class="pin-label">B</text>\n'
    svg += f'<text x="80" y="119" class="pin-label">C</text>\n'
    svg += f'<circle cx="120" cy="85" r="3" class="dot"/>\n'
    svg += f'<circle cx="120" cy="100" r="3" class="dot"/>\n'
    svg += f'<circle cx="120" cy="115" r="3" class="dot"/>\n'
    svg += f'<line x1="350" y1="100" x2="520" y2="100" class="wire"/>\n'
    svg += f'<text x="530" y="105" class="out-label">Y3</text>\n'
    
    # Y2: XOR(B, C) at x=280, y=145
    svg += draw_xor2(280, 145, "U2")
    # tap B and C
    svg += f'<polyline points="150,100 150,160 280,160" class="wire"/>\n'
    svg += f'<polyline points="170,115 170,180 280,180" class="wire"/>\n'
    svg += f'<circle cx="150" cy="100" r="3" class="dot"/>\n'
    svg += f'<circle cx="170" cy="115" r="3" class="dot"/>\n'
    svg += f'<line x1="336" y1="170" x2="520" y2="170" class="wire"/>\n'
    svg += f'<text x="530" y="175" class="out-label">Y2</text>\n'
    
    # Y1: C direct
    svg += f'<polyline points="170,115 170,225 520,225" class="wire"/>\n'
    svg += f'<text x="530" y="230" class="out-label">Y1 ( = C )</text>\n'
    
    # Y0: ~D direct
    svg += f'<line x1="120" y1="275" x2="520" y2="275" class="wire"/>\n'
    svg += f'<text x="75" y="279" class="pin-label">~D</text>\n'
    svg += f'<circle cx="120" cy="275" r="3" class="dot"/>\n'
    svg += f'<text x="530" y="280" class="out-label">Y0 ( = ~D )</text>\n'
    
    svg += '</svg>'
    return svg

# Generate all
files = {
    'lab1/schematy/zad1.svg': gen_zad1(),
    'lab1/schematy/zad2.svg': gen_zad2(),
    'lab1/schematy/zad3.svg': gen_zad3(),
    'lab1/schematy/zad4.svg': gen_zad4(),
    'lab1/schematy/zad5.svg': gen_zad5(),
    'lab1/schematy/zad6.svg': gen_zad6(),
    'lab1/schematy/zad7.svg': gen_zad7(),
    'lab1/schematy/zad8.svg': gen_zad8()
}

for path, content in files.items():
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f'Wrote {path}')
