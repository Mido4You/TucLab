#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generator wektorowych schematów SVG oraz wykresów czasowych dla Ćwiczenia 3:
Elementarne automaty sekwencyjne (Teoria Układów Cyfrowych - TUC).
Generuje dedykowane schematy dla Zadań 1, 2, 3, 4, 5, 6.
"""

import subprocess
import os

def test_svg(svg_path, png_path):
    cmd = f'rsvg-convert -o "{png_path}" "{svg_path}"'
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if res.returncode != 0:
        print(f"Error converting {svg_path}: {res.stderr}")
    else:
        print(f"Successfully converted {svg_path} -> {png_path}")

def generate_svg_zad1():
    # Zadanie 1: Przerzutnik synchroniczny JK
    svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 620" width="100%" height="620" style="background:#ffffff; font-family: 'Segoe UI', -apple-system, Arial, sans-serif;">
<defs>
  <style>
    .title { font-size: 16px; font-weight: bold; fill: #1d3557; }
    .subtitle { font-size: 12px; fill: #457b9d; }
    .sig-name { font-size: 13px; font-weight: bold; fill: #2b2d42; }
    .sig-clk { stroke: #028090; stroke-width: 2.2; fill: none; }
    .sig-j { stroke: #3a86ff; stroke-width: 2.2; fill: none; }
    .sig-k { stroke: #3a86ff; stroke-width: 2.2; fill: none; }
    .sig-q-pos { stroke: #e63946; stroke-width: 2.5; fill: none; }
    .sig-q-neg { stroke: #8338ec; stroke-width: 2.5; fill: none; }
    .sig-q-lvl { stroke: #2a9d8f; stroke-width: 2.5; fill: none; }
    .sig-q-ms { stroke: #f77f00; stroke-width: 2.5; fill: none; }
    .edge-line { stroke: #cbd5e1; stroke-width: 1.5; stroke-dasharray: 2,2; }
    .note-hdr { font-size: 12px; font-weight: bold; fill: #1e293b; }
    .note-txt { font-size: 10.5px; fill: #475569; }
  </style>
</defs>

<!-- Naglowek -->
<text x="30" y="32" class="title">Zadanie 1: Przerzutnik synchroniczny JK &#8212; Wykresy czasowe rozpoznawania trybu wyzwalania</text>
<text x="30" y="52" class="subtitle">Weryfikacja tryb&#243;w: wyzwalanie poziomem, wyzwalanie zboczem, wyzwalanie dwustopniowe (z problemem &#8222;&#322;apania 1&#8221; i &#8222;&#322;apania 0&#8221;)</text>

<!-- Osie czasu t0..t9 -->
'''
    x_steps = [180 + i * 65 for i in range(10)]
    for idx, x in enumerate(x_steps):
        svg += f'<line x1="{x}" y1="85" x2="{x}" y2="570" class="edge-line"/>\n'
        svg += f'<text x="{x}" y="80" font-size="10" fill="#94a3b8" text-anchor="middle">t{idx}</text>\n'

    # 1. C (Zegar)
    svg += '<text x="160" y="125" class="sig-name" text-anchor="end" style="fill:#028090;">C (zegar)</text>\n'
    clk_pts = "180,135 245,135 245,110 310,110 310,135 375,135 375,110 440,110 440,135 505,135 505,110 570,110 570,135 635,135 635,110 700,110 700,135 765,135"
    svg += f'<polyline points="{clk_pts}" class="sig-clk"/>\n'

    # 2. Wejscie J
    svg += '<text x="160" y="195" class="sig-name" text-anchor="end" style="fill:#3a86ff;">Wej&#347;cie J</text>\n'
    j_pts = "180,205 280,205 280,180 410,180 410,205 488,205 488,180 535,180 535,205 765,205"
    svg += f'<polyline points="{j_pts}" class="sig-j"/>\n'

    # 3. Wejscie K
    svg += '<text x="160" y="265" class="sig-name" text-anchor="end" style="fill:#3a86ff;">Wej&#347;cie K</text>\n'
    k_pts = "180,275 570,275 570,250 660,250 660,275 765,275"
    svg += f'<polyline points="{k_pts}" class="sig-k"/>\n'

    # 4. Q (Wyzwalanie zboczem narastajacym)
    svg += '<text x="160" y="335" class="sig-name" text-anchor="end" style="fill:#e63946;">Q (zboczem &#8593;)</text>\n'
    q_pos_pts = "180,345 375,345 375,320 635,320 635,345 765,345"
    svg += f'<polyline points="{q_pos_pts}" class="sig-q-pos"/>\n'

    # 5. Q (Wyzwalanie zboczem opadajacym)
    svg += '<text x="160" y="405" class="sig-name" text-anchor="end" style="fill:#8338ec;">Q (zboczem &#8595;)</text>\n'
    q_neg_pts = "180,415 310,415 310,390 700,390 700,415 765,415"
    svg += f'<polyline points="{q_neg_pts}" class="sig-q-neg"/>\n'

    # 6. Q (Wyzwalanie poziomem)
    svg += '<text x="160" y="475" class="sig-name" text-anchor="end" style="fill:#2a9d8f;">Q (poziomem)</text>\n'
    q_lvl_pts = "180,485 280,485 280,460 635,460 635,485 765,485"
    svg += f'<polyline points="{q_lvl_pts}" class="sig-q-lvl"/>\n'

    # 7. Q (Wyzwalanie dwustopniowe z problemem lapania 1)
    svg += '<text x="160" y="545" class="sig-name" text-anchor="end" style="fill:#f77f00;">Q (dwustopniowe)</text>\n'
    q_ms_pts = "180,555 310,555 310,530 700,530 700,555 765,555"
    svg += f'<polyline points="{q_ms_pts}" class="sig-q-ms"/>\n'

    # Prawa kolumna: Procedura laboratoryjna
    svg += '''
<rect x="785" y="85" width="295" height="495" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
<text x="800" y="112" class="note-hdr" style="fill:#1d3557;">Procedura rozpoznawania:</text>

<text x="800" y="135" class="note-hdr" style="font-size:11px; fill:#028090;">1. Wyzwalanie zboczem vs poziomem:</text>
<text x="800" y="152" class="note-txt">&#8226; Ustaw sta&#322;y stan zegara C = 1.</text>
<text x="800" y="167" class="note-txt">&#8226; Zmieniaj wej&#347;cia J i K (0 &#8596; 1).</text>
<text x="800" y="182" class="note-txt" fill="#334155;">&#8594; Je&#347;li Q zmienia si&#281; przy sta&#322;ym C=1:</text>
<text x="810" y="196" class="note-txt"><tspan font-weight="bold">wyzwalanie poziomem</tspan>.</text>
<text x="800" y="211" class="note-txt" fill="#334155;">&#8594; Je&#347;li Q nie reaguje: <tspan font-weight="bold">wyzwalanie zboczem</tspan></text>
<text x="810" y="225" class="note-txt">lub wyzwalanie dwustopniowe.</text>

<text x="800" y="248" class="note-hdr" style="font-size:11px; fill:#028090;">2. Polaryzacja zbocza:</text>
<text x="800" y="265" class="note-txt">&#8226; Ustaw J=1, K=0 przy Q=0.</text>
<text x="800" y="278" class="note-txt">&#8226; Naci&#347;nij i pu&#347;&#263; przycisk zegara C:</text>
<text x="800" y="293" class="note-txt" fill="#334155;">&#8594; Prze&#322;&#261;czenie przy wci&#347;ni&#281;ciu (0 &#8594; 1):</text>
<text x="810" y="307" class="note-txt" fill="#e63946;"><tspan font-weight="bold">wyzwalanie zboczem narastaj&#261;cym (&#8593;)</tspan>.</text>
<text x="800" y="322" class="note-txt" fill="#334155;">&#8594; Prze&#322;&#261;czenie przy puszczeniu (1 &#8594; 0):</text>
<text x="810" y="336" class="note-txt" fill="#8338ec;"><tspan font-weight="bold">wyzwalanie zboczem opadaj&#261;cym (&#8595;)</tspan>.</text>

<text x="800" y="360" class="note-hdr" style="font-size:11px; fill:#028090;">3. Wyzwalanie dwustopniowe (&#8222;&#322;apanie 1&#8221;):</text>
<text x="800" y="377" class="note-txt">&#8226; Ustaw Q=0, K=0.</text>
<text x="800" y="392" class="note-txt">&#8226; Wci&#347;nij i trzymaj przycisk zegara C = 1.</text>
<text x="800" y="407" class="note-txt">&#8226; Daj kr&#243;tki impuls J (0 &#8594; 1 &#8594; 0).</text>
<text x="800" y="422" class="note-txt">&#8226; Dopiero teraz pu&#347;&#263; zegar (1 &#8594; 0):</text>
<text x="800" y="437" class="note-txt" fill="#334155;">&#8594; Je&#347;li Q wskoczy&#322;o na 1 mimo J=0 przy zboczu:</text>
<text x="810" y="451" class="note-txt"><tspan font-weight="bold" fill="#f77f00;">wyzwalanie dwustopniowe z problemem &#8222;&#322;apania 1&#8221;</tspan>.</text>
<text x="800" y="468" class="note-txt" fill="#334155;">&#8594; Je&#347;li Q=0: uk&#322;ad czysto zboczowy.</text>

<rect x="795" y="495" width="275" height="75" rx="5" fill="#fef2f2" stroke="#fecaca"/>
<text x="805" y="513" font-size="10.5" font-weight="bold" fill="#991b1b;">Stanowisko laboratoryjne:</text>
<text x="805" y="529" font-size="9.5" fill="#7f1d1d;"><tspan font-weight="bold">Panel 37 (JK-MS)</tspan> realizuje wyzwalanie</text>
<text x="805" y="543" font-size="9.5" fill="#7f1d1d;">dwustopniowe (ze zjawiskiem &#8222;&#322;apania 1&#8221;).</text>
'''
    svg += '</svg>'
    return svg

def generate_svg_zad2():
    # Zadanie 2: Przerzutnik synchroniczny D
    svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 620" width="100%" height="620" style="background:#ffffff; font-family: 'Segoe UI', -apple-system, Arial, sans-serif;">
<defs>
  <style>
    .title { font-size: 16px; font-weight: bold; fill: #1d3557; }
    .subtitle { font-size: 12px; fill: #457b9d; }
    .sig-name { font-size: 13px; font-weight: bold; fill: #2b2d42; }
    .sig-clk { stroke: #028090; stroke-width: 2.2; fill: none; }
    .sig-d { stroke: #3a86ff; stroke-width: 2.2; fill: none; }
    .sig-q-pos { stroke: #e63946; stroke-width: 2.5; fill: none; }
    .sig-q-neg { stroke: #8338ec; stroke-width: 2.5; fill: none; }
    .sig-q-lvl { stroke: #2a9d8f; stroke-width: 2.5; fill: none; }
    .edge-line { stroke: #cbd5e1; stroke-width: 1.5; stroke-dasharray: 2,2; }
    .note-hdr { font-size: 12px; font-weight: bold; fill: #1e293b; }
    .note-txt { font-size: 10.5px; fill: #475569; }
  </style>
</defs>

<!-- Naglowek -->
<text x="30" y="32" class="title">Zadanie 2: Przerzutnik synchroniczny D &#8212; Wykresy czasowe rozpoznawania trybu wyzwalania</text>
<text x="30" y="52" class="subtitle">Weryfikacja tryb&#243;w: wyzwalanie zboczem narastaj&#261;cym (Panel 38), zboczem opadaj&#261;cym oraz wyzwalanie poziomem</text>

<!-- Osie czasu t0..t9 -->
'''
    x_steps = [180 + i * 65 for i in range(10)]
    for idx, x in enumerate(x_steps):
        svg += f'<line x1="{x}" y1="85" x2="{x}" y2="570" class="edge-line"/>\n'
        svg += f'<text x="{x}" y="80" font-size="10" fill="#94a3b8" text-anchor="middle">t{idx}</text>\n'

    # 1. C (Zegar)
    svg += '<text x="160" y="125" class="sig-name" text-anchor="end" style="fill:#028090;">C (zegar)</text>\n'
    clk_pts = "180,135 245,135 245,110 310,110 310,135 375,135 375,110 440,110 440,135 505,135 505,110 570,110 570,135 635,135 635,110 700,110 700,135 765,135"
    svg += f'<polyline points="{clk_pts}" class="sig-clk"/>\n'

    # 2. Wejscie D
    svg += '<text x="160" y="210" class="sig-name" text-anchor="end" style="fill:#3a86ff;">Wej&#347;cie D</text>\n'
    d_pts = "180,225 280,225 280,195 345,195 345,225 410,225 410,195 475,195 475,225 520,225 520,195 625,195 625,225 765,225"
    svg += f'<polyline points="{d_pts}" class="sig-d"/>\n'

    # 3. Q (Wyzwalanie zboczem narastajacym)
    svg += '<text x="160" y="315" class="sig-name" text-anchor="end" style="fill:#e63946;">Q (zboczem &#8593;)</text>\n'
    q_pos_pts = "180,335 375,335 375,305 505,305 505,335 635,335 635,305 765,305"
    svg += f'<polyline points="{q_pos_pts}" class="sig-q-pos"/>\n'

    # 4. Q (Wyzwalanie zboczem opadajacym)
    svg += '<text x="160" y="415" class="sig-name" text-anchor="end" style="fill:#8338ec;">Q (zboczem &#8595;)</text>\n'
    q_neg_pts = "180,430 310,430 310,400 440,400 440,430 570,430 570,400 765,400"
    svg += f'<polyline points="{q_neg_pts}" class="sig-q-neg"/>\n'

    # 5. Q (Wyzwalanie poziomem)
    svg += '<text x="160" y="515" class="sig-name" text-anchor="end" style="fill:#2a9d8f;">Q (poziomem)</text>\n'
    q_lvl_pts = "180,530 280,530 280,500 410,500 410,530 520,530 520,500 765,500"
    svg += f'<polyline points="{q_lvl_pts}" class="sig-q-lvl"/>\n'

    # Prawa kolumna: Procedura laboratoryjna
    svg += '''
<rect x="785" y="85" width="295" height="495" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
<text x="800" y="112" class="note-hdr" style="fill:#1d3557;">Procedura rozpoznawania:</text>

<text x="800" y="135" class="note-hdr" style="font-size:11px; fill:#028090;">1. Wyzwalanie poziomem vs zboczem:</text>
<text x="800" y="152" class="note-txt">1. Wymu&#347; na wej&#347;ciu zegara sta&#322;e C = 1.</text>
<text x="800" y="167" class="note-txt">2. Prze&#322;&#261;czaj wej&#347;cie D (0 &#8596; 1).</text>
<text x="800" y="182" class="note-txt" fill="#334155;">&#8594; Je&#347;li dioda Q zmienia si&#281; wraz z D:</text>
<text x="810" y="196" class="note-txt"><tspan font-weight="bold">wyzwalanie poziomem</tspan>.</text>
<text x="800" y="211" class="note-txt" fill="#334155;">&#8594; Je&#347;li dioda Q nie reaguje: uk&#322;ad realizuje</text>
<text x="810" y="225" class="note-txt"><tspan font-weight="bold">wyzwalanie zboczem</tspan>.</text>

<text x="800" y="255" class="note-hdr" style="font-size:11px; fill:#028090;">2. Polaryzacja zbocza:</text>
<text x="800" y="272" class="note-txt">1. Ustaw D=1 (gdy Q=0).</text>
<text x="800" y="287" class="note-txt">2. Naci&#347;nij przycisk zegara C (0 &#8594; 1):</text>
<text x="800" y="302" class="note-txt" fill="#334155;">&#8594; Zapalenie Q w momencie wci&#347;ni&#281;cia:</text>
<text x="810" y="316" class="note-txt" fill="#e63946;"><tspan font-weight="bold">wyzwalanie zboczem narastaj&#261;cym (&#8593;)</tspan></text>
<text x="810" y="330" class="note-txt">(cecha uk&#322;adu na <tspan font-weight="bold">Panelu 38</tspan>).</text>
<text x="800" y="348" class="note-txt">3. Je&#347;li Q zapala si&#281; przy puszczeniu:</text>
<text x="810" y="362" class="note-txt" fill="#8338ec;"><tspan font-weight="bold">wyzwalanie zboczem opadaj&#261;cym (&#8595;)</tspan>.</text>

<rect x="795" y="420" width="275" height="150" rx="6" fill="#eff6ff" stroke="#bfdbfe"/>
<text x="805" y="442" font-size="11" font-weight="bold" fill="#1e40af;">Brak problemu &#8222;&#322;apania 1&#8221;:</text>
<text x="805" y="462" class="note-txt">W przerzutniku D wej&#347;cie D steruje</text>
<text x="805" y="477" class="note-txt">symetrycznie obiema ga&#322;&#281;ziami uk&#322;adu.</text>
<text x="805" y="492" class="note-txt">Dlatego nie wyst&#281;puje w nim asymetryczne</text>
<text x="805" y="507" class="note-txt">zjawisko &#8222;&#322;apania 1&#8221; i &#8222;&#322;apania 0&#8221;.</text>
'''
    svg += '</svg>'
    return svg

def generate_svg_zad3():
    # Zadanie 3: Asynchroniczne wejscia PRESET i CLEAR w przerzutniku D (Panel 38)
    svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 620" width="100%" height="620" style="background:#ffffff; font-family: 'Segoe UI', -apple-system, Arial, sans-serif;">
<defs>
  <style>
    .title { font-size: 16px; font-weight: bold; fill: #1d3557; }
    .subtitle { font-size: 12px; fill: #457b9d; }
    .sig-name { font-size: 13px; font-weight: bold; fill: #2b2d42; }
    .pin-name { font-size: 11px; font-weight: bold; fill: #2b2d42; }
    .note-hdr { font-size: 12px; font-weight: bold; fill: #1e293b; }
    .note-txt { font-size: 10.5px; fill: #475569; }
    .wire { stroke: #2b2d42; stroke-width: 2; fill: none; }
    .edge-line { stroke: #cbd5e1; stroke-width: 1.5; stroke-dasharray: 2,2; }
    .sig-pre { stroke: #e63946; stroke-width: 2.2; fill: none; }
    .sig-clr { stroke: #028090; stroke-width: 2.2; fill: none; }
    .sig-clk { stroke: #8d99ae; stroke-width: 1.8; fill: none; }
    .sig-q { stroke: #3a86ff; stroke-width: 2.5; fill: none; }
    .sig-qn { stroke: #f77f00; stroke-width: 2.2; fill: none; }
  </style>
</defs>

<!-- Naglowek -->
<text x="30" y="32" class="title">Zadanie 3: Asynchroniczne wej&#347;cia do przerzutnika synchronicznego typu D (Panel 38)</text>
<text x="30" y="52" class="subtitle">Badanie poziomu aktywno&#347;ci wej&#347;&#263; (~S, ~R), nadrz&#281;dno&#347;ci wzgl&#281;dem zegara oraz wej&#347;cia dominuj&#261;cego</text>

<!-- BLOK PRZERZUTNIKA D PO LEWEJ -->
<rect x="40" y="105" width="150" height="180" rx="8" fill="#f8fafc" stroke="#1d3557" stroke-width="2"/>
<text x="115" y="130" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d3557;">Przerzutnik D</text>
<text x="115" y="145" text-anchor="middle" font-size="9.5" fill="#64748b;">(Panel 38)</text>

<!-- Wejscie asynchroniczne ~S na gorze (z inwersja) -->
<line x1="115" y1="75" x2="115" y2="101" class="wire" stroke="#e63946"/>
<circle cx="115" cy="101" r="3.5" fill="none" stroke="#e63946" stroke-width="2"/>
<text x="115" y="68" text-anchor="middle" font-size="11" font-weight="bold" fill="#e63946;">~S (PRESET)</text>

<!-- Wejscie asynchroniczne ~R na dole (z inwersja) -->
<line x1="115" y1="315" x2="115" y2="289" class="wire" stroke="#028090"/>
<circle cx="115" cy="289" r="3.5" fill="none" stroke="#028090" stroke-width="2"/>
<text x="115" y="330" text-anchor="middle" font-size="11" font-weight="bold" fill="#028090;">~R (CLEAR)</text>

<!-- Wejscia synchroniczne: D, C -->
<line x1="15" y1="175" x2="40" y2="175" class="wire"/>
<text x="48" y="179" class="pin-name">D</text>

<polyline points="40,215 50,220 40,225" fill="none" stroke="#2b2d42" stroke-width="1.8"/>
<line x1="15" y1="220" x2="40" y2="220" class="wire"/>
<text x="55" y="224" class="pin-name">C</text>

<!-- Wyjscia Q i ~Q po prawej -->
<line x1="190" y1="175" x2="220" y2="175" class="wire"/>
<text x="180" y="179" class="pin-name" text-anchor="end">Q</text>

<circle cx="194" cy="220" r="3.5" fill="none" stroke="#2b2d42" stroke-width="1.8"/>
<line x1="198" y1="220" x2="220" y2="220" class="wire"/>
<text x="180" y="224" class="pin-name" text-anchor="end">~Q</text>

<!-- Karta informacyjna na dole po lewej -->
<rect x="15" y="355" width="165" height="235" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2"/>
<text x="24" y="375" font-size="10.5" font-weight="bold" fill="#1d3557;">Stanowisko (Panel 38):</text>
<text x="24" y="396" font-size="9.5" font-weight="bold" fill="#028090;">Wej&#347;cia asynchroniczne:</text>
<text x="28" y="414" font-size="8.5" fill="#334155;">&#8226; ~S (g&#243;ra): Ustawienie Q=1</text>
<text x="28" y="430" font-size="8.5" fill="#334155;">&#8226; ~R (d&#243;&#322;): Kasowanie Q=0</text>
<text x="28" y="446" font-size="8.5" fill="#334155;">&#8226; Aktywne stanem 0 (GND)</text>

<text x="24" y="475" font-size="9.5" font-weight="bold" fill="#e63946;">Praca normalna:</text>
<text x="28" y="493" font-size="8.5" fill="#334155;">&#8226; Podepnij ~S i ~R do +5V (1)</text>

<rect x="20" y="525" width="155" height="55" rx="4" fill="#fef9c3" stroke="#fde047"/>
<text x="25" y="542" font-size="9" font-weight="bold" fill="#854d0e;">Zasada pracowni:</text>
<text x="25" y="557" font-size="8" fill="#713f12;">Wej&#347;cia ~S i ~R ignoruj&#261;</text>
<text x="25" y="570" font-size="8" fill="#713f12;">zegar C oraz wej&#347;cie D!</text>

<!-- WYKRES CZASOWY PO PRAWEJ -->
'''
    x_steps = [270 + i * 50 for i in range(10)]
    for idx, x in enumerate(x_steps):
        svg += f'<line x1="{x}" y1="85" x2="{x}" y2="580" class="edge-line"/>\n'
        svg += f'<text x="{x}" y="80" font-size="10" fill="#94a3b8" text-anchor="middle">t{idx}</text>\n'

    # Zegar C
    svg += '<text x="250" y="125" class="sig-name" text-anchor="end" style="fill:#8d99ae;">C (zegar)</text>\n'
    clk_pts = "270,135 295,135 295,115 320,115 320,135 345,135 345,115 370,115 370,135 395,135 395,115 420,115 420,135 445,135 445,115 470,115 470,135 495,135 495,115 520,115 520,135 545,135 545,115 570,115 570,135 595,135 595,115 620,115 620,135 645,135 645,115 670,115 670,135 720,135"
    svg += f'<polyline points="{clk_pts}" class="sig-clk"/>\n'

    # ~S
    svg += '<text x="250" y="195" class="sig-name" text-anchor="end" style="fill:#e63946;">~S</text>\n'
    pre_pts = "270,180 320,180 320,205 370,205 370,180 520,180 520,205 620,205 620,180 720,180"
    svg += f'<polyline points="{pre_pts}" class="sig-pre"/>\n'

    # ~R
    svg += '<text x="250" y="265" class="sig-name" text-anchor="end" style="fill:#028090;">~R</text>\n'
    clr_pts = "270,250 420,250 420,275 470,275 470,250 520,250 520,275 620,275 620,250 720,250"
    svg += f'<polyline points="{clr_pts}" class="sig-clr"/>\n'

    # Wyjscie Q
    svg += '<text x="250" y="355" class="sig-name" text-anchor="end" style="fill:#3a86ff;">Wyj&#347;cie Q</text>\n'
    q_pts = "270,365 320,365 320,340 420,340 420,365 520,365 520,340 720,340"
    svg += f'<polyline points="{q_pts}" class="sig-q"/>\n'

    # Wyjscie ~Q
    svg += '<text x="250" y="445" class="sig-name" text-anchor="end" style="fill:#f77f00;">Wyj&#347;cie ~Q</text>\n'
    qn_pts = "270,430 320,430 320,455 420,455 420,430 520,430 520,430 620,430 620,455 720,455"
    svg += f'<polyline points="{qn_pts}" class="sig-qn"/>\n'

    # Podswietlenie stanu niestabilnego / dominacji t5..t7
    svg += '<rect x="520" y="85" width="100" height="495" fill="#fee2e2" opacity="0.35"/>\n'
    svg += '<text x="570" y="102" font-size="9" font-weight="bold" fill="#dc2626" text-anchor="middle">~S=0 i ~R=0</text>\n'
    svg += '<text x="570" y="495" font-size="9" font-weight="bold" fill="#dc2626" text-anchor="middle">Q = 1 i ~Q = 1 !</text>\n'
    svg += '<text x="570" y="510" font-size="8" fill="#991b1b" text-anchor="middle">(Stan wewn. sprzeczny)</text>\n'

    # Prawa kolumna
    svg += '''
<rect x="745" y="85" width="335" height="495" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
<text x="760" y="112" class="note-hdr" style="fill:#1d3557;">Odpowiedzi na pytania z polecenia 3:</text>

<text x="760" y="135" class="note-hdr" style="font-size:11px; fill:#028090;">1. Poziom aktywno&#347;ci wej&#347;&#263;:</text>
<text x="760" y="152" class="note-txt">&#8226; Wej&#347;cia ~S i ~R s&#261; <tspan font-weight="bold" fill="#e63946;">aktywne poziomem niskim</tspan></text>
<text x="770" y="167" class="note-txt">(stanem logicznym 0 / 0 V / zwarcie do masy).</text>
<text x="760" y="182" class="note-txt">&#8226; Stan spoczynkowy (brak dzia&#322;ania): <tspan font-weight="bold">~S = 1, ~R = 1</tspan>.</text>

<text x="760" y="215" class="note-hdr" style="font-size:11px; fill:#028090;">2. Nadrz&#281;dno&#347;&#263; wzgl&#281;dem wej&#347;&#263; synchronicznych:</text>
<text x="760" y="232" class="note-txt">&#8226; Wej&#347;cia asynchroniczne maj&#261; bezwzgl&#281;dny priorytet</text>
<text x="770" y="246" class="note-txt">nad wej&#347;ciem danych D oraz zegarem C.</text>
<text x="760" y="261" class="note-txt">&#8226; Wymuszenie zachodzi natychmiastowo.</text>

<text x="760" y="295" class="note-hdr" style="font-size:11px; fill:#028090;">3. Kt&#243;re wej&#347;cie jest dominuj&#261;ce?</text>
<text x="760" y="312" class="note-txt">&#8226; Przy podaniu ~S = 0 oraz ~R = 0 naraz:</text>
<text x="770" y="327" class="note-txt" fill="#334155;">&#8594; <tspan font-weight="bold">&#379;adne wej&#347;cie nie dominuje logicznie!</tspan></text>
<text x="770" y="342" class="note-txt" fill="#334155;">&#8594; Obie bramki wymuszaj&#261; stan: <tspan font-weight="bold" fill="#dc2626;">Q = 1 oraz ~Q = 1</tspan>.</text>
<text x="760" y="365" class="note-txt">&#8226; O stanie po zwolnieniu pobudzenia decyduje to,</text>
<text x="770" y="380" class="note-txt">kt&#243;re wej&#347;cie zostanie zwolnione (wr&#243;ci do 1) jako <tspan font-weight="bold">DRUGIE</tspan>:</text>
<text x="775" y="398" class="note-txt">&#8226; puszczenie ~S najpierw &#8594; zostaje <tspan font-weight="bold" fill="#028090;">Q = 0 (kasowanie)</tspan>.</text>
<text x="775" y="415" class="note-txt">&#8226; puszczenie ~R najpierw &#8594; zostaje <tspan font-weight="bold" fill="#e63946;">Q = 1 (ustawienie)</tspan>.</text>
<text x="775" y="432" class="note-txt">&#8226; jednoczesne zwolnienie &#8594; hazard i stan nieustalony.</text>

<rect x="755" y="460" width="315" height="110" rx="5" fill="#fef9c3" stroke="#fde047"/>
<text x="765" y="478" font-size="10.5" font-weight="bold" fill="#854d0e;">Wnioski laboratoryjne:</text>
<text x="765" y="495" font-size="9.5" fill="#713f12;">1. Do normalnej pracy jako przerzutnik D, wej&#347;cia</text>
<text x="775" y="509" font-size="9.5" fill="#713f12;">~S i ~R <tspan font-weight="bold">MUSZ&#264; by&#263; pod&#322;&#261;czone do +5V (1)</tspan>!</text>
<text x="765" y="525" font-size="9.5" fill="#713f12;">2. Stan ~S = ~R = 0 jest stanem zabronionym.</text>
<text x="765" y="545" font-size="9.5" fill="#713f12;">3. Zwolnienie wej&#347;&#263; w spos&#243;b jednoczesny prowadzi</text>
<text x="775" y="559" font-size="9.5" fill="#713f12;">do nieprzewidywalnego stanu wyj&#347;cia.</text>
'''
    svg += '</svg>'
    return svg

def generate_svg_zad4():
    # Zadanie 4: Asynchroniczne wejscia PRESET i CLEAR w przerzutniku JK (Panel 37)
    svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 620" width="100%" height="620" style="background:#ffffff; font-family: 'Segoe UI', -apple-system, Arial, sans-serif;">
<defs>
  <style>
    .title { font-size: 16px; font-weight: bold; fill: #1d3557; }
    .subtitle { font-size: 12px; fill: #457b9d; }
    .sig-name { font-size: 13px; font-weight: bold; fill: #2b2d42; }
    .pin-name { font-size: 11px; font-weight: bold; fill: #2b2d42; }
    .note-hdr { font-size: 12px; font-weight: bold; fill: #1e293b; }
    .note-txt { font-size: 10.5px; fill: #475569; }
    .wire { stroke: #2b2d42; stroke-width: 2; fill: none; }
    .edge-line { stroke: #cbd5e1; stroke-width: 1.5; stroke-dasharray: 2,2; }
    .sig-pre { stroke: #e63946; stroke-width: 2.2; fill: none; }
    .sig-clr { stroke: #028090; stroke-width: 2.2; fill: none; }
    .sig-clk { stroke: #8d99ae; stroke-width: 1.8; fill: none; }
    .sig-q { stroke: #3a86ff; stroke-width: 2.5; fill: none; }
    .sig-qn { stroke: #f77f00; stroke-width: 2.2; fill: none; }
  </style>
</defs>

<!-- Naglowek -->
<text x="30" y="32" class="title">Zadanie 4: Asynchroniczne wej&#347;cia do przerzutnika synchronicznego typu JK (Panel 37)</text>
<text x="30" y="52" class="subtitle">Badanie poziomu aktywno&#347;ci wej&#347;&#263; (~S, ~R), nadrz&#281;dno&#347;ci wzgl&#281;dem wej&#347;&#263; J, K, C oraz wej&#347;cia dominuj&#261;cego</text>

<!-- BLOK PRZERZUTNIKA JK PO LEWEJ -->
<rect x="40" y="105" width="150" height="180" rx="8" fill="#f8fafc" stroke="#1d3557" stroke-width="2"/>
<text x="115" y="130" text-anchor="middle" font-size="13" font-weight="bold" fill="#1d3557;">Przerzutnik JK-MS</text>
<text x="115" y="145" text-anchor="middle" font-size="9.5" fill="#64748b;">(Panel 37)</text>

<!-- Wejscie asynchroniczne ~S na gorze (z inwersja) -->
<line x1="115" y1="75" x2="115" y2="101" class="wire" stroke="#e63946"/>
<circle cx="115" cy="101" r="3.5" fill="none" stroke="#e63946" stroke-width="2"/>
<text x="115" y="68" text-anchor="middle" font-size="11" font-weight="bold" fill="#e63946;">~S (PRESET)</text>

<!-- Wejscie asynchroniczne ~R na dole (z inwersja) -->
<line x1="115" y1="315" x2="115" y2="289" class="wire" stroke="#028090"/>
<circle cx="115" cy="289" r="3.5" fill="none" stroke="#028090" stroke-width="2"/>
<text x="115" y="330" text-anchor="middle" font-size="11" font-weight="bold" fill="#028090;">~R (CLEAR)</text>

<!-- Wejscia synchroniczne po lewej: J, C, K -->
<line x1="15" y1="165" x2="40" y2="165" class="wire"/>
<text x="48" y="169" class="pin-name">J</text>

<circle cx="36" cy="200" r="3" fill="none" stroke="#2b2d42" stroke-width="1.5"/>
<polyline points="40,195 50,200 40,205" fill="none" stroke="#2b2d42" stroke-width="1.8"/>
<line x1="15" y1="200" x2="33" y2="200" class="wire"/>
<text x="55" y="204" class="pin-name">C</text>

<line x1="15" y1="235" x2="40" y2="235" class="wire"/>
<text x="48" y="239" class="pin-name">K</text>

<!-- Wyjscia Q i ~Q po prawej -->
<line x1="190" y1="165" x2="220" y2="165" class="wire"/>
<text x="180" y="169" class="pin-name" text-anchor="end">Q</text>

<circle cx="194" cy="235" r="3.5" fill="none" stroke="#2b2d42" stroke-width="1.8"/>
<line x1="198" y1="235" x2="220" y2="235" class="wire"/>
<text x="180" y="239" class="pin-name" text-anchor="end">~Q</text>

<!-- Karta informacyjna na dole po lewej -->
<rect x="15" y="355" width="165" height="235" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2"/>
<text x="24" y="375" font-size="10.5" font-weight="bold" fill="#1d3557;">Stanowisko (Panel 37):</text>
<text x="24" y="396" font-size="9.5" font-weight="bold" fill="#028090;">Wej&#347;cia asynchroniczne:</text>
<text x="28" y="414" font-size="8.5" fill="#334155;">&#8226; ~S: g&#243;rne gniazdo (Ustawienie)</text>
<text x="28" y="430" font-size="8.5" fill="#334155;">&#8226; ~R: dolne gniazdo (Kasowanie)</text>
<text x="28" y="446" font-size="8.5" fill="#334155;">&#8226; Aktywne stanem niskim 0</text>

<text x="24" y="475" font-size="9.5" font-weight="bold" fill="#e63946;">Nadrz&#281;dno&#347;&#263; uk&#322;adu:</text>
<text x="28" y="493" font-size="8.5" fill="#334155;">&#8226; Dzia&#322;aj&#261; z pomini&#281;ciem Mastera</text>
<text x="28" y="507" font-size="8.5" fill="#334155;">&#8226; Blokuj&#261; dzia&#322;anie J, K i zegara C</text>

<rect x="20" y="525" width="155" height="55" rx="4" fill="#fef9c3" stroke="#fde047"/>
<text x="25" y="542" font-size="9" font-weight="bold" fill="#854d0e;">Zasada pracowni:</text>
<text x="25" y="557" font-size="8" fill="#713f12;">Do normalnej pracy JK,</text>
<text x="25" y="570" font-size="8" fill="#713f12;">~S i ~R podepnij do +5V (1)!</text>

<!-- WYKRES CZASOWY PO PRAWEJ -->
'''
    x_steps = [270 + i * 50 for i in range(10)]
    for idx, x in enumerate(x_steps):
        svg += f'<line x1="{x}" y1="85" x2="{x}" y2="580" class="edge-line"/>\n'
        svg += f'<text x="{x}" y="80" font-size="10" fill="#94a3b8" text-anchor="middle">t{idx}</text>\n'

    # Zegar C (aktywny synchronicznie)
    svg += '<text x="250" y="125" class="sig-name" text-anchor="end" style="fill:#8d99ae;">C (zegar)</text>\n'
    clk_pts = "270,135 295,135 295,115 320,115 320,135 345,135 345,115 370,115 370,135 395,135 395,115 420,115 420,135 445,135 445,115 470,115 470,135 495,135 495,115 520,115 520,135 545,135 545,115 570,115 570,135 595,135 595,115 620,115 620,135 645,135 645,115 670,115 670,135 720,135"
    svg += f'<polyline points="{clk_pts}" class="sig-clk"/>\n'

    # ~S (impuls 0 w t1..t2 oraz t5..t7)
    svg += '<text x="250" y="195" class="sig-name" text-anchor="end" style="fill:#e63946;">~S</text>\n'
    pre_pts = "270,180 320,180 320,205 370,205 370,180 520,180 520,205 620,205 620,180 720,180"
    svg += f'<polyline points="{pre_pts}" class="sig-pre"/>\n'

    # ~R (impuls 0 w t3..t4 oraz t5..t7)
    svg += '<text x="250" y="265" class="sig-name" text-anchor="end" style="fill:#028090;">~R</text>\n'
    clr_pts = "270,250 420,250 420,275 470,275 470,250 520,250 520,275 620,275 620,250 720,250"
    svg += f'<polyline points="{clr_pts}" class="sig-clr"/>\n'

    # Wyjscie Q
    svg += '<text x="250" y="355" class="sig-name" text-anchor="end" style="fill:#3a86ff;">Wyj&#347;cie Q</text>\n'
    q_pts = "270,365 320,365 320,340 420,340 420,365 520,365 520,340 720,340"
    svg += f'<polyline points="{q_pts}" class="sig-q"/>\n'

    # Wyjscie ~Q
    svg += '<text x="250" y="445" class="sig-name" text-anchor="end" style="fill:#f77f00;">Wyj&#347;cie ~Q</text>\n'
    qn_pts = "270,430 320,430 320,455 420,455 420,430 520,430 520,430 620,430 620,455 720,455"
    svg += f'<polyline points="{qn_pts}" class="sig-qn"/>\n'

    # Podswietlenie stanu niestabilnego / dominacji t5..t7
    svg += '<rect x="520" y="85" width="100" height="495" fill="#fee2e2" opacity="0.35"/>\n'
    svg += '<text x="570" y="102" font-size="9" font-weight="bold" fill="#dc2626" text-anchor="middle">~S=0 i ~R=0</text>\n'
    svg += '<text x="570" y="495" font-size="9" font-weight="bold" fill="#dc2626" text-anchor="middle">Q = 1 i ~Q = 1 !</text>\n'
    svg += '<text x="570" y="510" font-size="8" fill="#991b1b" text-anchor="middle">(Stan wewn. sprzeczny)</text>\n'

    # Prawa kolumna
    svg += '''
<rect x="745" y="85" width="335" height="495" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
<text x="760" y="112" class="note-hdr" style="fill:#1d3557;">Odpowiedzi na pytania z polecenia 4:</text>

<text x="760" y="135" class="note-hdr" style="font-size:11px; fill:#028090;">1. Poziom aktywno&#347;ci wej&#347;&#263;:</text>
<text x="760" y="152" class="note-txt">&#8226; Wej&#347;cia ~S i ~R przerzutnika JK s&#261;</text>
<text x="770" y="167" class="note-txt"><tspan font-weight="bold" fill="#e63946;">aktywne poziomem niskim (stanem 0 / 0 V)</tspan>.</text>
<text x="760" y="182" class="note-txt">&#8226; Stan spoczynkowy: <tspan font-weight="bold">~S = 1, ~R = 1</tspan> (brak dzia&#322;ania).</text>

<text x="760" y="215" class="note-hdr" style="font-size:11px; fill:#028090;">2. Nadrz&#281;dno&#347;&#263; wzgl&#281;dem wej&#347;&#263; J, K i zegara C:</text>
<text x="760" y="232" class="note-txt">&#8226; Wej&#347;cia asynchroniczne wprowadzaj&#261; sygna&#322;</text>
<text x="770" y="246" class="note-txt">bezpo&#347;rednio do bramek zatrzasku wyj&#347;ciowego.</text>
<text x="760" y="261" class="note-txt">&#8226; Ca&#322;kowicie ignoruj&#261; stan wej&#347;&#263; J, K oraz zegara C!</text>

<text x="760" y="295" class="note-hdr" style="font-size:11px; fill:#028090;">3. Kt&#243;re wej&#347;cie jest dominuj&#261;ce?</text>
<text x="760" y="312" class="note-txt">&#8226; Podanie ~S = 0 oraz ~R = 0 naraz:</text>
<text x="770" y="327" class="note-txt" fill="#334155;">&#8594; <tspan font-weight="bold">&#379;adne wej&#347;cie nie ma dominacji logicznej!</tspan></text>
<text x="770" y="342" class="note-txt" fill="#334155;">&#8594; Wymusza stan fizyczny: <tspan font-weight="bold" fill="#dc2626;">Q = 1 oraz ~Q = 1</tspan>.</text>
<text x="760" y="365" class="note-txt">&#8226; Przy powrocie decyduje kolejno&#347;&#263; zwalniania:</text>
<text x="775" y="380" class="note-txt">&#8226; puszczenie ~S wcze&#347;niej &#8594; zostaje <tspan font-weight="bold" fill="#028090;">Q = 0 (kasowanie)</tspan>.</text>
<text x="775" y="398" class="note-txt">&#8226; puszczenie ~R wcze&#347;niej &#8594; zostaje <tspan font-weight="bold" fill="#e63946;">Q = 1 (ustawienie)</tspan>.</text>
<text x="775" y="415" class="note-txt">&#8226; zwolnienie jednoczesne &#8594; hazard i stan losowy.</text>

<rect x="755" y="460" width="315" height="110" rx="5" fill="#fef9c3" stroke="#fde047"/>
<text x="765" y="478" font-size="10.5" font-weight="bold" fill="#854d0e;">Wskaz&#243;wka laboratoryjna:</text>
<text x="765" y="495" font-size="9.5" fill="#713f12;">W trakcie badania zadania 4 na Panelu 37, wej&#347;cia</text>
<text x="775" y="509" font-size="9.5" fill="#713f12;">synchroniczne J, K, C mog&#261; pozosta&#263; wolne</text>
<text x="765" y="525" font-size="9.5" fill="#713f12;">lub podpi&#281;te do 0V. Wej&#347;cia ~S i ~R sterowane s&#261;</text>
<text x="775" y="539" font-size="9.5" fill="#713f12;">z wyj&#347;&#263; Z zadajnik&#243;w Panelu 35.</text>
'''
    svg += '</svg>'
    return svg

def generate_svg_zad5():
    # Zadanie 5: Przerzutnik RS na dwoch bramkach NAND
    svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 620" width="100%" height="620" style="background:#ffffff; font-family: 'Segoe UI', -apple-system, Arial, sans-serif;">
<defs>
  <style>
    .title { font-size: 16px; font-weight: bold; fill: #1d3557; }
    .subtitle { font-size: 12px; fill: #457b9d; }
    .sig-name { font-size: 13px; font-weight: bold; fill: #2b2d42; }
    .pin-name { font-size: 11px; font-weight: bold; fill: #2b2d42; }
    .note-hdr { font-size: 12px; font-weight: bold; fill: #1e293b; }
    .note-txt { font-size: 10.5px; fill: #475569; }
    .wire { stroke: #2b2d42; stroke-width: 2; fill: none; stroke-linecap: round; stroke-linejoin: round; }
    .edge-line { stroke: #cbd5e1; stroke-width: 1.5; stroke-dasharray: 2,2; }
    .sig-s { stroke: #e63946; stroke-width: 2.2; fill: none; }
    .sig-r { stroke: #028090; stroke-width: 2.2; fill: none; }
    .sig-q { stroke: #3a86ff; stroke-width: 2.5; fill: none; }
    .sig-qn { stroke: #f77f00; stroke-width: 2.2; fill: none; }
  </style>
</defs>

<!-- Naglowek -->
<text x="30" y="32" class="title">Zadanie 5: Przerzutnik asynchroniczny RS na dw&#243;ch bramkach NAND (~S ~R Latch)</text>
<text x="30" y="52" class="subtitle">Analiza poziomu aktywno&#347;ci wej&#347;&#263;, sprz&#281;&#380;enia zwrotnego, stanu pami&#281;ci oraz stanu zakazanego (~S = 0, ~R = 0)</text>

<!-- SCHEMAT IDEOWY BRAMEK NAND PO LEWEJ (x od 20 do 220) -->
<!-- Wejscie ~S -->
<line x1="25" y1="115" x2="80" y2="115" class="wire" stroke="#e63946"/>
<text x="25" y="108" font-size="11" font-weight="bold" fill="#e63946">~S (Set)</text>

<!-- Wejscie sprzezenia do bramki 1 -->
<line x1="55" y1="135" x2="80" y2="135" class="wire"/>

<!-- Symbol NAND 1 -->
<path d="M 80,100 L 105,100 A 25,25 0 0,1 105,150 L 80,150 Z" fill="#f8fafc" stroke="#1d3557" stroke-width="2"/>
<circle cx="134" cy="125" r="4" fill="none" stroke="#1d3557" stroke-width="2"/>
<text x="96" y="129" font-size="10" font-weight="bold" fill="#1d3557;">NAND</text>

<!-- Wyjscie Q -->
<line x1="138" y1="125" x2="200" y2="125" class="wire" stroke="#3a86ff"/>
<circle cx="165" cy="125" r="3" fill="#3a86ff"/>
<text x="205" y="129" font-size="13" font-weight="bold" fill="#3a86ff">Q</text>

<!-- Wejscie sprzezenia do bramki 2 -->
<line x1="55" y1="230" x2="80" y2="230" class="wire"/>

<!-- Wejscie ~R -->
<line x1="25" y1="250" x2="80" y2="250" class="wire" stroke="#028090"/>
<text x="25" y="270" font-size="11" font-weight="bold" fill="#028090">~R (Reset)</text>

<!-- Symbol NAND 2 -->
<path d="M 80,215 L 105,215 A 25,25 0 0,1 105,265 L 80,265 Z" fill="#f8fafc" stroke="#1d3557" stroke-width="2"/>
<circle cx="134" cy="240" r="4" fill="none" stroke="#1d3557" stroke-width="2"/>
<text x="96" y="244" font-size="10" font-weight="bold" fill="#1d3557;">NAND</text>

<!-- Wyjscie ~Q -->
<line x1="138" y1="240" x2="200" y2="240" class="wire" stroke="#f77f00"/>
<circle cx="165" cy="240" r="3" fill="#f77f00"/>
<text x="205" y="244" font-size="13" font-weight="bold" fill="#f77f00">~Q</text>

<!-- Sprzezenia krzyzowe (cross-coupling) -->
<polyline points="165,125 165,185 55,185 55,230 80,230" class="wire"/>
<polyline points="165,240 165,175 55,175 55,135 80,135" class="wire"/>

<!-- KARTA LABORATORYJNA UKLADU 7400 NA DOLE PO LEWEJ -->
<rect x="20" y="315" width="205" height="275" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2"/>
<text x="30" y="336" font-size="11" font-weight="bold" fill="#1d3557;">Realizacja TTL (uk&#322;ad 7400):</text>

<g font-size="9" fill="#334155;">
  <text x="30" y="358" font-weight="bold" fill="#e63946;">Bramka 1 (SET):</text>
  <text x="35" y="372">&#8226; Pin 1: Wej&#347;cie ~S (klawisz K1)</text>
  <text x="35" y="386">&#8226; Pin 2: Sprz&#281;&#380;enie z Pinem 6 (~Q)</text>
  <text x="35" y="400">&#8226; Pin 3: Wyj&#347;cie Q (dioda LED)</text>

  <text x="30" y="422" font-weight="bold" fill="#028090;">Bramka 2 (RESET):</text>
  <text x="35" y="436">&#8226; Pin 4: Sprz&#281;&#380;enie z Pinem 3 (Q)</text>
  <text x="35" y="450">&#8226; Pin 5: Wej&#347;cie ~R (klawisz K2)</text>
  <text x="35" y="464">&#8226; Pin 6: Wyj&#347;cie ~Q (dioda LED)</text>

  <text x="30" y="486" font-weight="bold" fill="#1e293b;">Zasilanie 7400:</text>
  <text x="35" y="500">&#8226; Pin 7: GND (Masa 0 V)</text>
  <text x="35" y="514">&#8226; Pin 14: VCC (+5 V)</text>
</g>

<rect x="26" y="528" width="193" height="52" rx="4" fill="#fef2f2" stroke="#fecaca"/>
<text x="32" y="545" font-size="9" font-weight="bold" fill="#991b1b;">Uwaga laboratoryjna:</text>
<text x="32" y="559" font-size="8.5" fill="#7f1d1d;">Stan spoczynku to <tspan font-weight="bold">~S = 1, ~R = 1</tspan>!</text>
<text x="32" y="572" font-size="8.5" fill="#7f1d1d;">Aktywacja nast&#281;puje zwarciem do GND (0).</text>

<!-- WYKRES CZASOWY W SRODKU -->
'''
    x_steps = [340 + i * 50 for i in range(9)]
    for idx, x in enumerate(x_steps):
        svg += f'<line x1="{x}" y1="85" x2="{x}" y2="580" class="edge-line"/>\n'
        svg += f'<text x="{x}" y="80" font-size="10" fill="#94a3b8" text-anchor="middle">t{idx}</text>\n'

    # Sygnal ~S
    svg += '<text x="325" y="145" class="sig-name" text-anchor="end" style="fill:#e63946;">~S (Set)</text>\n'
    s_pts = "340,130 390,130 390,155 440,155 440,130 590,130 590,155 640,155 640,130 740,130"
    svg += f'<polyline points="{s_pts}" class="sig-s"/>\n'

    # Sygnal ~R
    svg += '<text x="325" y="225" class="sig-name" text-anchor="end" style="fill:#028090;">~R (Reset)</text>\n'
    r_pts = "340,210 490,210 490,235 540,235 540,210 590,210 590,235 640,235 640,210 740,210"
    svg += f'<polyline points="{r_pts}" class="sig-r"/>\n'

    # Wyjscie Q
    svg += '<text x="325" y="315" class="sig-name" text-anchor="end" style="fill:#3a86ff;">Wyj&#347;cie Q</text>\n'
    q_pts = "340,325 390,325 390,300 490,300 490,325 590,325 590,300 740,300"
    svg += f'<polyline points="{q_pts}" class="sig-q"/>\n'

    # Wyjscie ~Q
    svg += '<text x="325" y="395" class="sig-name" text-anchor="end" style="fill:#f77f00;">Wyj&#347;cie ~Q</text>\n'
    qn_pts = "340,380 390,380 390,405 490,405 490,380 590,380 590,380 640,380 640,405 740,405"
    svg += f'<polyline points="{qn_pts}" class="sig-qn"/>\n'

    # Podswietlenie stanu zakazanego t5..t6
    svg += '<rect x="590" y="85" width="50" height="495" fill="#fee2e2" opacity="0.35"/>\n'
    svg += '<text x="615" y="102" font-size="9" font-weight="bold" fill="#dc2626" text-anchor="middle">~S=0, ~R=0</text>\n'
    svg += '<text x="615" y="445" font-size="8.5" fill="#dc2626" text-anchor="middle">Q=1, ~Q=1</text>\n'
    svg += '<text x="615" y="460" font-size="8" fill="#991b1b" text-anchor="middle">(Sprzeczno&#347;&#263;)</text>\n'

    # Prawa kolumna
    svg += '''
<rect x="760" y="85" width="320" height="505" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
<text x="775" y="112" class="note-hdr" style="fill:#1d3557;">Analiza przerzutnika RS-NAND:</text>

<!-- Tabela stanow -->
<g style="font-size:10px;">
  <rect x="775" y="125" width="290" height="22" fill="#e2e8f0"/>
  <text x="790" y="140" font-weight="bold" fill="#1e293b;">~S</text>
  <text x="825" y="140" font-weight="bold" fill="#1e293b;">~R</text>
  <text x="865" y="140" font-weight="bold" fill="#1e293b;">Q(t+1)</text>
  <text x="925" y="140" font-weight="bold" fill="#1e293b;">Stan uk&#322;adu</text>

  <text x="790" y="162">1</text><text x="825" y="162">1</text><text x="875" y="162" font-weight="bold">Q(t)</text><text x="925" y="162" fill="#028090;">PAMI&#280;&#262;</text>
  <text x="790" y="182">0</text><text x="825" y="182">1</text><text x="875" y="182" font-weight="bold" fill="#e63946;">1</text><text x="925" y="182" fill="#e63946;">Ustawienie (SET)</text>
  <text x="790" y="202">1</text><text x="825" y="202">0</text><text x="875" y="202" font-weight="bold" fill="#028090;">0</text><text x="925" y="202" fill="#028090;">Kasowanie (RESET)</text>
  <rect x="775" y="208" width="290" height="18" fill="#fee2e2" opacity="0.6"/>
  <text x="790" y="222" font-weight="bold">0</text><text x="825" y="222" font-weight="bold">0</text><text x="875" y="222" font-weight="bold" fill="#dc2626;">1 / 1*</text><text x="925" y="222" font-weight="bold" fill="#dc2626;">ZABRONIONY</text>
</g>

<line x1="775" y1="235" x2="1065" y2="235" stroke="#cbd5e1" stroke-width="1"/>

<text x="775" y="255" class="note-hdr" style="font-size:11px; fill:#028090;">1. Poziom aktywno&#347;ci wej&#347;&#263;:</text>
<text x="775" y="272" class="note-txt">&#8226; Wej&#347;cia s&#261; <tspan font-weight="bold" fill="#e63946;">aktywne poziomem niskim (0 V / masa)</tspan>.</text>
<text x="775" y="288" class="note-txt">&#8226; Wynika to z logiki bramki NAND: zero na</text>
<text x="785" y="302" class="note-txt">dowolnym wej&#347;ciu bezwarunkowo wymusza 1:</text>
<text x="785" y="318" class="note-txt"><tspan font-weight="bold">NAND(0, x) = 1</tspan>.</text>

<text x="775" y="344" class="note-hdr" style="font-size:11px; fill:#028090;">2. Charakter dominuj&#261;cy wej&#347;&#263;:</text>
<text x="775" y="361" class="note-txt">&#8226; <tspan font-weight="bold">Zero (0) dominuje</tspan> nad sprz&#281;&#380;eniem zwrotnym!</text>
<text x="775" y="377" class="note-txt">&#8226; Gdy <tspan font-weight="bold">~S = 0</tspan>, wyj&#347;cie bramki 1 natychmiast Q = 1.</text>
<text x="775" y="393" class="note-txt">&#8226; Gdy <tspan font-weight="bold">~R = 0</tspan>, wyj&#347;cie bramki 2 natychmiast ~Q = 1,</text>
<text x="785" y="407" class="note-txt">co po sprz&#281;&#380;eniu wymusza Q = 0.</text>

<text x="775" y="433" class="note-hdr" style="font-size:11px; fill:#028090;">3. Stan zabroniony (~S = 0, ~R = 0):</text>
<text x="775" y="450" class="note-txt">&#8226; Obydwie bramki otrzymuj&#261; 0, wi&#281;c wymuszaj&#261;</text>
<text x="785" y="464" class="note-txt"><tspan font-weight="bold" fill="#dc2626;">Q = 1 oraz ~Q = 1</tspan> jednocze&#347;nie!</text>
<text x="775" y="480" class="note-txt">&#8226; Zanika relacja komplementarno&#347;ci wyj&#347;&#263;.</text>
<text x="775" y="496" class="note-txt">&#8226; Przy powrocie z 00 do 11 nast&#281;puje <tspan font-weight="bold">hazard</tspan></text>
<text x="785" y="510" class="note-txt">(wy&#347;cig czasowy bramek) &#8594; stan ko&#324;cowy</text>
<text x="785" y="524" class="note-txt">jest nieprzewidywalny lub metastabilny.</text>
'''
    svg += '</svg>'
    return svg

def generate_svg_zad6():
    # Zadanie 6: Przerzutnik RS na dwoch bramkach NOR
    svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 620" width="100%" height="620" style="background:#ffffff; font-family: 'Segoe UI', -apple-system, Arial, sans-serif;">
<defs>
  <style>
    .title { font-size: 16px; font-weight: bold; fill: #1d3557; }
    .subtitle { font-size: 12px; fill: #457b9d; }
    .sig-name { font-size: 13px; font-weight: bold; fill: #2b2d42; }
    .pin-name { font-size: 11px; font-weight: bold; fill: #2b2d42; }
    .note-hdr { font-size: 12px; font-weight: bold; fill: #1e293b; }
    .note-txt { font-size: 10.5px; fill: #475569; }
    .wire { stroke: #2b2d42; stroke-width: 2; fill: none; stroke-linecap: round; stroke-linejoin: round; }
    .edge-line { stroke: #cbd5e1; stroke-width: 1.5; stroke-dasharray: 2,2; }
    .sig-s { stroke: #e63946; stroke-width: 2.2; fill: none; }
    .sig-r { stroke: #028090; stroke-width: 2.2; fill: none; }
    .sig-q { stroke: #3a86ff; stroke-width: 2.5; fill: none; }
    .sig-qn { stroke: #f77f00; stroke-width: 2.2; fill: none; }
  </style>
</defs>

<!-- Naglowek -->
<text x="30" y="32" class="title">Zadanie 6: Przerzutnik asynchroniczny RS na dw&#243;ch bramkach NOR (SR Latch)</text>
<text x="30" y="52" class="subtitle">Analiza poziomu aktywno&#347;ci w stanie wysokim (S, R), sprz&#281;&#380;enia zwrotnego, stanu pami&#281;ci oraz stanu zakazanego (S = 1, R = 1)</text>

<!-- SCHEMAT IDEOWY BRAMEK NOR PO LEWEJ -->
<!-- Wejscie R do gornej bramki -->
<line x1="25" y1="115" x2="82" y2="115" class="wire" stroke="#028090"/>
<text x="25" y="108" font-size="11" font-weight="bold" fill="#028090">R (Reset)</text>

<!-- Wejscie sprzezenia do bramki 1 -->
<line x1="55" y1="135" x2="82" y2="135" class="wire"/>

<!-- Symbol NOR 1 -->
<path d="M 75,100 Q 90,125 75,150 Q 110,150 130,125 Q 110,100 75,100 Z" fill="#f8fafc" stroke="#1d3557" stroke-width="2"/>
<circle cx="134" cy="125" r="4" fill="none" stroke="#1d3557" stroke-width="2"/>
<text x="96" y="129" font-size="10" font-weight="bold" fill="#1d3557;">NOR</text>

<!-- Wyjscie Q -->
<line x1="138" y1="125" x2="200" y2="125" class="wire" stroke="#3a86ff"/>
<circle cx="165" cy="125" r="3" fill="#3a86ff"/>
<text x="205" y="129" font-size="13" font-weight="bold" fill="#3a86ff">Q</text>

<!-- Wejscie sprzezenia do bramki 2 -->
<line x1="55" y1="230" x2="82" y2="230" class="wire"/>

<!-- Wejscie S do dolnej bramki -->
<line x1="25" y1="250" x2="82" y2="250" class="wire" stroke="#e63946"/>
<text x="25" y="270" font-size="11" font-weight="bold" fill="#e63946">S (Set)</text>

<!-- Symbol NOR 2 -->
<path d="M 75,215 Q 90,240 75,265 Q 110,265 130,240 Q 110,215 75,215 Z" fill="#f8fafc" stroke="#1d3557" stroke-width="2"/>
<circle cx="134" cy="240" r="4" fill="none" stroke="#1d3557" stroke-width="2"/>
<text x="96" y="244" font-size="10" font-weight="bold" fill="#1d3557;">NOR</text>

<!-- Wyjscie ~Q -->
<line x1="138" y1="240" x2="200" y2="240" class="wire" stroke="#f77f00"/>
<circle cx="165" cy="240" r="3" fill="#f77f00"/>
<text x="205" y="244" font-size="13" font-weight="bold" fill="#f77f00">~Q</text>

<!-- Sprzezenia krzyzowe (cross-coupling) -->
<polyline points="165,125 165,185 55,185 55,230 82,230" class="wire"/>
<polyline points="165,240 165,175 55,175 55,135 82,135" class="wire"/>

<!-- KARTA LABORATORYJNA UKLADU 7402 NA DOLE PO LEWEJ -->
<rect x="20" y="315" width="205" height="275" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2"/>
<text x="30" y="336" font-size="11" font-weight="bold" fill="#1d3557;">Realizacja TTL (uk&#322;ad 7402):</text>

<g font-size="9" fill="#334155;">
  <text x="30" y="358" font-weight="bold" fill="#028090;">Bramka 1 (RESET - g&#243;rna):</text>
  <text x="35" y="372">&#8226; <tspan font-weight="bold" fill="#b91c1c;">Pin 1: Wyj&#347;cie Q</tspan> (dioda LED)</text>
  <text x="35" y="386">&#8226; Pin 2: Wej&#347;cie R (klawisz)</text>
  <text x="35" y="400">&#8226; Pin 3: Sprz&#281;&#380;enie z Pinem 4 (~Q)</text>

  <text x="30" y="422" font-weight="bold" fill="#e63946;">Bramka 2 (SET - dolna):</text>
  <text x="35" y="436">&#8226; <tspan font-weight="bold" fill="#b91c1c;">Pin 4: Wyj&#347;cie ~Q</tspan> (dioda LED)</text>
  <text x="35" y="450">&#8226; Pin 5: Sprz&#281;&#380;enie z Pinem 1 (Q)</text>
  <text x="35" y="464">&#8226; Pin 6: Wej&#347;cie S (klawisz)</text>

  <text x="30" y="486" font-weight="bold" fill="#1e293b;">Zasilanie 7402:</text>
  <text x="35" y="500">&#8226; Pin 7: GND (Masa 0 V)</text>
  <text x="35" y="514">&#8226; Pin 14: VCC (+5 V)</text>
</g>

<rect x="26" y="528" width="193" height="52" rx="4" fill="#fef2f2" stroke="#fecaca"/>
<text x="32" y="543" font-size="8.8" font-weight="bold" fill="#991b1b;">PU&#321;APKA PINOUTU 7402:</text>
<text x="32" y="556" font-size="8" fill="#7f1d1d;">W 7402 wyj&#347;cia to PINY 1 i 4,</text>
<text x="32" y="569" font-size="8" fill="#7f1d1d;">a wej&#347;cia to piny (2,3) oraz (5,6)!</text>

<!-- WYKRES CZASOWY W SRODKU -->
'''
    x_steps = [340 + i * 50 for i in range(9)]
    for idx, x in enumerate(x_steps):
        svg += f'<line x1="{x}" y1="85" x2="{x}" y2="580" class="edge-line"/>\n'
        svg += f'<text x="{x}" y="80" font-size="10" fill="#94a3b8" text-anchor="middle">t{idx}</text>\n'

    # Sygnal S
    svg += '<text x="325" y="145" class="sig-name" text-anchor="end" style="fill:#e63946;">Wej&#347;cie S (Set)</text>\n'
    s_pts = "340,155 390,155 390,130 440,130 440,155 590,155 590,130 640,130 640,155 740,155"
    svg += f'<polyline points="{s_pts}" class="sig-s"/>\n'

    # Sygnal R
    svg += '<text x="325" y="225" class="sig-name" text-anchor="end" style="fill:#028090;">Wej&#347;cie R (Reset)</text>\n'
    r_pts = "340,235 490,235 490,210 540,210 540,235 590,235 590,210 640,210 640,235 740,235"
    svg += f'<polyline points="{r_pts}" class="sig-r"/>\n'

    # Wyjscie Q
    svg += '<text x="325" y="315" class="sig-name" text-anchor="end" style="fill:#3a86ff;">Wyj&#347;cie Q</text>\n'
    q_pts = "340,325 390,325 390,300 490,300 490,325 590,325 590,325 640,325 640,300 740,300"
    svg += f'<polyline points="{q_pts}" class="sig-q"/>\n'

    # Wyjscie ~Q
    svg += '<text x="325" y="395" class="sig-name" text-anchor="end" style="fill:#f77f00;">Wyj&#347;cie ~Q</text>\n'
    qn_pts = "340,380 390,380 390,405 490,405 490,380 590,380 590,405 640,405 640,405 740,405"
    svg += f'<polyline points="{qn_pts}" class="sig-qn"/>\n'

    # Podswietlenie stanu zakazanego t5..t6
    svg += '<rect x="590" y="85" width="50" height="495" fill="#fee2e2" opacity="0.35"/>\n'
    svg += '<text x="615" y="102" font-size="9" font-weight="bold" fill="#dc2626" text-anchor="middle">S=1, R=1</text>\n'
    svg += '<text x="615" y="445" font-size="8.5" fill="#dc2626" text-anchor="middle">Q=0, ~Q=0</text>\n'
    svg += '<text x="615" y="460" font-size="8" fill="#991b1b" text-anchor="middle">(Sprzeczno&#347;&#263;)</text>\n'

    # Prawa kolumna
    svg += '''
<rect x="760" y="85" width="320" height="505" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
<text x="775" y="112" class="note-hdr" style="fill:#1d3557;">Analiza przerzutnika RS-NOR:</text>

<!-- Tabela stanow -->
<g style="font-size:10px;">
  <rect x="775" y="125" width="290" height="22" fill="#e2e8f0"/>
  <text x="790" y="140" font-weight="bold" fill="#1e293b;">S</text>
  <text x="825" y="140" font-weight="bold" fill="#1e293b;">R</text>
  <text x="865" y="140" font-weight="bold" fill="#1e293b;">Q(t+1)</text>
  <text x="925" y="140" font-weight="bold" fill="#1e293b;">Stan uk&#322;adu</text>

  <text x="790" y="162">0</text><text x="825" y="162">0</text><text x="875" y="162" font-weight="bold">Q(t)</text><text x="925" y="162" fill="#028090;">PAMI&#280;&#262;</text>
  <text x="790" y="182">1</text><text x="825" y="182">0</text><text x="875" y="182" font-weight="bold" fill="#e63946;">1</text><text x="925" y="182" fill="#e63946;">Ustawienie (SET)</text>
  <text x="790" y="202">0</text><text x="825" y="202">1</text><text x="875" y="202" font-weight="bold" fill="#028090;">0</text><text x="925" y="202" fill="#028090;">Kasowanie (RESET)</text>
  <rect x="775" y="208" width="290" height="18" fill="#fee2e2" opacity="0.6"/>
  <text x="790" y="222" font-weight="bold">1</text><text x="825" y="222" font-weight="bold">1</text><text x="875" y="222" font-weight="bold" fill="#dc2626;">0 / 0*</text><text x="925" y="222" font-weight="bold" fill="#dc2626;">ZABRONIONY</text>
</g>

<line x1="775" y1="235" x2="1065" y2="235" stroke="#cbd5e1" stroke-width="1"/>

<text x="775" y="255" class="note-hdr" style="font-size:11px; fill:#028090;">1. Poziom aktywno&#347;ci wej&#347;&#263;:</text>
<text x="775" y="272" class="note-txt">&#8226; Wej&#347;cia s&#261; <tspan font-weight="bold" fill="#e63946;">aktywne poziomem wysokim (stanem 1 / +5 V)</tspan>.</text>
<text x="775" y="288" class="note-txt">&#8226; Wynika to z w&#322;asno&#347;ci bramki NOR: jedynka na</text>
<text x="785" y="302" class="note-txt">dowolnym wej&#347;ciu bezwarunkowo wymusza 0:</text>
<text x="785" y="318" class="note-txt"><tspan font-weight="bold">NOR(1, x) = 0</tspan>.</text>

<text x="775" y="344" class="note-hdr" style="font-size:11px; fill:#028090;">2. Charakter dominuj&#261;cy wej&#347;&#263;:</text>
<text x="775" y="361" class="note-txt">&#8226; <tspan font-weight="bold">Jedynka (1) dominuje</tspan> nad sprz&#281;&#380;eniem zwrotnym!</text>
<text x="775" y="377" class="note-txt">&#8226; Gdy <tspan font-weight="bold">R = 1</tspan>, wyj&#347;cie g&#243;rnej bramki to natychmiast Q = 0.</text>
<text x="775" y="393" class="note-txt">&#8226; Gdy <tspan font-weight="bold">S = 1</tspan>, wyj&#347;cie dolnej bramki to natychmiast ~Q = 0,</text>
<text x="785" y="407" class="note-txt">co po sprz&#281;&#380;eniu wymusza Q = 1.</text>

<text x="775" y="433" class="note-hdr" style="font-size:11px; fill:#028090;">3. Stan zabroniony (S = 1, R = 1):</text>
<text x="775" y="450" class="note-txt">&#8226; Obydwie bramki otrzymuj&#261; 1, wi&#281;c wymuszaj&#261;</text>
<text x="785" y="464" class="note-txt"><tspan font-weight="bold" fill="#dc2626;">Q = 0 oraz ~Q = 0</tspan> jednocze&#347;nie!</text>
<text x="775" y="480" class="note-txt">&#8226; Zanika relacja komplementarno&#347;ci wyj&#347;&#263;.</text>
<text x="775" y="496" class="note-txt">&#8226; Przy powrocie z 11 do 00 nast&#281;puje <tspan font-weight="bold">hazard</tspan></text>
<text x="785" y="510" class="note-txt">(wy&#347;cig czasowy bramek) &#8594; stan ko&#324;cowy</text>
<text x="785" y="524" class="note-txt">jest nieprzewidywalny lub uk&#322;ad oscyluje.</text>
'''
    svg += '</svg>'
    return svg

if __name__ == '__main__':
    os.makedirs('lab3/schematy', exist_ok=True)
    with open('lab3/schematy/zad1_jk_wyzwalanie.svg', 'w', encoding='utf-8') as f:
        f.write(generate_svg_zad1())
    with open('lab3/schematy/zad2_d_wyzwalanie.svg', 'w', encoding='utf-8') as f:
        f.write(generate_svg_zad2())
    with open('lab3/schematy/zad3_d_asynchroniczne.svg', 'w', encoding='utf-8') as f:
        f.write(generate_svg_zad3())
    with open('lab3/schematy/zad4_jk_asynchroniczne.svg', 'w', encoding='utf-8') as f:
        f.write(generate_svg_zad4())
    # Backwards compatibility
    with open('lab3/schematy/zad3_4_asynchroniczne.svg', 'w', encoding='utf-8') as f:
        f.write(generate_svg_zad3())
    with open('lab3/schematy/zad5_rs_nand.svg', 'w', encoding='utf-8') as f:
        f.write(generate_svg_zad5())
    with open('lab3/schematy/zad6_rs_nor.svg', 'w', encoding='utf-8') as f:
        f.write(generate_svg_zad6())

    print("Generated all SVGs. Testing with rsvg-convert...")
    for name in ['zad1_jk_wyzwalanie', 'zad2_d_wyzwalanie', 'zad3_d_asynchroniczne', 'zad4_jk_asynchroniczne', 'zad5_rs_nand', 'zad6_rs_nor']:
        test_svg(f'lab3/schematy/{name}.svg', f'test_{name}.png')
