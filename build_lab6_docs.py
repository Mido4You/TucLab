#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generator kompletnych materiałów do Ćwiczenia 6:
Wybrane układy arytmetyczne
Przedmiot: Teoria Układów Cyfrowych (TUC)

Tworzy:
 - lab6/schematy/zad1.svg .. zad10.svg (schematy logiczne, blokowe i przebiegi czasowe)
 - lab6/Rozwiazania_Cwiczenie_6.md
 - lab6/Rozwiazania_Cwiczenie_6.html (z KaTeX, osadzonymi SVG i panelami tuc_panel_studio)

WAZNE: Brak znaku em dash w calym wygenerowanym materiale (zawsze zwykly lacznik '-').
"""

import re
import subprocess
from html import escape
from pathlib import Path

ROOT = Path("/home/mido/Documents/tuc_lab")
LAB6_DIR = ROOT / "lab6"
SCHEMATY_DIR = LAB6_DIR / "schematy"
PANELE_DIR = LAB6_DIR / "panele"


def _wave_path(levels, x0, step_w, y_high, y_low):
    pts = []
    cur_y = y_high if levels[0] else y_low
    pts.append(f"M {x0},{cur_y}")
    for i, lv in enumerate(levels):
        x_end = x0 + (i + 1) * step_w
        y_t = y_high if lv else y_low
        if y_t != cur_y:
            pts.append(f"L {x0 + i * step_w},{y_t}")
            cur_y = y_t
        pts.append(f"L {x_end},{cur_y}")
    return " ".join(pts)


def _clk_wave(n_cycles, x0, step_w, y_high, y_low):
    pts = [f"M {x0},{y_low}"]
    for i in range(n_cycles):
        xs = x0 + i * step_w
        xm = xs + step_w * 0.5
        xe = xs + step_w
        pts.append(f"L {xs},{y_low} L {xm},{y_low} L {xm},{y_high} L {xe},{y_high}")
    return " ".join(pts)


def _svg_header(title: str, subtitle: str, height: int = 480) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1160 {height}" width="100%" style="background:#ffffff; font-family: 'Segoe UI', Arial, sans-serif;">
<defs>
  <marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
    <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#334155"/>
  </marker>
  <style>
    .t-main {{ font-size: 15px; font-weight: 800; fill: #1d3557; }}
    .t-sub {{ font-size: 11.5px; fill: #475569; }}
    .sec {{ font-size: 12.5px; font-weight: 800; fill: #1d3557; }}
    .box {{ fill: #f8fafc; stroke: #334155; stroke-width: 1.8; }}
    .blk {{ fill: #fef3c7; stroke: #b45309; stroke-width: 1.8; }}
    .gate {{ fill: #e0f2fe; stroke: #0369a1; stroke-width: 1.8; }}
    .dff {{ fill: #ede9fe; stroke: #6d28d9; stroke-width: 1.8; }}
    .nt {{ font-size: 11.5px; font-weight: 800; fill: #0f172a; text-anchor: middle; }}
    .ns {{ font-size: 10px; fill: #0369a1; font-weight: 700; text-anchor: middle; }}
    .wire {{ fill: none; stroke: #334155; stroke-width: 1.7; marker-end: url(#arr); }}
    .wire-plain {{ fill: none; stroke: #334155; stroke-width: 1.7; }}
    .albl {{ font-size: 10.5px; font-weight: 700; fill: #0f172a; }}
    .albl-hit {{ font-size: 10.5px; font-weight: 800; fill: #b91c1c; }}
    .grid {{ stroke: #cbd5e1; stroke-width: 1; stroke-dasharray: 3,3; }}
    .wlbl {{ font-size: 11.5px; font-weight: 700; fill: #1e293b; text-anchor: end; }}
    .clk {{ fill: none; stroke: #2563eb; stroke-width: 2; }}
    .win {{ fill: none; stroke: #0d9488; stroke-width: 2.1; }}
    .wst {{ fill: none; stroke: #7c3aed; stroke-width: 1.9; }}
    .wout {{ fill: none; stroke: #dc2626; stroke-width: 2.4; }}
    .wtxt {{ font-size: 10px; fill: #334155; font-weight: 700; text-anchor: middle; }}
    .node {{ fill: #f8fafc; stroke: #1d3557; stroke-width: 2; }}
    .arc {{ fill: none; stroke: #334155; stroke-width: 1.7; marker-end: url(#arr); }}
  </style>
</defs>
<rect x="0" y="0" width="1160" height="{height}" fill="#ffffff"/>
<text x="20" y="28" class="t-main">{escape(title)}</text>
<text x="20" y="46" class="t-sub">{escape(subtitle)}</text>
<line x1="20" y1="56" x2="1140" y2="56" stroke="#e2e8f0" stroke-width="1.2"/>
"""


def _timing_block(x0: float, y0: float, step_w: float, labels_top, signals) -> str:
    n = len(signals[0]["vals"])
    parts = []
    h_total = 35 + len(signals) * 42
    for i in range(n + 1):
        xx = x0 + i * step_w
        parts.append(f'<line x1="{xx}" y1="{y0+18}" x2="{xx}" y2="{y0+h_total}" class="grid"/>')
    for i in range(n):
        cx = x0 + (i + 0.5) * step_w
        lbl = labels_top[i] if i < len(labels_top) else f"T{i+1}"
        parts.append(f'<text x="{cx}" y="{y0+13}" class="wtxt">{escape(lbl)}</text>')

    for idx, sig in enumerate(signals):
        yt = y0 + 28 + idx * 42
        yh, yl = yt, yt + 20
        parts.append(f'<text x="{x0-10}" y="{yt+14}" class="wlbl">{escape(sig["name"])}</text>')
        parts.append(f'<line x1="{x0}" y1="{yl}" x2="{x0+n*step_w}" y2="{yl}" stroke="#e2e8f0" stroke-width="0.9"/>')
        if sig.get("is_clk"):
            d = _clk_wave(n, x0, step_w, yh, yl)
            cls = "clk"
        else:
            d = _wave_path(sig["vals"], x0, step_w, yh, yl)
            cls = sig.get("cls", "win")
        parts.append(f'<path d="{d}" class="{cls}"/>')
        if sig.get("annots"):
            for i, txt in enumerate(sig["annots"]):
                if txt:
                    cx = x0 + (i + 0.5) * step_w
                    parts.append(f'<text x="{cx}" y="{yh-4}" class="wtxt" style="fill:#0f172a;">{escape(txt)}</text>')
    return "\n".join(parts)


def _gate_svg(cx: float, cy: float, kind: str, lbl: str) -> str:
    if kind == "NOT":
        return (
            f'<polygon points="{cx-18},{cy-14} {cx+12},{cy} {cx-18},{cy+14}" class="gate"/>'
            f'<circle cx="{cx+17}" cy="{cy}" r="4.5" fill="#fff" stroke="#0369a1" stroke-width="1.8"/>'
            f'<text x="{cx-4}" y="{cy+3.5}" class="nt" style="font-size:9px;">1</text>'
            f'<text x="{cx}" y="{cy+26}" class="ns">{escape(lbl)}</text>'
        )
    return (
        f'<rect x="{cx-26}" y="{cy-20}" width="52" height="40" rx="6" class="gate"/>'
        f'<text x="{cx}" y="{cy+4}" class="nt">{escape(kind)}</text>'
        f'<text x="{cx}" y="{cy+33}" class="ns">{escape(lbl)}</text>'
    )


def make_zad1_svg() -> str:
    hdr = _svg_header(
        "Zadanie 1: Badanie zasady działania 4-bitowego sumatora (Moduł 47A)",
        "Test diagnostyczny weryfikuje, czy sumator pracuje w kodzie SM, U1, U2 czy NKB (bez znaku)",
        height=400,
    )
    body = """
<rect x="20" y="76" width="460" height="300" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>
<text x="250" y="100" class="sec" text-anchor="middle">1. Konfiguracja pomiarowa (Moduł 35 -> Moduł 47A)</text>
<rect x="44" y="128" width="110" height="80" rx="6" class="box"/>
<text x="99" y="162" class="nt">Zadajniki Z1..Z4</text>
<text x="99" y="180" class="ns">A3 A2 A1 A0</text>
<rect x="44" y="232" width="110" height="80" rx="6" class="box"/>
<text x="99" y="266" class="nt">Zadajniki Z5..Z8</text>
<text x="99" y="284" class="ns">B3 B2 B1 B0</text>

<rect x="220" y="120" width="130" height="200" rx="6" class="blk"/>
<text x="285" y="210" class="nt">SUMATOR</text>
<text x="285" y="228" class="nt">4-BITOWY (47A)</text>
<text x="285" y="305" class="ns">C0 = 0 (GND)</text>

<path d="M 154,168 L 218,168" class="wire"/>
<path d="M 154,272 L 218,272" class="wire"/>
<path d="M 285,120 L 285,84" class="wire"/>
<text x="300" y="96" class="albl">C4 (przeniesienie)</text>
<path d="M 350,220 L 442,220" class="wire"/>
<text x="396" y="208" text-anchor="middle" class="albl">S3 S2 S1 S0</text>

<rect x="500" y="76" width="640" height="300" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>
<text x="820" y="100" class="sec" text-anchor="middle">2. Rozstrzygające pary testowe: tylko NKB daje 100% poprawny wynik</text>
<text x="525" y="138" class="albl">Test 1:  0011 + 0010 -> 0 | 0101   (wszystkie kody 3 + 2 = 5)</text>
<text x="525" y="176" class="albl-hit">Test 2:  0101 + 0100 -> 0 | 1001   (NKB: 5+4=9 OK | SM/U1/U2: nadmiar poza [+7], C4=0!)</text>
<text x="525" y="214" class="albl-hit">Test 3:  0101 + 1011 -> 1 | 0000   (NKB: 5+11=16 OK | SM: +5+(-3)!=16 | U1: +5+(-4)!=16)</text>
<text x="525" y="252" class="albl-hit">Test 4:  1011 + 1010 -> 1 | 0101   (NKB: 11+10=21 OK | SM: -3+(-2)=-5!=1_0101 | U2: -5+(-6)=-11 OK)</text>
<text x="525" y="290" class="albl">Test 5:  1111 + 1111 -> 1 | 1110   (NKB: 15+15=30 OK | U1: -0+(-0)!=1110)</text>
<rect x="525" y="314" width="590" height="44" rx="6" fill="#dcfce7" stroke="#16a34a"/>
<text x="820" y="341" text-anchor="middle" class="nt" style="fill:#166534;">WNIOSEK: Sumator 47A realizuje dodawanie liczb binarnych BEZ ZNAKU (NKB)</text>
"""
    return hdr + body + "</svg>"


def make_zad2_svg() -> str:
    hdr = _svg_header(
        "Zadanie 2: Badanie zasady działania 4-bitowego komparatora (Moduł 47B)",
        "Test porównujący 1000 vs 0111 jednoznacznie odróżnia kod bez znaku NKB od wszystkich kodów ze znakiem (SM, U1, U2)",
        height=400,
    )
    body = """
<rect x="20" y="76" width="460" height="300" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>
<text x="250" y="100" class="sec" text-anchor="middle">1. Podłączenie komparatora 47B (I_EQ = +5V, I_GT = I_LT = 0V)</text>
<rect x="44" y="128" width="110" height="75" rx="6" class="box"/>
<text x="99" y="160" class="nt">Z1..Z4 -> A3..A0</text>
<rect x="44" y="232" width="110" height="75" rx="6" class="box"/>
<text x="99" y="264" class="nt">Z5..Z8 -> B3..B0</text>
<rect x="220" y="120" width="130" height="200" rx="6" class="blk"/>
<text x="285" y="210" class="nt">KOMPARATOR</text>
<text x="285" y="228" class="nt">4-BITOWY (47B)</text>
<text x="285" y="255" class="ns">Kaskada: EQ=1</text>
<path d="M 154,165 L 218,165" class="wire"/>
<path d="M 154,270 L 218,270" class="wire"/>
<path d="M 350,175 L 445,175" class="wire"/>
<text x="398" y="165" text-anchor="middle" class="albl">A &gt; B</text>
<path d="M 350,220 L 445,220" class="wire"/>
<text x="398" y="210" text-anchor="middle" class="albl">A = B</text>
<path d="M 350,265 L 445,265" class="wire"/>
<text x="398" y="255" text-anchor="middle" class="albl">A &lt; B</text>

<rect x="500" y="76" width="640" height="300" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>
<text x="820" y="100" class="sec" text-anchor="middle">2. Kluczowy test rozstrzygający: A = 1000 vs B = 0111</text>
<text x="530" y="140" class="albl">W kodach ze znakiem bit MSB = 1 oznacza liczbę ujemną (A &lt; 0, B = +7 &gt; 0):</text>
<text x="550" y="172" class="albl">- Zapis modułowy SM:     A = 1000 (-0),   B = 0111 (+7)  => oczekiwano A &lt; B</text>
<text x="550" y="200" class="albl">- Zapis odwrotny U1:     A = 1000 (-7),   B = 0111 (+7)  => oczekiwano A &lt; B</text>
<text x="550" y="228" class="albl">- Zapis dopełnieniowy U2: A = 1000 (-8),   B = 0111 (+7)  => oczekiwano A &lt; B</text>
<text x="550" y="264" class="albl-hit">- Zapis BEZ ZNAKU NKB:   A = 1000 (8),    B = 0111 (7)   => wynik 47B: A &gt; B = 1!</text>
<rect x="525" y="314" width="590" height="44" rx="6" fill="#dcfce7" stroke="#16a34a"/>
<text x="820" y="341" text-anchor="middle" class="nt" style="fill:#166534;">WNIOSEK: Komparator 47B porównuje liczby binarne BEZ ZNAKU (NKB)</text>
"""
    return hdr + body + "</svg>"


def make_zad3_svg() -> str:
    hdr = _svg_header(
        "Zadanie 3: Pełny 1-bitowy sumator (Full Adder)",
        "S = A xor B xor Cin  |  Cout = A*B + (A xor B)*Cin",
        height=340,
    )
    body = f"""
<rect x="20" y="72" width="1120" height="245" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>
<text x="70" y="128" class="nt">A</text>
<text x="70" y="172" class="nt">B</text>
<text x="70" y="252" class="nt">Cin</text>
{_gate_svg(260, 145, "XOR2", "XOR1 (P)")}
{_gate_svg(480, 165, "XOR2", "XOR2 (S)")}
{_gate_svg(260, 235, "AND2", "AND1 (A*B)")}
{_gate_svg(480, 260, "AND2", "AND2 (P*Cin)")}
{_gate_svg(710, 248, "OR2", "OR1 (Cout)")}
<path d="M 90,124 L 232,135" class="wire"/>
<path d="M 150,129 L 150,225 L 232,225" class="wire"/>
<path d="M 90,168 L 232,155" class="wire"/>
<path d="M 130,162 L 130,245 L 232,245" class="wire"/>
<path d="M 286,145 L 452,155" class="wire"/>
<path d="M 350,149 L 350,250 L 452,250" class="wire"/>
<path d="M 90,248 L 390,248 L 390,175 L 452,175" class="wire"/>
<path d="M 390,248 L 390,270 L 452,270" class="wire"/>
<path d="M 286,235 L 682,238" class="wire"/>
<path d="M 506,260 L 682,258" class="wire"/>
<path d="M 506,165 L 860,165" class="wire"/>
<text x="880" y="169" class="albl">Wyjście S</text>
<path d="M 736,248 L 860,248" class="wire"/>
<text x="880" y="252" class="albl">Wyjście Cout</text>
<text x="990" y="140" class="sec">Realizacja:</text>
<text x="990" y="165" class="albl">2x XOR2 + 2x AND2 + 1x OR2</text>
<text x="990" y="190" class="t-sub">Panele: 35 + 36W#1 + 36W#2</text>
"""
    return hdr + body + "</svg>"


def make_zad4_svg() -> str:
    hdr = _svg_header(
        "Zadanie 4: Pełny 1-bitowy subtraktor (Full Subtractor)",
        "D = A xor B xor Bin  |  Bout = (~A)*B + ~(A xor B)*Bin",
        height=340,
    )
    body = f"""
<rect x="20" y="72" width="1120" height="245" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>
<text x="70" y="128" class="nt">A (i ~A)</text>
<text x="70" y="172" class="nt">B</text>
<text x="70" y="258" class="nt">Bin</text>
{_gate_svg(250, 145, "XOR2", "XOR1 (P)")}
{_gate_svg(500, 145, "XOR2", "XOR2 (D)")}
{_gate_svg(370, 225, "NOT", "NOT1 (~P)")}
{_gate_svg(250, 275, "AND2", "AND1 (~A*B)")}
{_gate_svg(520, 255, "AND2", "AND2 (~P*Bin)")}
{_gate_svg(740, 265, "OR2", "OR1 (Bout)")}
<path d="M 105,124 L 222,135" class="wire"/>
<path d="M 105,134 L 145,134 L 145,265 L 222,265" class="wire"/>
<path d="M 90,168 L 222,155" class="wire"/>
<path d="M 125,162 L 125,285 L 222,285" class="wire"/>
<path d="M 276,145 L 472,135" class="wire"/>
<path d="M 315,145 L 315,225 L 350,225" class="wire"/>
<path d="M 392,225 L 440,225 L 440,245 L 492,245" class="wire"/>
<path d="M 90,254 L 415,254 L 415,155 L 472,155" class="wire"/>
<path d="M 415,254 L 415,266 L 492,266" class="wire"/>
<path d="M 276,275 L 712,275" class="wire"/>
<path d="M 546,255 L 712,255" class="wire"/>
<path d="M 526,145 L 860,145" class="wire"/>
<text x="880" y="149" class="albl">Wyjście D (różnica)</text>
<path d="M 766,265 L 860,265" class="wire"/>
<text x="880" y="269" class="albl">Wyjście Bout (pożyczka)</text>
<text x="990" y="140" class="sec">Realizacja:</text>
<text x="990" y="165" class="albl">2x XOR2 + NOT + 2x AND2 + OR2</text>
<text x="990" y="190" class="t-sub">~A z wyjścia Z1.Z_bar Panelu 35</text>
"""
    return hdr + body + "</svg>"


def make_zad5_svg() -> str:
    hdr = _svg_header(
        "Zadanie 5: Pełny 1-bitowy komparator iteracyjny (kaskada LSB -> MSB)",
        "Bieżąca para (A, B) ma priorytet nad niższymi bitami (Gin, Ein, Lin)",
        height=370,
    )
    body = f"""
<rect x="20" y="72" width="1120" height="276" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>
<text x="70" y="110" class="nt">A, B</text>
<text x="70" y="210" class="nt">Gin, Ein, Lin</text>
{_gate_svg(220, 115, "XOR2", "A ^ B")}
{_gate_svg(335, 115, "NOT", "X = ~(A^B)")}
{_gate_svg(220, 190, "AND2", "A * ~B")}
{_gate_svg(220, 265, "AND2", "~A * B")}
{_gate_svg(500, 140, "AND2", "X * Ein")}
{_gate_svg(500, 210, "AND2", "X * Gin")}
{_gate_svg(500, 285, "AND2", "X * Lin")}
{_gate_svg(700, 200, "OR2", "Gout")}
{_gate_svg(700, 275, "OR2", "Lout")}
<path d="M 246,115 L 315,115" class="wire"/>
<path d="M 357,115 L 415,115 L 415,130 L 472,130" class="wire"/>
<path d="M 415,130 L 415,200 L 472,200" class="wire"/>
<path d="M 415,200 L 415,275 L 472,275" class="wire"/>
<path d="M 246,190 L 672,190" class="wire"/>
<path d="M 526,210 L 672,210" class="wire"/>
<path d="M 246,265 L 672,265" class="wire"/>
<path d="M 526,285 L 672,285" class="wire"/>
<path d="M 526,140 L 840,140" class="wire"/>
<text x="860" y="144" class="albl">Eout = X * Ein</text>
<path d="M 726,200 L 840,200" class="wire"/>
<text x="860" y="204" class="albl">Gout = A*~B + X*Gin</text>
<path d="M 726,275 L 840,275" class="wire"/>
<text x="860" y="279" class="albl">Lout = ~A*B + X*Lin</text>
"""
    return hdr + body + "</svg>"


def make_zad6_svg() -> str:
    hdr = _svg_header(
        "Zadanie 6: Pełny 1-bitowy komparator iteracyjny (kaskada MSB -> LSB)",
        "Wyższe bity (Gin, Lin) mają priorytet; bieżący bit decyduje tylko wtedy, gdy Ein = 1",
        height=370,
    )
    body = f"""
<rect x="20" y="72" width="1120" height="276" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>
<text x="75" y="120" class="nt">Gin, Ein, Lin</text>
<text x="75" y="200" class="nt">A, ~A, B, ~B</text>
{_gate_svg(260, 125, "AND3", "Ein*A*~B")}
{_gate_svg(260, 205, "AND3", "Ein*~A*B")}
{_gate_svg(260, 285, "XOR2", "A ^ B")}
{_gate_svg(375, 285, "NOT", "X = ~(A^B)")}
{_gate_svg(530, 125, "OR2", "Gout")}
{_gate_svg(530, 205, "OR2", "Lout")}
{_gate_svg(530, 285, "AND2", "Eout")}
<path d="M 286,125 L 502,125" class="wire"/>
<path d="M 286,205 L 502,205" class="wire"/>
<path d="M 286,285 L 355,285" class="wire"/>
<path d="M 397,285 L 502,285" class="wire"/>
<path d="M 556,125 L 780,125" class="wire"/>
<text x="800" y="129" class="albl">Gout = Gin + Ein * A * ~B</text>
<path d="M 556,205 L 780,205" class="wire"/>
<text x="800" y="209" class="albl">Lout = Lin + Ein * ~A * B</text>
<path d="M 556,285 L 780,285" class="wire"/>
<text x="800" y="289" class="albl">Eout = Ein * ~(A xor B)</text>
"""
    return hdr + body + "</svg>"


def make_zad7_svg() -> str:
    hdr = _svg_header(
        "Zadanie 7: Szeregowy sumator (Full Adder + przerzutnik D przeniesienia)",
        "Dane A i B podawane od LSB do MSB; przykład: 1011 (11) + 0110 (6) = 10001 (17)",
        height=440,
    )
    timing = _timing_block(
        560, 102, 105,
        ["T0 (LSB: 1+0)", "T1 (1+1)", "T2 (0+1)", "T3 (MSB: 1+0)", "T4 (C4)"],
        [
            {"name": "CLK (^)", "is_clk": True, "vals": [0] * 5},
            {"name": "A (1011)", "vals": [1, 1, 0, 1, 0], "cls": "win", "annots": ["1", "1", "0", "1", "0"]},
            {"name": "B (0110)", "vals": [0, 1, 1, 0, 0], "cls": "win", "annots": ["0", "1", "1", "0", "0"]},
            {"name": "C = Q", "vals": [0, 0, 1, 1, 1], "cls": "wst", "annots": ["0", "0", "1", "1", "1"]},
            {"name": "Suma S", "vals": [1, 0, 0, 0, 1], "cls": "wout", "annots": ["1", "0", "0", "0", "1"]},
        ],
    )
    body = f"""
<rect x="20" y="74" width="430" height="344" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>
<text x="235" y="98" class="sec" text-anchor="middle">1. Schemat blokowy sumatora szeregowego</text>
<rect x="115" y="128" width="180" height="110" rx="6" class="blk"/>
<text x="205" y="176" class="nt">PEŁNY SUMATOR</text>
<text x="205" y="194" class="ns">1-bitowy (Zad. 3)</text>
<rect x="155" y="292" width="100" height="72" rx="6" class="dff"/>
<text x="205" y="325" class="nt">Przerzutnik D</text>
<text x="205" y="343" class="ns">D = Cout, Q = Cin</text>
<path d="M 45,154 L 113,154" class="wire"/>
<text x="50" y="146" class="albl">A(t)</text>
<path d="M 45,204 L 113,204" class="wire"/>
<text x="50" y="196" class="albl">B(t)</text>
<path d="M 295,160 L 405,160" class="wire"/>
<text x="350" y="150" text-anchor="middle" class="albl">S(t)</text>
<path d="M 295,210 L 340,210 L 340,320 L 257,320" class="wire"/>
<text x="348" y="270" class="albl">Cout</text>
<path d="M 155,320 L 82,320 L 82,226 L 113,226" class="wire"/>
<text x="90" y="280" class="albl">Cin=Q</text>
<path d="M 95,352 L 153,352" class="wire"/>
<text x="55" y="356" class="albl">CLK</text>
<rect x="470" y="74" width="670" height="344" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>
<text x="805" y="98" class="sec" text-anchor="middle">2. Przebiegi czasowe: 1011 (11) + 0110 (6) = 10001 (17)</text>
{timing}
<text x="805" y="375" text-anchor="middle" class="t-sub">Przed rozpoczęciem dodawania wejście RST_bar=0 zeruje przerzutnik przeniesienia (C=0).</text>
"""
    return hdr + body + "</svg>"


def make_zad8_svg() -> str:
    hdr = _svg_header(
        "Zadanie 8: Szeregowy komparator (od LSB do MSB)",
        "Automat Moore'a (stany: EQ=00, GT=10, LT=01): nowsza (wyższa) różnica bitów nadpisuje wynik",
        height=440,
    )
    timing = _timing_block(
        560, 102, 125,
        ["T0 (LSB: 0<1)", "T1 (1>0)", "T2 (0=0)", "T3 (MSB: 1=1)"],
        [
            {"name": "CLK (^)", "is_clk": True, "vals": [0] * 4},
            {"name": "A (1010=10)", "vals": [0, 1, 0, 1], "cls": "win", "annots": ["0", "1", "0", "1"]},
            {"name": "B (1001=9)", "vals": [1, 0, 0, 1], "cls": "win", "annots": ["1", "0", "0", "1"]},
            {"name": "GT (Q_G)", "vals": [0, 0, 1, 1], "cls": "wout", "annots": ["0", "LT", "GT!", "GT!"]},
            {"name": "LT (Q_L)", "vals": [0, 1, 0, 0], "cls": "wst", "annots": ["0", "1", "0", "0"]},
        ],
    )
    body = f"""
<rect x="20" y="74" width="440" height="344" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>
<text x="240" y="98" class="sec" text-anchor="middle">1. Graf przejść automatu Moore'a (LSB -> MSB)</text>
<circle cx="240" cy="165" r="34" class="node"/>
<text x="240" y="162" class="nt">EQ (00)</text>
<text x="240" y="177" class="ns">A = B</text>
<circle cx="115" cy="310" r="34" class="node"/>
<text x="115" y="307" class="nt">GT (10)</text>
<text x="115" y="322" class="ns">A &gt; B</text>
<circle cx="365" cy="310" r="34" class="node"/>
<text x="365" y="307" class="nt">LT (01)</text>
<text x="365" y="322" class="ns">A &lt; B</text>
<path d="M 214,190 L 138,278" class="arc"/>
<text x="148" y="232" class="albl">10</text>
<path d="M 266,190 L 342,278" class="arc"/>
<text x="320" y="232" class="albl">01</text>
<path d="M 150,300 L 330,300" class="arc"/>
<text x="240" y="292" text-anchor="middle" class="albl-hit">01 (nadpisz LT)</text>
<path d="M 330,322 L 150,322" class="arc"/>
<text x="240" y="338" text-anchor="middle" class="albl-hit">10 (nadpisz GT)</text>
<text x="240" y="388" text-anchor="middle" class="albl">D_G = A*~B + X*Q_G  |  D_L = ~A*B + X*Q_L</text>

<rect x="480" y="74" width="660" height="344" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>
<text x="810" y="98" class="sec" text-anchor="middle">2. Przebiegi: 1010 (10) vs 1001 (9) od LSB</text>
{timing}
<text x="810" y="375" text-anchor="middle" class="t-sub">Po T0: tymczasowo LT=1 (bo 0&lt;1). Po T1: zmiana na GT=1 (bo 1&gt;0). T2, T3 podtrzymują GT=1.</text>
"""
    return hdr + body + "</svg>"


def make_zad9_svg() -> str:
    hdr = _svg_header(
        "Zadanie 9: Szeregowy komparator (od MSB do LSB)",
        "Automat Moore'a: pierwsza napotkana różnica bitów (gdy EQ=1) zatrzaskuje wynik na stałe",
        height=440,
    )
    timing = _timing_block(
        560, 102, 125,
        ["T0 (MSB: 1=1)", "T1 (0=0)", "T2 (0<1)", "T3 (LSB: 1>0)"],
        [
            {"name": "CLK (^)", "is_clk": True, "vals": [0] * 4},
            {"name": "A (1001=9)", "vals": [1, 0, 0, 1], "cls": "win", "annots": ["1", "0", "0", "1"]},
            {"name": "B (1010=10)", "vals": [1, 0, 1, 0], "cls": "win", "annots": ["1", "0", "1", "0"]},
            {"name": "EQ (~QG*~QL)", "vals": [1, 1, 1, 0], "cls": "wst", "annots": ["EQ", "EQ", "EQ", "0"]},
            {"name": "LT (Q_L)", "vals": [0, 0, 0, 1], "cls": "wout", "annots": ["0", "0", "0", "LT!"]},
        ],
    )
    body = f"""
<rect x="20" y="74" width="440" height="344" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>
<text x="240" y="98" class="sec" text-anchor="middle">1. Graf przejść automatu Moore'a (MSB -> LSB)</text>
<circle cx="240" cy="165" r="34" class="node"/>
<text x="240" y="162" class="nt">EQ (00)</text>
<text x="240" y="177" class="ns">00, 11</text>
<circle cx="120" cy="310" r="34" class="node"/>
<text x="120" y="307" class="nt">GT (10)</text>
<text x="120" y="322" class="ns">00,01,10,11</text>
<circle cx="360" cy="310" r="34" class="node"/>
<text x="360" y="307" class="nt">LT (01)</text>
<text x="360" y="322" class="ns">00,01,10,11</text>
<path d="M 214,190 L 142,278" class="arc"/>
<text x="148" y="232" class="albl-hit">10 (zatrzask GT)</text>
<path d="M 266,190 L 338,278" class="arc"/>
<text x="310" y="232" class="albl-hit">01 (zatrzask LT)</text>
<text x="240" y="378" text-anchor="middle" class="albl">E = ~(Q_G + Q_L)</text>
<text x="240" y="396" text-anchor="middle" class="albl">D_G = Q_G + E*A*~B  |  D_L = Q_L + E*~A*B</text>

<rect x="480" y="74" width="660" height="344" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>
<text x="810" y="98" class="sec" text-anchor="middle">2. Przebiegi: 1001 (9) vs 1010 (10) od MSB</text>
{timing}
<text x="810" y="375" text-anchor="middle" class="t-sub">Różnica w T2 (A=0 &lt; B=1) zatrzaskuje LT=1 na T3; młodszy bit w T3 (1&gt;0) jest ignorowany.</text>
"""
    return hdr + body + "</svg>"


def make_zad10_svg() -> str:
    hdr = _svg_header(
        "Zadanie 10: Sumatory 5-bitowe dla liczb ze znakiem (SM, U1, U2) na bazie 4-bitowego sumatora NKB",
        "Porównanie trzech architektur: 10a) Modułowy SM  |  10b) Odwrotny U1  |  10c) Dopełnieniowy U2",
        height=470,
    )
    body = """
<rect x="20" y="74" width="360" height="374" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>
<text x="200" y="98" class="sec" text-anchor="middle">10a) Zapis modułowy (SM)</text>
<rect x="55" y="116" width="290" height="58" rx="5" class="gate"/>
<text x="200" y="140" class="nt">Ez = A4 xor B4  (0: dodaj, 1: odejmij)</text>
<text x="200" y="158" class="ns">Warunkowa negacja |B| xor Ez, C0 = Ez</text>
<rect x="75" y="196" width="250" height="62" rx="5" class="blk"/>
<text x="200" y="224" class="nt">SUMATOR I (47A): |A| + (|B|^Ez) + Ez</text>
<text x="200" y="242" class="ns">Wyjścia: W[3:0] oraz C4</text>
<rect x="55" y="280" width="290" height="58" rx="5" class="gate"/>
<text x="200" y="304" class="nt">K = Ez * ~C4  (korekta U2 gdy |A| &lt; |B|)</text>
<text x="200" y="322" class="ns">S4 = A4 xor K,  V = ~Ez * C4</text>
<rect x="75" y="360" width="250" height="62" rx="5" class="blk"/>
<text x="200" y="388" class="nt">SUMATOR II (47A): (W^K) + 0 + K</text>
<text x="200" y="406" class="ns">Wyjście modułu wyniku: |S|[3:0]</text>
<path d="M 200,174 L 200,194" class="wire"/>
<path d="M 200,258 L 200,278" class="wire"/>
<path d="M 200,338 L 200,358" class="wire"/>

<rect x="400" y="74" width="360" height="374" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>
<text x="580" y="98" class="sec" text-anchor="middle">10b) Zapis odwrotny (U1)</text>
<rect x="455" y="124" width="250" height="64" rx="5" class="blk"/>
<text x="580" y="152" class="nt">SUMATOR I (47A): A[3:0] + B[3:0]</text>
<text x="580" y="170" class="ns">C0 = 0  ->  W[3:0], C4_1</text>
<rect x="435" y="214" width="290" height="68" rx="5" class="gate"/>
<text x="580" y="240" class="nt">Pełny sumator bitu znaku:</text>
<text x="580" y="258" class="ns">S4_1 = A4^B4^C4_1  |  C5 = A4*B4 + (A4^B4)*C4_1</text>
<rect x="455" y="308" width="250" height="64" rx="5" class="blk"/>
<text x="580" y="336" class="nt">SUMATOR II (47A): W[3:0] + 0 + C5</text>
<text x="580" y="354" class="ns">Przeniesienie cykliczne +1 na LSB!</text>
<text x="580" y="404" text-anchor="middle" class="albl">S4 = S4_1 xor C4_2</text>
<text x="580" y="424" text-anchor="middle" class="albl-hit">V = ~(A4 xor B4) * (A4 xor S4)</text>
<path d="M 580,188 L 580,212" class="wire"/>
<path d="M 580,282 L 580,306" class="wire"/>

<rect x="780" y="74" width="360" height="374" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>
<text x="960" y="98" class="sec" text-anchor="middle">10c) Zapis dopełnieniowy (U2)</text>
<rect x="835" y="136" width="250" height="72" rx="5" class="blk"/>
<text x="960" y="166" class="nt">SUMATOR (47A): A[3:0] + B[3:0]</text>
<text x="960" y="186" class="ns">C0 = 0  ->  S[3:0] oraz C4</text>
<rect x="815" y="246" width="290" height="76" rx="5" class="gate"/>
<text x="960" y="274" class="nt">5. bit znaku (1 pełny sumator):</text>
<text x="960" y="294" class="ns">S4 = A4 xor B4 xor C4</text>
<text x="960" y="310" class="ns">C5 = A4*B4 + (A4 xor B4)*C4</text>
<rect x="835" y="354" width="250" height="58" rx="5" fill="#fee2e2" stroke="#dc2626"/>
<text x="960" y="380" class="nt" style="fill:#991b1b;">Przepełnienie: V = C4 xor C5</text>
<text x="960" y="398" class="ns" style="fill:#991b1b;">Najprostsza realizacja (tylko 1x 47A!)</text>
<path d="M 960,208 L 960,244" class="wire"/>
<path d="M 960,322 L 960,352" class="wire"/>
"""
    return hdr + body + "</svg>"


def test_svg(path: Path) -> None:
    tmp = path.with_suffix(".tmp.png")
    res = subprocess.run(["rsvg-convert", "-o", str(tmp), str(path)], capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"Błąd konwersji SVG {path}: {res.stderr}")
    if tmp.exists():
        tmp.unlink()


def build_svgs() -> None:
    SCHEMATY_DIR.mkdir(parents=True, exist_ok=True)
    builders = {
        "zad1.svg": make_zad1_svg(),
        "zad2.svg": make_zad2_svg(),
        "zad3.svg": make_zad3_svg(),
        "zad4.svg": make_zad4_svg(),
        "zad5.svg": make_zad5_svg(),
        "zad6.svg": make_zad6_svg(),
        "zad7.svg": make_zad7_svg(),
        "zad8.svg": make_zad8_svg(),
        "zad9.svg": make_zad9_svg(),
        "zad10.svg": make_zad10_svg(),
    }
    for name, content in builders.items():
        assert "\u2014" not in content, f"Znaleziono em dash w {name}"
        p = SCHEMATY_DIR / name
        p.write_text(content, encoding="utf-8")
        test_svg(p)
        print(f"OK SVG: {p.relative_to(ROOT)}")


def _read_svg(path: Path) -> str:
    txt = path.read_text(encoding="utf-8")
    txt = re.sub(r"<\?xml[^>]*\?>\s*", "", txt)
    return txt


def build_markdown() -> str:
    return r"""# TUC Lab 6 - Wybrane układy arytmetyczne
## Kompletne opracowanie teoretyczne, równania, tabele prawdy oraz zweryfikowane wizualizacje okablowania paneli (Moduły 35, 36W, 38, 47A, 47B)

> **Przedmiot:** Teoria Układów Cyfrowych (TUC)  
> **Ćwiczenie 6:** Wybrane układy arytmetyczne  
> **Dostępne moduły:**
> * **Panel 35:** Zadajniki stanów logicznych (`Z1..Z8`), zasilacz `+5V / 0V`
> * **Panel 36W:** Panel własny bramek logicznych (`AND`, `OR`, `XOR`, `NOT`, `NOR`, `NAND`)
> * **Panel 38:** Przerzutniki synchroniczne typu `D` (wyzwalane zboczem narastającym $C\uparrow$) oraz wbudowany inwerter `NOT`
> * **Panel 47A:** Sumator binarny równoległy 4-bitowy (`A0..A3`, `B0..B3`, `C0`, `S0..S3`, `C4`)
> * **Panel 47B:** Komparator 4-bitowy (`A0..A3`, `B0..B3`, wejścia kaskadowe `A>B, A=B, A<B`, wyjścia `A>B, A=B, A<B`)

---

## 0. Teoria w pigułce: Reprezentacje 4-bitowych i 5-bitowych liczb binarnych

| Kod | Zasada zapisu liczby ujemnej $-X$ | Zakres 4-bitowy | Zakres 5-bitowy | Liczba `1000` (4-bit) |
|:---|:---|:---:|:---:|:---:|
| **d) NKB (bez znaku)** | Brak znaku, wagi $2^{n-1} \dots 2^0$ | $[0, 15]$ | $[0, 31]$ | **$+8$** |
| **a) SM (modułowy)** | Najstarszy bit znaku (`0`: $+$, `1`: $-$), reszta to moduł $|X|$ | $[-7, +7]$ | $[-15, +15]$ | **$-0$** |
| **b) U1 (odwrotny)** | Negacja bitowa wszystkich bitów liczby $+X$ | $[-7, +7]$ | $[-15, +15]$ | **$-7$** |
| **c) U2 (dopełnieniowy)** | $\text{U1} + 1$ (najstarszy bit ma wagę $-2^{n-1}$) | $[-8, +7]$ | $[-16, +15]$ | **$-8$** |

---

## Zadanie 1: Określenie zasady działania 4-bitowego sumatora (Moduł 47A)

> *Wykorzystując przygotowane przez siebie dane testowe (pary danych wejściowych i oczekiwanych wyników operacji), określ zasadę działania 4-bitowego sumatora względem wykorzystywanego sposobu przedstawiania liczb binarnych (SM, U1, U2, bez znaku).*

* **Ważne podłączenie:** Wejście przeniesienia `C0` na dole Panelu `47A` podłączamy na stałe do `0V` (masy).
* **Pary testowe i wynik na 47A:**

| Test | $A$ (`A3..A0`) | $B$ (`B3..B0`) | Wynik 47A (`C4 | S3..S0`) | a) SM | b) U1 | c) U2 | d) NKB (bez znaku) |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 1 | `0011` | `0010` | `0 | 0101` | $+3+(+2)=+5$ OK | $+3+(+2)=+5$ OK | $+3+(+2)=+5$ OK | $3+2=5$ OK |
| 2 | `0101` | `0100` | `0 | 1001` | nadmiar (poza $+7$) | nadmiar (poza $+7$) | nadmiar, `C4=0` | **$5+4=9$ OK** |
| 3 | `0101` | `1011` | `1 | 0000` | $+5+(-3)=+2$ (błąd) | $+5+(-4)=+1$ (błąd) | $+5+(-5)=0$ (z `C4=1`) | **$5+11=16$ OK** |
| 4 | `1011` | `1010` | `1 | 0101` | $-3+(-2)=-5$ (błąd) | nadmiar | $-5+(-6)=-11$ OK | **$11+10=21$ OK** |
| 5 | `1111` | `1111` | `1 | 1110` | nadmiar | $-0+(-0)=-0$ (błąd) | $-1+(-1)=-2$ (z `C4=1`) | **$15+15=30$ OK** |

* **Wniosek:** Moduł **47A** to sumator liczb binarnych **d) bez znaku (w kodzie NKB)**.
* ![Schemat Zadanie 1](schematy/zad1.svg)
* ![Panele Zadanie 1](panele/zad1/board.png)
* [Interaktywny symulator HTML](panele/zad1/interactive.html) • [Checklista okablowania](panele/zad1/wiring_guide.md)

---

## Zadanie 2: Określenie zasady działania 4-bitowego komparatora (Moduł 47B)

> *Wykorzystując przygotowane przez siebie dane testowe (pary danych wejściowych i oczekiwanych wyników operacji), określ zasadę działania 4-bitowego komparatora względem wykorzystywanego sposobu przedstawiania liczb binarnych (SM, U1, U2, bez znaku).*

* **Ważne podłączenie kaskadowe (prawa góra 47B):** Aby badać wyłącznie 4 bity `A3..A0` i `B3..B0`, należy ustawić stan równości z wyjścia poprzedniego stopnia: `A=B -> +5V (1)`, `A>B -> 0V (0)`, `A<B -> 0V (0)`.
* **Kluczowa para testowa `A = 1000`, `B = 0111`:**
  * W zapisie **SM**: `1000` to $-0$, `0111` to $+7$ -> oczekiwano $A < B$.
  * W zapisie **U1**: `1000` to $-7$, `0111` to $+7$ -> oczekiwano $A < B$.
  * W zapisie **U2**: `1000` to $-8$, `0111` to $+7$ -> oczekiwano $A < B$.
  * W zapisie **NKB (bez znaku)**: `1000` to $+8$, `0111` to $+7$ -> oczekiwano **$A > B$**.
* **Wynik na Panelu 47B:** Zapala się czerwona dioda **`A>B = 1`**, co jednoznacznie dowodzi pracy w kodzie **d) bez znaku (NKB)**.
* ![Schemat Zadanie 2](schematy/zad2.svg)
* ![Panele Zadanie 2](panele/zad2/board.png)
* [Interaktywny symulator HTML](panele/zad2/interactive.html) • [Checklista okablowania](panele/zad2/wiring_guide.md)

---

## Zadanie 3: Pełny 1-bitowy sumator (Full Adder)

> *Uzyskaj pełny 1-bitowy sumator.*

$$P = A \oplus B, \qquad S = P \oplus C_{in} = A \oplus B \oplus C_{in}, \qquad C_{out} = A \cdot B + P \cdot C_{in}$$

* ![Schemat Zadanie 3](schematy/zad3.svg)
* ![Panele Zadanie 3](panele/zad3/board.png)
* [Interaktywny symulator HTML](panele/zad3/interactive.html) • [Checklista okablowania](panele/zad3/wiring_guide.md)

---

## Zadanie 4: Pełny 1-bitowy subtraktor (Full Subtractor)

> *Uzyskaj pełny 1-bitowy subtraktor.*

$$P = A \oplus B, \qquad D = P \oplus B_{in} = A \oplus B \oplus B_{in}, \qquad B_{out} = \overline{A} \cdot B + \overline{P} \cdot B_{in}$$

* Wyjście $\overline{A}$ pobieramy bezpośrednio z gniazda `Z_bar` zadajnika `Z1` na Panelu 35.
* ![Schemat Zadanie 4](schematy/zad4.svg)
* ![Panele Zadanie 4](panele/zad4/board.png)
* [Interaktywny symulator HTML](panele/zad4/interactive.html) • [Checklista okablowania](panele/zad4/wiring_guide.md)

---

## Zadanie 5: Pełny 1-bitowy komparator (od bitów najmniej znaczących LSB -> MSB)

> *Uzyskaj pełny 1-bitowy komparator z porównaniem liczb od bitów najmniej znaczących.*

Jeśli bity $A$ i $B$ są różne, bieżąca pozycja (jako bardziej znacząca od już sprawdzonych niższych bitów) **nadpisuje** informację kaskadową $(G_{in}, E_{in}, L_{in})$. Gdy $A = B$ ($X = \overline{A \oplus B} = 1$), wynik jest przepisywany z wejść kaskadowych:
$$X = \overline{A \oplus B}, \qquad G_{out} = A\overline{B} + X \cdot G_{in}, \qquad L_{out} = \overline{A}B + X \cdot L_{in}, \qquad E_{out} = X \cdot E_{in}$$

* ![Schemat Zadanie 5](schematy/zad5.svg)
* ![Panele Zadanie 5](panele/zad5/board.png)
* [Interaktywny symulator HTML](panele/zad5/interactive.html) • [Checklista okablowania](panele/zad5/wiring_guide.md)

---

## Zadanie 6: Pełny 1-bitowy komparator (od bitów najbardziej znaczących MSB -> LSB)

> *Uzyskaj pełny 1-bitowy komparator z porównaniem liczb od bitów najbardziej znaczących.*

Wyższe bity ($G_{in}$ lub $L_{in}$) mają **bezwzględny priorytet**. Bieżąca para bitów $(A, B)$ decyduje wyłącznie wtedy, gdy wszystkie bity wyższe były równe ($E_{in} = 1$):
$$G_{out} = G_{in} + E_{in} \cdot A\overline{B}, \qquad L_{out} = L_{in} + E_{in} \cdot \overline{A}B, \qquad E_{out} = E_{in} \cdot \overline{A \oplus B}$$

* ![Schemat Zadanie 6](schematy/zad6.svg)
* ![Panele Zadanie 6](panele/zad6/board.png)
* [Interaktywny symulator HTML](panele/zad6/interactive.html) • [Checklista okablowania](panele/zad6/wiring_guide.md)

---

## Zadanie 7: Szeregowy sumator

> *Uzyskaj szeregowy sumator.*

Pełny 1-bitowy sumator z Zadania 3 podłączamy do przerzutnika synchronicznego `D` (Panel `38`), który pamięta przeniesienie $C(t) = Q(t)$ między kolejnymi taktami zegara (dane podawane szeregowo od **LSB do MSB**, przed startem zerowanie przez $\overline{R} = 0$):
$$S = A \oplus B \oplus Q, \qquad D = C_{out} = A \cdot B + (A \oplus B) \cdot Q$$

* ![Schemat Zadanie 7](schematy/zad7.svg)
* ![Panele Zadanie 7](panele/zad7/board.png)
* [Interaktywny symulator HTML](panele/zad7/interactive.html) • [Checklista okablowania](panele/zad7/wiring_guide.md)

---

## Zadanie 8: Szeregowy komparator (od bitów najmniej znaczących LSB -> MSB)

> *Uzyskaj szeregowy komparator z porównaniem liczb od bitów najmniej znaczących.*

Komparator z Zadania 5 sprzężony z dwoma przerzutnikami `D` (`FF1` = $Q_G$, `FF2` = $Q_L$, kodowanie: `00` = EQ, `10` = GT, `01` = LT, wyjście $EQ = \overline{Q_G + Q_L}$ na bramce `NOR2`). Nowa różnica bitów w wyższym takcie nadpisuje dotychczasowy wynik:
$$X = \overline{A \oplus B}, \qquad D_G = A\overline{B} + X \cdot Q_G, \qquad D_L = \overline{A}B + X \cdot Q_L, \qquad EQ = \overline{Q_G + Q_L}$$

* ![Schemat Zadanie 8](schematy/zad8.svg)
* ![Panele Zadanie 8](panele/zad8/board.png)
* [Interaktywny symulator HTML](panele/zad8/interactive.html) • [Checklista okablowania](panele/zad8/wiring_guide.md)

---

## Zadanie 9: Szeregowy komparator (od bitów najbardziej znaczących MSB -> LSB)

> *Uzyskaj szeregowy komparator z porównaniem liczb od bitów najbardziej znaczących.*

Komparator z Zadania 6 ze sprzężeniem zwrotnym przez 2 przerzutniki `D` (`FF1` = $Q_G$, `FF2` = $Q_L$). Pierwsza napotkana różnica (gdy $E = \overline{Q_G + Q_L} = 1$) ustawia odpowiedni przerzutnik i **zatrzaskuje** go do końca porównania (kolejne młodsze bity są ignorowane):
$$E = \overline{Q_G + Q_L}, \qquad D_G = Q_G + E \cdot A\overline{B}, \qquad D_L = Q_L + E \cdot \overline{A}B, \qquad EQ = E$$

* ![Schemat Zadanie 9](schematy/zad9.svg)
* ![Panele Zadanie 9](panele/zad9/board.png)
* [Interaktywny symulator HTML](panele/zad9/interactive.html) • [Checklista okablowania](panele/zad9/wiring_guide.md)

---

## Zadanie 10: Sumator 5-bitowy dla liczb ze znakiem (SM, U1, U2) na bazie sumatora 4-bitowego NKB

> *Bazując na 4-bitowym sumatorze liczb binarnych bez znaku zaprojektuj sumator 5-bitowy dla liczb ze znakiem w zapisie: a) modułowym, b) odwrotnym, c) dopełnieniowym.*

![Schemat blokowy Zadanie 10](schematy/zad10.svg)

### 10a) Zapis modułowy (SM), zakres $[-15, +15]$
* $E_z = A_4 \oplus B_4$ ($E_z = 0$: te same znaki -> dodawanie modułów; $E_z = 1$: przeciwne znaki -> odejmowanie $|A| - |B|$ przez dodanie w U2: $|A| + (|B| \oplus E_z) + E_z$).
* **Sumator I (`47A #1`):** $(C_4, W) = |A| + (|B| \oplus E_z) + E_z$.
* Sygnał korekty znaku przy $|A| < |B|$: $K = E_z \cdot \overline{C_4}$.
* **Sumator II (`47A #2`):** $|S| = (W \oplus K) + 0 + K$ (zamiana wyniku ujemnego U2 z powrotem na moduł).
* Znak i przepełnienie: $S_4 = A_4 \oplus K$, $V = \overline{E_z} \cdot C_4$.
* ![Panele Zadanie 10a SM](panele/zad10a/board.png)
* [Interaktywny symulator HTML (10a SM)](panele/zad10a/interactive.html) • [Checklista okablowania](panele/zad10a/wiring_guide.md)

### 10b) Zapis odwrotny (U1), zakres $[-15, +15]$
* Dodawanie w U1 wymaga dodania przeniesienia z najstarszego bitu znaku ($C_5$) z powrotem na najmłodszy bit (przeniesienie cykliczne *end-around carry*). Aby uniknąć pętli kombinacyjnej w układzie, realizujemy to bezpętlowo w 2 stopniach:
* **Sumator I (`47A #1`):** $(C_{4,1}, W) = A_{3..0} + B_{3..0} + 0$.
* **Blok znaku:** $P = A_4 \oplus B_4$, $S_{4,1} = P \oplus C_{4,1}$, $C_5 = A_4 B_4 + P \cdot C_{4,1}$.
* **Sumator II (`47A #2`):** $(C_{4,2}, S_{3..0}) = W + 0 + C_5$.
* Wynikowy bit znaku i przepełnienie: $S_4 = S_{4,1} \oplus C_{4,2}$, $V = \overline{P} \cdot (A_4 \oplus S_4)$.
* ![Panele Zadanie 10b U1](panele/zad10b/board.png)
* [Interaktywny symulator HTML (10b U1)](panele/zad10b/interactive.html) • [Checklista okablowania](panele/zad10b/wiring_guide.md)

### 10c) Zapis dopełnieniowy (U2), zakres $[-16, +15]$
* Najprostsza i najbardziej naturalna realizacja (wystarcza **jeden** sumator `47A` + 1 pełny sumator 1-bitowy dla bitu znaku):
* **Sumator (`47A`):** $(C_4, S_{3..0}) = A_{3..0} + B_{3..0} + 0$.
* **5. bit znaku:** $S_4 = A_4 \oplus B_4 \oplus C_4$, $C_5 = A_4 B_4 + (A_4 \oplus B_4) C_4$.
* **Przepełnienie (overflow):** $V = C_4 \oplus C_5$.
* ![Panele Zadanie 10c U2](panele/zad10c/board.png)
* [Interaktywny symulator HTML (10c U2)](panele/zad10c/interactive.html) • [Checklista okablowania](panele/zad10c/wiring_guide.md)
"""


def _table_html(headers, rows) -> str:
    ths = "".join(f"<th>{h}</th>" for h in headers)
    trs = []
    for r in rows:
        tds = []
        for cell in r:
            s = str(cell)
            if s.startswith("**") and s.endswith("**"):
                tds.append(f'<td class="val-1">{s[2:-2]}</td>')
            else:
                tds.append(f"<td>{s}</td>")
        trs.append(f"<tr>{''.join(tds)}</tr>")
    return f'<div class="table-container"><table><thead><tr>{ths}</tr></thead><tbody>{"".join(trs)}</tbody></table></div>'


def _panel_card_html(pan_svg: str, folder: str, label: str) -> str:
    return f"""
    <div class="panel-box">{pan_svg}</div>
    <div class="actions">
      <a class="btn-link" href="panele/{folder}/interactive.html">Interaktywny symulator HTML ({label})</a>
      <a class="btn-link sec-btn" href="panele/{folder}/wiring_guide.md">Checklista okablowania (.md)</a>
    </div>"""


def build_html() -> str:
    sch = {i: _read_svg(SCHEMATY_DIR / f"zad{i}.svg") for i in range(1, 11)}
    pan_keys = ["zad1", "zad2", "zad3", "zad4", "zad5", "zad6", "zad7", "zad8", "zad9", "zad10a", "zad10b", "zad10c"]
    pan = {k: _read_svg(PANELE_DIR / k / "board.svg") for k in pan_keys}

    return rf"""<!DOCTYPE html>
<html lang="pl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>TUC Lab 6 - Wybrane układy arytmetyczne</title>
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.8/dist/katex.min.css">
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.8/dist/katex.min.js"></script>
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.8/dist/contrib/auto-render.min.js"
    onload="renderMathInElement(document.body, {{delimiters: [{{left: '$$', right: '$$', display: true}}, {{left: '$', right: '$', display: false}}]}});"></script>
  <style>
    :root {{
      --primary: #1d3557;
      --primary-light: #457b9d;
      --bg: #f8fafc;
      --card: #ffffff;
      --text: #1e293b;
      --border: #e2e8f0;
    }}
    body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; line-height: 1.6; color: var(--text); background: var(--bg); margin: 0; }}
    header {{ background: linear-gradient(135deg, #1d3557 0%, #2a528a 100%); color: #fff; padding: 32px 20px; text-align: center; }}
    header h1 {{ margin: 0 0 8px 0; font-size: 2.05rem; }}
    .container {{ max-width: 1240px; margin: 26px auto; padding: 0 20px; }}
    .card {{ background: var(--card); border-radius: 12px; padding: 26px; margin-bottom: 28px; border: 1px solid var(--border); box-shadow: 0 4px 8px rgba(15,23,42,0.04); }}
    h2 {{ color: var(--primary); border-bottom: 2px solid var(--border); padding-bottom: 10px; margin-top: 0; }}
    h3 {{ color: var(--primary-light); margin-top: 22px; }}
    .prompt-box {{ background: #eff6ff; border-left: 4px solid #2563eb; padding: 14px 18px; border-radius: 0 8px 8px 0; margin: 12px 0 20px 0; color: #1e3a8a; }}
    .note-box {{ background: #fef3c7; border-left: 4px solid #d97706; padding: 12px 16px; border-radius: 0 8px 8px 0; margin: 12px 0; color: #78350f; }}
    .svg-box {{ background: #fff; border: 1px solid var(--border); border-radius: 10px; padding: 12px; margin: 16px 0; overflow-x: auto; }}
    .panel-box {{ background: #151016; border: 1px solid #334155; border-radius: 10px; padding: 12px; margin: 16px 0; overflow-x: auto; text-align: center; }}
    .panel-box svg {{ max-width: 100%; height: auto; }}
    .table-container {{ overflow-x: auto; margin: 14px 0; }}
    table {{ width: 100%; border-collapse: collapse; text-align: center; font-size: 0.91rem; }}
    th, td {{ border: 1px solid var(--border); padding: 8px 10px; }}
    th {{ background: #f1f5f9; color: var(--primary); font-weight: 700; }}
    .val-1 {{ background: #dcfce7; color: #166534; font-weight: 800; }}
    .nav-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 10px; list-style: none; padding: 0; }}
    .nav-grid a {{ display: block; padding: 11px 14px; background: #fff; border: 1px solid var(--border); border-radius: 8px; color: var(--primary); text-decoration: none; font-weight: 600; }}
    .nav-grid a:hover {{ background: #eff6ff; border-color: #3b82f6; }}
    .actions {{ display: flex; flex-wrap: wrap; gap: 10px; margin-top: 10px; }}
    .btn-link {{ display: inline-block; padding: 8px 14px; border-radius: 7px; text-decoration: none; font-weight: 700; font-size: 0.9rem; background: #0284c7; color: #fff; }}
    .btn-link.sec-btn {{ background: #334155; }}
    footer {{ text-align: center; padding: 26px; color: #64748b; border-top: 1px solid var(--border); }}
  </style>
</head>
<body>
<header>
  <h1>Teoria Układów Cyfrowych (TUC) - Ćwiczenie 6</h1>
  <p>Wybrane układy arytmetyczne - kompletne schematy, kody SM/U1/U2/NKB oraz wizualizacje okablowania paneli 35, 36W, 38, 47A, 47B</p>
</header>

<div class="container">
  <div class="card">
    <h2>Spis zadań i nawigacja</h2>
    <ul class="nav-grid">
      <li><a href="#teoria">0. Teoria: kody NKB, SM, U1, U2</a></li>
      <li><a href="#zad1">Zadanie 1: Sumator 4-bitowy (47A)</a></li>
      <li><a href="#zad2">Zadanie 2: Komparator 4-bitowy (47B)</a></li>
      <li><a href="#zad3">Zadanie 3: Pełny 1-bitowy sumator</a></li>
      <li><a href="#zad4">Zadanie 4: Pełny 1-bitowy subtraktor</a></li>
      <li><a href="#zad5">Zadanie 5: Komparator 1-bit LSB -&gt; MSB</a></li>
      <li><a href="#zad6">Zadanie 6: Komparator 1-bit MSB -&gt; LSB</a></li>
      <li><a href="#zad7">Zadanie 7: Szeregowy sumator</a></li>
      <li><a href="#zad8">Zadanie 8: Szeregowy komparator LSB -&gt; MSB</a></li>
      <li><a href="#zad9">Zadanie 9: Szeregowy komparator MSB -&gt; LSB</a></li>
      <li><a href="#zad10">Zadanie 10: Sumator 5-bitowy (SM, U1, U2)</a></li>
    </ul>
  </div>

  <div id="teoria" class="card">
    <h2>0. Zapisy liczb binarnych (NKB, SM, U1, U2)</h2>
    {_table_html(
        ["Kod", "Zasada reprezentacji ujemnych", "Zakres 4-bit", "Zakres 5-bit", "Wartość `1000` (4-bit)"],
        [
            ["d) NKB (bez znaku)", "Wagi $2^{n-1} \\dots 2^0$", "$[0, 15]$", "$[0, 31]$", "**$+8$**"],
            ["a) SM (modułowy)", "MSB to znak (0:+, 1:-), reszta moduł", "$[-7, +7]$", "$[-15, +15]$", "**$-0$**"],
            ["b) U1 (odwrotny)", "Negacja bitowa wszystkich bitów", "$[-7, +7]$", "$[-15, +15]$", "**$-7$**"],
            ["c) U2 (dopełnieniowy)", "U1 + 1 (waga MSB = $-2^{n-1}$)", "$[-8, +7]$", "$[-16, +15]$", "**$-8$**"],
        ]
    )}
  </div>

  <div id="zad1" class="card">
    <h2>Zadanie 1: Badanie 4-bitowego sumatora (Moduł 47A)</h2>
    <div class="prompt-box"><strong>Polecenie:</strong> <em>1. Wykorzystując przygotowane przez siebie dane testowe (pary danych wejściowych i oczekiwanych wyników operacji), określ zasadę działania 4-bitowego sumatora względem wykorzystywanego sposobu przedstawiania liczb binarnych (SM, U1, U2, bez znaku).</em></div>
    <div class="note-box"><strong>Ważne połączenie:</strong> Wejście przeniesienia <code>C0</code> na dole Panelu <code>47A</code> musi być spięte na stałe z <code>0V</code> (GND).</div>
    {_table_html(
        ["Nr", "$A$", "$B$", "Wynik 47A (`C4 | S3..S0`)", "a) SM", "b) U1", "c) U2", "d) NKB"],
        [
            ["1", "`0011`", "`0010`", "`0 | 0101`", "+3+(+2)=+5 OK", "+3+(+2)=+5 OK", "+3+(+2)=+5 OK", "**3+2=5 OK**"],
            ["2", "`0101`", "`0100`", "`0 | 1001`", "nadmiar", "nadmiar", "nadmiar, C4=0", "**5+4=9 OK**"],
            ["3", "`0101`", "`1011`", "`1 | 0000`", "+5+(-3)!=16", "+5+(-4)!=16", "+5+(-5)=0 (z C4)", "**5+11=16 OK**"],
            ["4", "`1011`", "`1010`", "`1 | 0101`", "-3+(-2)!=-5", "nadmiar", "-5+(-6)=-11 OK", "**11+10=21 OK**"],
            ["5", "`1111`", "`1111`", "`1 | 1110`", "nadmiar", "-0+(-0)!=1110", "-1+(-1)=-2 (z C4)", "**15+15=30 OK**"],
        ]
    )}
    <div class="svg-box">{sch[1]}</div>
    <h3>Wizualizacja okablowania: Panele 35 + 47A</h3>
    {_panel_card_html(pan["zad1"], "zad1", "Zadanie 1")}
  </div>

  <div id="zad2" class="card">
    <h2>Zadanie 2: Badanie 4-bitowego komparatora (Moduł 47B)</h2>
    <div class="prompt-box"><strong>Polecenie:</strong> <em>2. Wykorzystując przygotowane przez siebie dane testowe (pary danych wejściowych i oczekiwanych wyników operacji), określ zasadę działania 4-bitowego komparatora względem wykorzystywanego sposobu przedstawiania liczb binarnych (SM, U1, U2, bez znaku).</em></div>
    <div class="note-box"><strong>Ważne połączenie kaskadowe:</strong> Wejścia kaskadowe z prawej góry <code>47B</code> podłączamy jako: <code>A=B -> +5V (1)</code>, <code>A&gt;B -> 0V (0)</code>, <code>A&lt;B -> 0V (0)</code>. Para testowa <code>1000 vs 0111</code> daje wynik <code>A&gt;B = 1</code>, co dowodzi kodu <strong>d) bez znaku (NKB)</strong>.</div>
    <div class="svg-box">{sch[2]}</div>
    <h3>Wizualizacja okablowania: Panele 35 + 47B</h3>
    {_panel_card_html(pan["zad2"], "zad2", "Zadanie 2")}
  </div>

  <div id="zad3" class="card">
    <h2>Zadanie 3: Pełny 1-bitowy sumator (Full Adder)</h2>
    <div class="prompt-box"><strong>Polecenie:</strong> <em>3. Uzyskaj pełny 1-bitowy sumator.</em></div>
    <p>$$P = A \oplus B, \qquad S = P \oplus C_{{in}}, \qquad C_{{out}} = A \cdot B + P \cdot C_{{in}}$$</p>
    <div class="svg-box">{sch[3]}</div>
    <h3>Wizualizacja okablowania: Panele 35 + 36W#1 + 36W#2</h3>
    {_panel_card_html(pan["zad3"], "zad3", "Zadanie 3")}
  </div>

  <div id="zad4" class="card">
    <h2>Zadanie 4: Pełny 1-bitowy subtraktor (Full Subtractor)</h2>
    <div class="prompt-box"><strong>Polecenie:</strong> <em>4. Uzyskaj pełny 1-bitowy subtraktor.</em></div>
    <p>$$P = A \oplus B, \qquad D = P \oplus B_{{in}}, \qquad B_{{out}} = \overline{{A}} \cdot B + \overline{{P}} \cdot B_{{in}}$$</p>
    <div class="svg-box">{sch[4]}</div>
    <h3>Wizualizacja okablowania: Panele 35 + 36W#1 + 36W#2</h3>
    {_panel_card_html(pan["zad4"], "zad4", "Zadanie 4")}
  </div>

  <div id="zad5" class="card">
    <h2>Zadanie 5: Pełny 1-bitowy komparator (od LSB do MSB)</h2>
    <div class="prompt-box"><strong>Polecenie:</strong> <em>5. Uzyskaj pełny 1-bitowy komparator z porównaniem liczb od bitów najmniej znaczących.</em></div>
    <p>$$X = \overline{{A \oplus B}}, \qquad G_{{out}} = A\overline{{B}} + X \cdot G_{{in}}, \qquad L_{{out}} = \overline{{A}}B + X \cdot L_{{in}}, \qquad E_{{out}} = X \cdot E_{{in}}$$</p>
    <div class="svg-box">{sch[5]}</div>
    <h3>Wizualizacja okablowania: Panele 35 + 36W#1 + 36W#2 + 36W#3</h3>
    {_panel_card_html(pan["zad5"], "zad5", "Zadanie 5")}
  </div>

  <div id="zad6" class="card">
    <h2>Zadanie 6: Pełny 1-bitowy komparator (od MSB do LSB)</h2>
    <div class="prompt-box"><strong>Polecenie:</strong> <em>6. Uzyskaj pełny 1-bitowy komparator z porównaniem liczb od bitów najbardziej znaczących.</em></div>
    <p>$$G_{{out}} = G_{{in}} + E_{{in}} \cdot A\overline{{B}}, \qquad L_{{out}} = L_{{in}} + E_{{in}} \cdot \overline{{A}}B, \qquad E_{{out}} = E_{{in}} \cdot \overline{{A \oplus B}}$$</p>
    <div class="svg-box">{sch[6]}</div>
    <h3>Wizualizacja okablowania: Panele 35 + 36W#1 + 36W#2</h3>
    {_panel_card_html(pan["zad6"], "zad6", "Zadanie 6")}
  </div>

  <div id="zad7" class="card">
    <h2>Zadanie 7: Szeregowy sumator</h2>
    <div class="prompt-box"><strong>Polecenie:</strong> <em>7. Uzyskaj szeregowy sumator.</em></div>
    <p>Sumator 1-bitowy z przerzutnikiem D (<code>38 #1 FF1</code>) zapamiętującym przeniesienie $C = Q$: $$S = A \oplus B \oplus Q, \qquad D = C_{{out}} = A \cdot B + (A \oplus B) \cdot Q$$</p>
    <div class="svg-box">{sch[7]}</div>
    <h3>Wizualizacja okablowania: Panele 35 + 38#1 + 36W#1 + 36W#2</h3>
    {_panel_card_html(pan["zad7"], "zad7", "Zadanie 7")}
  </div>

  <div id="zad8" class="card">
    <h2>Zadanie 8: Szeregowy komparator (od LSB do MSB)</h2>
    <div class="prompt-box"><strong>Polecenie:</strong> <em>8. Uzyskaj szeregowy komparator z porównaniem liczb od bitów najmniej znaczących.</em></div>
    <p>Automat Moore'a na dwóch przerzutnikach D ($Q_G, Q_L$): $$X = \overline{{A \oplus B}}, \quad D_G = A\overline{{B}} + X \cdot Q_G, \quad D_L = \overline{{A}}B + X \cdot Q_L, \quad EQ = \overline{{Q_G + Q_L}}$$</p>
    <div class="svg-box">{sch[8]}</div>
    <h3>Wizualizacja okablowania: Panele 35 + 38#1 + 36W#1 + 36W#2</h3>
    {_panel_card_html(pan["zad8"], "zad8", "Zadanie 8")}
  </div>

  <div id="zad9" class="card">
    <h2>Zadanie 9: Szeregowy komparator (od MSB do LSB)</h2>
    <div class="prompt-box"><strong>Polecenie:</strong> <em>9. Uzyskaj szeregowy komparator z porównaniem liczb od bitów najbardziej znaczących.</em></div>
    <p>Automat Moore'a z zatrzaskiem pierwszej różnicy bitów: $$E = \overline{{Q_G + Q_L}}, \quad D_G = Q_G + E \cdot A\overline{{B}}, \quad D_L = Q_L + E \cdot \overline{{A}}B, \quad EQ = E$$</p>
    <div class="svg-box">{sch[9]}</div>
    <h3>Wizualizacja okablowania: Panele 35 + 38#1 + 36W#1 + 36W#2</h3>
    {_panel_card_html(pan["zad9"], "zad9", "Zadanie 9")}
  </div>

  <div id="zad10" class="card">
    <h2>Zadanie 10: Sumator 5-bitowy dla liczb ze znakiem (SM, U1, U2)</h2>
    <div class="prompt-box"><strong>Polecenie:</strong> <em>10. Bazując na 4-bitowym sumatorze liczb binarnych bez znaku zaprojektuj sumator 5-bitowy dla liczb ze znakiem w zapisie: a) modułowym, b) odwrotnym, c) dopełnieniowym.</em></div>
    <div class="svg-box">{sch[10]}</div>

    <h3>Wariant 10a: Zapis modułowy (SM), zakres [-15, +15]</h3>
    <p>$E_z = A_4 \oplus B_4$, Sumator I: $(C_4, W) = |A| + (|B| \oplus E_z) + E_z$, $K = E_z \cdot \overline{{C_4}}$, Sumator II: $|S| = (W \oplus K) + K$, $S_4 = A_4 \oplus K$, $V = \overline{{E_z}} \cdot C_4$.</p>
    {_panel_card_html(pan["zad10a"], "zad10a", "10a SM")}

    <h3>Wariant 10b: Zapis odwrotny (U1), zakres [-15, +15]</h3>
    <p>Sumator I: $(C_{{4,1}}, W) = A_{{3..0}} + B_{{3..0}}$, blok znaku: $P = A_4 \oplus B_4$, $S_{{4,1}} = P \oplus C_{{4,1}}$, $C_5 = A_4 B_4 + P C_{{4,1}}$, Sumator II: $(C_{{4,2}}, S_{{3..0}}) = W + C_5$ (przeniesienie cykliczne), $S_4 = S_{{4,1}} \oplus C_{{4,2}}$, $V = \overline{{P}} \cdot (A_4 \oplus S_4)$.</p>
    {_panel_card_html(pan["zad10b"], "zad10b", "10b U1")}

    <h3>Wariant 10c: Zapis dopełnieniowy (U2), zakres [-16, +15]</h3>
    <p>Sumator I (<code>47A</code>): $(C_4, S_{{3..0}}) = A_{{3..0}} + B_{{3..0}}$, pełny sumator 5. bitu: $S_4 = A_4 \oplus B_4 \oplus C_4$, $C_5 = A_4 B_4 + (A_4 \oplus B_4) C_4$, przepełnienie $V = C_4 \oplus C_5$.</p>
    {_panel_card_html(pan["zad10c"], "zad10c", "10c U2")}
  </div>
</div>

<footer>
  <p>Teoria Układów Cyfrowych (TUC) &#8226; Ćwiczenie 6: Wybrane układy arytmetyczne</p>
</footer>
</body>
</html>
"""


def main() -> None:
    build_svgs()
    md_path = LAB6_DIR / "Rozwiazania_Cwiczenie_6.md"
    html_path = LAB6_DIR / "Rozwiazania_Cwiczenie_6.html"
    md_text = build_markdown()
    html_text = build_html()
    assert "\u2014" not in md_text, "Znaleziono em dash w Markdown"
    assert "\u2014" not in html_text, "Znaleziono em dash w HTML"
    md_path.write_text(md_text, encoding="utf-8")
    html_path.write_text(html_text, encoding="utf-8")
    print(f"Zapisano: {md_path.relative_to(ROOT)} oraz {html_path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
