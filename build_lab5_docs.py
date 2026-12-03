#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generator kompletnych materiałów do Ćwiczenia 5:
Synchroniczne automaty sekwencyjne
Przedmiot: Teoria Układów Cyfrowych (TUC)

Tworzy:
 - lab5/schematy/zad1.svg .. zad7.svg (grafy stanów + przebiegi czasowe)
 - lab5/Rozwiazania_Cwiczenie_5.md
 - lab5/Rozwiazania_Cwiczenie_5.html (z KaTeX, osadzonymi SVG i panelami tuc_panel_studio)
Oraz synchronizuje całość do katalogu artefaktów.
"""

import os
import re
import shutil
import subprocess
from html import escape
from pathlib import Path

ROOT = Path("/home/mido/Documents/tuc_lab")
LAB5_DIR = ROOT / "lab5"
SCHEMATY_DIR = LAB5_DIR / "schematy"
PANELE_DIR = LAB5_DIR / "panele"
BRAIN_DIR = Path("/home/mido/.gemini/antigravity/brain/d6f53861-4554-4ef1-966d-9a083cd8382e")


def _wave_path(levels, x0, step_w, y_high, y_low):
    """Generuje ścieżkę SVG schodkowego przebiegu czasowego z poziomów 0/1."""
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


def _clk_wave(n_cycles, x0, step_w, y_high, y_low, rising=True):
    """Generuje zegar prostokątny o zadanej liczbie taktów (1 takt = step_w)."""
    pts = [f"M {x0},{y_low if rising else y_high}"]
    for i in range(n_cycles):
        xs = x0 + i * step_w
        xm = xs + step_w * 0.5
        xe = xs + step_w
        if rising:
            pts.append(f"L {xs},{y_high} L {xm},{y_high} L {xm},{y_low} L {xe},{y_low}")
        else:
            pts.append(f"L {xs},{y_low} L {xm},{y_low} L {xm},{y_high} L {xe},{y_high}")
    return " ".join(pts)


def _svg_header(title: str, subtitle: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1160 520" width="100%" style="background:#ffffff; font-family: 'Segoe UI', Arial, sans-serif;">
<defs>
  <marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
    <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#334155"/>
  </marker>
  <style>
    .t-main {{ font-size: 15px; font-weight: 800; fill: #1d3557; }}
    .t-sub {{ font-size: 11.5px; fill: #475569; }}
    .sec {{ font-size: 12.5px; font-weight: 800; fill: #1d3557; }}
    .node {{ fill: #f8fafc; stroke: #1d3557; stroke-width: 2; }}
    .node-hit {{ fill: #dcfce7; stroke: #15803d; stroke-width: 2.2; }}
    .nt {{ font-size: 11.5px; font-weight: 800; fill: #0f172a; text-anchor: middle; }}
    .ns {{ font-size: 10px; fill: #0369a1; font-weight: 700; text-anchor: middle; }}
    .arc {{ fill: none; stroke: #334155; stroke-width: 1.7; marker-end: url(#arr); }}
    .albl {{ font-size: 10.5px; font-weight: 700; fill: #0f172a; }}
    .albl-hit {{ font-size: 10.5px; font-weight: 800; fill: #b91c1c; }}
    .grid {{ stroke: #cbd5e1; stroke-width: 1; stroke-dasharray: 3,3; }}
    .wlbl {{ font-size: 11.5px; font-weight: 700; fill: #1e293b; text-anchor: end; }}
    .clk {{ fill: none; stroke: #2563eb; stroke-width: 2; }}
    .win {{ fill: none; stroke: #0d9488; stroke-width: 2.1; }}
    .wst {{ fill: none; stroke: #7c3aed; stroke-width: 1.9; }}
    .wout {{ fill: none; stroke: #dc2626; stroke-width: 2.4; }}
    .wtxt {{ font-size: 10px; fill: #334155; font-weight: 700; text-anchor: middle; }}
  </style>
</defs>
<rect x="0" y="0" width="1160" height="520" fill="#ffffff"/>
<text x="20" y="28" class="t-main">{escape(title)}</text>
<text x="20" y="46" class="t-sub">{escape(subtitle)}</text>
<line x1="20" y1="56" x2="1140" y2="56" stroke="#e2e8f0" stroke-width="1.2"/>
"""


def _timing_block(x0: float, y0: float, step_w: float, labels_top, signals, clk_rising=True) -> str:
    """Rysuje czytelny wykres czasowy z podziałką taktów T1..Tn."""
    n = len(signals[0]["vals"])
    parts = []
    # Linie siatki pionowej + numery taktów
    h_total = 35 + len(signals) * 44
    for i in range(n + 1):
        xx = x0 + i * step_w
        parts.append(f'<line x1="{xx}" y1="{y0+18}" x2="{xx}" y2="{y0+h_total}" class="grid"/>')
    for i in range(n):
        cx = x0 + (i + 0.5) * step_w
        lbl = labels_top[i] if i < len(labels_top) else f"T{i+1}"
        parts.append(f'<text x="{cx}" y="{y0+13}" class="wtxt">{escape(lbl)}</text>')

    for idx, sig in enumerate(signals):
        yt = y0 + 30 + idx * 44
        yh, yl = yt, yt + 22
        parts.append(f'<text x="{x0-10}" y="{yt+15}" class="wlbl">{escape(sig["name"])}</text>')
        parts.append(f'<line x1="{x0}" y1="{yl}" x2="{x0+n*step_w}" y2="{yl}" stroke="#e2e8f0" stroke-width="0.9"/>')
        if sig.get("is_clk"):
            d = _clk_wave(n, x0, step_w, yh, yl, rising=clk_rising)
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


def make_zad1_svg() -> str:
    hdr = _svg_header(
        "Zadanie 1: Wykrywacz nieparzystej liczby jedynek w słowach 2-bitowych (Mealy)",
        "Stany: S0(00)=oczekiwanie 1. bitu, S1(10)=1. bit był 0, S2(11)=1. bit był 1 | D1=!Q1, D2=X, Y=Q1*(Q2 XOR X)",
    )
    graph = """
<text x="20" y="80" class="sec">1. Graf przejść automatu Mealy'ego (wejście X / wyjście Y):</text>
<rect x="20" y="92" width="440" height="404" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>
<circle cx="240" cy="165" r="34" class="node"/>
<text x="240" y="162" class="nt">S0 (00)</text>
<text x="240" y="177" class="ns">1. bit słowa</text>

<circle cx="120" cy="345" r="34" class="node"/>
<text x="120" y="342" class="nt">S1 (10)</text>
<text x="120" y="357" class="ns">1. bit = 0</text>

<circle cx="360" cy="345" r="34" class="node"/>
<text x="360" y="342" class="nt">S2 (11)</text>
<text x="360" y="357" class="ns">1. bit = 1</text>

<!-- S0 -> S1 dla X=0/0 -->
<path d="M 215,190 Q 150,245 130,311" class="arc"/>
<text x="132" y="246" class="albl">0 / 0</text>
<!-- S1 -> S0 dla X=0/0 oraz X=1/1 -->
<path d="M 148,325 Q 202,272 226,198" class="arc"/>
<text x="198" y="268" class="albl-hit">1 / 1 (nieparz.)</text>
<text x="198" y="282" class="albl">0 / 0</text>

<!-- S0 -> S2 dla X=1/0 -->
<path d="M 265,190 Q 330,245 350,311" class="arc"/>
<text x="316" y="246" class="albl">1 / 0</text>
<!-- S2 -> S0 dla X=0/1 oraz X=1/0 -->
<path d="M 332,325 Q 278,272 254,198" class="arc"/>
<text x="275" y="268" class="albl-hit">0 / 1 (nieparz.)</text>
<text x="275" y="282" class="albl">1 / 0</text>

<text x="240" y="438" text-anchor="middle" class="t-sub">Wyjście Y pojawia się w takcie 2. bitu (słowa 01 oraz 10),</text>
<text x="240" y="454" text-anchor="middle" class="t-sub">czas trwania Y = 1 nie przekracza 1 okresu zegara CLK.</text>
<text x="240" y="476" text-anchor="middle" class="albl">D1 = !Q1,  D2 = X,  Y = Q1 * (Q2 XOR X)</text>
"""
    timing = _timing_block(
        560, 102, 70,
        ["Sł.00(b0)", "Sł.00(b1)", "Sł.01(b0)", "Sł.01(b1)", "Sł.10(b0)", "Sł.10(b1)", "Sł.11(b0)", "Sł.11(b1)"],
        [
            {"name": "CLK (↑)", "is_clk": True, "vals": [0]*8},
            {"name": "Wejście X", "vals": [0, 0, 0, 1, 1, 0, 1, 1], "cls": "win", "annots": ["0","0","0","1","1","0","1","1"]},
            {"name": "Stan Q1", "vals": [0, 1, 0, 1, 0, 1, 0, 1], "cls": "wst"},
            {"name": "Stan Q2", "vals": [0, 0, 0, 0, 1, 1, 0, 1], "cls": "wst"},
            {"name": "Wyjście Y", "vals": [0, 0, 0, 1, 0, 1, 0, 0], "cls": "wout", "annots": ["","0","","1!","","1!","","0"]},
        ],
        clk_rising=True,
    )
    right = f"""
<text x="480" y="80" class="sec">2. Przebiegi czasowe dla słów: 00, 01, 10, 11 (wyzwalanie zboczem narastającym CLK):</text>
<rect x="480" y="92" width="660" height="404" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>
{timing}
<text x="810" y="390" text-anchor="middle" class="albl">Realizacja JK:  J1 = 1, K1 = 1  |  J2 = X, K2 = !X</text>
<text x="810" y="410" text-anchor="middle" class="t-sub">Po zboczu narastającym CLK po 1. bicie Q1=1 odblokowuje bramkę AND wyjścia Y.</text>
<text x="810" y="428" text-anchor="middle" class="t-sub">Na końcu 2. bitu kolejne zbocze zeruje Q1=0 i Y natychmiast opada do 0.</text>
"""
    return hdr + graph + right + "</svg>"


def make_zad2_svg() -> str:
    hdr = _svg_header(
        "Zadanie 2: Wykrywacz liczby nieparzystej (słowo 2-bitowe, 1. bit MSB) — Automat Mealy'ego",
        "Liczba (b1 b0)2 jest nieparzysta &lt;=&gt; 2. bit b0 = 1 | Tylko 1 przerzutnik: D1 = !Q1 (lub J1=K1=1), Y = Q1 * X",
    )
    graph = """
<text x="20" y="80" class="sec">1. Graf przejść 2-stanowego automatu Mealy'ego:</text>
<rect x="20" y="92" width="440" height="404" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>
<circle cx="145" cy="240" r="38" class="node"/>
<text x="145" y="237" class="nt">S0 (Q=0)</text>
<text x="145" y="253" class="ns">Oczekuje MSB</text>

<circle cx="335" cy="240" r="38" class="node"/>
<text x="335" y="237" class="nt">S1 (Q=1)</text>
<text x="335" y="253" class="ns">Oczekuje LSB</text>

<path d="M 178,215 Q 240,165 302,215" class="arc"/>
<text x="240" y="182" text-anchor="middle" class="albl">0 / 0,  1 / 0 (1. bit MSB ignorowany)</text>

<path d="M 302,265 Q 240,315 178,265" class="arc"/>
<text x="240" y="308" text-anchor="middle" class="albl">0 / 0 (parzysta)</text>
<text x="240" y="325" text-anchor="middle" class="albl-hit">1 / 1 (NIEPARZYSTA)</text>

<text x="240" y="395" text-anchor="middle" class="albl">D = !Q  (albo  J = 1, K = 1)</text>
<text x="240" y="418" text-anchor="middle" class="albl">Y = Q * X</text>
<text x="240" y="446" text-anchor="middle" class="t-sub">Najmniejszy układ: 1 przerzutnik D/JK + 1 bramka AND2.</text>
"""
    timing = _timing_block(
        560, 102, 70,
        ["10(MSB)", "10(LSB)", "01(MSB)", "01(LSB)", "11(MSB)", "11(LSB)", "00(MSB)", "00(LSB)"],
        [
            {"name": "CLK (↑)", "is_clk": True, "vals": [0]*8},
            {"name": "Wejście X", "vals": [1, 0, 0, 1, 1, 1, 0, 0], "cls": "win", "annots": ["1","0","0","1","1","1","0","0"]},
            {"name": "Stan Q1", "vals": [0, 1, 0, 1, 0, 1, 0, 1], "cls": "wst"},
            {"name": "Wyjście Y", "vals": [0, 0, 0, 1, 0, 1, 0, 0], "cls": "wout", "annots": ["","0","","1!","","1!","","0"]},
        ],
        clk_rising=True,
    )
    right = f"""
<text x="480" y="80" class="sec">2. Przebiegi czasowe dla słów: 10 (2), 01 (1), 11 (3), 00 (0):</text>
<rect x="480" y="92" width="660" height="404" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>
{timing}
<text x="810" y="365" text-anchor="middle" class="t-sub">O nieparzystości decyduje wyłącznie młodszy bit LSB (drugi w kolejności podawania).</text>
<text x="810" y="385" text-anchor="middle" class="t-sub">Przerzutnik D pełni rolę licznika modulo-2 wskazującego parzysty/nieparzysty takt.</text>
"""
    return hdr + graph + right + "</svg>"


def make_zad3_svg() -> str:
    hdr = _svg_header(
        "Zadanie 3: Wykrywacz liczby nieparzystej (słowo 2-bitowe, 1. bit LSB) — Automat Moore'a",
        "Liczba (b1 b0)2 jest nieparzysta &lt;=&gt; 1. bit b0 = 1 | Wyjście Y=1 trwa cały 1 takt podczas podawania 2. bitu",
    )
    graph = """
<text x="20" y="80" class="sec">1. Graf przejść 3-stanowego automatu Moore'a (stan / Y):</text>
<rect x="20" y="92" width="440" height="404" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>
<circle cx="240" cy="165" r="36" class="node"/>
<text x="240" y="162" class="nt">S0 (00)</text>
<text x="240" y="177" class="ns">Y = 0</text>

<circle cx="120" cy="345" r="36" class="node"/>
<text x="120" y="342" class="nt">S1 (10)</text>
<text x="120" y="357" class="ns">LSB=0 / Y=0</text>

<circle cx="360" cy="345" r="36" class="node-hit"/>
<text x="360" y="342" class="nt">S2 (11)</text>
<text x="360" y="357" class="ns">LSB=1 / Y=1</text>

<path d="M 212,188 Q 145,245 128,309" class="arc"/>
<text x="138" y="246" class="albl">X = 0</text>
<path d="M 150,322 Q 204,270 226,198" class="arc"/>
<text x="195" y="275" class="albl">X = 0, 1</text>

<path d="M 268,188 Q 335,245 352,309" class="arc"/>
<text x="328" y="246" class="albl-hit">X = 1 (zapamiętaj)</text>
<path d="M 330,322 Q 276,270 254,198" class="arc"/>
<text x="275" y="275" class="albl">X = 0, 1</text>

<text x="240" y="432" text-anchor="middle" class="albl">D1 = !Q1,  D2 = X  (lub bez d: !Q1 * X)</text>
<text x="240" y="454" text-anchor="middle" class="albl">Y = Q1 * Q2  (wyłącznie od stanu -&gt; model Moore'a)</text>
"""
    timing = _timing_block(
        560, 102, 70,
        ["Sł.1(b0)", "Sł.1(b1)", "Sł.2(b0)", "Sł.2(b1)", "Sł.3(b0)", "Sł.3(b1)", "Sł.0(b0)", "Sł.0(b1)"],
        [
            {"name": "CLK (↑)", "is_clk": True, "vals": [0]*8},
            {"name": "Wejście X", "vals": [1, 0, 0, 1, 1, 1, 0, 0], "cls": "win", "annots": ["1","0","0","1","1","1","0","0"]},
            {"name": "Stan Q1", "vals": [0, 1, 0, 1, 0, 1, 0, 1], "cls": "wst"},
            {"name": "Stan Q2", "vals": [0, 1, 0, 0, 1, 1, 1, 0], "cls": "wst"},
            {"name": "Wyjście Y", "vals": [0, 1, 0, 0, 0, 1, 0, 0], "cls": "wout", "annots": ["","1!","","0","","1!","","0"]},
        ],
        clk_rising=True,
    )
    right = f"""
<text x="480" y="80" class="sec">2. Przebiegi czasowe (kolejność bitów od LSB: 1=[1,0], 2=[0,1], 3=[1,1], 0=[0,0]):</text>
<rect x="480" y="92" width="660" height="404" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>
{timing}
<text x="810" y="395" text-anchor="middle" class="t-sub">Po zboczu kończącym 1. bit (LSB=1) układ przechodzi do stanu S2(11),</text>
<text x="810" y="413" text-anchor="middle" class="t-sub">w którym wyjście Y=1 świeci stabilnie przez dokładnie cały jeden takt 2. bitu.</text>
"""
    return hdr + graph + right + "</svg>"


def _divider_svg(zad_nr: int, duty_str: str, eq_y: str, p1_vals, y_annots) -> str:
    hdr = _svg_header(
        f"Zadanie {zad_nr}: Programowany dzielnik częstotliwości (÷2 dla P=0, ÷4 dla P=1, wypełnienie {duty_str})",
        f"Wspólny licznik mod-4 JK-MS: J0=K0=1, J1=K1=Q0 (wyzwalanie C↓) | Dekoder wyjścia: {eq_y}",
    )
    p0_vals = [0, 1, 0, 1, 0, 1, 0, 1]
    graph = f"""
<text x="20" y="80" class="sec">1. Graf przejść wspólnego licznika mod-4 (Q1 Q0):</text>
<rect x="20" y="92" width="440" height="404" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>
<circle cx="155" cy="175" r="34" class="node"/>
<text x="155" y="172" class="nt">00 (0)</text>
<text x="155" y="187" class="ns">start</text>

<circle cx="325" cy="175" r="34" class="node"/>
<text x="325" y="172" class="nt">01 (1)</text>
<text x="325" y="187" class="ns">Q0=1</text>

<circle cx="325" cy="325" r="34" class="node"/>
<text x="325" y="322" class="nt">10 (2)</text>
<text x="325" y="337" class="ns">Q1=1</text>

<circle cx="155" cy="325" r="34" class="node-hit"/>
<text x="155" y="322" class="nt">11 (3)</text>
<text x="155" y="337" class="ns">Q1=Q0=1</text>

<path d="M 189,175 L 291,175" class="arc"/>
<path d="M 325,209 L 325,291" class="arc"/>
<path d="M 291,325 L 189,325" class="arc"/>
<path d="M 155,291 L 155,209" class="arc"/>

<text x="240" y="250" text-anchor="middle" class="albl">Licznik zlicza co C↓</text>
<text x="240" y="268" text-anchor="middle" class="t-sub">J0 = K0 = 1</text>
<text x="240" y="284" text-anchor="middle" class="t-sub">J1 = K1 = Q0</text>
<text x="240" y="408" text-anchor="middle" class="albl">Dla P=0: Y = Q0 (okres 2 takty: 0, 1)</text>
<text x="240" y="428" text-anchor="middle" class="albl-hit">Dla P=1: {escape(eq_y)}</text>
<text x="240" y="452" text-anchor="middle" class="t-sub">Wypełnienie w zadaniu: {escape(duty_str)}</text>
"""
    timing = _timing_block(
        560, 102, 70,
        ["T1", "T2", "T3", "T4", "T5", "T6", "T7", "T8"],
        [
            {"name": "CLK (↓)", "is_clk": True, "vals": [0]*8},
            {"name": "Stan Q0", "vals": [1, 0, 1, 0, 1, 0, 1, 0], "cls": "wst"},
            {"name": "Stan Q1", "vals": [0, 1, 1, 0, 0, 1, 1, 0], "cls": "wst"},
            {"name": "Y (P=0 ÷2)", "vals": p0_vals, "cls": "win", "annots": ["1","0","1","0","1","0","1","0"]},
            {"name": "Y (P=1 ÷4)", "vals": p1_vals, "cls": "wout", "annots": y_annots},
        ],
        clk_rising=False,
    )
    right = f"""
<text x="480" y="80" class="sec">2. Przebiegi wyjść Y przy dzieleniu przez 2 (P=0) oraz przez 4 (P=1):</text>
<rect x="480" y="92" width="660" height="404" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>
{timing}
<text x="810" y="395" text-anchor="middle" class="t-sub">Dla P=0 sygnał powtarza się co 2 okresy CLK (częstotliwość f/2).</text>
<text x="810" y="415" text-anchor="middle" class="t-sub">Dla P=1 sygnał powtarza się co 4 okresy CLK (częstotliwość f/4) o wymaganym wypełnieniu.</text>
"""
    return hdr + graph + right + "</svg>"


def make_zad7_svg() -> str:
    hdr = _svg_header(
        "Zadanie 7: Układ mnożenia przez 2 dla N-bitowej liczby szeregowej (od LSB) — Automat Moore'a",
        "Mnożenie przez 2 = przesunięcie bitowe w lewo (wstawienie zera na pozycji LSB) | D1 = X, Y = Q1 (0 bramek!)",
    )
    graph = """
<text x="20" y="80" class="sec">1. Graf przejść 2-stanowego opóźniacza o 1 takt:</text>
<rect x="20" y="92" width="440" height="404" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>
<circle cx="145" cy="240" r="38" class="node"/>
<text x="145" y="237" class="nt">S0 (Q=0)</text>
<text x="145" y="253" class="ns">Wyjście Y = 0</text>

<circle cx="335" cy="240" r="38" class="node-hit"/>
<text x="335" y="237" class="nt">S1 (Q=1)</text>
<text x="335" y="253" class="ns">Wyjście Y = 1</text>

<path d="M 122,208 C 90,145 190,145 162,205" class="arc"/>
<text x="142" y="150" text-anchor="middle" class="albl">X = 0</text>

<path d="M 318,205 C 290,145 390,145 358,208" class="arc"/>
<text x="338" y="150" text-anchor="middle" class="albl">X = 1</text>

<path d="M 180,224 Q 240,192 300,224" class="arc"/>
<text x="240" y="200" text-anchor="middle" class="albl">X = 1</text>

<path d="M 300,256 Q 240,288 180,256" class="arc"/>
<text x="240" y="285" text-anchor="middle" class="albl">X = 0</text>

<text x="240" y="368" text-anchor="middle" class="albl">D = X,   Y = Q   (lub  JK: J = X, K = !X, Y = Q)</text>
<text x="240" y="394" text-anchor="middle" class="t-sub">Przed nową liczbą zerujemy Q=0 sygnałem RST.</text>
<text x="240" y="414" text-anchor="middle" class="t-sub">Przykład: wejście 5 = (101)2 podane jako 1, 0, 1, 0</text>
<text x="240" y="432" text-anchor="middle" class="t-sub">daje na wyjściu Y bity 0, 1, 0, 1 = (1010)2 = 10.</text>
"""
    timing = _timing_block(
        560, 102, 70,
        ["T1(b0=1)", "T2(b1=0)", "T3(b2=1)", "T4(dop.0)", "T5(b0=1)", "T6(b1=1)", "T7(b2=0)", "T8(b3=1)"],
        [
            {"name": "CLK (↑)", "is_clk": True, "vals": [0]*8},
            {"name": "Wejście X", "vals": [1, 0, 1, 0, 1, 1, 0, 1], "cls": "win", "annots": ["1","0","1","0","1","1","0","1"]},
            {"name": "Wyj. Y=Q", "vals": [0, 1, 0, 1, 0, 1, 1, 0], "cls": "wout", "annots": ["0(LSB)","1","0","1(MSB)","0(LSB)","1","1","0"]},
        ],
        clk_rising=True,
    )
    right = f"""
<text x="480" y="80" class="sec">2. Przebiegi czasowe: 5=(101)2 -&gt; 10=(1010)2 oraz start 11=(1011)2 -&gt; 22=(10110)2:</text>
<rect x="480" y="92" width="660" height="404" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>
{timing}
<text x="810" y="365" text-anchor="middle" class="t-sub">Przesunięcie bitowe w prawo w czasie (od LSB do MSB) odpowiada dopisaniu zera na LSB:</text>
<text x="810" y="385" text-anchor="middle" class="albl">2 * (b_(N-1) ... b_1 b_0)_2 = (b_(N-1) ... b_1 b_0 0)_2</text>
"""
    return hdr + graph + right + "</svg>"


def test_svg(path: Path) -> None:
    tmp = path.with_suffix(".png")
    res = subprocess.run(["rsvg-convert", "-o", str(tmp), str(path)], capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"Błąd konwersji SVG {path}: {res.stderr}")
    if tmp.exists():
        tmp.unlink()


def build_svgs() -> None:
    SCHEMATY_DIR.mkdir(parents=True, exist_ok=True)
    svgs = {
        "zad1.svg": make_zad1_svg(),
        "zad2.svg": make_zad2_svg(),
        "zad3.svg": make_zad3_svg(),
        "zad4.svg": _divider_svg(4, "1/2 (50%)", "Y = !P*Q0 + P*Q1", [0, 1, 1, 0, 0, 1, 1, 0], ["0","1","1","0","0","1","1","0"]),
        "zad5.svg": _divider_svg(5, "najmniejsze (1/2 lub 1/4)", "Y = Q0*(!P + Q1)", [0, 0, 1, 0, 0, 0, 1, 0], ["0","0","1!","0","0","0","1!","0"]),
        "zad6.svg": _divider_svg(6, "największe (1/2 lub 3/4)", "Y = Q0 + P*Q1", [1, 1, 1, 0, 1, 1, 1, 0], ["1","1","1","0!","1","1","1","0!"]),
        "zad7.svg": make_zad7_svg(),
    }
    for name, content in svgs.items():
        p = SCHEMATY_DIR / name
        p.write_text(content, encoding="utf-8")
        test_svg(p)
        print(f"OK SVG: {p.relative_to(ROOT)}")


def _read_svg(path: Path) -> str:
    txt = path.read_text(encoding="utf-8")
    # Usuń deklarację <?xml ...?> jeśli istnieje i zostaw czyste <svg...>
    txt = re.sub(r"<\?xml[^>]*\?>\s*", "", txt)
    return txt


def build_markdown() -> str:
    return r"""# TUC Lab 5 — Synchroniczne automaty sekwencyjne
## Kompletne opracowanie: grafy przejść, tablice wzbudzeń dla przerzutników D i JK, siatki Karnaugha oraz zweryfikowane schematy na panelach laboratoryjnych

> **Przedmiot:** Teoria Układów Cyfrowych (TUC)  
> **Ćwiczenie 5:** Synchroniczne automaty sekwencyjne  
> **Dostępne elementy na stanowisku:**
> * **Panel 35:** Zadajniki stanów logicznych ($X, P, CLK, \overline{RST}$)
> * **Panel 36W / 36B / 36D:** Bramki logiczne (`AND`, `OR`, `XOR`, `NAND`, `NOR`, `NOT`)
> * **Panel 37:** Przerzutniki synchroniczne **JK-MS** (wyzwalane zboczem opadającym $C\downarrow$ oraz asynchronicznym $\overline{S}, \overline{R}$)
> * **Panel 38:** Przerzutniki synchroniczne typu **D** (wyzwalane zboczem narastającym $C\uparrow$ oraz asynchronicznym $\overline{S}, \overline{R}$)

---

## Polecenia z instrukcji laboratoryjnej (dosłowne źródło)

1. *Zaprojektuj układ synchroniczny wykrywający nieparzystą liczbę jedynek logicznych w 2-bitowych słowach podawanych na szeregowe wejście X. Wykrycie powinno być sygnalizowane poprzez ustawienie wyjścia na czas nie dłuższy niż jeden takt zegara.*
2. *Zaprojektuj układ synchroniczny wykrywający, że liczba binarna, tworzona przez 2-bitowe słowo podawane na szeregowe wejście X, jest liczbą nieparzystą. Pierwszy bit słowa jest bardziej znaczący. Wykrycie powinno być sygnalizowane poprzez ustawienie wyjścia na czas nie dłuższy niż jeden takt zegara.*
3. *Zaprojektuj układ synchroniczny wykrywający, że liczba binarna, tworzona przez 2-bitowe słowo podawane na szeregowe wejście X, jest liczbą nieparzystą. Pierwszy bit słowa jest mniej znaczący. Wykrycie powinno być sygnalizowane poprzez ustawienie wyjścia na czas nie dłuższy niż jeden takt zegara.*
4. *Zaprojektuj synchroniczny programowany dzielnik częstotliwości o wypełnieniu sygnału ½. Dla wartości sygnału programującego 0 powinno następować dzielenie przez 2, a dla wartości 1 dzielenie przez 4.*
5. *Zaprojektuj synchroniczny programowany dzielnik częstotliwości o najmniejszym możliwym wypełnieniu sygnału. Dla wartości sygnału programującego 0 powinno następować dzielenie przez 2, a dla wartości 1 dzielenie przez 4.*
6. *Zaprojektuj synchroniczny programowany dzielnik częstotliwości o największym możliwym wypełnieniu sygnału. Dla wartości sygnału programującego 0 powinno następować dzielenie przez 2, a dla wartości 1 dzielenie przez 4.*
7. *Zaprojektuj układ synchroniczny realizujący operację mnożenia przez 2 dla N-bitowej liczby binarnej, podawanej na szeregowe wejście X od bitu najmniej znaczącego.*

---

## 0. Teoria w pigułce: Automaty Mealy’ego vs Moore’a i wzbudzenia D / JK

1. **Brak wyścigów i hazardu:** W układzie synchronicznym przejścia zachodzą wyłącznie w takt aktywnego zbocza zegara $CLK$. Hazardy kombinacyjne zdążą zaniknąć przed kolejnym taktem, więc kodowanie stanów można dobrać pod minimalizację liczby bramek (nie trzeba kodu Graya ani sklejeń redundantnych).
2. **Automat Mealy'ego vs Moore'a:**
   * **Mealy ($Y = g(Q, X)$):** wyjście reaguje natychmiast na zmianę wejścia $X$ w bieżącym stanie (mniejsza liczba stanów, np. 2 stany w Zad. 2).
   * **Moore ($Y = g(Q)$):** wyjście zależy wyłącznie od stanu przerzutników, więc jest wolne od krótkich szpilek przy zmianie $X$ między zboczami zegara (np. Zad. 3 i Zad. 7).
3. **Tablice wzbudzeń przerzutników:**
   * **Przerzutnik D:** $D = Q^+$ (funkcja wzbudzenia równa wprost funkcji przejścia stanu następnego).
   * **Przerzutnik JK:**
     * $0 \to 0$: $J = 0, K = d$
     * $0 \to 1$: $J = 1, K = d$
     * $1 \to 0$: $J = d, K = 1$
     * $1 \to 1$: $J = d, K = 0$

---

## Zadanie 1: Wykrywacz nieparzystej liczby jedynek w słowach 2-bitowych

> *Zaprojektuj układ synchroniczny wykrywający nieparzystą liczbę jedynek logicznych w 2-bitowych słowach podawanych na szeregowe wejście X. Wykrycie powinno być sygnalizowane poprzez ustawienie wyjścia na czas nie dłuższy niż jeden takt zegara.*

### 1. Analiza i kodowanie stanów (model Mealy'ego):
Słowo jest podawane parami bitów ($b_0$, potem $b_1$). Automat potrzebuje zapamiętać numer bitu w parze oraz wartość pierwszego bitu:
* **Stan $S_0$ ($Q_1 Q_2 = 00$ lub $01$):** Oczekiwanie na **1. bit słowa** ($Q_1 = 0$, $Y = 0$). Po 1. bicie przechodzimy do $Q_1 = 1$ i pamiętamy $Q_2 = X$.
* **Stan $S_1$ ($Q_1 Q_2 = 10$):** Odebrano **1. bit = 0**, oczekiwanie na 2. bit. Jeśli $X=1 \implies Y=1$ (słowo `01` ma 1 jedynkę); jeśli $X=0 \implies Y=0$.
* **Stan $S_2$ ($Q_1 Q_2 = 11$):** Odebrano **1. bit = 1**, oczekiwanie na 2. bit. Jeśli $X=0 \implies Y=1$ (słowo `10` ma 1 jedynkę); jeśli $X=1 \implies Y=0$.

*(Uwaga: jeśli na labie prowadzący woli model Moore'a — wymaga on 4 stanów z $Y=1$ na osobny takt po zakończeniu słowa: $D_1=\overline{Q_1}$, $D_2=\overline{Q_1}X + Q_1(Q_2\oplus X)$, wyjście w dodatkowym takcie).*

### 2. Tablica przejść, wzbudzeń D/JK i wyjść:
| Stan obecny $Q_1 Q_2$ | Wejście $X$ | Stan następny $Q_1^+ Q_2^+$ | $D_1 D_2$ | $J_1 K_1$ | $J_2 K_2$ | Wyjście $Y$ |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| $00$ (1. bit) | $0$ | $10$ | $1\ 0$ | $1\ d$ | $0\ d$ | **0** |
| $00$ (1. bit) | $1$ | $11$ | $1\ 1$ | $1\ d$ | $1\ d$ | **0** |
| $01$ (=1. bit) | $0$ | $10$ | $1\ 0$ | $1\ d$ | $d\ 1$ | **0** |
| $01$ (=1. bit) | $1$ | $11$ | $1\ 1$ | $1\ d$ | $d\ 0$ | **0** |
| $10$ (2. bit, $b_0=0$) | $0$ | $00$ | $0\ 0$ | $d\ 1$ | $0\ d$ | **0** |
| $10$ (2. bit, $b_0=0$) | $1$ | $01$ | $0\ 1$ | $d\ 1$ | $1\ d$ | **1** |
| $11$ (2. bit, $b_0=1$) | $0$ | $00$ | $0\ 0$ | $d\ 1$ | $d\ 1$ | **1** |
| $11$ (2. bit, $b_0=1$) | $1$ | $01$ | $0\ 1$ | $d\ 1$ | $d\ 0$ | **0** |

### 3. Siatki Karnaugha i równania:
* **Dla $D_1 = Q_1^+$:**
  | $Q_1 Q_2 \backslash X$ | 0 | 1 |
  |:---:|:---:|:---:|
  | **00** | **1** | **1** |
  | **01** | **1** | **1** |
  | **11** | 0 | 0 |
  | **10** | 0 | 0 |
  $$D_1 = \overline{Q_1}, \qquad J_1 = 1, \quad K_1 = 1$$
* **Dla $D_2 = Q_2^+$:**
  | $Q_1 Q_2 \backslash X$ | 0 | 1 |
  |:---:|:---:|:---:|
  | **00** | 0 | **1** |
  | **01** | 0 | **1** |
  | **11** | 0 | **1** |
  | **10** | 0 | **1** |
  $$D_2 = X, \qquad J_2 = X, \quad K_2 = \overline{X}$$
* **Wyjście $Y$:**
  | $Q_1 Q_2 \backslash X$ | 0 | 1 |
  |:---:|:---:|:---:|
  | **00** | 0 | 0 |
  | **01** | 0 | 0 |
  | **11** | **1** | 0 |
  | **10** | 0 | **1** |
  $$Y = Q_1 \cdot \overline{Q_2} \cdot X + Q_1 \cdot Q_2 \cdot \overline{X} = Q_1 \cdot (Q_2 \oplus X)$$

### 4. Graf stanów i przebiegi czasowe:
![Graf stanów i przebiegi Zadanie 1](schematy/zad1.svg)

### 5. Realizacja na panelach (`tuc_panel_studio`):
* **Wariant 1 (Panele `35` + `38 #1` + `36W #1`, bramka XOR2+AND2):**
  * ![Panele Zadanie 1](panele/zad1/board.png)
  * [Symulator HTML](panele/zad1/interactive.html) • [Instrukcja podłączenia](panele/zad1/wiring_guide.md)
* **Wariant 2 — Przerzutniki typu D + czyste bramki NAND (Panele `35` + `38 #1` + `36B #1`):**
  * $D_1 = \overline{Q_1}$, $D_2 = X$, a funkcja wyjścia w czystej bazie NAND (bez bramki XOR):
    $$Y = \overline{\overline{(Q_1 \cdot Q_2 \cdot \overline{X})} \cdot \overline{(Q_1 \cdot \overline{Q_2} \cdot X)}}$$
    *(zrealizowana na dwóch bramkach 4-wejściowych `NAND4`, `NAND5` oraz jednej bramce `NAND1` na Panelu `36B`)*.
  * ![Panele Zadanie 1 Wariant D+NAND](panele/zad1_d/board.png)
  * [Symulator HTML (Wariant D + NAND)](panele/zad1_d/interactive.html) • [Instrukcja podłączenia](panele/zad1_d/wiring_guide.md)

---

## Zadanie 2: Liczba 2-bitowa nieparzysta (1. bit bardziej znaczący — MSB)

> *Zaprojektuj układ synchroniczny wykrywający, że liczba binarna, tworzona przez 2-bitowe słowo podawane na szeregowe wejście X, jest liczbą nieparzystą. Pierwszy bit słowa jest bardziej znaczący. Wykrycie powinno być sygnalizowane poprzez ustawienie wyjścia na czas nie dłuższy niż jeden takt zegara.*

### 1. Analiza i minimalizacja do 2 stanów (Mealy):
Liczba binarna $(b_1 b_0)_2$ jest nieparzysta dokładnie wtedy, gdy jej **najmłodszy bit $b_0 = 1$**. Ponieważ jako pierwszy podawany jest bit starszy ($b_1$), w takcie 1. bitu wystarczy przejść ze stanu $S_0(0)$ do $S_1(1)$, ignorując wartość $b_1$. Dopiero w stanie $S_1$ (takt 2. bitu $b_0$) ustawiamy $Y = 1$, jeśli $X = 1$.

### 2. Tablica przejść, wzbudzeń i wyjść:
| Stan $Q_1$ | Wejście $X$ | Stan następny $Q_1^+$ | $D_1$ | $J_1 K_1$ | Wyjście $Y$ |
|:---:|:---:|:---:|:---:|:---:|:---:|
| $0$ ($S_0$: 1. bit MSB) | $0$ | $1$ | **1** | $1\ d$ | **0** |
| $0$ ($S_0$: 1. bit MSB) | $1$ | $1$ | **1** | $1\ d$ | **0** |
| $1$ ($S_1$: 2. bit LSB) | $0$ | $0$ | **0** | $d\ 1$ | **0** |
| $1$ ($S_1$: 2. bit LSB) | $1$ | $0$ | **0** | $d\ 1$ | **1** |

### 3. Siatki Karnaugha i równania (1 przerzutnik + 1 bramka AND2!):
$$D_1 = \overline{Q_1}, \qquad J_1 = 1, \quad K_1 = 1$$
$$Y = Q_1 \cdot X$$

### 4. Graf stanów i przebiegi czasowe:
![Graf stanów i przebiegi Zadanie 2](schematy/zad2.svg)

### 5. Realizacja na panelach (`tuc_panel_studio`):
* **Wariant 1 — Automat Mealy'ego (Panele `35` + `38 #1` + `36W #1`, $D_1=\overline{Q_1}, Y=Q_1\cdot X$):**
  * ![Panele Zadanie 2](panele/zad2/board.png)
  * [Symulator HTML](panele/zad2/interactive.html) • [Instrukcja podłączenia](panele/zad2/wiring_guide.md)
* **Wariant 2 — Przerzutniki typu D + bramki `NAND2+NOT` w modelu Moore'a (Panele `35` + `38 #1` + `36B #1`):**
  * 3-stanowy automat Moore'a wolny od szpilek przy zmianie $X$ między taktami zegara:
    $$D_1 = \overline{Q_1}, \qquad D_2 = \overline{\overline{Q_1 \cdot X}} = Q_1 \cdot X, \qquad Y = Q_2$$
  * ![Panele Zadanie 2 Wariant D+bramki](panele/zad2_d/board.png)
  * [Symulator HTML (Wariant D + bramki)](panele/zad2_d/interactive.html) • [Instrukcja podłączenia](panele/zad2_d/wiring_guide.md)

---

## Zadanie 3: Liczba 2-bitowa nieparzysta (1. bit mniej znaczący — LSB)

> *Zaprojektuj układ synchroniczny wykrywający, że liczba binarna, tworzona przez 2-bitowe słowo podawane na szeregowe wejście X, jest liczbą nieparzystą. Pierwszy bit słowa jest mniej znaczący. Wykrycie powinno być sygnalizowane poprzez ustawienie wyjścia na czas nie dłuższy niż jeden takt zegara.*

### 1. Analiza i wybór modelu Moore'a:
Jako pierwszy podawany jest bit **najmniej znaczący $b_0$**. Już po 1. takcie wiadomo, czy liczba jest nieparzysta ($b_0 = 1$), ale trzeba to wyjście wystawić w kolejnym takcie (podczas odbierania 2. bitu $b_1$) niezależnie od bieżącego $X$:
* **$S_0$ ($Q_1 Q_2 = 00$, $Y=0$):** Oczekiwanie na 1. bit LSB.
* **$S_1$ ($Q_1 Q_2 = 10$, $Y=0$):** Odebrano LSB $= 0$ (liczba parzysta). Po 2. bicie powrót do $Q_1=0$.
* **$S_2$ ($Q_1 Q_2 = 11$, $Y=1$):** Odebrano LSB $= 1$ (liczba **nieparzysta**!). Wyjście $Y=1$ trwa dokładnie przez cały 1 takt podczas podawania 2. bitu. Po 2. bicie powrót do $Q_1=0$ ($Y$ gaśnie).

### 2. Tablica przejść i wzbudzeń D / JK:
| Stan obecny $Q_1 Q_2$ | $X$ | Stan następny $Q_1^+ Q_2^+$ | $D_1 D_2$ | $J_1 K_1$ | $J_2 K_2$ | Wyjście $Y$ |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| $00$ (1. bit LSB) | $0$ | $10$ | $1\ 0$ | $1\ d$ | $0\ d$ | **0** |
| $00$ (1. bit LSB) | $1$ | $11$ | $1\ 1$ | $1\ d$ | $1\ d$ | **0** |
| $01$ (=1. bit LSB) | $0$ | $10$ | $1\ 0$ | $1\ d$ | $d\ 1$ | **0** |
| $01$ (=1. bit LSB) | $1$ | $11$ | $1\ 1$ | $1\ d$ | $d\ 0$ | **0** |
| $10$ (2. bit, parzysta) | $0$ | $00$ | $0\ 0$ | $d\ 1$ | $0\ d$ | **0** |
| $10$ (2. bit, parzysta) | $1$ | $01$ | $0\ 1$ | $d\ 1$ | $1\ d$ | **0** |
| $11$ (2. bit, nieparz.) | $0$ | $00$ | $0\ 0$ | $d\ 1$ | $d\ 1$ | **1** |
| $11$ (2. bit, nieparz.) | $1$ | $01$ | $0\ 1$ | $d\ 1$ | $d\ 0$ | **1** |

### 3. Równania logiczne:
* **Dla przerzutników D:** $D_1 = \overline{Q_1}$, $D_2 = X$
* **Dla przerzutników JK:** $J_1 = 1,\ K_1 = 1$, $J_2 = X,\ K_2 = \overline{X}$
* **Wyjście Moore'a:** $Y = Q_1 \cdot Q_2$

### 4. Graf stanów i przebiegi czasowe:
![Graf stanów i przebiegi Zadanie 3](schematy/zad3.svg)

### 5. Realizacja na panelach (`tuc_panel_studio`):
* **Wariant 1 — Ze stanem `01` jako don't care (Panele `35` + `38 #1` + `36W #1`, $D_2=X, Y=Q_1\cdot Q_2$):**
  * ![Panele Zadanie 3](panele/zad3/board.png)
  * [Symulator HTML](panele/zad3/interactive.html) • [Instrukcja podłączenia](panele/zad3/wiring_guide.md)
* **Wariant 2 — Przerzutniki typu D + bramki `NAND2+NOT` bez stanu `01` (Panele `35` + `38 #1` + `36B #1`):**
  * Pełny automat Moore'a wracający po każdym 2. bicie bezpośrednio do `00` (wyjście wprost z `FF2.Q`):
    $$D_1 = \overline{Q_1}, \qquad D_2 = \overline{Q_1} \cdot X, \qquad Y = Q_2$$
  * ![Panele Zadanie 3 Wariant D+bramki](panele/zad3_d/board.png)
  * [Symulator HTML (Wariant D + bramki)](panele/zad3_d/interactive.html) • [Instrukcja podłączenia](panele/zad3_d/wiring_guide.md)

---

## Wspólna część zadań 4, 5 i 6: Licznik synchroniczny modulo-4

W zadaniach 4–6 najwygodniej (i z minimalną liczbą bramek!) użyć **jednego wspólnego licznika synchronicznego modulo-4** z wejściem programującym $P$ na dekoderze wyjść (`00 → 01 → 10 → 11 → 00`):

| Stan obecny $Q_1 Q_0$ | Stan następny $Q_1^+ Q_0^+$ | $D_1 D_0$ | $J_1 K_1$ | $J_0 K_0$ | $Y_{\text{Zad.4}}$ ($P=0 / 1$) | $Y_{\text{Zad.5}}$ ($P=0 / 1$) | $Y_{\text{Zad.6}}$ ($P=0 / 1$) |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| $00$ | $01$ | $0\ 1$ | $0\ d$ | $1\ d$ | **0 / 0** | **0 / 0** | **0 / 0** |
| $01$ | $10$ | $1\ 0$ | $1\ d$ | $d\ 1$ | **1 / 0** | **1 / 0** | **1 / 1** |
| $10$ | $11$ | $1\ 1$ | $d\ 0$ | $1\ d$ | **0 / 1** | **0 / 0** | **0 / 1** |
| $11$ | $00$ | $0\ 0$ | $d\ 1$ | $d\ 1$ | **1 / 1** | **1 / 1** | **1 / 1** |

* **Wzbudzenia licznika JK-MS (Panel 37 — 0 bramek!):**  
  $$J_0 = 1,\quad K_0 = 1, \qquad J_1 = Q_0,\quad K_1 = Q_0$$
* **Wzbudzenia licznika na przerzutnikach D:**  
  $$D_0 = \overline{Q_0}, \qquad D_1 = Q_1 \oplus Q_0$$

---

## Zadanie 4: Programowany dzielnik częstotliwości o wypełnieniu ½

> *Zaprojektuj synchroniczny programowany dzielnik częstotliwości o wypełnieniu sygnału ½. Dla wartości sygnału programującego 0 powinno następować dzielenie przez 2, a dla wartości 1 dzielenie przez 4.*

### 1. Siatka Karnaugha i funkcja wyjścia $Y(P, Q_1, Q_0)$:
* Gdy $P = 0$: dzielenie przez 2 o wypełnieniu $\frac{1}{2}$ (`0, 1, 0, 1`), czyli $Y = Q_0$.
* Gdy $P = 1$: dzielenie przez 4 o wypełnieniu $\frac{2}{4} = \frac{1}{2}$ (`0, 0, 1, 1`), czyli $Y = Q_1$.

| $P \backslash Q_1 Q_0$ | 00 | 01 | 11 | 10 |
|:---:|:---:|:---:|:---:|:---:|
| **0 ($\div 2$)** | 0 | **1** | **1** | 0 |
| **1 ($\div 4$)** | 0 | 0 | **1** | **1** |

$$Y = \overline{P} \cdot Q_0 + P \cdot Q_1$$

### 2. Graf stanów i przebiegi czasowe:
![Graf stanów i przebiegi Zadanie 4](schematy/zad4.svg)

### 3. Realizacja na panelach (`tuc_panel_studio`):
* **Wariant 1 — Licznik mod-4 na JK-MS (Panele `35` + `37 #1` + `36W #1`):**
  * ![Panele Zadanie 4](panele/zad4/board.png)
  * [Symulator HTML](panele/zad4/interactive.html) • [Instrukcja podłączenia](panele/zad4/wiring_guide.md)
* **Wariant 2 — Przerzutniki typu D + bramki (Panele `35` + `38 #1` + `36W #1`):**
  * Licznik synchroniczny mod-4 na przerzutnikach `D`: $D_0 = \overline{Q_0}$, $D_1 = Q_1 \oplus Q_0$ (`XOR2`), wyjście $Y = \overline{P}\cdot Q_0 + P\cdot Q_1$.
  * ![Panele Zadanie 4 Wariant D+bramki](panele/zad4_d/board.png)
  * [Symulator HTML (Wariant D + bramki)](panele/zad4_d/interactive.html) • [Instrukcja podłączenia](panele/zad4_d/wiring_guide.md)

---

## Zadanie 5: Programowany dzielnik o najmniejszym możliwym wypełnieniu

> *Zaprojektuj synchroniczny programowany dzielnik częstotliwości o najmniejszym możliwym wypełnieniu sygnału. Dla wartości sygnału programującego 0 powinno następować dzielenie przez 2, a dla wartości 1 dzielenie przez 4.*

### 1. Siatka Karnaugha i funkcja wyjścia $Y(P, Q_1, Q_0)$:
Najmniejsze niezerowe wypełnienie przy okresie $N$ to $\frac{1}{N}$ (jeden impuls wysoki na cały cykl):
* $P = 0$ ($\div 2$): wypełnienie $\frac{1}{2}$ (`0, 1, 0, 1`).
* $P = 1$ ($\div 4$): wypełnienie $\frac{1}{4}$ (`0, 0, 0, 1` — wyjście wysokie wyłącznie w stanie $11$).

| $P \backslash Q_1 Q_0$ | 00 | 01 | 11 | 10 |
|:---:|:---:|:---:|:---:|:---:|
| **0 ($\div 2$)** | 0 | **1** | **1** | 0 |
| **1 ($\div 4$)** | 0 | 0 | **1** | 0 |

$$Y = \overline{P} \cdot Q_0 + P \cdot Q_1 \cdot Q_0 = Q_0 \cdot (\overline{P} + Q_1)$$

### 2. Graf stanów i przebiegi czasowe:
![Graf stanów i przebiegi Zadanie 5](schematy/zad5.svg)

### 3. Realizacja na panelach (`tuc_panel_studio`):
* **Wariant 1 — Licznik mod-4 na JK-MS (Panele `35` + `37 #1` + `36W #1`):**
  * ![Panele Zadanie 5](panele/zad5/board.png)
  * [Symulator HTML](panele/zad5/interactive.html) • [Instrukcja podłączenia](panele/zad5/wiring_guide.md)
* **Wariant 2 — Przerzutniki typu D + bramki (Panele `35` + `38 #1` + `36W #1`):**
  * Licznik mod-4 na `D` ($D_0 = \overline{Q_0}$, $D_1 = Q_1 \oplus Q_0$) + bramki $Y = Q_0 \cdot (\overline{P} + Q_1)$.
  * ![Panele Zadanie 5 Wariant D+bramki](panele/zad5_d/board.png)
  * [Symulator HTML (Wariant D + bramki)](panele/zad5_d/interactive.html) • [Instrukcja podłączenia](panele/zad5_d/wiring_guide.md)

---

## Zadanie 6: Programowany dzielnik o największym możliwym wypełnieniu

> *Zaprojektuj synchroniczny programowany dzielnik częstotliwości o największym możliwym wypełnieniu sygnału. Dla wartości sygnału programującego 0 powinno następować dzielenie przez 2, a dla wartości 1 dzielenie przez 4.*

### 1. Siatka Karnaugha i funkcja wyjścia $Y(P, Q_1, Q_0)$:
Największe wypełnienie (nie będące stałą jedynką) przy okresie $N$ to $\frac{N-1}{N}$:
* $P = 0$ ($\div 2$): wypełnienie $\frac{1}{2}$ (`0, 1, 0, 1`).
* $P = 1$ ($\div 4$): wypełnienie $\frac{3}{4}$ (`0, 1, 1, 1` — tylko stan $00$ ma wyjście niskie).

| $P \backslash Q_1 Q_0$ | 00 | 01 | 11 | 10 |
|:---:|:---:|:---:|:---:|:---:|
| **0 ($\div 2$)** | 0 | **1** | **1** | 0 |
| **1 ($\div 4$)** | 0 | **1** | **1** | **1** |

$$Y = Q_0 + P \cdot Q_1$$

### 2. Graf stanów i przebiegi czasowe:
![Graf stanów i przebiegi Zadanie 6](schematy/zad6.svg)

### 3. Realizacja na panelach (`tuc_panel_studio`):
* **Wariant 1 — Licznik mod-4 na JK-MS (Panele `35` + `37 #1` + `36W #1`):**
  * ![Panele Zadanie 6](panele/zad6/board.png)
  * [Symulator HTML](panele/zad6/interactive.html) • [Instrukcja podłączenia](panele/zad6/wiring_guide.md)
* **Wariant 2 — Przerzutniki typu D + bramki (Panele `35` + `38 #1` + `36W #1`):**
  * Licznik mod-4 na `D` ($D_0 = \overline{Q_0}$, $D_1 = Q_1 \oplus Q_0$) + bramki $Y = Q_0 + P \cdot Q_1$.
  * ![Panele Zadanie 6 Wariant D+bramki](panele/zad6_d/board.png)
  * [Symulator HTML (Wariant D + bramki)](panele/zad6_d/interactive.html) • [Instrukcja podłączenia](panele/zad6_d/wiring_guide.md)

---

## Zadanie 7: Mnożenie przez 2 dla N-bitowej liczby podawanej szeregowo od LSB

> *Zaprojektuj układ synchroniczny realizujący operację mnożenia przez 2 dla N-bitowej liczby binarnej, podawanej na szeregowe wejście X od bitu najmniej znaczącego.*

### 1. Idea (przesunięcie bitowe o 1 pozycję w lewo):
Mnożenie dowolnej $N$-bitowej liczby binarnej przez $2$ polega na dopisaniu zera jako najmłodszego bitu LSB i przesunięciu wszystkich dotychczasowych bitów o 1 pozycję wyżej:
$$2 \cdot (b_{N-1}\dots b_1 b_0)_2 = (b_{N-1}\dots b_1 b_0\, 0)_2$$
Ponieważ bity podajemy **od najmniej znaczącego ($b_0$)**, układ ma w 1. takcie wystawić $0$ (zapamiętane przed startem liczby przez zerowanie $\overline{R}=0$), a w każdym następnym takcie wystawić bit poprzedni — czyli jest to **1-bitowy rejestr przesuwający (linia opóźniająca o 1 takt)**!

### 2. Tablica przejść, wzbudzeń i wyjść:
| Stan obecny $Q$ | Wejście $X$ | Stan następny $Q^+$ | $D$ | $J\ K$ | Wyjście $Y$ |
|:---:|:---:|:---:|:---:|:---:|:---:|
| $0$ ($S_0$) | $0$ | $0$ | **0** | $0\ d$ | **0** |
| $0$ ($S_0$) | $1$ | $1$ | **1** | $1\ d$ | **0** |
| $1$ ($S_1$) | $0$ | $0$ | **0** | $d\ 1$ | **1** |
| $1$ ($S_1$) | $1$ | $1$ | **1** | $d\ 0$ | **1** |

* **Przerzutnik D (0 bramek!):** $D = X,\quad Y = Q$
* **Przerzutnik JK:** $J = X,\quad K = \overline{X},\quad Y = Q$

### 3. Graf stanów i przebiegi czasowe:
![Graf stanów i przebiegi Zadanie 7](schematy/zad7.svg)

### 4. Realizacja na panelach (`tuc_panel_studio`):
* **Wariant 1 — Minimalny bez bramek (Panele `35` + `38 #1`, $D=X, Y=Q$, zerowanie przez $\overline{R}$):**
  * ![Panele Zadanie 7](panele/zad7/board.png)
  * [Symulator HTML](panele/zad7/interactive.html) • [Instrukcja podłączenia](panele/zad7/wiring_guide.md)
* **Wariant 2 — Przerzutnik D + bramka synchronicznego startu LSB (Panele `35` + `38 #1` + `36B #1`):**
  * Przerzutnik `D` pamięta poprzedni bit ($D = X$), a bramka wyjściowa na Panelu `36B` (`NAND2 + NOT`) realizuje funkcję $Y = \overline{\text{START}} \cdot Q$ — podanie $\text{START}=1$ podczas 1. bitu nowej liczby wstawia `0` na LSB bez potrzeby resetu asynchronicznego!
  * ![Panele Zadanie 7 Wariant D+bramki](panele/zad7_d/board.png)
  * [Symulator HTML (Wariant D + bramki)](panele/zad7_d/interactive.html) • [Instrukcja podłączenia](panele/zad7_d/wiring_guide.md)

---

## 8. Ściągawka laboratoryjna (Panele 35, 36W, 37, 38)

1. **Zasilanie:** Połącz `+5V` i `0V` z Panelu 35 do badanych paneli przed rozpoczęciem testów.
2. **Zbocza zegara (ważne!):**
   * Panel **38 (Przerzutniki D)** wyzwala się **zboczem narastającym** $C: 0 \to 1$.
   * Panel **37 (Przerzutniki JK-MS)** ma symbol `○>` — stan wyjścia $Q$ zmienia się na **zboczu opadającym** $C: 1 \to 0$ (przy $C=1$ ładuje się tylko stopień Master).
3. **Asynchroniczne zerowanie przed testem:** Krótki impuls `0` na wejściu $\overline{R}$ (`Z3=0 → 1`) przed podaniem pierwszego słowa/liczby gwarantuje znany stan startowy `00`.
"""


def _table_html(headers, rows):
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


def build_html() -> str:
    sch = {i: _read_svg(SCHEMATY_DIR / f"zad{i}.svg") for i in range(1, 8)}
    pan = {i: _read_svg(PANELE_DIR / f"zad{i}" / "board.svg") for i in range(1, 8)}
    pan_d = {i: _read_svg(PANELE_DIR / f"zad{i}_d" / "board.svg") for i in range(1, 8)}

    return rf"""<!DOCTYPE html>
<html lang="pl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>TUC Lab 5 — Synchroniczne automaty sekwencyjne</title>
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
    header h1 {{ margin: 0 0 8px 0; font-size: 2.1rem; }}
    .container {{ max-width: 1220px; margin: 26px auto; padding: 0 20px; }}
    .card {{ background: var(--card); border-radius: 12px; padding: 26px; margin-bottom: 28px; border: 1px solid var(--border); box-shadow: 0 4px 8px rgba(15,23,42,0.04); }}
    h2 {{ color: var(--primary); border-bottom: 2px solid var(--border); padding-bottom: 10px; margin-top: 0; }}
    h3 {{ color: var(--primary-light); margin-top: 22px; }}
    .prompt-box {{ background: #eff6ff; border-left: 4px solid #2563eb; padding: 14px 18px; border-radius: 0 8px 8px 0; margin: 12px 0 20px 0; color: #1e3a8a; }}
    .svg-box {{ background: #fff; border: 1px solid var(--border); border-radius: 10px; padding: 12px; margin: 16px 0; overflow-x: auto; }}
    .panel-box {{ background: #151016; border: 1px solid #334155; border-radius: 10px; padding: 12px; margin: 16px 0; overflow-x: auto; text-align: center; }}
    .panel-box svg {{ max-width: 100%; height: auto; }}
    .table-container {{ overflow-x: auto; margin: 14px 0; }}
    table {{ width: 100%; border-collapse: collapse; text-align: center; font-size: 0.92rem; }}
    th, td {{ border: 1px solid var(--border); padding: 8px 10px; }}
    th {{ background: #f1f5f9; color: var(--primary); font-weight: 700; }}
    .val-1 {{ background: #dcfce7; color: #166534; font-weight: 800; }}
    .nav-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 10px; list-style: none; padding: 0; }}
    .nav-grid a {{ display: block; padding: 11px 14px; background: #fff; border: 1px solid var(--border); border-radius: 8px; color: var(--primary); text-decoration: none; font-weight: 600; }}
    .nav-grid a:hover {{ background: #eff6ff; border-color: #3b82f6; }}
    .actions {{ display: flex; flex-wrap: wrap; gap: 10px; margin-top: 10px; }}
    .btn-link {{ display: inline-block; padding: 8px 14px; border-radius: 7px; text-decoration: none; font-weight: 700; font-size: 0.9rem; background: #0284c7; color: #fff; }}
    .btn-link.sec-btn {{ background: #334155; }}
    .kgrid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 16px; }}
    footer {{ text-align: center; padding: 26px; color: #64748b; border-top: 1px solid var(--border); }}
  </style>
</head>
<body>
<header>
  <h1>Teoria Układów Cyfrowych (TUC) — Ćwiczenie 5</h1>
  <p>Synchroniczne automaty sekwencyjne — grafy stanów, siatki Karnaugha (D i JK) oraz zweryfikowane schematy paneli</p>
</header>

<div class="container">
  <div class="card">
    <h2>Spis zadań i nawigacja</h2>
    <ul class="nav-grid">
      <li><a href="#teoria">0. Teoria: D vs JK i Mealy vs Moore</a></li>
      <li><a href="#zad1">Zadanie 1: Nieparzysta liczba jedynek (2-bit)</a></li>
      <li><a href="#zad2">Zadanie 2: Liczba nieparzysta (1. bit MSB)</a></li>
      <li><a href="#zad3">Zadanie 3: Liczba nieparzysta (1. bit LSB)</a></li>
      <li><a href="#zad4">Zadanie 4: Dzielnik ÷2 / ÷4 (wypełnienie ½)</a></li>
      <li><a href="#zad5">Zadanie 5: Dzielnik ÷2 / ÷4 (min wypełnienie)</a></li>
      <li><a href="#zad6">Zadanie 6: Dzielnik ÷2 / ÷4 (max wypełnienie)</a></li>
      <li><a href="#zad7">Zadanie 7: Mnożenie ×2 dla N-bit szeregowo</a></li>
    </ul>
  </div>

  <div id="teoria" class="card">
    <h2>0. Zasady syntezy synchronicznej (D oraz JK)</h2>
    <p>W automatach synchronicznych wszystkie przerzutniki zmieniają stan jednocześnie w chwili aktywnego zbocza zegara systemowego ($CLK\uparrow$ dla Panelu 38 D, $CLK\downarrow$ dla Panelu 37 JK-MS). Dzięki temu wyścigi i hazardy kombinacyjne zdążają zaniknąć przed kolejnym taktem.</p>
    {_table_html(
        ["Przejście $Q \\to Q^+$", "Wejście $D$", "Wejścia $J\\ K$"],
        [
            ["$0 \\to 0$", "$0$", "$0\\ d$"],
            ["$0 \\to 1$", "$1$", "$1\\ d$"],
            ["$1 \\to 0$", "$0$", "$d\\ 1$"],
            ["$1 \\to 1$", "$1$", "$d\\ 0$"],
        ]
    )}
  </div>

  <div id="zad1" class="card">
    <h2>Zadanie 1: Nieparzysta liczba jedynek w słowach 2-bitowych</h2>
    <div class="prompt-box"><strong>Polecenie:</strong> <em>1. Zaprojektuj układ synchroniczny wykrywający nieparzystą liczbę jedynek logicznych w 2-bitowych słowach podawanych na szeregowe wejście X. Wykrycie powinno być sygnalizowane poprzez ustawienie wyjścia na czas nie dłuższy niż jeden takt zegara.</em></div>
    <p>Automat Mealy'ego: $Q_1$ zlicza numer bitu w słowie ($D_1 = \overline{{Q_1}}$, lub $J_1=K_1=1$), $Q_2$ pamięta pierwszy bit ($D_2 = X$, lub $J_2=X, K_2=\overline{{X}}$). Wyjście: $Y = Q_1 \cdot (Q_2 \oplus X)$.</p>
    {_table_html(
        ["$Q_1 Q_2$", "$X$", "$Q_1^+ Q_2^+$", "$D_1 D_2$", "$J_1 K_1$", "$J_2 K_2$", "$Y$"],
        [
            ["00 (1. bit)", "0", "10", "1 0", "1 d", "0 d", "0"],
            ["00 (1. bit)", "1", "11", "1 1", "1 d", "1 d", "0"],
            ["10 ($b_0=0$)", "0", "00", "0 0", "d 1", "0 d", "0"],
            ["10 ($b_0=0$)", "1", "01", "0 1", "d 1", "1 d", "**1**"],
            ["11 ($b_0=1$)", "0", "00", "0 0", "d 1", "d 1", "**1**"],
            ["11 ($b_0=1$)", "1", "01", "0 1", "d 1", "d 0", "0"],
        ]
    )}
    <div class="svg-box">{sch[1]}</div>
    <h3>Wariant 1: Panele 35 + 38 (D) + 36W (XOR2 + AND2)</h3>
    <div class="panel-box">{pan[1]}</div>
    <div class="actions">
      <a class="btn-link" href="panele/zad1/interactive.html">Symulator HTML (Wariant 1)</a>
      <a class="btn-link sec-btn" href="panele/zad1/wiring_guide.md">Checklista połączeń (.md)</a>
    </div>
    <h3>Wariant 2: Przerzutniki typu D + czyste bramki NAND (Panele 35 + 38 + 36B)</h3>
    <p>Realizacja w czystej bazie NAND bez bramki XOR: $D_1=\overline{{Q_1}}$, $D_2=X$, $Y = \overline{{\overline{{(Q_1 Q_2 \overline{{X}})}} \cdot \overline{{(Q_1 \overline{{Q_2}} X)}}}}$.</p>
    <div class="panel-box">{pan_d[1]}</div>
    <div class="actions">
      <a class="btn-link" href="panele/zad1_d/interactive.html">Symulator HTML (Wariant D + NAND)</a>
      <a class="btn-link sec-btn" href="panele/zad1_d/wiring_guide.md">Checklista połączeń (.md)</a>
    </div>
  </div>

  <div id="zad2" class="card">
    <h2>Zadanie 2: Liczba 2-bitowa nieparzysta (1. bit bardziej znaczący — MSB)</h2>
    <div class="prompt-box"><strong>Polecenie:</strong> <em>2. Zaprojektuj układ synchroniczny wykrywający, że liczba binarna, tworzona przez 2-bitowe słowo podawane na szeregowe wejście X, jest liczbą nieparzystą. Pierwszy bit słowa jest bardziej znaczący. Wykrycie powinno być sygnalizowane poprzez ustawienie wyjścia na czas nie dłuższy niż jeden takt zegara.</em></div>
    <p>Liczba $(b_1 b_0)_2$ jest nieparzysta dokładnie wtedy, gdy drugi bit (LSB) $b_0 = 1$: $$D_1 = \overline{{Q_1}} \quad (J_1 = K_1 = 1), \qquad Y = Q_1 \cdot X$$</p>
    {_table_html(
        ["$Q_1$", "$X$", "$Q_1^+$", "$D_1$", "$J_1 K_1$", "$Y$"],
        [
            ["0 (1. bit MSB)", "0", "1", "1", "1 d", "0"],
            ["0 (1. bit MSB)", "1", "1", "1", "1 d", "0"],
            ["1 (2. bit LSB)", "0", "0", "0", "d 1", "0"],
            ["1 (2. bit LSB)", "1", "0", "0", "d 1", "**1**"],
        ]
    )}
    <div class="svg-box">{sch[2]}</div>
    <h3>Wariant 1: Automat Mealy'ego (Panele 35 + 38 + 36W, 1× DFF + AND2)</h3>
    <div class="panel-box">{pan[2]}</div>
    <div class="actions">
      <a class="btn-link" href="panele/zad2/interactive.html">Symulator HTML (Mealy)</a>
      <a class="btn-link sec-btn" href="panele/zad2/wiring_guide.md">Checklista połączeń (.md)</a>
    </div>
    <h3>Wariant 2: Przerzutniki typu D + bramki (Panele 35 + 38 + 36B, automat Moore'a)</h3>
    <p>Wariant Moore'a bez szpilek wyjściowych: $D_1 = \overline{{Q_1}}$, $D_2 = Q_1 \cdot X$ (`NAND1+NOT1`), wyjście $Y = Q_2$ trwa dokładnie 1 takt zegara.</p>
    <div class="panel-box">{pan_d[2]}</div>
    <div class="actions">
      <a class="btn-link" href="panele/zad2_d/interactive.html">Symulator HTML (Wariant D + bramki)</a>
      <a class="btn-link sec-btn" href="panele/zad2_d/wiring_guide.md">Checklista połączeń (.md)</a>
    </div>
  </div>

  <div id="zad3" class="card">
    <h2>Zadanie 3: Liczba 2-bitowa nieparzysta (1. bit mniej znaczący — LSB)</h2>
    <div class="prompt-box"><strong>Polecenie:</strong> <em>3. Zaprojektuj układ synchroniczny wykrywający, że liczba binarna, tworzona przez 2-bitowe słowo podawane na szeregowe wejście X, jest liczbą nieparzystą. Pierwszy bit słowa jest mniej znaczący. Wykrycie powinno być sygnalizowane poprzez ustawienie wyjścia na czas nie dłuższy niż jeden takt zegara.</em></div>
    <p>Automat Moore'a: zapamiętujemy 1. bit LSB ($D_1 = \overline{{Q_1}}, D_2 = X$, lub $J_1=K_1=1, J_2=X, K_2=\overline{{X}}$) i wystawiamy $Y = Q_1 \cdot Q_2$ na czas jednego taktu 2. bitu.</p>
    <div class="svg-box">{sch[3]}</div>
    <h3>Wariant 1: Panele 35 + 38 + 36W ($D_2 = X$, $Y = Q_1 \cdot Q_2$)</h3>
    <div class="panel-box">{pan[3]}</div>
    <div class="actions">
      <a class="btn-link" href="panele/zad3/interactive.html">Symulator HTML (Wariant 1)</a>
      <a class="btn-link sec-btn" href="panele/zad3/wiring_guide.md">Checklista połączeń (.md)</a>
    </div>
    <h3>Wariant 2: Przerzutniki typu D + bramki bez stanu `01` (Panele 35 + 38 + 36B)</h3>
    <p>Zredukowany automat Moore'a: $D_1 = \overline{{Q_1}}$, $D_2 = \overline{{Q_1}} \cdot X$ (`NAND1+NOT1`), wyjście wprost z `FF2.Q` ($Y = Q_2$).</p>
    <div class="panel-box">{pan_d[3]}</div>
    <div class="actions">
      <a class="btn-link" href="panele/zad3_d/interactive.html">Symulator HTML (Wariant D + bramki)</a>
      <a class="btn-link sec-btn" href="panele/zad3_d/wiring_guide.md">Checklista połączeń (.md)</a>
    </div>
  </div>

  <div id="zad4" class="card">
    <h2>Zadanie 4: Programowany dzielnik częstotliwości (wypełnienie ½)</h2>
    <div class="prompt-box"><strong>Polecenie:</strong> <em>4. Zaprojektuj synchroniczny programowany dzielnik częstotliwości o wypełnieniu sygnału ½. Dla wartości sygnału programującego 0 powinno następować dzielenie przez 2, a dla wartości 1 dzielenie przez 4.</em></div>
    <p>Licznik mod-4 JK-MS ($J_0=K_0=1$, $J_1=K_1=Q_0$) + dekoder wyjścia: $$Y = \overline{{P}} \cdot Q_0 + P \cdot Q_1$$</p>
    <div class="svg-box">{sch[4]}</div>
    <h3>Wariant 1: Licznik JK-MS (Panele 35 + 37 + 36W)</h3>
    <div class="panel-box">{pan[4]}</div>
    <div class="actions">
      <a class="btn-link" href="panele/zad4/interactive.html">Symulator HTML (JK-MS)</a>
      <a class="btn-link sec-btn" href="panele/zad4/wiring_guide.md">Checklista połączeń (.md)</a>
    </div>
    <h3>Wariant 2: Przerzutniki typu D + bramki (Panele 35 + 38 + 36W)</h3>
    <p>Licznik mod-4 na przerzutnikach `D`: $D_0 = \overline{{Q_0}}$, $D_1 = Q_1 \oplus Q_0$ (`XOR2`), wyjście $Y = \overline{{P}} \cdot Q_0 + P \cdot Q_1$.</p>
    <div class="panel-box">{pan_d[4]}</div>
    <div class="actions">
      <a class="btn-link" href="panele/zad4_d/interactive.html">Symulator HTML (Wariant D + bramki)</a>
      <a class="btn-link sec-btn" href="panele/zad4_d/wiring_guide.md">Checklista połączeń (.md)</a>
    </div>
  </div>

  <div id="zad5" class="card">
    <h2>Zadanie 5: Programowany dzielnik o najmniejszym możliwym wypełnieniu</h2>
    <div class="prompt-box"><strong>Polecenie:</strong> <em>5. Zaprojektuj synchroniczny programowany dzielnik częstotliwości o najmniejszym możliwym wypełnieniu sygnału. Dla wartości sygnału programującego 0 powinno następować dzielenie przez 2, a dla wartości 1 dzielenie przez 4.</em></div>
    <p>Wypełnienie $\frac{{1}}{{2}}$ dla $P=0$ oraz $\frac{{1}}{{4}}$ dla $P=1$ (stan `11`): $$Y = \overline{{P}} Q_0 + P Q_1 Q_0 = Q_0 \cdot (\overline{{P}} + Q_1)$$</p>
    <div class="svg-box">{sch[5]}</div>
    <h3>Wariant 1: Licznik JK-MS (Panele 35 + 37 + 36W)</h3>
    <div class="panel-box">{pan[5]}</div>
    <div class="actions">
      <a class="btn-link" href="panele/zad5/interactive.html">Symulator HTML (JK-MS)</a>
      <a class="btn-link sec-btn" href="panele/zad5/wiring_guide.md">Checklista połączeń (.md)</a>
    </div>
    <h3>Wariant 2: Przerzutniki typu D + bramki (Panele 35 + 38 + 36W)</h3>
    <p>Licznik mod-4 na przerzutnikach `D`: $D_0 = \overline{{Q_0}}$, $D_1 = Q_1 \oplus Q_0$, dekoder wyjścia $Y = Q_0 \cdot (\overline{{P}} + Q_1)$.</p>
    <div class="panel-box">{pan_d[5]}</div>
    <div class="actions">
      <a class="btn-link" href="panele/zad5_d/interactive.html">Symulator HTML (Wariant D + bramki)</a>
      <a class="btn-link sec-btn" href="panele/zad5_d/wiring_guide.md">Checklista połączeń (.md)</a>
    </div>
  </div>

  <div id="zad6" class="card">
    <h2>Zadanie 6: Programowany dzielnik o największym możliwym wypełnieniu</h2>
    <div class="prompt-box"><strong>Polecenie:</strong> <em>6. Zaprojektuj synchroniczny programowany dzielnik częstotliwości o największym możliwym wypełnieniu sygnału. Dla wartości sygnału programującego 0 powinno następować dzielenie przez 2, a dla wartości 1 dzielenie przez 4.</em></div>
    <p>Wypełnienie $\frac{{1}}{{2}}$ dla $P=0$ oraz $\frac{{3}}{{4}}$ dla $P=1$ (stany `01, 10, 11`): $$Y = Q_0 + P \cdot Q_1$$</p>
    <div class="svg-box">{sch[6]}</div>
    <h3>Wariant 1: Licznik JK-MS (Panele 35 + 37 + 36W)</h3>
    <div class="panel-box">{pan[6]}</div>
    <div class="actions">
      <a class="btn-link" href="panele/zad6/interactive.html">Symulator HTML (JK-MS)</a>
      <a class="btn-link sec-btn" href="panele/zad6/wiring_guide.md">Checklista połączeń (.md)</a>
    </div>
    <h3>Wariant 2: Przerzutniki typu D + bramki (Panele 35 + 38 + 36W)</h3>
    <p>Licznik mod-4 na przerzutnikach `D`: $D_0 = \overline{{Q_0}}$, $D_1 = Q_1 \oplus Q_0$, dekoder wyjścia $Y = Q_0 + P \cdot Q_1$.</p>
    <div class="panel-box">{pan_d[6]}</div>
    <div class="actions">
      <a class="btn-link" href="panele/zad6_d/interactive.html">Symulator HTML (Wariant D + bramki)</a>
      <a class="btn-link sec-btn" href="panele/zad6_d/wiring_guide.md">Checklista połączeń (.md)</a>
    </div>
  </div>

  <div id="zad7" class="card">
    <h2>Zadanie 7: Mnożenie przez 2 dla N-bitowej liczby szeregowej (od LSB)</h2>
    <div class="prompt-box"><strong>Polecenie:</strong> <em>7. Zaprojektuj układ synchroniczny realizujący operację mnożenia przez 2 dla N-bitowej liczby binarnej, podawanej na szeregowe wejście X od bitu najmniej znaczącego.</em></div>
    <p>Przesunięcie o 1 bit w lewo z dopisaniem zera na LSB: 1-bitowa linia opóźniająca Moore'a ($D = X,\ Y = Q$, lub $J=X,\ K=\overline{{X}},\ Y=Q$). Po wyzerowaniu $\overline{{R}}=0$ przed liczbą pierwszym wyjściowym bitem jest $0$.</p>
    <div class="svg-box">{sch[7]}</div>
    <h3>Wariant 1: Minimalny bez bramek (Panele 35 + 38, zerowanie przez $\overline{{R}}$)</h3>
    <div class="panel-box">{pan[7]}</div>
    <div class="actions">
      <a class="btn-link" href="panele/zad7/interactive.html">Symulator HTML (Minimalny)</a>
      <a class="btn-link sec-btn" href="panele/zad7/wiring_guide.md">Checklista połączeń (.md)</a>
    </div>
    <h3>Wariant 2: Przerzutnik D + bramka synchronicznego startu LSB (Panele 35 + 38 + 36B)</h3>
    <p>Przerzutnik `D` ($D = X$) + bramka `AND` (`NAND1+NOT1` na Panelu `36B`) realizująca $Y = \overline{{\text{{START}}}} \cdot Q$ — wstawienie zera na LSB podczas 1. bitu bez resetu asynchronicznego.</p>
    <div class="panel-box">{pan_d[7]}</div>
    <div class="actions">
      <a class="btn-link" href="panele/zad7_d/interactive.html">Symulator HTML (Wariant D + bramki)</a>
      <a class="btn-link sec-btn" href="panele/zad7_d/wiring_guide.md">Checklista połączeń (.md)</a>
    </div>
  </div>
</div>

<footer>
  <p>Teoria Układów Cyfrowych (TUC) &#8226; Ćwiczenie 5: Synchroniczne automaty sekwencyjne</p>
</footer>
</body>
</html>
"""


def sync_artifacts(md_path: Path, html_path: Path) -> None:
    dest_lab5 = BRAIN_DIR / "lab5"
    dest_sch = dest_lab5 / "schematy"
    dest_pan = dest_lab5 / "panele"
    dest_sch.mkdir(parents=True, exist_ok=True)
    shutil.copy(md_path, dest_lab5)
    shutil.copy(html_path, dest_lab5)
    shutil.copy(md_path, BRAIN_DIR)
    shutil.copy(html_path, BRAIN_DIR)
    for f in SCHEMATY_DIR.glob("*.svg"):
        shutil.copy(f, dest_sch)
    if dest_pan.exists():
        shutil.rmtree(dest_pan)
    shutil.copytree(PANELE_DIR, dest_pan)
    print(f"Zsynchronizowano artefakty do {dest_lab5}")


def main() -> None:
    build_svgs()
    md_path = LAB5_DIR / "Rozwiazania_Cwiczenie_5.md"
    html_path = LAB5_DIR / "Rozwiazania_Cwiczenie_5.html"
    md_path.write_text(build_markdown(), encoding="utf-8")
    html_text = build_html()
    assert "__SVG_" not in html_text
    html_path.write_text(html_text, encoding="utf-8")
    print(f"Zapisano: {md_path.relative_to(ROOT)} oraz {html_path.relative_to(ROOT)}")
    sync_artifacts(md_path, html_path)


if __name__ == "__main__":
    main()
