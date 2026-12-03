import sys

content = r'''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kompletny generator materiałów przygotowawczych dla Ćwiczenia 4:
Asynchroniczne automaty sekwencyjne
Przedmiot: Teoria Układów Cyfrowych (TUC)
"""

import os
import subprocess
import shutil

os.makedirs("lab4/schematy", exist_ok=True)

def test_svg(svg_path):
    png_path = svg_path.replace(".svg", "_test.png")
    cmd = f'rsvg-convert -o "{png_path}" "{svg_path}"'
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if res.returncode != 0:
        print(f"Error converting {svg_path}: {res.stderr}")
        return False
    else:
        print(f"OK: {svg_path}")
        if os.path.exists(png_path):
            os.remove(png_path)
        return True

# -----------------------------------------------------------------------------
# GENEROWANIE 6 WEKTOROWYCH SCHEMATOW SVG
# -----------------------------------------------------------------------------

def get_svg_zad1():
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

def get_svg_zad2():
    ts = [150, 270, 390, 510, 630, 750, 870, 990]
    phases = ["1. Woda rośnie", "2. P1 odwadnia", "3. Woda rośnie", "4. P2 odwadnia",
              "5. Woda rośnie", "6. P1 odwadnia", "7. Woda rośnie", "8. P2 odwadnia"]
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
    .trans-line {{ stroke: #334155; stroke-width: 1.8; fill: none; marker-end: url(#arrow2); }}
    .trans-txt {{ font-size: 10px; font-weight: bold; fill: #0369a1; }}
    .wire {{ stroke: #0f172a; stroke-width: 1.6; fill: none; }}
    .wire-p1 {{ stroke: #2563eb; stroke-width: 2.2; fill: none; }}
    .wire-p2 {{ stroke: #d97706; stroke-width: 2.2; fill: none; }}
    .sig-name {{ font-size: 12px; font-weight: bold; fill: #1e293b; text-anchor: end; }}
    .sig-h2o {{ stroke: #0284c7; stroke-width: 2.2; fill: none; }}
    .sig-x {{ stroke: #0d9488; stroke-width: 2.0; fill: none; }}
    .sig-y {{ stroke: #7c3aed; stroke-width: 2.0; fill: none; }}
    .grid-line {{ stroke: #e2e8f0; stroke-width: 1.2; stroke-dasharray: 2,2; }}
    .phase-label {{ font-size: 10px; font-weight: bold; fill: #64748b; text-anchor: middle; }}
  </style>
  <marker id="arrow2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
    <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#334155"/>
  </marker>
</defs>

<!-- NAGLOWEK -->
<rect x="15" y="12" width="1120" height="48" rx="8" fill="#f8fafc" stroke="#e2e8f0"/>
<text x="35" y="34" class="title">Zadanie 2: Układ sterowania dwiema pompami odwadniającymi (przepompownia)</text>
<text x="35" y="50" class="subtitle">Załączanie przy x1=1 (zbiornik pełny), wyłączanie przy x2=0 (zbiornik pusty) &#8226; Praca naprzemienna P1 i P2</text>

<!-- PANEL LEWY: GRAF PRZEJSC -->
<rect x="15" y="68" width="480" height="310" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
<text x="30" y="90" class="section-title">1. Graf przejść automatu odwadniającego (kod Graya y1 y2)</text>

<!-- Wezel A: 00 (woda naplywa, pompy off) -->
<circle cx="110" cy="160" r="38" class="node-circ"/>
<text x="110" y="150" class="node-txt-main">Stan A</text>
<text x="110" y="165" class="node-code">y1y2 = 00</text>
<text x="110" y="180" class="node-txt-sub">P1=0, P2=0</text>

<!-- Wezel B: 01 (odwadnianie P1) -->
<circle cx="380" cy="160" r="38" class="node-circ"/>
<text x="380" y="150" class="node-txt-main">Stan B</text>
<text x="380" y="165" class="node-code">y1y2 = 01</text>
<text x="380" y="180" class="node-txt-sub" fill="#2563eb" font-weight="bold">P1=1, P2=0</text>

<!-- Wezel C: 11 (woda naplywa powtornie) -->
<circle cx="380" cy="300" r="38" class="node-circ"/>
<text x="380" y="290" class="node-txt-main">Stan C</text>
<text x="380" y="305" class="node-code">y1y2 = 11</text>
<text x="380" y="320" class="node-txt-sub">P1=0, P2=0</text>

<!-- Wezel D: 10 (odwadnianie P2) -->
<circle cx="110" cy="300" r="38" class="node-circ"/>
<text x="110" y="290" class="node-txt-main">Stan D</text>
<text x="110" y="305" class="node-code">y1y2 = 10</text>
<text x="110" y="320" class="node-txt-sub" fill="#d97706" font-weight="bold">P1=0, P2=1</text>

<!-- Przejscia -->
<path d="M 148 160 L 342 160" class="trans-line"/>
<rect x="215" y="142" width="75" height="18" rx="4" fill="#eff6ff" stroke="#bfdbfe"/>
<text x="252" y="155" class="trans-txt" text-anchor="middle">x1=1 (pełny)</text>

<path d="M 380 198 L 380 262" class="trans-line"/>
<rect x="390" y="222" width="75" height="18" rx="4" fill="#eff6ff" stroke="#bfdbfe"/>
<text x="427" y="235" class="trans-txt" text-anchor="middle">x2=0 (pusty)</text>

<path d="M 342 300 L 148 300" class="trans-line"/>
<rect x="215" y="282" width="75" height="18" rx="4" fill="#eff6ff" stroke="#bfdbfe"/>
<text x="252" y="295" class="trans-txt" text-anchor="middle">x1=1 (pełny)</text>

<path d="M 110 262 L 110 198" class="trans-line"/>
<rect x="30" y="222" width="75" height="18" rx="4" fill="#eff6ff" stroke="#bfdbfe"/>
<text x="67" y="235" class="trans-txt" text-anchor="middle">x2=0 (pusty)</text>

<!-- PANEL PRAWY: ROWNANIA I REALIZACJA -->
<rect x="505" y="68" width="630" height="310" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
<text x="525" y="90" class="section-title">2. Równania syntezy i logika sterowania pompami</text>

<rect x="525" y="105" width="590" height="85" rx="6" fill="#f8fafc" stroke="#e2e8f0"/>
<text x="540" y="125" font-size="11.5" font-weight="bold" fill="#0f172a">Równania zmiennych stanu i sterowania pompami:</text>
<text x="540" y="145" font-size="11.5" fill="#1e293b">&#8226; <tspan font-weight="bold" fill="#7c3aed">Y1</tspan> = x2&#773; &#183; y2 + y1 &#183; x2 + <tspan fill="#b91c1c" font-weight="bold">y1 &#183; y2</tspan>  <tspan fill="#b91c1c" font-size="10.5">(sklejenie wolne od hazardu)</tspan></text>
<text x="540" y="165" font-size="11.5" fill="#1e293b">&#8226; <tspan font-weight="bold" fill="#7c3aed">Y2</tspan> = y1&#773; &#183; x1 + y2 &#183; x1&#773; + <tspan fill="#b91c1c" font-weight="bold">y1&#773; &#183; y2</tspan>  <tspan fill="#b91c1c" font-size="10.5">(sklejenie wolne od hazardu)</tspan></text>
<text x="540" y="183" font-size="11.5" fill="#1e293b">&#8226; <tspan font-weight="bold" fill="#2563eb">P1</tspan> = y1&#773; &#183; y2 (aktywna w stanie B) &#160;&#160;&#160;&#160; &#8226; <tspan font-weight="bold" fill="#d97706">P2</tspan> = y1 &#183; y2&#773; (aktywna w stanie D)</text>

<rect x="525" y="200" width="590" height="165" rx="6" fill="#ffffff" stroke="#cbd5e1"/>
<text x="540" y="220" font-size="11" font-weight="bold" fill="#1e293b">Porównanie z Zadaniem 1 (symetria dwoista):</text>
<text x="540" y="240" font-size="10.5" fill="#334155">W Zadaniu 1 pompy włączały się przy braku wody (napełnianie zbiornika wieży ciśnień).</text>
<text x="540" y="258" font-size="10.5" fill="#334155">W Zadaniu 2 pompy włączają się przy nadmiarze cieczy (odwadnianie / przepompownia ścieków).</text>
<text x="540" y="276" font-size="10.5" fill="#334155">Równania zmiennych stanu Y1 i Y2 są identyczne dzięki zachowaniu cyklicznego kodu Graya,</text>
<text x="540" y="294" font-size="10.5" fill="#334155">natomiast stany załączenia wyjść P1 i P2 są przesunięte w fazie o pół cyklu (stany B i D zamiast A i C).</text>

<!-- DOL: PRZEBIEGI CZASOWE -->
<rect x="15" y="390" width="1120" height="315" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
<text x="35" y="412" class="section-title">3. Wykres czasowy pracy pomp odwadniających (zbiornik wzrasta -> P1 wypompowuje -> wzrasta -> P2 wypompowuje)</text>

{grid_lines}
{phase_texts}

<!-- Poziom H2O (odwadnianie) -->
<text x="140" y="460" class="sig-name">Poziom H2O</text>
<polyline points="150,470 270,440 390,470 510,440 630,470 750,440 870,470 990,440 1110,470" class="sig-h2o"/>

<!-- x1 -->
<text x="140" y="495" class="sig-name">x1 (górny)</text>
<polyline points="150,505 270,505 270,485 300,485 300,505 510,505 510,485 540,485 540,505 750,505 750,485 780,485 780,505 990,505 990,485 1020,485 1020,505 1110,505" class="sig-x"/>

<!-- x2 -->
<text x="140" y="530" class="sig-name">x2 (dolny)</text>
<polyline points="150,540 210,540 210,520 390,520 390,540 450,540 450,520 630,520 630,540 690,540 690,520 870,520 870,540 930,540 930,520 1110,520" class="sig-x"/>

<!-- y1 -->
<text x="140" y="565" class="sig-name">y1 (stan)</text>
<polyline points="150,575 390,575 390,555 870,555 870,575 1110,575" class="sig-y"/>

<!-- y2 -->
<text x="140" y="600" class="sig-name">y2 (stan)</text>
<polyline points="150,610 270,610 270,590 630,590 630,610 750,610 750,590 1110,590" class="sig-y"/>

<!-- P1 -->
<text x="140" y="635" class="sig-name" style="fill:#2563eb;">Pompa P1</text>
<polyline points="150,645 270,645 270,625 390,625 390,645 750,645 750,625 870,625 870,645 1110,645" class="wire-p1"/>

<!-- P2 -->
<text x="140" y="670" class="sig-name" style="fill:#d97706;">Pompa P2</text>
<polyline points="150,680 510,680 510,660 630,660 630,680 990,680 990,660 1110,660" class="wire-p2"/>

</svg>'''

def get_svg_zad3():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1150 720" width="100%" height="720" style="background:#ffffff; font-family: 'Segoe UI', -apple-system, Arial, sans-serif;">
<defs>
  <style>
    .title { font-size: 16px; font-weight: bold; fill: #1d3557; }
    .subtitle { font-size: 12px; fill: #457b9d; }
    .section-title { font-size: 13px; font-weight: bold; fill: #1d3557; }
    .node-circ { fill: #f8fafc; stroke: #1d3557; stroke-width: 2.2; }
    .node-txt-main { font-size: 12px; font-weight: bold; fill: #0f172a; text-anchor: middle; }
    .node-txt-sub { font-size: 10px; fill: #475569; text-anchor: middle; }
    .trans-line { stroke: #334155; stroke-width: 1.8; fill: none; marker-end: url(#arrow3); }
    .trans-txt { font-size: 10px; font-weight: bold; fill: #0369a1; }
    .wire { stroke: #0f172a; stroke-width: 1.6; fill: none; }
    .sig-name { font-size: 12px; font-weight: bold; fill: #1e293b; text-anchor: end; }
    .sig-btn { stroke: #0284c7; stroke-width: 2.0; fill: none; }
    .wire-p1 { stroke: #2563eb; stroke-width: 2.2; fill: none; }
    .grid-line { stroke: #e2e8f0; stroke-width: 1.2; stroke-dasharray: 2,2; }
    .ff-body { fill: #f8fafc; stroke: #0284c7; stroke-width: 1.8; }
    .phase-label { font-size: 9.5px; font-weight: bold; fill: #64748b; text-anchor: middle; }
  </style>
  <marker id="arrow3" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
    <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#334155"/>
  </marker>
</defs>

<!-- NAGLOWEK -->
<rect x="15" y="12" width="1120" height="48" rx="8" fill="#f8fafc" stroke="#e2e8f0"/>
<text x="35" y="34" class="title">Zadanie 3: Układ sterowania silnikiem (prawo P, lewo L, hamowanie H)</text>
<text x="35" y="50" class="subtitle">Przyciski impulsowe xP, xL, xH &#8226; Wzajemna blokada kierunków &#8226; Zatrzymanie wyłącznie przyciskiem xH</text>

<!-- PANEL LEWY: GRAF PRZEJSC -->
<rect x="15" y="68" width="450" height="310" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
<text x="30" y="90" class="section-title">1. Graf stanów automatu ze sprzętową blokadą</text>

<!-- Wezel STOP -->
<circle cx="225" cy="150" r="36" class="node-circ"/>
<text x="225" y="145" class="node-txt-main">STOP</text>
<text x="225" y="162" class="node-txt-sub" fill="#dc2626" font-weight="bold">H=1, P=0, L=0</text>

<!-- Wezel PRAWO -->
<circle cx="100" cy="300" r="36" class="node-circ"/>
<text x="100" y="295" class="node-txt-main">PRAWO</text>
<text x="100" y="312" class="node-txt-sub" fill="#2563eb" font-weight="bold">P=1, L=0, H=0</text>

<!-- Wezel LEWO -->
<circle cx="350" cy="300" r="36" class="node-circ"/>
<text x="350" y="295" class="node-txt-main">LEWO</text>
<text x="350" y="312" class="node-txt-sub" fill="#d97706" font-weight="bold">L=1, P=0, H=0</text>

<!-- Przejscia -->
<path d="M 200 175 L 125 270" class="trans-line"/>
<text x="140" y="215" class="trans-txt">xP=1</text>

<path d="M 125 270 L 205 175" class="trans-line" stroke="#dc2626"/>
<text x="180" y="240" font-size="10" font-weight="bold" fill="#dc2626">xH=1</text>

<path d="M 250 175 L 325 270" class="trans-line"/>
<text x="300" y="215" class="trans-txt">xL=1</text>

<path d="M 325 270 L 245 175" class="trans-line" stroke="#dc2626"/>
<text x="260" y="240" font-size="10" font-weight="bold" fill="#dc2626">xH=1</text>

<text x="225" y="340" font-size="11" font-weight="bold" fill="#b91c1c" text-anchor="middle">&#10006; Brak bezpośredniego przejścia PRAWO &#8596; LEWO</text>

<!-- PANEL PRAWY: SCHEMAT NA PRZERZUTNIKACH RS -->
<rect x="475" y="68" width="660" height="310" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
<text x="495" y="90" class="section-title">2. Realizacja sprzętowa na dwóch asynchronicznych przerzutnikach RS</text>

<!-- Przerzutnik RS1 (Prawo) -->
<rect x="520" y="125" width="110" height="90" rx="6" class="ff-body"/>
<text x="575" y="145" font-size="11" font-weight="bold" fill="#0284c7" text-anchor="middle">Przerzutnik RS1</text>
<text x="575" y="160" font-size="10" fill="#64748b" text-anchor="middle">(Panel 37/38)</text>
<text x="535" y="175" font-size="10" font-weight="bold" fill="#334155">S1</text>
<text x="535" y="200" font-size="10" font-weight="bold" fill="#334155">R1</text>
<text x="615" y="180" font-size="11" font-weight="bold" fill="#2563eb">Q1 (P)</text>

<!-- Przerzutnik RS2 (Lewo) -->
<rect x="520" y="250" width="110" height="90" rx="6" class="ff-body"/>
<text x="575" y="270" font-size="11" font-weight="bold" fill="#0284c7" text-anchor="middle">Przerzutnik RS2</text>
<text x="575" y="285" font-size="10" fill="#64748b" text-anchor="middle">(Panel 37/38)</text>
<text x="535" y="300" font-size="10" font-weight="bold" fill="#334155">S2</text>
<text x="535" y="325" font-size="10" font-weight="bold" fill="#334155">R2</text>
<text x="615" y="305" font-size="11" font-weight="bold" fill="#d97706">Q2 (L)</text>

<!-- Rownania logiczne obok -->
<rect x="670" y="125" width="445" height="215" rx="6" fill="#f8fafc" stroke="#e2e8f0"/>
<text x="690" y="150" font-size="12" font-weight="bold" fill="#0f172a">Funkcje wzbudzeń i blokady sprzętowej:</text>
<text x="690" y="175" font-size="11.5" fill="#1e293b">&#8226; <tspan font-weight="bold" fill="#2563eb">S1</tspan> = xP &#183; Q2&#773; &#160;&#160;(zezwolenie na jazdę w prawo tylko gdy nie jedzie w lewo)</text>
<text x="690" y="200" font-size="11.5" fill="#1e293b">&#8226; <tspan font-weight="bold" fill="#2563eb">R1</tspan> = xH &#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;(kasowanie natychmiastowe przyciskiem hamulca)</text>
<text x="690" y="230" font-size="11.5" fill="#1e293b">&#8226; <tspan font-weight="bold" fill="#d97706">S2</tspan> = xL &#183; Q1&#773; &#160;&#160;(zezwolenie na jazdę w lewo tylko gdy nie jedzie w prawo)</text>
<text x="690" y="255" font-size="11.5" fill="#1e293b">&#8226; <tspan font-weight="bold" fill="#d97706">R2</tspan> = xH &#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;(kasowanie natychmiastowe przyciskiem hamulca)</text>
<text x="690" y="285" font-size="11.5" fill="#1e293b">&#8226; <tspan font-weight="bold" fill="#dc2626">H</tspan> = Q1&#773; &#183; Q2&#773; = (P + L)&#773; &#160;&#160;<tspan fill="#64748b">(bramka NOR na Panelu 36 sygnalizuje postój)</tspan></text>
<text x="690" y="315" font-size="11" font-weight="bold" fill="#166534">&#10004; Naciśnięcie xL w trakcie jazdy w prawo jest całkowicie ignorowane!</text>

<!-- DOL: PRZEBIEGI CZASOWE -->
<rect x="15" y="390" width="1120" height="315" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
<text x="35" y="412" class="section-title">3. Wykres czasowy sterowania pracą silnika i test ignorowania przycisków w ruchu</text>

<line x1="150" y1="425" x2="150" y2="685" class="grid-line"/>
<line x1="290" y1="425" x2="290" y2="685" class="grid-line"/>
<line x1="430" y1="425" x2="430" y2="685" class="grid-line"/>
<line x1="570" y1="425" x2="570" y2="685" class="grid-line"/>
<line x1="710" y1="425" x2="710" y2="685" class="grid-line"/>
<line x1="850" y1="425" x2="850" y2="685" class="grid-line"/>
<line x1="990" y1="425" x2="990" y2="685" class="grid-line"/>

<text x="220" y="430" class="phase-label">1. Impuls xP -> Start Prawo</text>
<text x="360" y="430" class="phase-label">2. Impuls xL (IGNOROWANY)</text>
<text x="500" y="430" class="phase-label">3. Impuls xH -> Stop/Hamulec</text>
<text x="640" y="430" class="phase-label">4. Impuls xL -> Start Lewo</text>
<text x="780" y="430" class="phase-label">5. Impuls xP (IGNOROWANY)</text>
<text x="920" y="430" class="phase-label">6. Impuls xH -> Stop</text>

<!-- xP -->
<text x="140" y="465" class="sig-name">Przycisk xP</text>
<polyline points="150,470 200,470 200,450 240,450 240,470 730,470 730,450 770,450 770,470 1110,470" class="sig-btn"/>

<!-- xL -->
<text x="140" y="505" class="sig-name">Przycisk xL</text>
<polyline points="150,510 340,510 340,490 380,490 380,510 600,510 600,490 640,490 640,510 1110,510" class="sig-btn"/>

<!-- xH -->
<text x="140" y="545" class="sig-name">Przycisk xH</text>
<polyline points="150,550 480,550 480,530 520,530 520,550 880,550 880,530 920,530 920,550 1110,550" class="sig-btn" style="stroke:#dc2626;"/>

<!-- Wyjscie P (Prawo) -->
<text x="140" y="590" class="sig-name" style="fill:#2563eb;">Wyjście P (Prawo)</text>
<polyline points="150,600 200,600 200,575 480,575 480,600 1110,600" class="wire-p1"/>

<!-- Wyjscie L (Lewo) -->
<text x="140" y="630" class="sig-name" style="fill:#d97706;">Wyjście L (Lewo)</text>
<polyline points="150,640 600,640 600,615 880,615 880,640 1110,640" style="stroke:#d97706; stroke-width:2.2; fill:none;"/>

<!-- Wyjscie H (Hamowanie) -->
<text x="140" y="670" class="sig-name" style="fill:#dc2626;">Wyjście H (Hamulec)</text>
<polyline points="150,655 200,655 200,680 480,680 480,655 600,655 600,680 880,680 880,655 1110,655" style="stroke:#dc2626; stroke-width:2.2; fill:none;"/>

</svg>'''

def get_svg_zad4():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1150 720" width="100%" height="720" style="background:#ffffff; font-family: 'Segoe UI', -apple-system, Arial, sans-serif;">
<defs>
  <style>
    .title { font-size: 16px; font-weight: bold; fill: #1d3557; }
    .subtitle { font-size: 12px; fill: #457b9d; }
    .section-title { font-size: 13px; font-weight: bold; fill: #1d3557; }
    .node-circ { fill: #f8fafc; stroke: #1d3557; stroke-width: 2.2; }
    .node-txt-main { font-size: 12px; font-weight: bold; fill: #0f172a; text-anchor: middle; }
    .node-txt-sub { font-size: 10px; fill: #475569; text-anchor: middle; }
    .trans-line { stroke: #334155; stroke-width: 1.8; fill: none; marker-end: url(#arrow4); }
    .trans-txt { font-size: 10px; font-weight: bold; fill: #0369a1; }
    .sig-name { font-size: 12px; font-weight: bold; fill: #1e293b; text-anchor: end; }
    .sig-h2o { stroke: #0284c7; stroke-width: 2.2; fill: none; }
    .grid-line { stroke: #e2e8f0; stroke-width: 1.2; stroke-dasharray: 2,2; }
    .phase-label { font-size: 10px; font-weight: bold; fill: #64748b; text-anchor: middle; }
  </style>
  <marker id="arrow4" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
    <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#334155"/>
  </marker>
</defs>

<!-- NAGLOWEK -->
<rect x="15" y="12" width="1120" height="48" rx="8" fill="#f8fafc" stroke="#e2e8f0"/>
<text x="35" y="34" class="title">Zadanie 4: Zbiornik mieszalnika farb (czujniki x1, x2, x3 &#8226; Z1, Z2, M, O)</text>
<text x="35" y="50" class="subtitle">Trzy poziomy cieczy &#8226; Sekwencja: Napełnianie Z1 -> Mieszanie M i dopływ Z2 -> Opróżnianie O</text>

<!-- PANEL LEWY: GRAF CYKLU TECHNOLOGICZNEGO -->
<rect x="15" y="68" width="500" height="310" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
<text x="30" y="90" class="section-title">1. Graf sekwencji technologicznej procesu mieszania farb</text>

<!-- Krok 1: Napelnianie Z1 -->
<circle cx="100" cy="180" r="38" class="node-circ"/>
<text x="100" y="170" class="node-txt-main">Faza 1</text>
<text x="100" y="185" font-size="10" font-weight="bold" fill="#0284c7" text-anchor="middle">y1y2 = 00</text>
<text x="100" y="200" class="node-txt-sub" fill="#2563eb" font-weight="bold">Z1=1</text>

<!-- Krok 2: Mieszanie M + Z2 -->
<circle cx="260" cy="180" r="38" class="node-circ"/>
<text x="260" y="170" class="node-txt-main">Faza 2</text>
<text x="260" y="185" font-size="10" font-weight="bold" fill="#0284c7" text-anchor="middle">y1y2 = 01</text>
<text x="260" y="200" class="node-txt-sub" fill="#d97706" font-weight="bold">Z2=1, M=1</text>

<!-- Krok 3: Oproznianie O (pelny) -->
<circle cx="420" cy="180" r="38" class="node-circ"/>
<text x="420" y="170" class="node-txt-main">Faza 3</text>
<text x="420" y="185" font-size="10" font-weight="bold" fill="#0284c7" text-anchor="middle">y1y2 = 11</text>
<text x="420" y="200" class="node-txt-sub" fill="#dc2626" font-weight="bold">O=1</text>

<!-- Krok 4: Oproznianie O (ponizej x2) -->
<circle cx="260" cy="310" r="38" class="node-circ"/>
<text x="260" y="300" class="node-txt-main">Faza 4</text>
<text x="260" y="315" font-size="10" font-weight="bold" fill="#0284c7" text-anchor="middle">y1y2 = 10</text>
<text x="260" y="330" class="node-txt-sub" fill="#dc2626" font-weight="bold">O=1</text>

<!-- Przejscia -->
<path d="M 138 180 L 222 180" class="trans-line"/>
<text x="180" y="172" class="trans-txt" text-anchor="middle">x2=1</text>

<path d="M 298 180 L 382 180" class="trans-line"/>
<text x="340" y="172" class="trans-txt" text-anchor="middle">x1=1</text>

<path d="M 420 218 L 420 280 L 298 310" class="trans-line"/>
<text x="390" y="260" class="trans-txt">x2=0</text>

<path d="M 222 310 L 100 280 L 100 218" class="trans-line"/>
<text x="135" y="260" class="trans-txt">x3=0</text>

<!-- PANEL PRAWY: TABELA SYGNAŁÓW I LOGIKA -->
<rect x="525" y="68" width="610" height="310" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
<text x="545" y="90" class="section-title">2. Urządzenia wykonawcze i funkcje logiczne</text>

<rect x="545" y="105" width="570" height="95" rx="6" fill="#f8fafc" stroke="#e2e8f0"/>
<text x="560" y="125" font-size="11.5" font-weight="bold" fill="#0f172a">Zmienne stanu (kod Graya 00 -> 01 -> 11 -> 10) i wyjścia:</text>
<text x="560" y="145" font-size="11" fill="#1e293b">&#8226; <tspan font-weight="bold" fill="#2563eb">Z1 (Zawór składnika 1)</tspan> = y1&#773; &#183; y2&#773; &#160;&#160;(otwarty gdy pusty do poziomu x2)</text>
<text x="560" y="165" font-size="11" fill="#1e293b">&#8226; <tspan font-weight="bold" fill="#d97706">Z2 (Zawór składnika 2)</tspan> = y1&#773; &#183; y2 &#160;&#160;&#160;&#160;&#8226; <tspan font-weight="bold" fill="#16a34a">M (Mieszadło)</tspan> = y1&#773; &#183; y2</text>
<text x="560" y="185" font-size="11" fill="#1e293b">&#8226; <tspan font-weight="bold" fill="#dc2626">O (Zawór odpływu)</tspan> = y1 &#160;&#160;(otwarty w fazach 3 i 4: y1y2=11 oraz 10 aż do x3=0)</text>

<rect x="545" y="210" width="570" height="155" rx="6" fill="#ffffff" stroke="#cbd5e1"/>
<text x="560" y="230" font-size="11" font-weight="bold" fill="#1e293b">Warunki przełączania czujników poziomu:</text>
<text x="560" y="250" font-size="10.5" fill="#334155">&#8226; x1 (górny czujnik): osiągnięcie pełnego zbiornika &#8594; stop mieszadła i Z2, start odpływu O.</text>
<text x="560" y="270" font-size="10.5" fill="#334155">&#8226; x2 (środkowy czujnik): przełączenie ze składnika Z1 na składnik Z2 + start mieszadła M.</text>
<text x="560" y="290" font-size="10.5" fill="#334155">&#8226; x3 (dolny czujnik): spadek poniżej x3 &#8594; zamknięcie odpływu O, powrót do napełniania Z1.</text>
<text x="560" y="310" font-size="10.5" font-weight="bold" fill="#166534">&#10004; Zastosowanie 4 stanów w kodzie Graya eliminuje wyścigi krytyczne przy opróżnianiu.</text>

<!-- DOL: PRZEBIEGI CZASOWE -->
<rect x="15" y="390" width="1120" height="315" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
<text x="35" y="412" class="section-title">3. Przebieg czasowy pełnego cyklu produkcji farby w mieszalniku</text>

<line x1="150" y1="425" x2="150" y2="685" class="grid-line"/>
<line x1="390" y1="425" x2="390" y2="685" class="grid-line"/>
<line x1="630" y1="425" x2="630" y2="685" class="grid-line"/>
<line x1="870" y1="425" x2="870" y2="685" class="grid-line"/>
<line x1="1050" y1="425" x2="1050" y2="685" class="grid-line"/>

<text x="270" y="430" class="phase-label">1. Dopływ Z1 (do x2)</text>
<text x="510" y="430" class="phase-label">2. Dopływ Z2 + Mieszadło M (do x1)</text>
<text x="750" y="430" class="phase-label">3. Opróżnianie odpływem O (do x3)</text>
<text x="960" y="430" class="phase-label">4. Restart cyklu (Z1)</text>

<!-- Poziom cieczy -->
<text x="140" y="460" class="sig-name">Poziom cieczy</text>
<polyline points="150,475 390,455 630,440 870,475 1050,455" class="sig-h2o"/>
<text x="148" y="443" font-size="9" fill="#0284c7">x1 (góra)</text>
<text x="148" y="458" font-size="9" fill="#0284c7">x2 (środek)</text>
<text x="148" y="478" font-size="9" fill="#0284c7">x3 (dół)</text>

<!-- Zawor Z1 -->
<text x="140" y="505" class="sig-name" style="fill:#2563eb;">Zawór Z1</text>
<polyline points="150,495 390,495 390,515 870,515 870,495 1110,495" style="stroke:#2563eb; stroke-width:2.2; fill:none;"/>

<!-- Zawor Z2 -->
<text x="140" y="545" class="sig-name" style="fill:#d97706;">Zawór Z2</text>
<polyline points="150,555 390,555 390,535 630,535 630,555 1110,555" style="stroke:#d97706; stroke-width:2.2; fill:none;"/>

<!-- Mieszadlo M -->
<text x="140" y="585" class="sig-name" style="fill:#16a34a;">Mieszadło M</text>
<polyline points="150,595 390,595 390,575 630,575 630,595 1110,595" style="stroke:#16a34a; stroke-width:2.2; fill:none;"/>

<!-- Odplyw O -->
<text x="140" y="625" class="sig-name" style="fill:#dc2626;">Odpływ O</text>
<polyline points="150,635 630,635 630,615 870,615 870,635 1110,635" style="stroke:#dc2626; stroke-width:2.2; fill:none;"/>

<!-- Stan y1 -->
<text x="140" y="665" class="sig-name" style="fill:#7c3aed;">Stan y1</text>
<polyline points="150,675 630,675 630,655 870,655 870,675 1110,675" style="stroke:#7c3aed; stroke-width:2.0; fill:none;"/>

</svg>'''

def get_svg_zad5():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1150 720" width="100%" height="720" style="background:#ffffff; font-family: 'Segoe UI', -apple-system, Arial, sans-serif;">
<defs>
  <style>
    .title { font-size: 16px; font-weight: bold; fill: #1d3557; }
    .subtitle { font-size: 12px; fill: #457b9d; }
    .section-title { font-size: 13px; font-weight: bold; fill: #1d3557; }
    .node-circ { fill: #f8fafc; stroke: #1d3557; stroke-width: 2.2; }
    .node-txt-main { font-size: 11px; font-weight: bold; fill: #0f172a; text-anchor: middle; }
    .node-txt-sub { font-size: 9.5px; fill: #475569; text-anchor: middle; }
    .trans-line { stroke: #334155; stroke-width: 1.8; fill: none; marker-end: url(#arrow5); }
    .trans-txt { font-size: 10px; font-weight: bold; fill: #0369a1; }
    .sig-name { font-size: 12px; font-weight: bold; fill: #1e293b; text-anchor: end; }
    .sig-h2o { stroke: #0284c7; stroke-width: 2.2; fill: none; }
    .wire-p1 { stroke: #2563eb; stroke-width: 2.2; fill: none; }
    .wire-p2 { stroke: #d97706; stroke-width: 2.2; fill: none; }
    .grid-line { stroke: #e2e8f0; stroke-width: 1.2; stroke-dasharray: 2,2; }
    .phase-label { font-size: 9.5px; font-weight: bold; fill: #64748b; text-anchor: middle; }
  </style>
  <marker id="arrow5" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
    <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#334155"/>
  </marker>
</defs>

<!-- NAGLOWEK -->
<rect x="15" y="12" width="1120" height="48" rx="8" fill="#f8fafc" stroke="#e2e8f0"/>
<text x="35" y="34" class="title">Zadanie 5: Wieża ciśnień z przełączaniem pomp w połowie napełniania i zamianą ról</text>
<text x="35" y="50" class="subtitle">Przełączenie pompy przy x2 &#8226; Wyłączenie przy x1 &#8226; Cykl 1: P1 dół, P2 góra &#8594; Cykl 2: P2 dół, P1 góra</text>

<!-- PANEL LEWY: GRAF PRZEJSC 6 STANOW -->
<rect x="15" y="68" width="530" height="310" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
<text x="30" y="90" class="section-title">1. Pierścieniowy graf 6 stanów roboczych automatu</text>

<!-- 6 Wezlow w ukladzie kołowym -->
<circle cx="90" cy="160" r="34" class="node-circ"/>
<text x="90" y="152" class="node-txt-main">Stan 1</text>
<text x="90" y="167" class="node-txt-sub" fill="#2563eb" font-weight="bold">P1=1 (dół)</text>

<circle cx="265" cy="140" r="34" class="node-circ"/>
<text x="265" y="132" class="node-txt-main">Stan 2</text>
<text x="265" y="147" class="node-txt-sub" fill="#d97706" font-weight="bold">P2=1 (góra)</text>

<circle cx="440" cy="160" r="34" class="node-circ"/>
<text x="440" y="152" class="node-txt-main">Stan 3</text>
<text x="440" y="167" class="node-txt-sub">Opadanie</text>

<circle cx="440" cy="290" r="34" class="node-circ"/>
<text x="440" y="282" class="node-txt-main">Stan 4</text>
<text x="440" y="297" class="node-txt-sub" fill="#d97706" font-weight="bold">P2=1 (dół)</text>

<circle cx="265" cy="310" r="34" class="node-circ"/>
<text x="265" y="302" class="node-txt-main">Stan 5</text>
<text x="265" y="317" class="node-txt-sub" fill="#2563eb" font-weight="bold">P1=1 (góra)</text>

<circle cx="90" cy="290" r="34" class="node-circ"/>
<text x="90" y="282" class="node-txt-main">Stan 6</text>
<text x="90" y="297" class="node-txt-sub">Opadanie</text>

<!-- Przejscia -->
<path d="M 124 155 L 231 143" class="trans-line"/>
<text x="175" y="140" class="trans-txt">x2=1</text>

<path d="M 299 143 L 406 155" class="trans-line"/>
<text x="350" y="140" class="trans-txt">x1=1</text>

<path d="M 440 194 L 440 256" class="trans-line"/>
<text x="445" y="230" class="trans-txt">x2=0</text>

<path d="M 406 295 L 299 307" class="trans-line"/>
<text x="350" y="318" class="trans-txt">x2=1</text>

<path d="M 231 307 L 124 295" class="trans-line"/>
<text x="175" y="318" class="trans-txt">x1=1</text>

<path d="M 90 256 L 90 194" class="trans-line"/>
<text x="65" y="230" class="trans-txt">x2=0</text>

<!-- PANEL PRAWY: OPIS ZMIENNYCH I KODOWANIE -->
<rect x="555" y="68" width="580" height="310" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
<text x="575" y="90" class="section-title">2. Zasada działania i podział sekwencji napełniania</text>

<rect x="575" y="105" width="540" height="100" rx="6" fill="#f8fafc" stroke="#e2e8f0"/>
<text x="590" y="125" font-size="11.5" font-weight="bold" fill="#0f172a">Kluczowy warunek zadania:</text>
<text x="590" y="145" font-size="10.5" fill="#334155">&#8226; W trakcie jednego napełniania pracują OBYDWIE pompy po kolei!</text>
<text x="590" y="162" font-size="10.5" fill="#334155">&#8226; Przekroczenie dolnego czujnika x2 natychmiast wyłącza pompę dolną i załącza górną.</text>
<text x="590" y="180" font-size="10.5" fill="#334155">&#8226; Kolejny cykl po opadnięciu wody zamienia kolejność załączania pomp (P2 &#8594; P1 zamiast P1 &#8594; P2).</text>

<rect x="575" y="215" width="540" height="150" rx="6" fill="#ffffff" stroke="#cbd5e1"/>
<text x="590" y="235" font-size="11" font-weight="bold" fill="#1e293b">Kodowanie 3 zmiennymi stanu (y1, y2, y3) bez wyścigów krytycznych:</text>
<text x="590" y="255" font-size="10.5" fill="#1e293b">&#8226; Stan 1: 000 &#8594; Stan 2: 001 &#8594; Stan 3: 011</text>
<text x="590" y="275" font-size="10.5" fill="#1e293b">&#8226; Stan 4: 010 &#8594; Stan 5: 110 &#8594; Stan 6: 100 &#8594; powrót do 000</text>
<text x="590" y="295" font-size="10.5" fill="#64748b">W każdym kroku zmienia się dokładnie jeden bit (kod pierścieniowy Graya).</text>
<text x="590" y="315" font-size="10.5" font-weight="bold" fill="#166534">&#10004; Gwarancja absolutnego braku wyścigów krytycznych na stanowisku laboratoryjnym!</text>

<!-- DOL: PRZEBIEGI CZASOWE -->
<rect x="15" y="390" width="1120" height="315" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
<text x="35" y="412" class="section-title">3. Przebieg czasowy pracy pomp (Cykl 1: P1->P2, opadanie, Cykl 2: P2->P1, opadanie)</text>

<line x1="150" y1="425" x2="150" y2="685" class="grid-line"/>
<line x1="270" y1="425" x2="270" y2="685" class="grid-line"/>
<line x1="390" y1="425" x2="390" y2="685" class="grid-line"/>
<line x1="510" y1="425" x2="510" y2="685" class="grid-line"/>
<line x1="630" y1="425" x2="630" y2="685" class="grid-line"/>
<line x1="750" y1="425" x2="750" y2="685" class="grid-line"/>
<line x1="870" y1="425" x2="870" y2="685" class="grid-line"/>
<line x1="990" y1="425" x2="990" y2="685" class="grid-line"/>

<text x="210" y="430" class="phase-label">1. P1 (dół)</text>
<text x="330" y="430" class="phase-label">2. P2 (góra)</text>
<text x="450" y="430" class="phase-label">3. Opadanie</text>
<text x="570" y="430" class="phase-label">4. P2 (dół)</text>
<text x="690" y="430" class="phase-label">5. P1 (góra)</text>
<text x="810" y="430" class="phase-label">6. Opadanie</text>
<text x="930" y="430" class="phase-label">7. Powtórka (P1)</text>

<!-- Poziom H2O -->
<text x="140" y="460" class="sig-name">Poziom H2O</text>
<polyline points="150,470 270,455 390,440 510,470 630,470 750,455 870,440 990,470 1110,470" class="sig-h2o"/>
<text x="148" y="443" font-size="9" fill="#0284c7">x1 (góra)</text>
<text x="148" y="458" font-size="9" fill="#0284c7">x2 (dół)</text>

<!-- Pompa P1 -->
<text x="140" y="520" class="sig-name" style="fill:#2563eb;">Pompa P1</text>
<polyline points="150,505 270,505 270,535 630,535 750,535 750,505 870,505 870,535 1110,535" class="wire-p1"/>

<!-- Pompa P2 -->
<text x="140" y="580" class="sig-name" style="fill:#d97706;">Pompa P2</text>
<polyline points="150,595 270,595 270,565 390,565 390,595 630,595 630,565 750,565 750,595 1110,595" class="wire-p2"/>

<!-- Sygnal x1 -->
<text x="140" y="630" class="sig-name">Czujnik x1</text>
<polyline points="150,640 390,640 390,620 410,620 410,640 870,640 870,620 890,620 890,640 1110,640" style="stroke:#0d9488; stroke-width:1.8; fill:none;"/>

<!-- Sygnal x2 -->
<text x="140" y="665" class="sig-name">Czujnik x2</text>
<polyline points="150,675 270,675 270,655 490,655 490,675 750,675 750,655 970,655 970,675 1110,675" style="stroke:#0d9488; stroke-width:1.8; fill:none;"/>

</svg>'''

def get_svg_zad6():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1150 720" width="100%" height="720" style="background:#ffffff; font-family: 'Segoe UI', -apple-system, Arial, sans-serif;">
<defs>
  <style>
    .title { font-size: 16px; font-weight: bold; fill: #1d3557; }
    .subtitle { font-size: 12px; fill: #457b9d; }
    .section-title { font-size: 13px; font-weight: bold; fill: #1d3557; }
    .node-circ { fill: #f8fafc; stroke: #1d3557; stroke-width: 2.2; }
    .node-txt-main { font-size: 11px; font-weight: bold; fill: #0f172a; text-anchor: middle; }
    .node-txt-sub { font-size: 9.5px; fill: #475569; text-anchor: middle; }
    .trans-line { stroke: #334155; stroke-width: 1.8; fill: none; marker-end: url(#arrow6); }
    .trans-txt { font-size: 10px; font-weight: bold; fill: #0369a1; }
    .sig-name { font-size: 12px; font-weight: bold; fill: #1e293b; text-anchor: end; }
    .wire-w1 { stroke: #2563eb; stroke-width: 2.2; fill: none; }
    .wire-w2 { stroke: #16a34a; stroke-width: 2.2; fill: none; }
    .grid-line { stroke: #e2e8f0; stroke-width: 1.2; stroke-dasharray: 2,2; }
    .phase-label { font-size: 9.5px; font-weight: bold; fill: #64748b; text-anchor: middle; }
  </style>
  <marker id="arrow6" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
    <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#334155"/>
  </marker>
</defs>

<!-- NAGLOWEK -->
<rect x="15" y="12" width="1120" height="48" rx="8" fill="#f8fafc" stroke="#e2e8f0"/>
<text x="35" y="34" class="title">Zadanie 6: Układ sterowania wentylacją dwustopniową (wentylatory W1, W2)</text>
<text x="35" y="50" class="subtitle">Przyciski impulsowe x1 (stopnie 1, 2) oraz x2 (wyłączenie) &#8226; Ignorowanie naciśnięć powyżej 2. stopnia</text>

<!-- PANEL LEWY: GRAF CYKLU PRZYCISKÓW -->
<rect x="15" y="68" width="530" height="310" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
<text x="30" y="90" class="section-title">1. Graf stanów automatu impulsowego (rozróżnienie wciśnięć i puszczeń)</text>

<!-- Stan 0: Wylaczony -->
<circle cx="80" cy="180" r="32" class="node-circ"/>
<text x="80" y="175" class="node-txt-main">Stan 0</text>
<text x="80" y="190" class="node-txt-sub">W1W2=00</text>

<!-- Stan 1: 1. wcisniecie x1 -->
<circle cx="200" cy="140" r="32" class="node-circ"/>
<text x="200" y="135" class="node-txt-main">Stan 1</text>
<text x="200" y="150" class="node-txt-sub" fill="#2563eb" font-weight="bold">W1=1 (x1=1)</text>

<!-- Stan 2: 1. puszczenie x1 -->
<circle cx="320" cy="140" r="32" class="node-circ"/>
<text x="320" y="135" class="node-txt-main">Stan 2</text>
<text x="320" y="150" class="node-txt-sub" fill="#2563eb" font-weight="bold">W1=1 (x1=0)</text>

<!-- Stan 3: 2. wcisniecie x1 -->
<circle cx="440" cy="180" r="32" class="node-circ"/>
<text x="440" y="175" class="node-txt-main">Stan 3</text>
<text x="440" y="190" class="node-txt-sub" fill="#16a34a" font-weight="bold">W1W2=11</text>

<!-- Stan 4: 2. puszczenie x1 -->
<circle cx="320" cy="270" r="32" class="node-circ"/>
<text x="320" y="265" class="node-txt-main">Stan 4</text>
<text x="320" y="280" class="node-txt-sub" fill="#16a34a" font-weight="bold">W1W2=11</text>

<!-- Przejscia x1 -->
<path d="M 108 168 L 172 148" class="trans-line"/>
<text x="135" y="150" class="trans-txt">x1=1</text>

<path d="M 232 140 L 288 140" class="trans-line"/>
<text x="260" y="132" class="trans-txt">x1=0</text>

<path d="M 348 148 L 412 168" class="trans-line"/>
<text x="385" y="150" class="trans-txt">x1=1</text>

<path d="M 425 208 L 345 252" class="trans-line"/>
<text x="390" y="235" class="trans-txt">x1=0</text>

<!-- Reset x2 do Stanu 0 -->
<path d="M 288 270 L 112 185" class="trans-line" stroke="#dc2626"/>
<text x="200" y="245" font-size="10" font-weight="bold" fill="#dc2626">x2=1 (RESET)</text>

<!-- PANEL PRAWY: OPIS I RÓWNANIA -->
<rect x="555" y="68" width="580" height="310" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
<text x="575" y="90" class="section-title">2. Zasady sterowania i nadrzędność wyłączenia</text>

<rect x="575" y="105" width="540" height="110" rx="6" fill="#f8fafc" stroke="#e2e8f0"/>
<text x="590" y="125" font-size="11.5" font-weight="bold" fill="#0f172a">Kluczowe wymagania funkcjonalne:</text>
<text x="590" y="145" font-size="10.5" fill="#334155">&#8226; 1. naciśnięcie x1 &#8594; załączenie pierwszego wentylatora W1 (Bieg 1: W1=1, W2=0).</text>
<text x="590" y="163" font-size="10.5" fill="#334155">&#8226; 2. naciśnięcie x1 &#8594; załączenie drugiego wentylatora W2 (Bieg 2: W1=1, W2=1).</text>
<text x="590" y="181" font-size="10.5" fill="#334155">&#8226; Kolejne naciśnięcia x1 po osiągnięciu stopnia 2 są całkowicie IGNOROWANE.</text>
<text x="590" y="199" font-size="10.5" fill="#334155">&#8226; Naciśnięcie x2 wyłącza wentylację z dowolnego stopnia (reset asynchroniczny).</text>

<rect x="575" y="225" width="540" height="140" rx="6" fill="#ffffff" stroke="#cbd5e1"/>
<text x="590" y="245" font-size="11" font-weight="bold" fill="#1e293b">Realizacja na przerzutnikach asynchronicznych RS lub liczniku:</text>
<text x="590" y="265" font-size="10.5" fill="#1e293b">&#8226; Przerzutnik RS1 (Wentylator 1): Set przy 1. impulsie x1, Reset sygnałem x2.</text>
<text x="590" y="285" font-size="10.5" fill="#1e293b">&#8226; Przerzutnik RS2 (Wentylator 2): Set przy 2. impulsie x1 (gdy RS1 już w 1), Reset sygnałem x2.</text>
<text x="590" y="305" font-size="10.5" fill="#64748b">&#8226; Gdy żaden wentylator nie pracuje (W1=W2=0), naciśnięcie x2 nie wywołuje żadnej akcji.</text>
<text x="590" y="325" font-size="10.5" font-weight="bold" fill="#166534">&#10004; Zgodność w 100% z zachowaniem modelowym automatu asynchronicznego!</text>

<!-- DOL: PRZEBIEGI CZASOWE -->
<rect x="15" y="390" width="1120" height="315" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
<text x="35" y="412" class="section-title">3. Wykres czasowy cyklu pracy wentylacji (1. impuls -> bieg 1, 2. impuls -> bieg 2, ignorowanie x1, reset x2)</text>

<line x1="150" y1="425" x2="150" y2="685" class="grid-line"/>
<line x1="280" y1="425" x2="280" y2="685" class="grid-line"/>
<line x1="410" y1="425" x2="410" y2="685" class="grid-line"/>
<line x1="550" y1="425" x2="550" y2="685" class="grid-line"/>
<line x1="690" y1="425" x2="690" y2="685" class="grid-line"/>
<line x1="830" y1="425" x2="830" y2="685" class="grid-line"/>
<line x1="970" y1="425" x2="970" y2="685" class="grid-line"/>

<text x="215" y="430" class="phase-label">1. Impuls x1 (Start W1)</text>
<text x="345" y="430" class="phase-label">2. W1 pracuje</text>
<text x="480" y="430" class="phase-label">3. Impuls x1 (Start W2)</text>
<text x="620" y="430" class="phase-label">4. Impuls x1 (IGNOROWANY)</text>
<text x="760" y="430" class="phase-label">5. Impuls x2 (RESET)</text>
<text x="900" y="430" class="phase-label">6. Impuls x2 (BEZCZYNNY)</text>

<!-- Przycisk x1 -->
<text x="140" y="465" class="sig-name">Przycisk x1</text>
<polyline points="150,470 180,470 180,450 220,450 220,470 440,470 440,450 480,450 480,470 580,470 580,450 620,450 620,470 1110,470" style="stroke:#0284c7; stroke-width:2.0; fill:none;"/>

<!-- Przycisk x2 -->
<text x="140" y="505" class="sig-name">Przycisk x2 (stop)</text>
<polyline points="150,510 720,510 720,490 760,490 760,510 860,510 860,490 900,490 900,510 1110,510" style="stroke:#dc2626; stroke-width:2.0; fill:none;"/>

<!-- Wentylator W1 -->
<text x="140" y="555" class="sig-name" style="fill:#2563eb;">Wentylator W1</text>
<polyline points="150,565 180,565 180,540 720,540 720,565 1110,565" class="wire-w1"/>

<!-- Wentylator W2 -->
<text x="140" y="605" class="sig-name" style="fill:#16a34a;">Wentylator W2</text>
<polyline points="150,615 440,615 440,590 720,590 720,615 1110,615" class="wire-w2"/>

<!-- Sygnal Stopnia -->
<text x="140" y="655" class="sig-name" style="fill:#7c3aed;">Stopień pracy</text>
<text x="215" y="655" font-size="11" font-weight="bold" fill="#7c3aed" text-anchor="middle">Stopień 1</text>
<text x="550" y="655" font-size="11" font-weight="bold" fill="#7c3aed" text-anchor="middle">Stopień 2</text>
<text x="800" y="655" font-size="11" font-weight="bold" fill="#64748b" text-anchor="middle">WYŁĄCZONY (0)</text>

</svg>'''

# Save all SVGs:
svgs = {
    "lab4/schematy/zad1_wieza_cisnien.svg": get_svg_zad1,
    "lab4/schematy/zad2_pompy_odwadniajace.svg": get_svg_zad2,
    "lab4/schematy/zad3_sterowanie_silnikiem.svg": get_svg_zad3,
    "lab4/schematy/zad4_mieszalnik_farb.svg": get_svg_zad4,
    "lab4/schematy/zad5_wieza_dwustopniowa.svg": get_svg_zad5,
    "lab4/schematy/zad6_wentylacja.svg": get_svg_zad6,
}

for p, fn in svgs.items():
    with open(p, "w", encoding="utf-8") as f:
        f.write(fn())
    assert test_svg(p), f"Błąd w pliku {p}"

print("Wszystkie 6 schematów SVG zapisane i sprawdzone!")
'''

with open('build_lab4_full.py', 'w', encoding='utf-8') as f:
    f.write(content)
print("Saved build_lab4_full.py part 1")
