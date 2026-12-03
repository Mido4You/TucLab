#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kompletny skrypt budujący materiały dla Ćwiczenia 4:
Asynchroniczne automaty sekwencyjne
Przedmiot: Teoria Układów Cyfrowych (TUC)
"""

import os
import subprocess
import shutil

os.makedirs("lab4/schematy", exist_ok=True)

# ------------------------------------------------------------------------------
# 1. KOD DLA WSZYSTKICH 6 SCHEMATÓW SVG
# ------------------------------------------------------------------------------

def make_zad1_svg():
    ts = [150, 270, 390, 510, 630, 750, 870, 990]
    phases = ["1. Pusta: Start P1", "2. P1 napełnia", "3. Pełna: Stop P1", "4. Opadanie wody",
              "5. Pusta: Start P2", "6. P2 napełnia", "7. Pełna: Stop P2", "8. Opadanie wody"]
    grid_lines = "".join([f'<line x1="{x}" y1="425" x2="{x}" y2="685" class="grid-line"/>\n' for x in ts])
    phase_texts = "".join([f'<text x="{ts[i]+60}" y="430" class="phase-label">{phases[i]}</text>\n' for i in range(len(phases))])

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1150 720" width="100%" height="720" style="background:#ffffff; font-family: 'Segoe UI', -apple-system, Arial, sans-serif;">
<defs>
  <style>
    .title {{ font-size: 16px; font-weight: bold; fill: #1d3557; }}
    .subtitle {{ font-size: 12px; fill: #457b9d; }}
    .section-title {{ font-size: 13px; font-weight: bold; fill: #1d3557; }}
    .node-circ {{ fill: #f8fafc; stroke: #1d3557; stroke-width: 2.2; }}
    .node-txt-main {{ font-size: 12px; font-weight: bold; fill: #0f172a; text-anchor: middle; }}
    .node-txt-sub {{ font-size: 10px; fill: #475569; text-anchor: middle; }}
    .node-code {{ font-size: 10px; font-weight: bold; fill: #0284c7; text-anchor: middle; }}
    .trans-line {{ stroke: #334155; stroke-width: 1.8; fill: none; marker-end: url(#arrow1); }}
    .trans-txt {{ font-size: 10px; font-weight: bold; fill: #0369a1; }}
    .wire {{ stroke: #0f172a; stroke-width: 1.6; fill: none; }}
    .wire-p1 {{ stroke: #2563eb; stroke-width: 2.2; fill: none; }}
    .wire-p2 {{ stroke: #d97706; stroke-width: 2.2; fill: none; }}
    .wire-fb {{ stroke: #9333ea; stroke-width: 1.5; stroke-dasharray: 3,3; fill: none; }}
    .sig-name {{ font-size: 12px; font-weight: bold; fill: #1e293b; text-anchor: end; }}
    .sig-h2o {{ stroke: #0284c7; stroke-width: 2.2; fill: none; }}
    .sig-x {{ stroke: #0d9488; stroke-width: 2.0; fill: none; }}
    .sig-y {{ stroke: #7c3aed; stroke-width: 2.0; fill: none; }}
    .grid-line {{ stroke: #e2e8f0; stroke-width: 1.2; stroke-dasharray: 2,2; }}
    .phase-label {{ font-size: 10px; font-weight: bold; fill: #64748b; text-anchor: middle; }}
  </style>
  <marker id="arrow1" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
    <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#334155"/>
  </marker>
</defs>

<!-- NAGLOWEK -->
<rect x="15" y="12" width="1120" height="48" rx="8" fill="#f8fafc" stroke="#e2e8f0"/>
<text x="35" y="34" class="title">Zadanie 1: Układ sterowania wieżą ciśnień (pompy P1 i P2 na przemian)</text>
<text x="35" y="50" class="subtitle">Metoda Huffmana &#8226; Kodowanie Graya bez wyścigów (y1, y2) &#8226; Równania wolne od hazardu &#8226; Przebiegi czasowe</text>

<!-- PANEL LEWY: GRAF PRZEJSC (MOORE) -->
<rect x="15" y="68" width="480" height="310" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
<text x="30" y="90" class="section-title">1. Graf przejść automatu (Kodowanie Graya y1 y2 wolne od wyścigów)</text>

<!-- Wezel A: 00 -->
<circle cx="110" cy="160" r="38" class="node-circ"/>
<text x="110" y="150" class="node-txt-main">Stan A</text>
<text x="110" y="165" class="node-code">y1y2 = 00</text>
<text x="110" y="180" class="node-txt-sub" fill="#2563eb" font-weight="bold">P1=1, P2=0</text>

<!-- Wezel B: 01 -->
<circle cx="380" cy="160" r="38" class="node-circ"/>
<text x="380" y="150" class="node-txt-main">Stan B</text>
<text x="380" y="165" class="node-code">y1y2 = 01</text>
<text x="380" y="180" class="node-txt-sub">P1=0, P2=0</text>

<!-- Wezel C: 11 -->
<circle cx="380" cy="300" r="38" class="node-circ"/>
<text x="380" y="290" class="node-txt-main">Stan C</text>
<text x="380" y="305" class="node-code">y1y2 = 11</text>
<text x="380" y="320" class="node-txt-sub" fill="#d97706" font-weight="bold">P1=0, P2=1</text>

<!-- Wezel D: 10 -->
<circle cx="110" cy="300" r="38" class="node-circ"/>
<text x="110" y="290" class="node-txt-main">Stan D</text>
<text x="110" y="305" class="node-code">y1y2 = 10</text>
<text x="110" y="320" class="node-txt-sub">P1=0, P2=0</text>

<!-- Przejscie A -> B (woda rosnie do x1=1) -->
<path d="M 148 160 L 342 160" class="trans-line"/>
<rect x="215" y="142" width="75" height="18" rx="4" fill="#eff6ff" stroke="#bfdbfe"/>
<text x="252" y="155" class="trans-txt" text-anchor="middle">x1=1 (pełny)</text>

<!-- Przejscie B -> C (woda opada do x2=0) -->
<path d="M 380 198 L 380 262" class="trans-line"/>
<rect x="390" y="222" width="75" height="18" rx="4" fill="#eff6ff" stroke="#bfdbfe"/>
<text x="427" y="235" class="trans-txt" text-anchor="middle">x2=0 (pusty)</text>

<!-- Przejscie C -> D (woda rosnie do x1=1) -->
<path d="M 342 300 L 148 300" class="trans-line"/>
<rect x="215" y="282" width="75" height="18" rx="4" fill="#eff6ff" stroke="#bfdbfe"/>
<text x="252" y="295" class="trans-txt" text-anchor="middle">x1=1 (pełny)</text>

<!-- Przejscie D -> A (woda opada do x2=0) -->
<path d="M 110 262 L 110 198" class="trans-line"/>
<rect x="30" y="222" width="75" height="18" rx="4" fill="#eff6ff" stroke="#bfdbfe"/>
<text x="67" y="235" class="trans-txt" text-anchor="middle">x2=0 (pusty)</text>

<!-- PANEL PRAWY: ROWNANIA WOLNE OD HAZARDU I REALIZACJA -->
<rect x="505" y="68" width="630" height="310" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
<text x="525" y="90" class="section-title">2. Realizacja logiczna wolna od hazardu statycznego</text>

<rect x="525" y="105" width="590" height="75" rx="6" fill="#f8fafc" stroke="#e2e8f0"/>
<text x="540" y="125" font-size="11.5" font-weight="bold" fill="#0f172a">Równania zmiennych stanu i wyjść (model Moore&#8217;a):</text>
<text x="540" y="145" font-size="11.5" fill="#1e293b">&#8226; <tspan font-weight="bold" fill="#7c3aed">Y1</tspan> = x2&#773; &#183; y2 + y1 &#183; x2 + <tspan fill="#b91c1c" font-weight="bold">y1 &#183; y2</tspan>  <tspan fill="#b91c1c" font-size="10.5">(sklejenie redundantne przeciw hazardowi statycznemu)</tspan></text>
<text x="540" y="165" font-size="11.5" fill="#1e293b">&#8226; <tspan font-weight="bold" fill="#7c3aed">Y2</tspan> = y1&#773; &#183; x1 + y2 &#183; x1&#773; + <tspan fill="#b91c1c" font-weight="bold">y1&#773; &#183; y2</tspan>  <tspan fill="#b91c1c" font-size="10.5">(sklejenie redundantne przeciw hazardowi statycznemu)</tspan></text>
<text x="540" y="185" font-size="11.5" fill="#1e293b">&#8226; <tspan font-weight="bold" fill="#2563eb">P1</tspan> = y1&#773; &#183; y2&#773; (Stan A) &#160;&#160;&#160;&#160; &#8226; <tspan font-weight="bold" fill="#d97706">P2</tspan> = y1 &#183; y2 (Stan C)</text>

<!-- Mini Schemat Blokowy -->
<rect x="525" y="190" width="280" height="175" rx="6" fill="#ffffff" stroke="#cbd5e1"/>
<text x="535" y="210" font-size="11" font-weight="bold" fill="#1e293b">Sprzężenie zwrotne w pętli asynchronicznej:</text>
<rect x="545" y="225" width="105" height="110" rx="4" fill="#f0fdf4" stroke="#166534" stroke-width="1.6"/>
<text x="597" y="270" font-size="11" font-weight="bold" fill="#166534" text-anchor="middle">Układ</text>
<text x="597" y="285" font-size="11" font-weight="bold" fill="#166534" text-anchor="middle">Kombinacyjny</text>

<line x1="510" y1="245" x2="545" y2="245" class="wire"/>
<text x="505" y="248" font-size="10.5" font-weight="bold" fill="#0d9488" text-anchor="end">x1</text>
<line x1="510" y1="265" x2="545" y2="265" class="wire"/>
<text x="505" y="268" font-size="10.5" font-weight="bold" fill="#0d9488" text-anchor="end">x2</text>

<line x1="650" y1="250" x2="720" y2="250" class="wire"/>
<circle cx="720" cy="250" r="3" fill="#7c3aed"/>
<text x="690" y="242" font-size="10" font-weight="bold" fill="#7c3aed">Y1</text>
<line x1="720" y1="250" x2="720" y2="345" class="wire-fb"/>
<line x1="720" y1="345" x2="530" y2="345" class="wire-fb"/>
<line x1="530" y1="345" x2="530" y2="295" class="wire-fb"/>
<line x1="530" y1="295" x2="545" y2="295" class="wire-fb"/>
<text x="535" y="308" font-size="9" font-weight="bold" fill="#9333ea">y1</text>

<line x1="650" y1="280" x2="750" y2="280" class="wire"/>
<circle cx="750" cy="280" r="3" fill="#7c3aed"/>
<text x="690" y="274" font-size="10" font-weight="bold" fill="#7c3aed">Y2</text>
<line x1="750" y1="280" x2="750" y2="355" class="wire-fb"/>
<line x1="750" y1="355" x2="520" y2="355" class="wire-fb"/>
<line x1="520" y1="355" x2="520" y2="315" class="wire-fb"/>
<line x1="520" y1="315" x2="545" y2="315" class="wire-fb"/>
<text x="535" y="328" font-size="9" font-weight="bold" fill="#9333ea">y2</text>

<!-- Wyjscia P1, P2 -->
<rect x="820" y="190" width="295" height="175" rx="6" fill="#ffffff" stroke="#cbd5e1"/>
<text x="835" y="212" font-size="11" font-weight="bold" fill="#1e293b">Diody wyjściowe i przekaźniki pomp:</text>
<rect x="840" y="235" width="85" height="40" rx="4" fill="#eff6ff" stroke="#2563eb" stroke-width="1.5"/>
<text x="882" y="258" font-size="10" font-weight="bold" fill="#2563eb" text-anchor="middle">P1 = y1&#773; &#183; y2&#773;</text>
<line x1="925" y1="255" x2="980" y2="255" class="wire-p1"/>
<polygon points="980,250 995,255 980,260" fill="#2563eb"/>
<text x="1005" y="259" font-size="11" font-weight="bold" fill="#2563eb">Pompa P1 (LED)</text>

<rect x="840" y="295" width="85" height="40" rx="4" fill="#fffbeb" stroke="#d97706" stroke-width="1.5"/>
<text x="882" y="318" font-size="10" font-weight="bold" fill="#d97706" text-anchor="middle">P2 = y1 &#183; y2</text>
<line x1="925" y1="315" x2="980" y2="315" class="wire-p2"/>
<polygon points="980,310 995,315 980,320" fill="#d97706"/>
<text x="1005" y="319" font-size="11" font-weight="bold" fill="#d97706">Pompa P2 (LED)</text>

<!-- DOL: PRZEBIEGI CZASOWE -->
<rect x="15" y="390" width="1120" height="315" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
<text x="35" y="412" class="section-title">3. Wykres czasowy pracy automatu wieży ciśnień (Dwa pełne cykle na przemian: P1, potem P2)</text>

{grid_lines}
{phase_texts}

<text x="140" y="460" class="sig-name">Poziom H2O</text>
<polyline points="150,470 270,455 390,440 510,455 630,470 750,455 870,440 990,455 1110,470" class="sig-h2o"/>
<text x="148" y="443" font-size="9" fill="#0284c7">x1 (góra)</text>
<text x="148" y="473" font-size="9" fill="#0284c7">x2 (dół)</text>

<text x="140" y="495" class="sig-name">x1 (górny)</text>
<polyline points="150,505 390,505 390,485 510,485 510,505 870,505 870,485 990,485 990,505 1110,505" class="sig-x"/>

<text x="140" y="530" class="sig-name">x2 (dolny)</text>
<polyline points="150,540 270,540 270,520 630,520 630,540 750,540 750,520 1110,520" class="sig-x"/>

<text x="140" y="565" class="sig-name">y1 (stan)</text>
<polyline points="150,575 630,575 630,555 1110,555" class="sig-y"/>

<text x="140" y="600" class="sig-name">y2 (stan)</text>
<polyline points="150,610 390,610 390,590 870,590 870,610 1110,610" class="sig-y"/>

<text x="140" y="635" class="sig-name" style="fill:#2563eb;">Pompa P1</text>
<polyline points="150,625 390,625 390,645 1110,645" class="wire-p1"/>

<text x="140" y="670" class="sig-name" style="fill:#d97706;">Pompa P2</text>
<polyline points="150,680 630,680 630,660 870,660 870,680 1110,680" class="wire-p2"/>

</svg>'''

# Save all SVGs and test them:
from generate_clean_lab4_svgs import test_svg
from generate_all_lab4_assets import get_svg_zad2, get_svg_zad3, get_svg_zad4, get_svg_zad5, get_svg_zad6

svg_map = {
    "lab4/schematy/zad1_wieza_cisnien.svg": make_zad1_svg,
    "lab4/schematy/zad2_pompy_odwadniajace.svg": get_svg_zad2,
    "lab4/schematy/zad3_sterowanie_silnikiem.svg": get_svg_zad3,
    "lab4/schematy/zad4_mieszalnik_farb.svg": get_svg_zad4,
    "lab4/schematy/zad5_wieza_dwustopniowa.svg": get_svg_zad5,
    "lab4/schematy/zad6_wentylacja.svg": get_svg_zad6,
}

for path, fn in svg_map.items():
    with open(path, "w", encoding="utf-8") as f:
        f.write(fn())
    assert test_svg(path), f"Blad w {path}"

print("Wszystkie 6 schematow SVG w pelni zweryfikowane!")
