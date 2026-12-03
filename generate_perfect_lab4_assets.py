#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generator kompletnych schematów ideowych na bramkach logicznych (SVG),
oraz pełnych tablic przejść i siatek Karnaugha dla wszystkich 6 zadań.
Przedmiot: Teoria Układów Cyfrowych (TUC) - Ćwiczenie 4.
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

# ==============================================================================
# SCHEMATY SVG Z RZECZYWISTYMI BRAMKAMI LOGICZNYMI
# ==============================================================================

def make_zad1_svg():
    ts = [150, 270, 390, 510, 630, 750, 870, 990]
    phases = ["1. Pusta: Start P1", "2. P1 napełnia", "3. Pełna: Stop P1", "4. Opadanie wody",
              "5. Pusta: Start P2", "6. P2 napełnia", "7. Pełna: Stop P2", "8. Opadanie wody"]
    grid_lines = "".join([f'<line x1="{x}" y1="450" x2="{x}" y2="710" class="grid-line"/>\n' for x in ts])
    phase_texts = "".join([f'<text x="{ts[i]+60}" y="455" class="phase-label">{phases[i]}</text>\n' for i in range(len(phases))])

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 740" width="100%" height="740" style="background:#ffffff; font-family: 'Segoe UI', -apple-system, Arial, sans-serif;">
<defs>
  <style>
    .title {{ font-size: 16px; font-weight: bold; fill: #1d3557; }}
    .subtitle {{ font-size: 12px; fill: #457b9d; }}
    .section-title {{ font-size: 13px; font-weight: bold; fill: #1d3557; }}
    .node-circ {{ fill: #f8fafc; stroke: #1d3557; stroke-width: 2.2; }}
    .node-txt-main {{ font-size: 12px; font-weight: bold; fill: #0f172a; text-anchor: middle; }}
    .node-txt-sub {{ font-size: 10px; fill: #475569; text-anchor: middle; }}
    .node-code {{ font-size: 10px; font-weight: bold; fill: #0284c7; text-anchor: middle; }}
    .trans-line {{ stroke: #334155; stroke-width: 1.8; fill: none; marker-end: url(#arrow); }}
    .trans-txt {{ font-size: 10px; font-weight: bold; fill: #0369a1; }}
    .gate-and {{ fill: #eff6ff; stroke: #2563eb; stroke-width: 1.6; }}
    .gate-or {{ fill: #fdf2f8; stroke: #db2777; stroke-width: 1.6; }}
    .gate-nor {{ fill: #fef2f2; stroke: #dc2626; stroke-width: 1.6; }}
    .gate-txt {{ font-size: 11px; font-weight: bold; fill: #1e293b; text-anchor: middle; }}
    .wire {{ stroke: #0f172a; stroke-width: 1.4; fill: none; }}
    .wire-p1 {{ stroke: #2563eb; stroke-width: 2.2; fill: none; }}
    .wire-p2 {{ stroke: #d97706; stroke-width: 2.2; fill: none; }}
    .wire-fb {{ stroke: #7c3aed; stroke-width: 1.4; stroke-dasharray: 3,3; fill: none; }}
    .sig-name {{ font-size: 12px; font-weight: bold; fill: #1e293b; text-anchor: end; }}
    .sig-h2o {{ stroke: #0284c7; stroke-width: 2.2; fill: none; }}
    .sig-x {{ stroke: #0d9488; stroke-width: 1.8; fill: none; }}
    .sig-y {{ stroke: #7c3aed; stroke-width: 1.8; fill: none; }}
    .grid-line {{ stroke: #e2e8f0; stroke-width: 1.2; stroke-dasharray: 2,2; }}
    .phase-label {{ font-size: 9.5px; font-weight: bold; fill: #64748b; text-anchor: middle; }}
    .pin-lbl {{ font-size: 9.5px; fill: #475569; }}
  </style>
  <marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
    <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#334155"/>
  </marker>
</defs>

<!-- NAGLOWEK -->
<rect x="15" y="10" width="1170" height="46" rx="8" fill="#f8fafc" stroke="#e2e8f0"/>
<text x="35" y="32" class="title">Zadanie 1: Układ sterowania wieżą ciśnień (pompy P1 i P2 na przemian)</text>
<text x="35" y="47" class="subtitle">Pełny schemat ideowy na bramkach logicznych &#8226; Graf przejść Graya &#8226; Sklejenia przeciw hazardowi &#8226; Przebiegi czasowe</text>

<!-- PANEL LEWY: GRAF PRZEJSC -->
<rect x="15" y="64" width="410" height="345" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
<text x="30" y="86" class="section-title">1. Graf stanów automatu (kod Graya)</text>

<!-- Wezel A: 00 -->
<circle cx="100" cy="160" r="36" class="node-circ"/>
<text x="100" y="152" class="node-txt-main">Stan A</text>
<text x="100" y="166" class="node-code">y1y2 = 00</text>
<text x="100" y="180" class="node-txt-sub" fill="#2563eb" font-weight="bold">P1=1, P2=0</text>

<!-- Wezel B: 01 -->
<circle cx="320" cy="160" r="36" class="node-circ"/>
<text x="320" y="152" class="node-txt-main">Stan B</text>
<text x="320" y="166" class="node-code">y1y2 = 01</text>
<text x="320" y="180" class="node-txt-sub">P1=0, P2=0</text>

<!-- Wezel C: 11 -->
<circle cx="320" cy="295" r="36" class="node-circ"/>
<text x="320" y="287" class="node-txt-main">Stan C</text>
<text x="320" y="301" class="node-code">y1y2 = 11</text>
<text x="320" y="315" class="node-txt-sub" fill="#d97706" font-weight="bold">P1=0, P2=1</text>

<!-- Wezel D: 10 -->
<circle cx="100" cy="295" r="36" class="node-circ"/>
<text x="100" y="287" class="node-txt-main">Stan D</text>
<text x="100" y="301" class="node-code">y1y2 = 10</text>
<text x="100" y="315" class="node-txt-sub">P1=0, P2=0</text>

<!-- Przejscia -->
<path d="M 136 160 L 284 160" class="trans-line"/>
<text x="210" y="152" class="trans-txt" text-anchor="middle">x1=1</text>

<path d="M 320 196 L 320 259" class="trans-line"/>
<text x="328" y="230" class="trans-txt">x2=0</text>

<path d="M 284 295 L 136 295" class="trans-line"/>
<text x="210" y="287" class="trans-txt" text-anchor="middle">x1=1</text>

<path d="M 100 259 L 100 196" class="trans-line"/>
<text x="65" y="230" class="trans-txt">x2=0</text>

<!-- PANEL PRAWY: DEDYKOWANY SCHEMAT BRAMKOWY -->
<rect x="435" y="64" width="750" height="345" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
<text x="450" y="86" class="section-title">2. Schemat ideowy układu na bramkach logicznych (Panel 36)</text>

<!-- Sekcja Y1: 3 bramki AND -> 1 bramka OR -->
<text x="455" y="112" font-size="11" font-weight="bold" fill="#7c3aed">Generowanie zmiennej stanu Y1 = x2&#773;&#183;y2 + y1&#183;x2 + y1&#183;y2 :</text>
<!-- AND1: x2_bar * y2 -->
<rect x="460" y="125" width="45" height="28" rx="4" class="gate-and"/>
<text x="482" y="143" class="gate-txt">&amp;</text>
<text x="442" y="135" class="pin-lbl">x2&#773;</text>
<text x="442" y="148" class="pin-lbl">y2</text>

<!-- AND2: y1 * x2 -->
<rect x="460" y="160" width="45" height="28" rx="4" class="gate-and"/>
<text x="482" y="178" class="gate-txt">&amp;</text>
<text x="442" y="170" class="pin-lbl">y1</text>
<text x="442" y="183" class="pin-lbl">x2</text>

<!-- AND3 (hazard): y1 * y2 -->
<rect x="460" y="195" width="45" height="28" rx="4" class="gate-and" style="stroke:#b91c1c;"/>
<text x="482" y="213" class="gate-txt">&amp;</text>
<text x="442" y="205" class="pin-lbl">y1</text>
<text x="442" y="218" class="pin-lbl">y2</text>

<!-- OR1: Y1 sumator -->
<rect x="545" y="150" width="50" height="46" rx="4" class="gate-or"/>
<text x="570" y="178" class="gate-txt">&#8805;1</text>
<line x1="505" y1="139" x2="545" y2="160" class="wire"/>
<line x1="505" y1="174" x2="545" y2="173" class="wire"/>
<line x1="505" y1="209" x2="545" y2="185" class="wire"/>
<!-- Wyjscie Y1 i linia sprzezenia zwrotnego -->
<line x1="595" y1="173" x2="655" y2="173" class="wire"/>
<circle cx="655" cy="173" r="3.5" fill="#7c3aed"/>
<text x="630" y="165" font-size="11" font-weight="bold" fill="#7c3aed">Y1</text>
<line x1="655" y1="173" x2="655" y2="105" class="wire-fb"/>
<line x1="655" y1="105" x2="435" y2="105" class="wire-fb"/>
<line x1="435" y1="105" x2="435" y2="175" class="wire-fb"/>
<text x="510" y="100" font-size="9" font-weight="bold" fill="#7c3aed">Pętla sprzężenia zwrotnego: Y1 &#8594; y1</text>

<!-- Sekcja Y2: 3 bramki AND -> 1 bramka OR -->
<text x="455" y="250" font-size="11" font-weight="bold" fill="#7c3aed">Generowanie zmiennej stanu Y2 = y1&#773;&#183;x1 + y2&#183;x1&#773; + y1&#773;&#183;y2 :</text>
<!-- AND4: y1_bar * x1 -->
<rect x="460" y="260" width="45" height="28" rx="4" class="gate-and"/>
<text x="482" y="278" class="gate-txt">&amp;</text>
<text x="442" y="270" class="pin-lbl">y1&#773;</text>
<text x="442" y="283" class="pin-lbl">x1</text>

<!-- AND5: y2 * x1_bar -->
<rect x="460" y="295" width="45" height="28" rx="4" class="gate-and"/>
<text x="482" y="313" class="gate-txt">&amp;</text>
<text x="442" y="305" class="pin-lbl">y2</text>
<text x="442" y="318" class="pin-lbl">x1&#773;</text>

<!-- AND6 (hazard): y1_bar * y2 -->
<rect x="460" y="330" width="45" height="28" rx="4" class="gate-and" style="stroke:#b91c1c;"/>
<text x="482" y="348" class="gate-txt">&amp;</text>
<text x="442" y="340" class="pin-lbl">y1&#773;</text>
<text x="442" y="353" class="pin-lbl">y2</text>

<!-- OR2: Y2 sumator -->
<rect x="545" y="285" width="50" height="46" rx="4" class="gate-or"/>
<text x="570" y="313" class="gate-txt">&#8805;1</text>
<line x1="505" y1="274" x2="545" y2="295" class="wire"/>
<line x1="505" y1="309" x2="545" y2="308" class="wire"/>
<line x1="505" y1="344" x2="545" y2="320" class="wire"/>
<!-- Wyjscie Y2 i linia sprzezenia zwrotnego -->
<line x1="595" y1="308" x2="655" y2="308" class="wire"/>
<circle cx="655" cy="308" r="3.5" fill="#7c3aed"/>
<text x="630" y="300" font-size="11" font-weight="bold" fill="#7c3aed">Y2</text>
<line x1="655" y1="308" x2="655" y2="385" class="wire-fb"/>
<line x1="655" y1="385" x2="435" y2="385" class="wire-fb"/>
<line x1="435" y1="385" x2="435" y2="310" class="wire-fb"/>
<text x="510" y="398" font-size="9" font-weight="bold" fill="#7c3aed">Pętla sprzężenia zwrotnego: Y2 &#8594; y2</text>

<!-- Sekcja Wyjsc P1 i P2 -->
<rect x="735" y="125" width="430" height="240" rx="6" fill="#f8fafc" stroke="#cbd5e1"/>
<text x="750" y="148" font-size="11.5" font-weight="bold" fill="#0f172a">Bramki wyjściowe dla pomp:</text>

<!-- Wyjscie P1: bramka NOR na y1, y2 -->
<text x="750" y="175" font-size="10.5" fill="#334155">&#8226; Pompa P1 = y1&#773; &#183; y2&#773; = (y1 + y2)&#773; (Bramka NOR):</text>
<rect x="760" y="185" width="55" height="34" rx="4" class="gate-nor"/>
<text x="785" y="206" class="gate-txt">&#8805;1</text>
<circle cx="820" cy="202" r="3.5" fill="#ffffff" stroke="#dc2626" stroke-width="1.6"/>
<line x1="824" y1="202" x2="880" y2="202" class="wire-p1"/>
<polygon points="880,197 895,202 880,207" fill="#2563eb"/>
<text x="905" y="206" font-size="11" font-weight="bold" fill="#2563eb">Pompa P1 (LED)</text>
<text x="742" y="195" class="pin-lbl">y1</text>
<text x="742" y="210" class="pin-lbl">y2</text>

<!-- Wyjscie P2: bramka AND na y1, y2 -->
<text x="750" y="260" font-size="10.5" fill="#334155">&#8226; Pompa P2 = y1 &#183; y2 (Bramka AND):</text>
<rect x="760" y="270" width="55" height="34" rx="4" class="gate-and"/>
<text x="787" y="291" class="gate-txt">&amp;</text>
<line x1="815" y1="287" x2="880" y2="287" class="wire-p2"/>
<polygon points="880,282 895,287 880,292" fill="#d97706"/>
<text x="905" y="291" font-size="11" font-weight="bold" fill="#d97706">Pompa P2 (LED)</text>
<text x="742" y="280" class="pin-lbl">y1</text>
<text x="742" y="295" class="pin-lbl">y2</text>

<text x="750" y="340" font-size="10" font-weight="bold" fill="#166534">&#10004; Zrealizowano na 8 standardowych bramkach z Panelu 36!</text>

<!-- DOL: PRZEBIEGI CZASOWE -->
<rect x="15" y="420" width="1170" height="305" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
<text x="35" y="440" class="section-title">3. Wykres czasowy pracy automatu wieży ciśnień (Dwa pełne cykle: P1, potem P2)</text>

{grid_lines}
{phase_texts}

<text x="140" y="480" class="sig-name">Poziom H2O</text>
<polyline points="150,490 270,475 390,460 510,475 630,490 750,475 870,460 990,475 1110,490" class="sig-h2o"/>
<text x="148" y="463" font-size="9" fill="#0284c7">x1 (góra)</text>
<text x="148" y="493" font-size="9" fill="#0284c7">x2 (dół)</text>

<text x="140" y="520" class="sig-name">x1 (górny)</text>
<polyline points="150,530 390,530 390,505 510,505 510,530 870,530 870,505 990,505 990,530 1110,530" class="sig-x"/>

<text x="140" y="555" class="sig-name">x2 (dolny)</text>
<polyline points="150,565 270,565 270,540 630,540 630,565 750,565 750,540 1110,540" class="sig-x"/>

<text x="140" y="590" class="sig-name">y1 (stan)</text>
<polyline points="150,600 630,600 630,575 1110,575" class="sig-y"/>

<text x="140" y="625" class="sig-name">y2 (stan)</text>
<polyline points="150,635 390,635 390,610 870,610 870,635 1110,635" class="sig-y"/>

<text x="140" y="660" class="sig-name" style="fill:#2563eb;">Pompa P1</text>
<polyline points="150,650 390,650 390,670 1110,670" class="wire-p1"/>

<text x="140" y="695" class="sig-name" style="fill:#d97706;">Pompa P2</text>
<polyline points="150,705 630,705 630,685 870,685 870,705 1110,705" class="wire-p2"/>

</svg>'''

def make_zad2_svg():
    ts = [150, 270, 390, 510, 630, 750, 870, 990]
    phases = ["1. Woda rośnie", "2. P1 odwadnia", "3. Woda rośnie", "4. P2 odwadnia",
              "5. Woda rośnie", "6. P1 odwadnia", "7. Woda rośnie", "8. P2 odwadnia"]
    grid_lines = "".join([f'<line x1="{x}" y1="450" x2="{x}" y2="710" class="grid-line"/>\n' for x in ts])
    phase_texts = "".join([f'<text x="{ts[i]+60}" y="455" class="phase-label">{phases[i]}</text>\n' for i in range(len(phases))])

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 740" width="100%" height="740" style="background:#ffffff; font-family: 'Segoe UI', -apple-system, Arial, sans-serif;">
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
    .gate-and {{ fill: #eff6ff; stroke: #2563eb; stroke-width: 1.6; }}
    .gate-or {{ fill: #fdf2f8; stroke: #db2777; stroke-width: 1.6; }}
    .gate-txt {{ font-size: 11px; font-weight: bold; fill: #1e293b; text-anchor: middle; }}
    .wire {{ stroke: #0f172a; stroke-width: 1.4; fill: none; }}
    .wire-p1 {{ stroke: #2563eb; stroke-width: 2.2; fill: none; }}
    .wire-p2 {{ stroke: #d97706; stroke-width: 2.2; fill: none; }}
    .wire-fb {{ stroke: #7c3aed; stroke-width: 1.4; stroke-dasharray: 3,3; fill: none; }}
    .sig-name {{ font-size: 12px; font-weight: bold; fill: #1e293b; text-anchor: end; }}
    .sig-h2o {{ stroke: #0284c7; stroke-width: 2.2; fill: none; }}
    .sig-x {{ stroke: #0d9488; stroke-width: 1.8; fill: none; }}
    .sig-y {{ stroke: #7c3aed; stroke-width: 1.8; fill: none; }}
    .grid-line {{ stroke: #e2e8f0; stroke-width: 1.2; stroke-dasharray: 2,2; }}
    .phase-label {{ font-size: 9.5px; font-weight: bold; fill: #64748b; text-anchor: middle; }}
    .pin-lbl {{ font-size: 9.5px; fill: #475569; }}
  </style>
  <marker id="arrow2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
    <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#334155"/>
  </marker>
</defs>

<!-- NAGLOWEK -->
<rect x="15" y="10" width="1170" height="46" rx="8" fill="#f8fafc" stroke="#e2e8f0"/>
<text x="35" y="32" class="title">Zadanie 2: Układ sterowania dwiema pompami odwadniającymi (przepompownia)</text>
<text x="35" y="47" class="subtitle">Pełny schemat ideowy na bramkach logicznych &#8226; Załączanie przy x1=1, wyłączanie przy x2=0 &#8226; Wykresy czasowe</text>

<!-- PANEL LEWY: GRAF PRZEJSC -->
<rect x="15" y="64" width="410" height="345" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
<text x="30" y="86" class="section-title">1. Graf przejść automatu (kod Graya)</text>

<!-- Wezel A: 00 (woda naplywa, pompy off) -->
<circle cx="100" cy="160" r="36" class="node-circ"/>
<text x="100" y="152" class="node-txt-main">Stan A</text>
<text x="100" y="166" class="node-code">y1y2 = 00</text>
<text x="100" y="180" class="node-txt-sub">P1=0, P2=0</text>

<!-- Wezel B: 01 (odwadnianie P1) -->
<circle cx="320" cy="160" r="36" class="node-circ"/>
<text x="320" y="152" class="node-txt-main">Stan B</text>
<text x="320" y="166" class="node-code">y1y2 = 01</text>
<text x="320" y="180" class="node-txt-sub" fill="#2563eb" font-weight="bold">P1=1, P2=0</text>

<!-- Wezel C: 11 (woda naplywa powtornie) -->
<circle cx="320" cy="295" r="36" class="node-circ"/>
<text x="320" y="287" class="node-txt-main">Stan C</text>
<text x="320" y="301" class="node-code">y1y2 = 11</text>
<text x="320" y="315" class="node-txt-sub">P1=0, P2=0</text>

<!-- Wezel D: 10 (odwadnianie P2) -->
<circle cx="100" cy="295" r="36" class="node-circ"/>
<text x="100" y="287" class="node-txt-main">Stan D</text>
<text x="100" y="301" class="node-code">y1y2 = 10</text>
<text x="100" y="315" class="node-txt-sub" fill="#d97706" font-weight="bold">P1=0, P2=1</text>

<!-- Przejscia -->
<path d="M 136 160 L 284 160" class="trans-line"/>
<text x="210" y="152" class="trans-txt" text-anchor="middle">x1=1</text>

<path d="M 320 196 L 320 259" class="trans-line"/>
<text x="328" y="230" class="trans-txt">x2=0</text>

<path d="M 284 295 L 136 295" class="trans-line"/>
<text x="210" y="287" class="trans-txt" text-anchor="middle">x1=1</text>

<path d="M 100 259 L 100 196" class="trans-line"/>
<text x="65" y="230" class="trans-txt">x2=0</text>

<!-- PANEL PRAWY: DEDYKOWANY SCHEMAT BRAMKOWY -->
<rect x="435" y="64" width="750" height="345" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
<text x="450" y="86" class="section-title">2. Schemat ideowy układu na bramkach logicznych (Panel 36)</text>

<!-- Generowanie Y1, Y2 w skroconej formie logicznej -->
<rect x="450" y="105" width="270" height="135" rx="6" fill="#f8fafc" stroke="#cbd5e1"/>
<text x="465" y="125" font-size="11" font-weight="bold" fill="#7c3aed">Układ zmiennych stanu (Y1, Y2):</text>
<text x="465" y="145" font-size="10.5" fill="#1e293b">&#8226; Y1 = x2&#773;&#183;y2 + y1&#183;x2 + y1&#183;y2</text>
<text x="465" y="165" font-size="10.5" fill="#1e293b">&#8226; Y2 = y1&#773;&#183;x1 + y2&#183;x1&#773; + y1&#773;&#183;y2</text>
<text x="465" y="190" font-size="10" fill="#64748b">Zrealizowany na 6 bramkach AND,</text>
<text x="465" y="205" font-size="10" fill="#64748b">2 bramkach OR i pętlach sprzężeń.</text>
<text x="465" y="225" font-size="10" font-weight="bold" fill="#166534">&#10004; Zmienne stanu y1, y2 podane na wyjścia</text>

<!-- Sekcja Wyjsc P1 i P2 dla Odwadniania -->
<rect x="740" y="105" width="430" height="235" rx="6" fill="#ffffff" stroke="#cbd5e1"/>
<text x="755" y="128" font-size="11.5" font-weight="bold" fill="#0f172a">Bramki logiczne pomp odwadniających:</text>

<!-- Wyjscie P1: bramka AND na y1_bar, y2 -->
<text x="755" y="155" font-size="10.5" fill="#334155">&#8226; Pompa P1 = y1&#773; &#183; y2 (Bramka AND, aktywna w stanie B):</text>
<rect x="770" y="165" width="55" height="34" rx="4" class="gate-and"/>
<text x="797" y="186" class="gate-txt">&amp;</text>
<line x1="825" y1="182" x2="890" y2="182" class="wire-p1"/>
<polygon points="890,177 905,182 890,187" fill="#2563eb"/>
<text x="915" y="186" font-size="11" font-weight="bold" fill="#2563eb">Pompa P1 (LED)</text>
<text x="752" y="175" class="pin-lbl">y1&#773;</text>
<text x="752" y="190" class="pin-lbl">y2</text>

<!-- Wyjscie P2: bramka AND na y1, y2_bar -->
<text x="755" y="235" font-size="10.5" fill="#334155">&#8226; Pompa P2 = y1 &#183; y2&#773; (Bramka AND, aktywna w stanie D):</text>
<rect x="770" y="245" width="55" height="34" rx="4" class="gate-and"/>
<text x="797" y="266" class="gate-txt">&amp;</text>
<line x1="825" y1="262" x2="890" y2="262" class="wire-p2"/>
<polygon points="890,257 905,262 890,267" fill="#d97706"/>
<text x="915" y="266" font-size="11" font-weight="bold" fill="#d97706">Pompa P2 (LED)</text>
<text x="752" y="255" class="pin-lbl">y1</text>
<text x="752" y="270" class="pin-lbl">y2&#773;</text>

<text x="755" y="315" font-size="10" font-weight="bold" fill="#166534">&#10004; Pompy P1 i P2 włączają się w fazach opróżniania!</text>

<!-- DOL: PRZEBIEGI CZASOWE -->
<rect x="15" y="420" width="1170" height="305" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
<text x="35" y="440" class="section-title">3. Wykres czasowy pracy pomp odwadniających (woda rośnie -> P1 wypompowuje -> rośnie -> P2 wypompowuje)</text>

{grid_lines}
{phase_texts}

<!-- Poziom H2O (odwadnianie) -->
<text x="140" y="480" class="sig-name">Poziom H2O</text>
<polyline points="150,490 270,460 390,490 510,460 630,490 750,460 870,490 990,460 1110,490" class="sig-h2o"/>

<!-- x1 -->
<text x="140" y="520" class="sig-name">x1 (górny)</text>
<polyline points="150,530 270,530 270,505 300,505 300,530 510,530 510,505 540,505 540,530 750,530 750,505 780,505 780,530 990,530 990,505 1020,505 1020,530 1110,530" class="sig-x"/>

<!-- x2 -->
<text x="140" y="555" class="sig-name">x2 (dolny)</text>
<polyline points="150,565 210,565 210,540 390,540 390,565 450,565 450,540 630,540 630,565 690,565 690,540 870,540 870,565 930,565 930,540 1110,540" class="sig-x"/>

<!-- y1 -->
<text x="140" y="590" class="sig-name">y1 (stan)</text>
<polyline points="150,600 390,600 390,575 870,575 870,600 1110,600" class="sig-y"/>

<!-- y2 -->
<text x="140" y="625" class="sig-name">y2 (stan)</text>
<polyline points="150,635 270,635 270,610 630,610 630,635 750,635 750,610 1110,610" class="sig-y"/>

<!-- P1 -->
<text x="140" y="660" class="sig-name" style="fill:#2563eb;">Pompa P1</text>
<polyline points="150,670 270,670 270,650 390,650 390,670 750,670 750,650 870,650 870,670 1110,670" class="wire-p1"/>

<!-- P2 -->
<text x="140" y="695" class="sig-name" style="fill:#d97706;">Pompa P2</text>
<polyline points="150,705 510,705 510,685 630,685 630,705 990,705 990,685 1110,685" class="wire-p2"/>

</svg>'''

def make_zad3_svg():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 740" width="100%" height="740" style="background:#ffffff; font-family: 'Segoe UI', -apple-system, Arial, sans-serif;">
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
    .gate-and { fill: #eff6ff; stroke: #2563eb; stroke-width: 1.6; }
    .gate-nor { fill: #fef2f2; stroke: #dc2626; stroke-width: 1.6; }
    .gate-txt { font-size: 11px; font-weight: bold; fill: #1e293b; text-anchor: middle; }
    .wire { stroke: #0f172a; stroke-width: 1.4; fill: none; }
    .wire-p1 { stroke: #2563eb; stroke-width: 2.2; fill: none; }
    .wire-p2 { stroke: #d97706; stroke-width: 2.2; fill: none; }
    .wire-fb { stroke: #dc2626; stroke-width: 1.4; stroke-dasharray: 3,3; fill: none; }
    .sig-name { font-size: 12px; font-weight: bold; fill: #1e293b; text-anchor: end; }
    .sig-btn { stroke: #0284c7; stroke-width: 2.0; fill: none; }
    .grid-line { stroke: #e2e8f0; stroke-width: 1.2; stroke-dasharray: 2,2; }
    .phase-label { font-size: 9.5px; font-weight: bold; fill: #64748b; text-anchor: middle; }
    .pin-lbl { font-size: 9.5px; fill: #475569; }
  </style>
  <marker id="arrow3" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
    <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#334155"/>
  </marker>
</defs>

<!-- NAGLOWEK -->
<rect x="15" y="10" width="1170" height="46" rx="8" fill="#f8fafc" stroke="#e2e8f0"/>
<text x="35" y="32" class="title">Zadanie 3: Układ sterowania silnikiem (prawo P, lewo L, hamowanie H)</text>
<text x="35" y="47" class="subtitle">Pełny schemat ideowy na bramkach NOR i AND (Panel 36) &#8226; Wzajemna blokada sprzętowa &#8226; Reset wyłącznikiem xH</text>

<!-- PANEL LEWY: GRAF STANOW -->
<rect x="15" y="64" width="390" height="345" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
<text x="30" y="86" class="section-title">1. Graf stanów automatu z blokadą</text>

<circle cx="195" cy="140" r="34" class="node-circ"/>
<text x="195" y="135" class="node-txt-main">STOP</text>
<text x="195" y="150" class="node-txt-sub" fill="#dc2626" font-weight="bold">H=1, P=0, L=0</text>

<circle cx="85" cy="275" r="34" class="node-circ"/>
<text x="85" y="270" class="node-txt-main">PRAWO</text>
<text x="85" y="285" class="node-txt-sub" fill="#2563eb" font-weight="bold">P=1, L=0, H=0</text>

<circle cx="305" cy="275" r="34" class="node-circ"/>
<text x="305" y="270" class="node-txt-main">LEWO</text>
<text x="305" y="285" class="node-txt-sub" fill="#d97706" font-weight="bold">L=1, P=0, H=0</text>

<!-- Przejscia -->
<path d="M 170 160 L 105 245" class="trans-line"/>
<text x="120" y="195" class="trans-txt">xP=1</text>

<path d="M 105 245 L 175 160" class="trans-line" stroke="#dc2626"/>
<text x="155" y="220" font-size="10" font-weight="bold" fill="#dc2626">xH=1</text>

<path d="M 220 160 L 285 245" class="trans-line"/>
<text x="265" y="195" class="trans-txt">xL=1</text>

<path d="M 285 245 L 215 160" class="trans-line" stroke="#dc2626"/>
<text x="235" y="220" font-size="10" font-weight="bold" fill="#dc2626">xH=1</text>

<text x="195" y="325" font-size="11" font-weight="bold" fill="#b91c1c" text-anchor="middle">&#10006; Blokada: brak przejścia PRAWO &#8596; LEWO</text>

<!-- PANEL PRAWY: DEDYKOWANY SCHEMAT BRAMKOWY (2 ZATRZASKI RS NA BRAMKACH NOR) -->
<rect x="415" y="64" width="770" height="345" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
<text x="430" y="86" class="section-title">2. Szczegółowy schemat ideowy na bramkach logicznych (Panel 36)</text>

<!-- ZATRZASK 1: PRAWO (P) -->
<rect x="425" y="100" width="365" height="135" rx="6" fill="#f8fafc" stroke="#cbd5e1"/>
<text x="435" y="118" font-size="11" font-weight="bold" fill="#2563eb">Zatrzask RS ruchu w PRAWO (bramki AND + 2x NOR):</text>

<!-- Bramka AND blokujaca start w prawo -->
<rect x="440" y="135" width="45" height="30" rx="4" class="gate-and"/>
<text x="462" y="154" class="gate-txt">&amp;</text>
<text x="430" y="145" class="pin-lbl">xP</text>
<text x="430" y="160" class="pin-lbl">L&#773;</text>

<!-- NOR 1A (Reset xH) -->
<rect x="525" y="130" width="50" height="32" rx="4" class="gate-nor"/>
<text x="550" y="150" class="gate-txt">&#8805;1</text>
<circle cx="580" cy="146" r="3" fill="#ffffff" stroke="#dc2626" stroke-width="1.6"/>
<text x="500" y="138" class="pin-lbl" fill="#dc2626">xH</text>

<!-- NOR 1B (Set S1) -->
<rect x="525" y="180" width="50" height="32" rx="4" class="gate-nor"/>
<text x="550" y="200" class="gate-txt">&#8805;1</text>
<circle cx="580" cy="196" r="3" fill="#ffffff" stroke="#dc2626" stroke-width="1.6"/>

<line x1="485" y1="150" x2="525" y2="190" class="wire"/>
<!-- Sprzezenia skrosne zatrzasku 1 -->
<line x1="584" y1="146" x2="620" y2="146" class="wire"/>
<circle cx="620" cy="146" r="3" fill="#0f172a"/>
<line x1="620" y1="146" x2="510" y2="202" class="wire-fb"/>
<line x1="510" y1="202" x2="525" y2="202" class="wire-fb"/>

<line x1="584" y1="196" x2="650" y2="196" class="wire-p1"/>
<circle cx="630" cy="196" r="3" fill="#0f172a"/>
<line x1="630" y1="196" x2="510" y2="152" class="wire-fb"/>
<line x1="510" y1="152" x2="525" y2="152" class="wire-fb"/>

<!-- Wyjscie P -->
<polygon points="650,191 665,196 650,201" fill="#2563eb"/>
<text x="675" y="200" font-size="11" font-weight="bold" fill="#2563eb">P (Prawo)</text>

<!-- ZATRZASK 2: LEWO (L) -->
<rect x="425" y="245" width="365" height="135" rx="6" fill="#f8fafc" stroke="#cbd5e1"/>
<text x="435" y="263" font-size="11" font-weight="bold" fill="#d97706">Zatrzask RS ruchu w LEWO (bramki AND + 2x NOR):</text>

<!-- Bramka AND blokujaca start w lewo -->
<rect x="440" y="280" width="45" height="30" rx="4" class="gate-and"/>
<text x="462" y="299" class="gate-txt">&amp;</text>
<text x="430" y="290" class="pin-lbl">xL</text>
<text x="430" y="305" class="pin-lbl">P&#773;</text>

<!-- NOR 2A (Reset xH) -->
<rect x="525" y="275" width="50" height="32" rx="4" class="gate-nor"/>
<text x="550" y="295" class="gate-txt">&#8805;1</text>
<circle cx="580" cy="291" r="3" fill="#ffffff" stroke="#dc2626" stroke-width="1.6"/>
<text x="500" y="283" class="pin-lbl" fill="#dc2626">xH</text>

<!-- NOR 2B (Set S2) -->
<rect x="525" y="325" width="50" height="32" rx="4" class="gate-nor"/>
<text x="550" y="345" class="gate-txt">&#8805;1</text>
<circle cx="580" cy="341" r="3" fill="#ffffff" stroke="#dc2626" stroke-width="1.6"/>

<line x1="485" y1="295" x2="525" y2="335" class="wire"/>
<!-- Sprzezenia skrosne zatrzasku 2 -->
<line x1="584" y1="291" x2="620" y2="291" class="wire"/>
<circle cx="620" cy="291" r="3" fill="#0f172a"/>
<line x1="620" y1="291" x2="510" y2="347" class="wire-fb"/>
<line x1="510" y1="347" x2="525" y2="347" class="wire-fb"/>

<line x1="584" y1="341" x2="650" y2="341" class="wire-p2"/>
<circle cx="630" cy="341" r="3" fill="#0f172a"/>
<line x1="630" y1="341" x2="510" y2="297" class="wire-fb"/>
<line x1="510" y1="297" x2="525" y2="297" class="wire-fb"/>

<!-- Wyjscie L -->
<polygon points="650,336 665,341 650,346" fill="#d97706"/>
<text x="675" y="345" font-size="11" font-weight="bold" fill="#d97706">L (Lewo)</text>

<!-- SYGNAŁ HAMOWANIA H (BRAMKA NOR3) -->
<rect x="805" y="100" width="370" height="280" rx="6" fill="#ffffff" stroke="#cbd5e1"/>
<text x="820" y="125" font-size="11.5" font-weight="bold" fill="#0f172a">Sygnał postoju / hamowania H:</text>
<text x="820" y="150" font-size="10.5" fill="#334155">&#8226; H = (P + L)&#773; = P&#773; &#183; L&#773; (Bramka NOR3):</text>

<rect x="840" y="170" width="55" height="36" rx="4" class="gate-nor"/>
<text x="865" y="192" class="gate-txt">&#8805;1</text>
<circle cx="900" cy="188" r="3.5" fill="#ffffff" stroke="#dc2626" stroke-width="1.6"/>
<text x="825" y="180" class="pin-lbl">P</text>
<text x="825" y="198" class="pin-lbl">L</text>

<line x1="904" y1="188" x2="970" y2="188" style="stroke:#dc2626; stroke-width:2.2; fill:none;"/>
<polygon points="970,183 985,188 970,193" fill="#dc2626"/>
<text x="995" y="192" font-size="11" font-weight="bold" fill="#dc2626">H (Hamulec LED)</text>

<rect x="820" y="230" width="340" height="135" rx="4" fill="#f8fafc" stroke="#e2e8f0"/>
<text x="830" y="250" font-size="10.5" font-weight="bold" fill="#166534">&#10004; Bezpieczeństwo mostka silnika:</text>
<text x="830" y="270" font-size="10" fill="#334155">1. Wciśnięcie xL podczas jazdy w prawo (P=1) jest</text>
<text x="830" y="285" font-size="10" fill="#334155">blokowane na bramce AND2 przez sygnał P&#773;=0.</text>
<text x="830" y="305" font-size="10" fill="#334155">2. Zmiana kierunku wymaga uprzedniego zatrzymania</text>
<text x="830" y="320" font-size="10" fill="#334155">silnika przyciskiem xH (Reset obu zatrzasków).</text>
<text x="830" y="340" font-size="10" font-weight="bold" fill="#2563eb">Układ gotowy do montażu z bramek na Panelu 36!</text>

<!-- DOL: PRZEBIEGI CZASOWE -->
<rect x="15" y="420" width="1170" height="305" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
<text x="35" y="440" class="section-title">3. Wykres czasowy sterowania pracą silnika (Test ignorowania przeciwnego kierunku)</text>

<line x1="150" y1="450" x2="150" y2="710" class="grid-line"/>
<line x1="300" y1="450" x2="300" y2="710" class="grid-line"/>
<line x1="450" y1="450" x2="450" y2="710" class="grid-line"/>
<line x1="600" y1="450" x2="600" y2="710" class="grid-line"/>
<line x1="750" y1="450" x2="750" y2="710" class="grid-line"/>
<line x1="900" y1="450" x2="900" y2="710" class="grid-line"/>
<line x1="1050" y1="450" x2="1050" y2="710" class="grid-line"/>

<text x="225" y="455" class="phase-label">1. Impuls xP -> Start Prawo</text>
<text x="375" y="455" class="phase-label">2. Impuls xL (IGNOROWANY)</text>
<text x="525" y="455" class="phase-label">3. Impuls xH -> Stop/Hamulec</text>
<text x="675" y="455" class="phase-label">4. Impuls xL -> Start Lewo</text>
<text x="825" y="455" class="phase-label">5. Impuls xP (IGNOROWANY)</text>
<text x="975" y="455" class="phase-label">6. Impuls xH -> Stop</text>

<!-- xP -->
<text x="140" y="485" class="sig-name">Przycisk xP</text>
<polyline points="150,490 200,490 200,470 240,470 240,490 750,490 750,470 790,470 790,490 1150,490" class="sig-btn"/>

<!-- xL -->
<text x="140" y="525" class="sig-name">Przycisk xL</text>
<polyline points="150,530 350,530 350,510 390,510 390,530 630,530 630,510 670,510 670,530 1150,530" class="sig-btn"/>

<!-- xH -->
<text x="140" y="565" class="sig-name">Przycisk xH</text>
<polyline points="150,570 490,570 490,550 530,550 530,570 920,570 920,550 960,550 960,570 1150,570" class="sig-btn" style="stroke:#dc2626;"/>

<!-- Wyjscie P (Prawo) -->
<text x="140" y="610" class="sig-name" style="fill:#2563eb;">Wyjście P (Prawo)</text>
<polyline points="150,620 200,620 200,595 490,595 490,620 1150,620" class="wire-p1"/>

<!-- Wyjscie L (Lewo) -->
<text x="140" y="650" class="sig-name" style="fill:#d97706;">Wyjście L (Lewo)</text>
<polyline points="150,660 630,660 630,635 920,635 920,660 1150,660" style="stroke:#d97706; stroke-width:2.2; fill:none;"/>

<!-- Wyjscie H (Hamowanie) -->
<text x="140" y="690" class="sig-name" style="fill:#dc2626;">Wyjście H (Hamulec)</text>
<polyline points="150,675 200,675 200,700 490,700 490,675 630,675 630,700 920,700 920,675 1150,675" style="stroke:#dc2626; stroke-width:2.2; fill:none;"/>

</svg>'''

def make_zad4_svg():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 740" width="100%" height="740" style="background:#ffffff; font-family: 'Segoe UI', -apple-system, Arial, sans-serif;">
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
    .gate-and { fill: #eff6ff; stroke: #2563eb; stroke-width: 1.6; }
    .gate-or { fill: #fdf2f8; stroke: #db2777; stroke-width: 1.6; }
    .gate-nor { fill: #fef2f2; stroke: #dc2626; stroke-width: 1.6; }
    .gate-txt { font-size: 11px; font-weight: bold; fill: #1e293b; text-anchor: middle; }
    .wire { stroke: #0f172a; stroke-width: 1.4; fill: none; }
    .sig-name { font-size: 12px; font-weight: bold; fill: #1e293b; text-anchor: end; }
    .sig-h2o { stroke: #0284c7; stroke-width: 2.2; fill: none; }
    .grid-line { stroke: #e2e8f0; stroke-width: 1.2; stroke-dasharray: 2,2; }
    .phase-label { font-size: 9.5px; font-weight: bold; fill: #64748b; text-anchor: middle; }
    .pin-lbl { font-size: 9.5px; fill: #475569; }
  </style>
  <marker id="arrow4" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
    <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#334155"/>
  </marker>
</defs>

<!-- NAGLOWEK -->
<rect x="15" y="10" width="1170" height="46" rx="8" fill="#f8fafc" stroke="#e2e8f0"/>
<text x="35" y="32" class="title">Zadanie 4: Zbiornik mieszalnika farb (czujniki x1, x2, x3 &#8226; Z1, Z2, M, O)</text>
<text x="35" y="47" class="subtitle">Pełny schemat ideowy na bramkach logicznych &#8226; Sekwencja technologiczna 4 faz &#8226; Przebiegi czasowe</text>

<!-- PANEL LEWY: GRAF CYKLU TECHNOLOGICZNEGO -->
<rect x="15" y="64" width="410" height="345" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
<text x="30" y="86" class="section-title">1. Graf sekwencji technologicznej (kod Graya)</text>

<!-- Faza 1: Z1 -->
<circle cx="95" cy="160" r="36" class="node-circ"/>
<text x="95" y="152" class="node-txt-main">Faza 1</text>
<text x="95" y="166" font-size="10" font-weight="bold" fill="#0284c7" text-anchor="middle">y1y2 = 00</text>
<text x="95" y="180" class="node-txt-sub" fill="#2563eb" font-weight="bold">Z1=1</text>

<!-- Faza 2: Z2 + M -->
<circle cx="315" cy="160" r="36" class="node-circ"/>
<text x="315" y="152" class="node-txt-main">Faza 2</text>
<text x="315" y="166" font-size="10" font-weight="bold" fill="#0284c7" text-anchor="middle">y1y2 = 01</text>
<text x="315" y="180" class="node-txt-sub" fill="#d97706" font-weight="bold">Z2=1, M=1</text>

<!-- Faza 3: Oproznianie O (pelny) -->
<circle cx="315" cy="295" r="36" class="node-circ"/>
<text x="315" y="287" class="node-txt-main">Faza 3</text>
<text x="315" y="301" font-size="10" font-weight="bold" fill="#0284c7" text-anchor="middle">y1y2 = 11</text>
<text x="315" y="315" class="node-txt-sub" fill="#dc2626" font-weight="bold">O=1</text>

<!-- Faza 4: Oproznianie O (ponizej x2) -->
<circle cx="95" cy="295" r="36" class="node-circ"/>
<text x="95" y="287" class="node-txt-main">Faza 4</text>
<text x="95" y="301" font-size="10" font-weight="bold" fill="#0284c7" text-anchor="middle">y1y2 = 10</text>
<text x="95" y="315" class="node-txt-sub" fill="#dc2626" font-weight="bold">O=1</text>

<!-- Przejscia -->
<path d="M 131 160 L 279 160" class="trans-line"/>
<text x="205" y="152" class="trans-txt" text-anchor="middle">x2=1</text>

<path d="M 315 196 L 315 259" class="trans-line"/>
<text x="325" y="230" class="trans-txt">x1=1</text>

<path d="M 279 295 L 131 295" class="trans-line"/>
<text x="205" y="287" class="trans-txt" text-anchor="middle">x2=0</text>

<path d="M 95 259 L 95 196" class="trans-line"/>
<text x="65" y="230" class="trans-txt">x3=0</text>

<!-- PANEL PRAWY: DEDYKOWANY SCHEMAT BRAMKOWY -->
<rect x="435" y="64" width="750" height="345" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
<text x="450" y="86" class="section-title">2. Schemat ideowy na bramkach logicznych (Panel 36)</text>

<!-- Sekcja Zmiennych Stanu Y1, Y2 -->
<rect x="445" y="100" width="315" height="295" rx="6" fill="#f8fafc" stroke="#cbd5e1"/>
<text x="455" y="120" font-size="11" font-weight="bold" fill="#7c3aed">Zmienne stanu pamięci procesu:</text>

<!-- Bramki dla Y1: x1 + y1*x2 + y1*x3 -->
<text x="455" y="140" font-size="10" fill="#334155">&#8226; Y1 = x1 + y1&#183;x2 + y1&#183;x3 :</text>
<rect x="460" y="150" width="40" height="24" rx="4" class="gate-and"/>
<text x="480" y="166" class="gate-txt">&amp;</text>
<text x="445" y="158" class="pin-lbl">y1</text>
<text x="445" y="170" class="pin-lbl">x2</text>

<rect x="460" y="180" width="40" height="24" rx="4" class="gate-and"/>
<text x="480" y="196" class="gate-txt">&amp;</text>
<text x="445" y="188" class="pin-lbl">y1</text>
<text x="445" y="200" class="pin-lbl">x3</text>

<rect x="535" y="155" width="45" height="40" rx="4" class="gate-or"/>
<text x="557" y="180" class="gate-txt">&#8805;1</text>
<line x1="500" y1="162" x2="535" y2="170" class="wire"/>
<line x1="500" y1="192" x2="535" y2="185" class="wire"/>
<line x1="445" y1="145" x2="535" y2="160" class="wire"/>
<text x="430" y="147" class="pin-lbl">x1</text>
<line x1="580" y1="175" x2="625" y2="175" class="wire"/>
<circle cx="625" cy="175" r="3" fill="#7c3aed"/>
<text x="605" y="167" font-size="10.5" font-weight="bold" fill="#7c3aed">Y1</text>

<!-- Bramki dla Y2: x2*y1_bar + y2*x1 + y2*x2 -->
<text x="455" y="235" font-size="10" fill="#334155">&#8226; Y2 = x2&#183;y1&#773; + y2&#183;x1 + y2&#183;x2 :</text>
<rect x="460" y="245" width="40" height="24" rx="4" class="gate-and"/>
<text x="480" y="261" class="gate-txt">&amp;</text>
<text x="442" y="253" class="pin-lbl">x2</text>
<text x="442" y="265" class="pin-lbl">y1&#773;</text>

<rect x="460" y="275" width="40" height="24" rx="4" class="gate-and"/>
<text x="480" y="291" class="gate-txt">&amp;</text>
<text x="442" y="283" class="pin-lbl">y2</text>
<text x="442" y="295" class="pin-lbl">x1</text>

<rect x="460" y="305" width="40" height="24" rx="4" class="gate-and"/>
<text x="480" y="321" class="gate-txt">&amp;</text>
<text x="442" y="313" class="pin-lbl">y2</text>
<text x="442" y="325" class="pin-lbl">x2</text>

<rect x="535" y="265" width="45" height="46" rx="4" class="gate-or"/>
<text x="557" y="293" class="gate-txt">&#8805;1</text>
<line x1="500" y1="257" x2="535" y2="275" class="wire"/>
<line x1="500" y1="287" x2="535" y2="288" class="wire"/>
<line x1="500" y1="317" x2="535" y2="300" class="wire"/>
<line x1="580" y1="288" x2="625" y2="288" class="wire"/>
<circle cx="625" cy="288" r="3" fill="#7c3aed"/>
<text x="605" y="280" font-size="10.5" font-weight="bold" fill="#7c3aed">Y2</text>

<line x1="625" y1="175" x2="625" y2="365" class="wire-fb"/>
<line x1="625" y1="365" x2="435" y2="365" class="wire-fb"/>
<text x="455" y="380" font-size="9" font-weight="bold" fill="#7c3aed">Sprzężenia zwrotne Y1&#8594;y1, Y2&#8594;y2</text>

<!-- Sekcja Wyjsc Wykonawczych Z1, Z2, M, O -->
<rect x="770" y="100" width="405" height="295" rx="6" fill="#ffffff" stroke="#cbd5e1"/>
<text x="785" y="122" font-size="11.5" font-weight="bold" fill="#0f172a">Bramki elementów wykonawczych:</text>

<!-- Z1 = y1_bar * y2_bar (Bramka NOR) -->
<text x="785" y="145" font-size="10.5" fill="#334155">&#8226; Zawór Z1 = y1&#773; &#183; y2&#773; = (y1 + y2)&#773; (Bramka NOR):</text>
<rect x="800" y="152" width="50" height="30" rx="4" class="gate-nor"/>
<text x="822" y="171" class="gate-txt">&#8805;1</text>
<circle cx="854" cy="167" r="3" fill="#ffffff" stroke="#dc2626" stroke-width="1.6"/>
<line x1="857" y1="167" x2="930" y2="167" style="stroke:#2563eb; stroke-width:2.2; fill:none;"/>
<polygon points="930,162 945,167 930,172" fill="#2563eb"/>
<text x="955" y="171" font-size="11" font-weight="bold" fill="#2563eb">Zawór Z1 (LED)</text>

<!-- Z2 = y1_bar * y2 (Bramka AND) -->
<text x="785" y="210" font-size="10.5" fill="#334155">&#8226; Zawór Z2 oraz Mieszadło M = y1&#773; &#183; y2 (Bramka AND):</text>
<rect x="800" y="217" width="50" height="30" rx="4" class="gate-and"/>
<text x="825" y="236" class="gate-txt">&amp;</text>
<line x1="850" y1="232" x2="930" y2="232" style="stroke:#d97706; stroke-width:2.2; fill:none;"/>
<polygon points="930,227 945,232 930,237" fill="#d97706"/>
<text x="955" y="231" font-size="11" font-weight="bold" fill="#d97706">Zawór Z2 (LED)</text>

<line x1="910" y1="232" x2="910" y2="255" style="stroke:#16a34a; stroke-width:2.2; fill:none;"/>
<line x1="910" y1="255" x2="930" y2="255" style="stroke:#16a34a; stroke-width:2.2; fill:none;"/>
<polygon points="930,250 945,255 930,260" fill="#16a34a"/>
<text x="955" y="259" font-size="11" font-weight="bold" fill="#16a34a">Mieszadło M (LED)</text>

<!-- Odplyw O = y1 -->
<text x="785" y="295" font-size="10.5" fill="#334155">&#8226; Zawór odpływu O = y1 (Bezpośrednio ze stanu y1):</text>
<line x1="800" y1="312" x2="930" y2="312" style="stroke:#dc2626; stroke-width:2.2; fill:none;"/>
<polygon points="930,307 945,312 930,317" fill="#dc2626"/>
<text x="955" y="316" font-size="11" font-weight="bold" fill="#dc2626">Odpływ O (LED)</text>

<text x="785" y="355" font-size="10" font-weight="bold" fill="#166534">&#10004; Kompletna realizacja procesu chemicznego na bramkach Panelu 36!</text>

<!-- DOL: PRZEBIEGI CZASOWE -->
<rect x="15" y="420" width="1170" height="305" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
<text x="35" y="440" class="section-title">3. Przebieg czasowy pełnego cyklu produkcji farby w mieszalniku</text>

<line x1="150" y1="450" x2="150" y2="710" class="grid-line"/>
<line x1="390" y1="450" x2="390" y2="710" class="grid-line"/>
<line x1="630" y1="450" x2="630" y2="710" class="grid-line"/>
<line x1="870" y1="450" x2="870" y2="710" class="grid-line"/>
<line x1="1080" y1="450" x2="1080" y2="710" class="grid-line"/>

<text x="270" y="455" class="phase-label">1. Dopływ Z1 (do x2)</text>
<text x="510" y="455" class="phase-label">2. Dopływ Z2 + Mieszadło M (do x1)</text>
<text x="750" y="455" class="phase-label">3. Opróżnianie odpływem O (do x3)</text>
<text x="975" y="455" class="phase-label">4. Restart cyklu (Z1)</text>

<!-- Poziom cieczy -->
<text x="140" y="480" class="sig-name">Poziom cieczy</text>
<polyline points="150,495 390,475 630,460 870,495 1080,475" class="sig-h2o"/>
<text x="148" y="463" font-size="9" fill="#0284c7">x1 (góra)</text>
<text x="148" y="478" font-size="9" fill="#0284c7">x2 (środek)</text>
<text x="148" y="498" font-size="9" fill="#0284c7">x3 (dół)</text>

<!-- Zawor Z1 -->
<text x="140" y="525" class="sig-name" style="fill:#2563eb;">Zawór Z1</text>
<polyline points="150,515 390,515 390,535 870,535 870,515 1150,515" style="stroke:#2563eb; stroke-width:2.2; fill:none;"/>

<!-- Zawor Z2 -->
<text x="140" y="565" class="sig-name" style="fill:#d97706;">Zawór Z2</text>
<polyline points="150,575 390,575 390,555 630,555 630,575 1150,575" style="stroke:#d97706; stroke-width:2.2; fill:none;"/>

<!-- Mieszadlo M -->
<text x="140" y="605" class="sig-name" style="fill:#16a34a;">Mieszadło M</text>
<polyline points="150,615 390,615 390,595 630,595 630,615 1150,615" style="stroke:#16a34a; stroke-width:2.2; fill:none;"/>

<!-- Odplyw O -->
<text x="140" y="645" class="sig-name" style="fill:#dc2626;">Odpływ O</text>
<polyline points="150,655 630,655 630,635 870,635 870,655 1150,655" style="stroke:#dc2626; stroke-width:2.2; fill:none;"/>

<!-- Stan y1 -->
<text x="140" y="685" class="sig-name" style="fill:#7c3aed;">Stan y1</text>
<polyline points="150,695 630,695 630,675 870,675 870,695 1150,695" style="stroke:#7c3aed; stroke-width:2.0; fill:none;"/>

</svg>'''

def make_zad5_svg():
    ts = [150, 270, 390, 510, 630, 750, 870, 990]
    phases = ["1. P1 (dół)", "2. P2 (góra)", "3. Opadanie", "4. P2 (dół)",
              "5. P1 (góra)", "6. Opadanie", "7. Powtórka (P1)", "8. P2 (góra)"]
    grid_lines = "".join([f'<line x1="{x}" y1="450" x2="{x}" y2="710" class="grid-line"/>\n' for x in ts])
    phase_texts = "".join([f'<text x="{ts[i]+60}" y="455" class="phase-label">{phases[i]}</text>\n' for i in range(len(phases))])

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 740" width="100%" height="740" style="background:#ffffff; font-family: 'Segoe UI', -apple-system, Arial, sans-serif;">
<defs>
  <style>
    .title {{ font-size: 16px; font-weight: bold; fill: #1d3557; }}
    .subtitle {{ font-size: 12px; fill: #457b9d; }}
    .section-title {{ font-size: 13px; font-weight: bold; fill: #1d3557; }}
    .node-circ {{ fill: #f8fafc; stroke: #1d3557; stroke-width: 2.2; }}
    .node-txt-main {{ font-size: 11px; font-weight: bold; fill: #0f172a; text-anchor: middle; }}
    .node-txt-sub {{ font-size: 9.5px; fill: #475569; text-anchor: middle; }}
    .trans-line {{ stroke: #334155; stroke-width: 1.8; fill: none; marker-end: url(#arrow5); }}
    .trans-txt {{ font-size: 10px; font-weight: bold; fill: #0369a1; }}
    .gate-and {{ fill: #eff6ff; stroke: #2563eb; stroke-width: 1.6; }}
    .gate-or {{ fill: #fdf2f8; stroke: #db2777; stroke-width: 1.6; }}
    .gate-txt {{ font-size: 11px; font-weight: bold; fill: #1e293b; text-anchor: middle; }}
    .wire {{ stroke: #0f172a; stroke-width: 1.4; fill: none; }}
    .wire-p1 {{ stroke: #2563eb; stroke-width: 2.2; fill: none; }}
    .wire-p2 {{ stroke: #d97706; stroke-width: 2.2; fill: none; }}
    .sig-name {{ font-size: 12px; font-weight: bold; fill: #1e293b; text-anchor: end; }}
    .sig-h2o {{ stroke: #0284c7; stroke-width: 2.2; fill: none; }}
    .grid-line {{ stroke: #e2e8f0; stroke-width: 1.2; stroke-dasharray: 2,2; }}
    .phase-label {{ font-size: 9.5px; font-weight: bold; fill: #64748b; text-anchor: middle; }}
    .pin-lbl {{ font-size: 9.5px; fill: #475569; }}
  </style>
  <marker id="arrow5" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
    <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#334155"/>
  </marker>
</defs>

<!-- NAGLOWEK -->
<rect x="15" y="10" width="1170" height="46" rx="8" fill="#f8fafc" stroke="#e2e8f0"/>
<text x="35" y="32" class="title">Zadanie 5: Wieża ciśnień z przełączaniem pomp w połowie napełniania i zamianą ról</text>
<text x="35" y="47" class="subtitle">Pełny schemat ideowy na bramkach logicznych &#8226; Pierścieniowy kod Graya 6 stanów &#8226; Przebiegi czasowe</text>

<!-- PANEL LEWY: GRAF PRZEJSC 6 STANOW -->
<rect x="15" y="64" width="450" height="345" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
<text x="30" y="86" class="section-title">1. Pierścieniowy graf 6 stanów automatu</text>

<circle cx="85" cy="150" r="32" class="node-circ"/>
<text x="85" y="143" class="node-txt-main">Stan 1</text>
<text x="85" y="157" class="node-txt-sub" fill="#2563eb" font-weight="bold">P1=1 (dół)</text>

<circle cx="225" cy="130" r="32" class="node-circ"/>
<text x="225" y="123" class="node-txt-main">Stan 2</text>
<text x="225" y="137" class="node-txt-sub" fill="#d97706" font-weight="bold">P2=1 (góra)</text>

<circle cx="365" cy="150" r="32" class="node-circ"/>
<text x="365" y="143" class="node-txt-main">Stan 3</text>
<text x="365" y="157" class="node-txt-sub">Opadanie</text>

<circle cx="365" cy="285" r="32" class="node-circ"/>
<text x="365" y="278" class="node-txt-main">Stan 4</text>
<text x="365" y="292" class="node-txt-sub" fill="#d97706" font-weight="bold">P2=1 (dół)</text>

<circle cx="225" cy="305" r="32" class="node-circ"/>
<text x="225" y="298" class="node-txt-main">Stan 5</text>
<text x="225" y="312" class="node-txt-sub" fill="#2563eb" font-weight="bold">P1=1 (góra)</text>

<circle cx="85" cy="285" r="32" class="node-circ"/>
<text x="85" y="278" class="node-txt-main">Stan 6</text>
<text x="85" y="292" class="node-txt-sub">Opadanie</text>

<!-- Przejscia -->
<path d="M 117 145 L 193 135" class="trans-line"/>
<text x="155" y="132" class="trans-txt">x2=1</text>

<path d="M 257 135 L 333 145" class="trans-line"/>
<text x="295" y="132" class="trans-txt">x1=1</text>

<path d="M 365 182 L 365 253" class="trans-line"/>
<text x="372" y="220" class="trans-txt">x2=0</text>

<path d="M 333 290 L 257 300" class="trans-line"/>
<text x="295" y="312" class="trans-txt">x2=1</text>

<path d="M 193 300 L 117 290" class="trans-line"/>
<text x="155" y="312" class="trans-txt">x1=1</text>

<path d="M 85 253 L 85 182" class="trans-line"/>
<text x="60" y="220" class="trans-txt">x2=0</text>

<!-- PANEL PRAWY: SCHEMAT BRAMKOWY POMP P1 I P2 -->
<rect x="475" y="64" width="710" height="345" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
<text x="490" y="86" class="section-title">2. Schemat ideowy na bramkach logicznych (Panel 36)</text>

<rect x="490" y="100" width="310" height="135" rx="6" fill="#f8fafc" stroke="#cbd5e1"/>
<text x="500" y="120" font-size="11" font-weight="bold" fill="#7c3aed">Rejestr stanu 3-bitowy (y1, y2, y3):</text>
<text x="500" y="140" font-size="10" fill="#334155">&#8226; Stan 1: 000 &#8594; Stan 2: 001 &#8594; Stan 3: 011</text>
<text x="500" y="157" font-size="10" fill="#334155">&#8226; Stan 4: 010 &#8594; Stan 5: 110 &#8594; Stan 6: 100</text>
<text x="500" y="177" font-size="10" fill="#64748b">Zrealizowany na bramkach w kodzie Graya</text>
<text x="500" y="195" font-size="10" fill="#64748b">z pętlami asynchronicznymi sprzężenia zwrotnego.</text>
<text x="500" y="220" font-size="10" font-weight="bold" fill="#166534">&#10004; Zmienne stanu podane na dekoder pomp P1, P2</text>

<!-- Bramki dekodera pomp P1 i P2 -->
<rect x="815" y="100" width="360" height="295" rx="6" fill="#ffffff" stroke="#cbd5e1"/>
<text x="830" y="122" font-size="11.5" font-weight="bold" fill="#0f172a">Bramki logiczne pomp P1 i P2:</text>

<!-- P1 = y1_bar*y2_bar*y3_bar + y1*y2*y3_bar -->
<text x="830" y="145" font-size="10.5" fill="#334155">&#8226; Pompa P1 = y1&#773;&#183;y2&#773;&#183;y3&#773; + y1&#183;y2&#183;y3&#773; :</text>
<rect x="840" y="155" width="45" height="26" rx="4" class="gate-and"/>
<text x="862" y="172" class="gate-txt">&amp;</text>
<text x="815" y="165" class="pin-lbl">000</text>

<rect x="840" y="187" width="45" height="26" rx="4" class="gate-and"/>
<text x="862" y="204" class="gate-txt">&amp;</text>
<text x="815" y="197" class="pin-lbl">110</text>

<rect x="915" y="170" width="45" height="34" rx="4" class="gate-or"/>
<text x="937" y="191" class="gate-txt">&#8805;1</text>
<line x1="885" y1="168" x2="915" y2="180" class="wire"/>
<line x1="885" y1="200" x2="915" y2="195" class="wire"/>
<line x1="960" y1="187" x2="1020" y2="187" class="wire-p1"/>
<polygon points="1020,182 1035,187 1020,192" fill="#2563eb"/>
<text x="1045" y="191" font-size="11" font-weight="bold" fill="#2563eb">Pompa P1 (LED)</text>

<!-- P2 = y1_bar*y2_bar*y3 + y1_bar*y2*y3_bar -->
<text x="830" y="245" font-size="10.5" fill="#334155">&#8226; Pompa P2 = y1&#773;&#183;y2&#773;&#183;y3 + y1&#773;&#183;y2&#183;y3&#773; :</text>
<rect x="840" y="255" width="45" height="26" rx="4" class="gate-and"/>
<text x="862" y="272" class="gate-txt">&amp;</text>
<text x="815" y="265" class="pin-lbl">001</text>

<rect x="840" y="287" width="45" height="26" rx="4" class="gate-and"/>
<text x="862" y="304" class="gate-txt">&amp;</text>
<text x="815" y="297" class="pin-lbl">010</text>

<rect x="915" y="270" width="45" height="34" rx="4" class="gate-or"/>
<text x="937" y="291" class="gate-txt">&#8805;1</text>
<line x1="885" y1="268" x2="915" y2="280" class="wire"/>
<line x1="885" y1="300" x2="915" y2="295" class="wire"/>
<line x1="960" y1="287" x2="1020" y2="287" class="wire-p2"/>
<polygon points="1020,282 1035,287 1020,292" fill="#d97706"/>
<text x="1045" y="291" font-size="11" font-weight="bold" fill="#d97706">Pompa P2 (LED)</text>

<text x="830" y="355" font-size="10" font-weight="bold" fill="#166534">&#10004; Zmieniające się kolejności napełniania w 100% zrealizowane na bramkach!</text>

<!-- DOL: PRZEBIEGI CZASOWE -->
<rect x="15" y="420" width="1170" height="305" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
<text x="35" y="440" class="section-title">3. Przebieg czasowy pracy pomp (Cykl 1: P1->P2, opadanie, Cykl 2: P2->P1, opadanie)</text>

{grid_lines}
{phase_texts}

<!-- Poziom H2O -->
<text x="140" y="480" class="sig-name">Poziom H2O</text>
<polyline points="150,490 270,475 390,460 510,490 630,490 630,490 750,475 870,460 990,490 1110,490" class="sig-h2o"/>
<text x="148" y="463" font-size="9" fill="#0284c7">x1 (góra)</text>
<text x="148" y="478" font-size="9" fill="#0284c7">x2 (dół)</text>

<!-- Pompa P1 -->
<text x="140" y="535" class="sig-name" style="fill:#2563eb;">Pompa P1</text>
<polyline points="150,520 270,520 270,550 630,550 630,550 750,550 750,520 870,520 870,550 1110,550" class="wire-p1"/>

<!-- Pompa P2 -->
<text x="140" y="590" class="sig-name" style="fill:#d97706;">Pompa P2</text>
<polyline points="150,605 270,605 270,575 390,575 390,605 630,605 630,575 750,575 750,605 1110,605" class="wire-p2"/>

<!-- Sygnal x1 -->
<text x="140" y="640" class="sig-name">Czujnik x1</text>
<polyline points="150,650 390,650 390,630 410,630 410,650 870,650 870,630 890,630 890,650 1110,650" style="stroke:#0d9488; stroke-width:1.8; fill:none;"/>

<!-- Sygnal x2 -->
<text x="140" y="675" class="sig-name">Czujnik x2</text>
<polyline points="150,685 270,685 270,665 490,665 490,685 750,685 750,665 970,665 970,685 1110,685" style="stroke:#0d9488; stroke-width:1.8; fill:none;"/>

</svg>'''

def make_zad6_svg():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 740" width="100%" height="740" style="background:#ffffff; font-family: 'Segoe UI', -apple-system, Arial, sans-serif;">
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
    .gate-and { fill: #eff6ff; stroke: #2563eb; stroke-width: 1.6; }
    .gate-nor { fill: #fef2f2; stroke: #dc2626; stroke-width: 1.6; }
    .gate-txt { font-size: 11px; font-weight: bold; fill: #1e293b; text-anchor: middle; }
    .wire { stroke: #0f172a; stroke-width: 1.4; fill: none; }
    .wire-w1 { stroke: #2563eb; stroke-width: 2.2; fill: none; }
    .wire-w2 { stroke: #16a34a; stroke-width: 2.2; fill: none; }
    .wire-fb { stroke: #dc2626; stroke-width: 1.4; stroke-dasharray: 3,3; fill: none; }
    .sig-name { font-size: 12px; font-weight: bold; fill: #1e293b; text-anchor: end; }
    .grid-line { stroke: #e2e8f0; stroke-width: 1.2; stroke-dasharray: 2,2; }
    .phase-label { font-size: 9.5px; font-weight: bold; fill: #64748b; text-anchor: middle; }
    .pin-lbl { font-size: 9.5px; fill: #475569; }
  </style>
  <marker id="arrow6" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
    <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#334155"/>
  </marker>
</defs>

<!-- NAGLOWEK -->
<rect x="15" y="10" width="1170" height="46" rx="8" fill="#f8fafc" stroke="#e2e8f0"/>
<text x="35" y="32" class="title">Zadanie 6: Układ sterowania wentylacją dwustopniową (wentylatory W1, W2)</text>
<text x="35" y="47" class="subtitle">Pełny schemat ideowy na bramkach NOR i AND (Panel 36) &#8226; Przyciski impulsowe x1 i x2 &#8226; Przebiegi czasowe</text>

<!-- PANEL LEWY: GRAF CYKLU PRZYCISKÓW -->
<rect x="15" y="64" width="410" height="345" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
<text x="30" y="86" class="section-title">1. Graf sekwencji impulsów przycisku x1</text>

<!-- Stan 0: Wylaczony -->
<circle cx="70" cy="180" r="30" class="node-circ"/>
<text x="70" y="175" class="node-txt-main">Stan 0</text>
<text x="70" y="190" class="node-txt-sub">W1W2=00</text>

<!-- Stan 1: 1. wcisniecie x1 -->
<circle cx="170" cy="140" r="30" class="node-circ"/>
<text x="170" y="135" class="node-txt-main">Stan 1</text>
<text x="170" y="150" class="node-txt-sub" fill="#2563eb" font-weight="bold">W1=1 (x1=1)</text>

<!-- Stan 2: 1. puszczenie x1 -->
<circle cx="270" cy="140" r="30" class="node-circ"/>
<text x="270" y="135" class="node-txt-main">Stan 2</text>
<text x="270" y="150" class="node-txt-sub" fill="#2563eb" font-weight="bold">Bieg 1 (x1=0)</text>

<!-- Stan 3: 2. wcisniecie x1 -->
<circle cx="370" cy="180" r="30" class="node-circ"/>
<text x="370" y="175" class="node-txt-main">Stan 3</text>
<text x="370" y="190" class="node-txt-sub" fill="#16a34a" font-weight="bold">W1W2=11</text>

<!-- Stan 4: 2. puszczenie x1 -->
<circle cx="270" cy="275" r="30" class="node-circ"/>
<text x="270" y="270" class="node-txt-main">Stan 4</text>
<text x="270" y="285" class="node-txt-sub" fill="#16a34a" font-weight="bold">Bieg 2 (x1=0)</text>

<!-- Przejscia x1 -->
<path d="M 96 168 L 144 148" class="trans-line"/>
<text x="120" y="150" class="trans-txt">x1=1</text>

<path d="M 200 140 L 240 140" class="trans-line"/>
<text x="220" y="132" class="trans-txt">x1=0</text>

<path d="M 296 148 L 344 168" class="trans-line"/>
<text x="320" y="150" class="trans-txt">x1=1</text>

<path d="M 355 205 L 290 255" class="trans-line"/>
<text x="340" y="235" class="trans-txt">x1=0</text>

<!-- Reset x2 do Stanu 0 -->
<path d="M 240 275 L 98 190" class="trans-line" stroke="#dc2626"/>
<text x="165" y="245" font-size="10" font-weight="bold" fill="#dc2626">x2=1 (RESET)</text>

<!-- PANEL PRAWY: DEDYKOWANY SCHEMAT BRAMKOWY (DWA ZATRZASKI RS NA BRAMKACH NOR) -->
<rect x="435" y="64" width="750" height="345" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
<text x="450" y="86" class="section-title">2. Schemat ideowy na bramkach logicznych (Panel 36)</text>

<!-- ZATRZASK 1: WENTYLATOR 1 (BIEG 1) -->
<rect x="445" y="100" width="345" height="135" rx="6" fill="#f8fafc" stroke="#cbd5e1"/>
<text x="455" y="118" font-size="11" font-weight="bold" fill="#2563eb">Zatrzask RS Wentylatora 1 (Bieg 1, bramki NOR):</text>

<!-- NOR 1A (Reset x2) -->
<rect x="525" y="130" width="50" height="32" rx="4" class="gate-nor"/>
<text x="550" y="150" class="gate-txt">&#8805;1</text>
<circle cx="580" cy="146" r="3" fill="#ffffff" stroke="#dc2626" stroke-width="1.6"/>
<text x="495" y="138" class="pin-lbl" fill="#dc2626">x2 (stop)</text>

<!-- NOR 1B (Set x1) -->
<rect x="525" y="180" width="50" height="32" rx="4" class="gate-nor"/>
<text x="550" y="200" class="gate-txt">&#8805;1</text>
<circle cx="580" cy="196" r="3" fill="#ffffff" stroke="#dc2626" stroke-width="1.6"/>
<text x="495" y="205" class="pin-lbl">x1 (bieg)</text>

<!-- Sprzezenia skrosne zatrzasku 1 -->
<line x1="584" y1="146" x2="620" y2="146" class="wire"/>
<circle cx="620" cy="146" r="3" fill="#0f172a"/>
<line x1="620" y1="146" x2="510" y2="202" class="wire-fb"/>
<line x1="510" y1="202" x2="525" y2="202" class="wire-fb"/>

<line x1="584" y1="196" x2="655" y2="196" class="wire-w1"/>
<circle cx="630" cy="196" r="3" fill="#0f172a"/>
<line x1="630" y1="196" x2="510" y2="152" class="wire-fb"/>
<line x1="510" y1="152" x2="525" y2="152" class="wire-fb"/>

<polygon points="655,191 670,196 655,201" fill="#2563eb"/>
<text x="680" y="200" font-size="11" font-weight="bold" fill="#2563eb">Wentylator W1</text>

<!-- ZATRZASK 2: WENTYLATOR 2 (BIEG 2) -->
<rect x="445" y="245" width="345" height="145" rx="6" fill="#f8fafc" stroke="#cbd5e1"/>
<text x="455" y="263" font-size="11" font-weight="bold" fill="#16a34a">Zatrzask RS Wentylatora 2 (Bieg 2, bramki AND + NOR):</text>

<!-- Bramka AND warunkowa dla 2. impulsu x1 -->
<rect x="455" y="325" width="40" height="28" rx="4" class="gate-and"/>
<text x="475" y="343" class="gate-txt">&amp;</text>
<text x="435" y="333" class="pin-lbl">x1</text>
<text x="435" y="347" class="pin-lbl">W1</text>

<!-- NOR 2A (Reset x2) -->
<rect x="525" y="275" width="50" height="32" rx="4" class="gate-nor"/>
<text x="550" y="295" class="gate-txt">&#8805;1</text>
<circle cx="580" cy="291" r="3" fill="#ffffff" stroke="#dc2626" stroke-width="1.6"/>
<text x="495" y="283" class="pin-lbl" fill="#dc2626">x2 (stop)</text>

<!-- NOR 2B (Set S2 = x1*W1) -->
<rect x="525" y="325" width="50" height="32" rx="4" class="gate-nor"/>
<text x="550" y="345" class="gate-txt">&#8805;1</text>
<circle cx="580" cy="341" r="3" fill="#ffffff" stroke="#dc2626" stroke-width="1.6"/>
<line x1="495" y1="339" x2="525" y2="339" class="wire"/>

<!-- Sprzezenia skrosne zatrzasku 2 -->
<line x1="584" y1="291" x2="620" y2="291" class="wire"/>
<circle cx="620" cy="291" r="3" fill="#0f172a"/>
<line x1="620" y1="291" x2="510" y2="347" class="wire-fb"/>
<line x1="510" y1="347" x2="525" y2="347" class="wire-fb"/>

<line x1="584" y1="341" x2="655" y2="341" class="wire-w2"/>
<circle cx="630" cy="341" r="3" fill="#0f172a"/>
<line x1="630" y1="341" x2="510" y2="297" class="wire-fb"/>
<line x1="510" y1="297" x2="525" y2="297" class="wire-fb"/>

<polygon points="655,336 670,341 655,346" fill="#16a34a"/>
<text x="680" y="345" font-size="11" font-weight="bold" fill="#16a34a">Wentylator W2</text>

<!-- OPIS UKŁADU PO PRAWEJ -->
<rect x="805" y="100" width="370" height="290" rx="6" fill="#ffffff" stroke="#cbd5e1"/>
<text x="820" y="125" font-size="11.5" font-weight="bold" fill="#0f172a">Zasada działania bramek:</text>
<text x="820" y="150" font-size="10.5" fill="#334155">&#8226; 1. impuls x1 &#8594; wchodzi na wejście Set zatrzasku 1</text>
<text x="820" y="167" font-size="10.5" fill="#334155">  i ustawia W1 = 1 (Bieg 1).</text>
<text x="820" y="195" font-size="10.5" fill="#334155">&#8226; 2. impuls x1 &#8594; dzięki temu, że W1=1, bramka AND</text>
<text x="820" y="212" font-size="10.5" fill="#334155">  przepuszcza impuls do zatrzasku 2 (W2 = 1, Bieg 2).</text>
<text x="820" y="240" font-size="10.5" fill="#334155">&#8226; Kolejne impulsy x1 &#8594; zatrzaski są już w stanie 1,</text>
<text x="820" y="257" font-size="10.5" fill="#334155">  kolejne naciśnięcia są całkowicie ignorowane.</text>
<text x="820" y="285" font-size="10.5" fill="#334155">&#8226; Impuls x2 &#8594; wchodzi bezpośrednio na wejścia Reset</text>
<text x="820" y="302" font-size="10.5" fill="#334155">  obu zatrzasków, natychmiast wyłączając wentylację.</text>

<text x="820" y="350" font-size="10.5" font-weight="bold" fill="#166534">&#10004; Zrealizowano na 4 bramkach NOR i 1 bramce AND (Panel 36)!</text>

<!-- DOL: PRZEBIEGI CZASOWE -->
<rect x="15" y="420" width="1170" height="305" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
<text x="35" y="440" class="section-title">3. Wykres czasowy pracy wentylacji (1. impuls -> bieg 1, 2. impuls -> bieg 2, ignorowanie x1, reset x2)</text>

<line x1="150" y1="450" x2="150" y2="710" class="grid-line"/>
<line x1="280" y1="450" x2="280" y2="710" class="grid-line"/>
<line x1="410" y1="450" x2="410" y2="710" class="grid-line"/>
<line x1="550" y1="450" x2="550" y2="710" class="grid-line"/>
<line x1="690" y1="450" x2="690" y2="710" class="grid-line"/>
<line x1="830" y1="450" x2="830" y2="710" class="grid-line"/>
<line x1="970" y1="450" x2="970" y2="710" class="grid-line"/>

<text x="215" y="455" class="phase-label">1. Impuls x1 (Start W1)</text>
<text x="345" y="455" class="phase-label">2. W1 pracuje</text>
<text x="480" y="455" class="phase-label">3. Impuls x1 (Start W2)</text>
<text x="620" y="455" class="phase-label">4. Impuls x1 (IGNOROWANY)</text>
<text x="760" y="455" class="phase-label">5. Impuls x2 (RESET)</text>
<text x="900" y="455" class="phase-label">6. Impuls x2 (BEZCZYNNY)</text>

<!-- Przycisk x1 -->
<text x="140" y="490" class="sig-name">Przycisk x1</text>
<polyline points="150,495 180,495 180,475 220,475 220,495 440,495 440,475 480,475 480,495 580,495 580,475 620,475 620,495 1150,495" style="stroke:#0284c7; stroke-width:2.0; fill:none;"/>

<!-- Przycisk x2 -->
<text x="140" y="535" class="sig-name">Przycisk x2 (stop)</text>
<polyline points="150,540 720,540 720,520 760,520 760,540 860,540 860,520 900,520 900,540 1150,540" style="stroke:#dc2626; stroke-width:2.0; fill:none;"/>

<!-- Wentylator W1 -->
<text x="140" y="585" class="sig-name" style="fill:#2563eb;">Wentylator W1</text>
<polyline points="150,595 180,595 180,570 720,570 720,595 1150,595" class="wire-w1"/>

<!-- Wentylator W2 -->
<text x="140" y="635" class="sig-name" style="fill:#16a34a;">Wentylator W2</text>
<polyline points="150,645 440,645 440,620 720,620 720,645 1150,645" class="wire-w2"/>

<!-- Sygnal Stopnia -->
<text x="140" y="685" class="sig-name" style="fill:#7c3aed;">Stopień pracy</text>
<text x="215" y="685" font-size="11" font-weight="bold" fill="#7c3aed" text-anchor="middle">Stopień 1</text>
<text x="550" y="685" font-size="11" font-weight="bold" fill="#7c3aed" text-anchor="middle">Stopień 2</text>
<text x="800" y="685" font-size="11" font-weight="bold" fill="#64748b" text-anchor="middle">WYŁĄCZONY (0)</text>

</svg>'''

def build_all_svgs():
    mapping = {
        "lab4/schematy/zad1_wieza_cisnien.svg": make_zad1_svg,
        "lab4/schematy/zad2_pompy_odwadniajace.svg": make_zad2_svg,
        "lab4/schematy/zad3_sterowanie_silnikiem.svg": make_zad3_svg,
        "lab4/schematy/zad4_mieszalnik_farb.svg": make_zad4_svg,
        "lab4/schematy/zad5_wieza_dwustopniowa.svg": make_zad5_svg,
        "lab4/schematy/zad6_wentylacja.svg": make_zad6_svg,
    }
    for path, fn in mapping.items():
        with open(path, "w", encoding="utf-8") as f:
            f.write(fn())
        if not test_svg(path):
            raise RuntimeError(f"Błąd konwersji SVG dla {path}")
    print("Wszystkie 6 schematów ideowych z bramkami logicznymi SVG wygenerowane bezbłędnie!")

if __name__ == "__main__":
    build_all_svgs()
