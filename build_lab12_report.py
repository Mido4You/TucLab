#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generator kompletnego sprawozdania laboratoryjnego w formacie DOCX dla Ćwiczenia 12 (TUC).
Formatowanie oparte na wzorcu Cwiczenie6.docx / Cwiczenie6.pdf (Fizyka).
"""

import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        f'<w:top w:w="{top}" w:type="dxa"/>'
        f'<w:bottom w:w="{bottom}" w:type="dxa"/>'
        f'<w:left w:w="{left}" w:type="dxa"/>'
        f'<w:right w:w="{right}" w:type="dxa"/>'
        f'</w:tcMar>'
    )
    tcPr.append(tcMar)

def set_table_borders(table, color="D3D3D3", sz="4", val="single"):
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:bottom w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:left w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:right w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideH w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideV w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)

def build_docx():
    doc = docx.Document()
    
    # Ustawienia strony (A4, standardowe marginesy)
    for s in doc.sections:
        s.page_width = Inches(8.27)
        s.page_height = Inches(11.69)
        s.top_margin = Inches(0.9)
        s.bottom_margin = Inches(0.9)
        s.left_margin = Inches(0.9)
        s.right_margin = Inches(0.6)
        
    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Noto Sans'
    normal_style.font.size = Pt(11)
    normal_style.font.color.rgb = RGBColor(0x22, 0x22, 0x22)
    normal_style.paragraph_format.line_spacing = 1.15
    normal_style.paragraph_format.space_after = Pt(4)
    
    # ----------------------------------------------------
    # STRONA 1: METRYCZKA / STRONA TYTUŁOWA
    # ----------------------------------------------------
    p_pre = doc.add_paragraph()
    p_pre.paragraph_format.space_before = Pt(40)
    
    p_univ = doc.add_paragraph()
    p_univ.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_univ = p_univ.add_run("POLITECHNIKA WROCŁAWSKA\nWYDZIAŁ INFORMATYKI I TELEKOMUNIKACJI")
    r_univ.font.size = Pt(13)
    r_univ.font.bold = True
    r_univ.font.color.rgb = RGBColor(0x22, 0x22, 0x22)
    
    p_div = doc.add_paragraph()
    p_div.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_div.paragraph_format.space_after = Pt(50)
    
    p_course = doc.add_paragraph()
    p_course.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_course = p_course.add_run("TEORIA UKŁADÓW CYFROWYCH - LABORATORIUM")
    r_course.font.size = Pt(15)
    r_course.font.bold = True
    r_course.font.color.rgb = RGBColor(0x22, 0x22, 0x22)
    
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(10)
    p_title.paragraph_format.space_after = Pt(25)
    r_title = p_title.add_run("Sprawozdanie z Ćwiczenia 12\nElementy komputerowo wspomaganego projektowania automatów cyfrowych (CAD)")
    r_title.font.size = Pt(20)
    r_title.font.bold = True
    r_title.font.color.rgb = RGBColor(0x22, 0x22, 0x22)
    
    p_mode = doc.add_paragraph()
    p_mode.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_mode.paragraph_format.space_after = Pt(80)
    r_mode = p_mode.add_run("Tryb realizacji: Zdalny asynchroniczny (oprogramowanie dedykowane PZE)")
    r_mode.font.size = Pt(11)
    r_mode.font.italic = True
    
    # Tabela z danymi studenta
    table_meta = doc.add_table(rows=4, cols=2)
    table_meta.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(table_meta, "B0C4DE", "8")
    
    meta_data = [
        ("Kierunek / Grupa laboratoryjna:", "Informatyka Techniczna / INF"),
        ("Autor sprawozdania:", "Mikołaj Zimon"),
        ("Oprogramowanie projektowe:", "KazKania (Kazakow), DMUX-MUX, SP-Counters"),
        ("Data opracowania:", "Listopad 2026 r.")
    ]
    for idx, (label, val) in enumerate(meta_data):
        row = table_meta.rows[idx]
        cell_lbl, cell_val = row.cells[0], row.cells[1]
        cell_lbl.width = Inches(2.8)
        cell_val.width = Inches(3.8)
        set_cell_background(cell_lbl, "F1F5F9")
        set_cell_background(cell_val, "FFFFFF")
        set_cell_margins(cell_lbl, 120, 120, 150, 150)
        set_cell_margins(cell_val, 120, 120, 150, 150)
        
        p0 = cell_lbl.paragraphs[0]
        r0 = p0.add_run(label)
        r0.font.bold = True
        r0.font.size = Pt(10.5)
        
        p1 = cell_val.paragraphs[0]
        r1 = p1.add_run(val)
        r1.font.size = Pt(10.5)
        if idx == 1:
            r1.font.bold = True
            r1.font.color.rgb = RGBColor(0x22, 0x22, 0x22)
            
    doc.add_page_break()
    
    # ----------------------------------------------------
    # STRONA 2: OŚWIADCZENIE O SAMODZIELNOŚCI (Wzór PWr)
    # ----------------------------------------------------
    p_osw_title = doc.add_paragraph()
    p_osw_title.paragraph_format.space_before = Pt(40)
    p_osw_title.paragraph_format.space_after = Pt(20)
    p_osw_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_ot = p_osw_title.add_run("OŚWIADCZENIE O SAMODZIELNOŚCI PRZYGOTOWANIA SPRAWOZDANIA")
    r_ot.font.size = Pt(13)
    r_ot.font.bold = True
    r_ot.font.color.rgb = RGBColor(0x22, 0x22, 0x22)
    
    table_osw = doc.add_table(rows=3, cols=3)
    table_osw.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(table_osw, "457B9D", "12")
    
    # Merge first row across 3 columns
    cell_decl = table_osw.rows[0].cells[0]
    cell_decl.merge(table_osw.rows[0].cells[1])
    cell_decl.merge(table_osw.rows[0].cells[2])
    set_cell_background(cell_decl, "F8FAFC")
    set_cell_margins(cell_decl, 200, 200, 200, 200)
    
    p_d = cell_decl.paragraphs[0]
    p_d.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r_d = p_d.add_run(
        "Oświadczam, że niniejsze sprawozdanie zostało przygotowane samodzielnie i nie zawiera "
        "nieoznaczonych zapożyczeń z cudzych prac. Narzędzia komputerowe oraz sztuczna inteligencja, "
        "jeśli zostały użyte, miały wyłącznie charakter pomocniczy i zostały odpowiednio oznaczone w tekście. "
        "Ponoszę pełną odpowiedzialność za treść sprawozdania, poprawność merytoryczną oraz za poszanowanie praw autorskich."
    )
    r_d.font.size = Pt(10.5)
    r_d.font.italic = True
    
    # Header row
    hdr_cells = table_osw.rows[1].cells
    hdr_cells[0].width = Inches(0.8)
    hdr_cells[1].width = Inches(3.6)
    hdr_cells[2].width = Inches(2.2)
    for c, text in zip(hdr_cells, ["Lp.", "Imię i nazwisko", "Podpis"]):
        set_cell_background(c, "E2E8F0")
        set_cell_margins(c, 100, 100, 120, 120)
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(text)
        r.font.bold = True
        r.font.size = Pt(10.5)
        
    # Student row
    row_cells = table_osw.rows[2].cells
    set_cell_margins(row_cells[0], 120, 120, 120, 120)
    set_cell_margins(row_cells[1], 120, 120, 120, 120)
    set_cell_margins(row_cells[2], 120, 120, 120, 120)
    row_cells[0].paragraphs[0].add_run("1.").font.size = Pt(10.5)
    row_cells[0].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_nm = row_cells[1].paragraphs[0].add_run("Mikołaj Zimon")
    r_nm.font.size = Pt(10.5)
    r_nm.font.bold = True
    row_cells[2].paragraphs[0].add_run("").font.size = Pt(10.5)
    
    doc.add_page_break()
    
    # ----------------------------------------------------
    # TREŚĆ WŁAŚCIWA SPRAWOZDANIA
    # ----------------------------------------------------
    def add_sec_heading(title):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(18)
        p.paragraph_format.space_after = Pt(8)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(title)
        r.font.size = Pt(14)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0x22, 0x22, 0x22)
        return p

    def add_sub_heading(title):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(title)
        r.font.size = Pt(12)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0x22, 0x22, 0x22)
        return p

    def add_img(path, caption, width=Inches(5.8)):
        if os.path.exists(path):
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(8)
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.keep_with_next = True
            run = p.add_run()
            run.add_picture(path, width=width)
            
            p_cap = doc.add_paragraph()
            p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_cap.paragraph_format.space_before = Pt(2)
            p_cap.paragraph_format.space_after = Pt(10)
            r_cap = p_cap.add_run(caption)
            r_cap.font.size = Pt(9.5)
            r_cap.font.italic = True
            r_cap.font.color.rgb = RGBColor(0x22, 0x22, 0x22)

    def add_commentary(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(6)
        p.paragraph_format.space_after = Pt(8)
        p.paragraph_format.left_indent = Inches(0.2)
        r_lbl = p.add_run("Komentarz analityczny (analiza pracy algorytmu):\n")
        r_lbl.font.bold = True
        r_lbl.font.size = Pt(10.5)
        r_lbl.font.color.rgb = RGBColor(0x22, 0x22, 0x22)
        r_txt = p.add_run(text)
        r_txt.font.size = Pt(10.5)

    # 1. Cel ćwiczenia
    add_sec_heading("1. Cel i zakres ćwiczenia")
    p_cel = doc.add_paragraph(
        "Celem ćwiczenia jest zapoznanie się z komputerowymi metodami wspomagania projektowania automatów cyfrowych (CAD) "
        "oraz weryfikacja algorytmów stosowanych w automatycznej syntezie struktur logicznych. "
        "Zakres ćwiczenia obejmuje trzy kluczowe zagadnienia:\n"
        "1. Minimalizację funkcji słabo określonej wielu zmiennych przy użyciu programowej implementacji algorytmu Kazakova (program KazKania).\n"
        "2. Syntezę struktur logicznych w oparciu o komutatory (multipleksery i demultipleksery) dla zminimalizowanego wyrażenia logicznego (program DMUX-MUX).\n"
        "3. Projektowanie struktury licznika szeregowo-równoległego z optymalizacją sygnałów taktujących i informacyjnych (program SP-Counters)."
    )
    p_cel.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    # 2. Zadanie 1
    add_sec_heading("2. Zadanie 1: Minimalizacja funkcji logicznej metodą Kazakova (Program KazKania)")
    add_sub_heading("2.1. Treść zadania i wytyczne projektowe")
    doc.add_paragraph(
        "Zgodnie z instrukcją laboratoryjną przygotowano własną unikalną definicję funkcji logicznej podlegającej minimalizacji, "
        "spełniającą następujące wytyczne:\n"
        "• Liczba zmiennych wejściowych: n = 6 (zmienne X5, X4, X3, X2, X1, X0),\n"
        "• Liczba składników jedynki (elementarnych implikantów): przynajmniej 5 (wybrano 6 składników),\n"
        "• Liczba czynników zera (elementarnych implicentów): przynajmniej 5 (wybrano 6 czynników),\n"
        "• Pozostałe 52 kombinacje spośród 2^6 = 64 stanowią stany nieokreślone (don't care, Ø),\n"
        "• W postaci minimalnej sumy iloczynów (SOP) żaden iloczyn nie może być pojedynczą zmienną oraz żadna ze zmiennych "
        "nie może ulec całkowitej redukcji (wszystkie 6 zmiennych musi występować w wyrażeniu końcowym)."
    )
    
    add_sub_heading("2.2. Definicja wejściowa funkcji logicznej")
    # Tabela mintermów i maksytermów
    t_z1 = doc.add_table(rows=7, cols=4)
    t_z1.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_z1)
    
    z1_headers = ["Lp.", "Składniki jedynki (F = 1) [Mintermy]", "Lp.", "Czynniki zera (F = 0) [Maksytermy]"]
    for idx, c in enumerate(t_z1.rows[0].cells):
        set_cell_background(c, "E2E8F0")
        set_cell_margins(c, 80, 80, 100, 100)
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run(z1_headers[idx]).font.bold = True
        
    z1_rows = [
        ("1", "m50 = (110010)₂ = X5·X4·~X3·~X2·X1·~X0", "1", "M18 = (010010)₂ = ~X5·X4·~X3·~X2·X1·~X0"),
        ("2", "m53 = (110101)₂ = X5·X4·~X3·X2·~X1·X0", "2", "M37 = (100101)₂ = X5·~X4·~X3·X2·~X1·X0"),
        ("3", "m46 = (101110)₂ = X5·~X4·X3·X2·X1·~X0", "3", "M58 = (111010)₂ = X5·X4·X3·~X2·X1·~X0"),
        ("4", "m7  = (000111)₂ = ~X5·~X4·~X3·X2·X1·X0", "4", "M42 = (101010)₂ = X5·~X4·X3·~X2·X1·~X0"),
        ("5", "m25 = (011001)₂ = ~X5·X4·X3·~X2·~X1·X0", "5", "M5  = (000101)₂ = ~X5·~X4·~X3·X2·~X1·X0"),
        ("6", "m11 = (001011)₂ = ~X5·~X4·X3·~X2·X1·X0", "6", "M24 = (011000)₂ = ~X5·X4·X3·~X2·~X1·~X0")
    ]
    for r_idx, row_data in enumerate(z1_rows, start=1):
        for c_idx, val in enumerate(row_data):
            cell = t_z1.rows[r_idx].cells[c_idx]
            set_cell_margins(cell, 60, 60, 80, 80)
            p = cell.paragraphs[0]
            if c_idx in [0, 2]:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.add_run(val).font.size = Pt(9.5)

    add_img("lab12/schematy/zad1_1_definicja.png", "Rysunek 1.1: Okno programu Kazakow z wprowadzonymi parametrami i definicją funkcji 6 zmiennych")
    
    add_sub_heading("2.3. Przebieg minimalizacji i wyniki")
    add_img("lab12/schematy/zad1_wynik.png", "Rysunek 1.2: Wynik minimalizacji metodą Kazakova - zbiór implikantów prostych i postać minimalna")
    
    # Tabela implikantów
    t_imp = doc.add_table(rows=6, cols=5)
    t_imp.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_imp)
    imp_hdrs = ["Nr", "Implikant prosty", "Zapis iloczynowy", "Pokrywane mintermy", "Status w pokryciu"]
    for idx, c in enumerate(t_imp.rows[0].cells):
        set_cell_background(c, "E2E8F0")
        set_cell_margins(c, 80, 80, 100, 100)
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run(imp_hdrs[idx]).font.bold = True
        
    imp_data = [
        ("1", "X5 X4 ~X3", "X5·X4·~X3", "m50 (1), m53 (2)", "ISTOTNY (Essential) - włączony do rozwiązania"),
        ("2", "X3 X2", "X3·X2", "m46 (3)", "ODRZUCONY (Redundantny) - nadmiarowy"),
        ("3", "X2 X1", "X2·X1", "m46 (3), m7 (4)", "ISTOTNY (Essential) - włączony do rozwiązania"),
        ("4", "X4 X0", "X4·X0", "m53 (2), m25 (5)", "ODRZUCONY (Redundantny) - nadmiarowy"),
        ("5", "X3 X0", "X3·X0", "m25 (5), m11 (6)", "ISTOTNY (Essential) - włączony do rozwiązania")
    ]
    for r_idx, row_data in enumerate(imp_data, start=1):
        is_ess = "ISTOTNY" in row_data[4]
        for c_idx, val in enumerate(row_data):
            cell = t_imp.rows[r_idx].cells[c_idx]
            set_cell_margins(cell, 60, 60, 80, 80)
            if is_ess:
                set_cell_background(cell, "F0FDF4")
            p = cell.paragraphs[0]
            if c_idx in [0, 4]:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(val)
            r.font.size = Pt(9.5)
            if is_ess and c_idx == 4:
                r.font.bold = True
                r.font.color.rgb = RGBColor(0x16, 0x65, 0x34)
            elif not is_ess and c_idx == 4:
                r.font.color.rgb = RGBColor(0x99, 0x1B, 0x1B)

    p_res1 = doc.add_paragraph()
    p_res1.paragraph_format.space_before = Pt(8)
    p_res1.paragraph_format.space_after = Pt(8)
    r_r1 = p_res1.add_run("Końcowe zminimalizowane wyrażenie logiczne (pokrycie minimalne {1, 3, 5}):\n")
    r_r1.font.bold = True
    r_r1_f = p_res1.add_run("F = X5·X4·~X3 + X2·X1 + X3·X0")
    r_r1_f.font.size = Pt(13)
    r_r1_f.font.bold = True
    r_r1_f.font.color.rgb = RGBColor(0x22, 0x22, 0x22)

    add_commentary(
        "1. Zasada działania algorytmu Kazakova dla funkcji słabo określonych:\n"
        "W przeciwieństwie do klasycznej metody Quine'a-McCluskeya generującej wszystkie możliwe implikanty proste poprzez "
        "systematyczne sklejanie sąsiednich mintermów, metoda Kazakova dedykowana jest funkcjom wielu zmiennych o dużej liczbie "
        "stanów nieokreślonych (w naszym zadaniu aż 52 stany Ø). Algorytm bierze po kolei każdy zdefiniowany składnik jedynki "
        "i bada możliwość redukcji kolejnych literałów w zadanym kierunku przeszukiwania, weryfikując jedynie, czy utworzony sześcian "
        "nie pokrywa żadnego ze zdefiniowanych czynników zera (maksytermów). Dzięki temu eliminacja literałów następuje niezwykle szybko.\n\n"
        "2. Uzasadnienie odrzucenia implikantów 2 (X3·X2) i 4 (X4·X0):\n"
        "• Implikant 1 (X5·X4·~X3) jest implikantem bezwzględnie istotnym, ponieważ jako jedyny pokrywa minterm m50.\n"
        "• Implikant 3 (X2·X1) jest implikantem bezwzględnie istotnym, ponieważ jako jedyny pokrywa minterm m7 (dla którego X3=0, X0=1).\n"
        "• Implikant 5 (X3·X0) jest implikantem bezwzględnie istotnym, ponieważ jako jedyny pokrywa minterm m11 (dla którego X5=0, X2=0).\n"
        "Utworzony zbiór implikantów istotnych {1, 3, 5} pokrywa łącznie mintermy: m50 (przez 1), m53 (przez 1), m46 (przez 3), "
        "m7 (przez 3), m25 (przez 5) oraz m11 (przez 5). Zatem wszystkie mintermy zostały w pełni pokryte!\n"
        "Implikant 2 (X3·X2) pokrywał wyłącznie minterm m46 (już pokryty przez implikant 3), a implikant 4 (X4·X0) pokrywał "
        "mintermy m53 i m25 (już pokryte odpowiednio przez 1 i 5). Z tego względu implikanty 2 i 4 stanowiły nadmiarowość "
        "i zostały prawidłowo odrzucone przez procedurę minimalnego pokrycia.\n\n"
        "3. Weryfikacja warunków zadania:\n"
        "Wszystkie iloczyny mają długość co najmniej dwóch zmiennych (długości: 3, 2, 2). Zmienne występujące w iloczynach to:\n"
        "X5, X4, X3 (z pierwszego składnika), X2, X1 (z drugiego) oraz X3, X0 (z trzeciego). Suma zbiorów zmiennych daje "
        "{X5, X4, X3, X2, X1, X0} - wszystkie 6 zmiennych występuje w rozwiązaniu, żadna nie uległa całkowitej redukcji."
    )

    # 3. Zadanie 2
    add_sec_heading("3. Zadanie 2: Realizacja funkcji na komutatorach (Program DMUX-MUX)")
    add_sub_heading("3.1. Treść zadania i postać wprowadzona")
    doc.add_paragraph(
        "Zminimalizowane wyrażenie uzyskane metodą Kazakova przeniesiono do programu DMUX-MUX w postaci literałowej:\n"
        "x5x4~x3 + x2x1 + x3x0\n"
        "Wygenerowano pięć wymaganych struktur sprzętowych z wykorzystaniem bazy bramek NAND:"
    )

    add_sub_heading("3.2. Schematy wygenerowanych struktur logicznych")
    add_img("lab12/schematy/zad2_1_mux16_nand.png", "Rysunek 2.1: Struktura (a) - Multiplekser 16-bitowy (16:1) z bramkami NAND")
    add_img("lab12/schematy/zad2_2_mux8_nand.png", "Rysunek 2.2: Struktura (b) - Multiplekser 8-bitowy (8:1) z bramkami NAND")
    add_img("lab12/schematy/zad2_3_mux4_nand.png", "Rysunek 2.3: Struktura (c) - Multiplekser 4-bitowy (4:1) z bramkami NAND")
    add_img("lab12/schematy/zad2_4a_dmux8_mux8.png", "Rysunek 2.4a: Struktura (d1) - Pierwszy wariant DMUX-MUX (DMUX 1:8 + MUX 8:1)")
    add_img("lab12/schematy/zad2_4b_dmux16_mux4.png", "Rysunek 2.4b: Struktura (d2) - Drugi wariant DMUX-MUX (DMUX 1:16 + MUX 4:1)")
    add_img("lab12/schematy/zad2_5_drzewo_mux4.png", "Rysunek 2.5: Struktura (e) - Drzewo multiplekserów 4-bitowych (Tree of 4-bit MUXes)")

    add_commentary(
        "1. Zasada podziału zmiennych na adresowe i informacyjne:\n"
        "W komutatorze realizującym funkcję kombinacyjną n zmiennych, wejścia adresowe k-bitowego multipleksera (k = log₂ M) "
        "dokonują podziału przestrzeni zmiennych na 2^k podfunkcji resztkowych, które muszą zostać podane na wejścia danych D₀...D_{M-1}.\n"
        "• Dla MUX 16:1 (Rys. 2.1): k=4 linie adresowe (A3..A0 podłączone do zmiennych x3, x5, x4, x2). Na wejścia danych podawane są "
        "stałe logiczne 0 (GND), 1 (VCC) lub proste literały/bramki zależne od pozostałych 2 zmiennych (x1, x0). Bramki NAND generują "
        "iloczyny resztkowe dla wybranych gałęzi.\n"
        "• Dla MUX 8:1 (Rys. 2.2): k=3 linie adresowe (x3, x5, x4). Pozostałe 3 zmienne (x2, x1, x0) wymagają bardziej rozbudowanej "
        "sieci bramek NAND na wejściach informacyjnych.\n"
        "• Dla MUX 4:1 (Rys. 2.3): k=2 linie adresowe (x3, x5). Na wejścia danych wprowadzana jest logika kombinacyjna aż 4 zmiennych, "
        "co wymusza kaskadowe łączenie bramek NAND i inwerterów.\n\n"
        "2. Wpływ metody macierzowej na redukcję liczby bramek:\n"
        "Program DMUX-MUX stosuje optymalizację macierzową kolejności zmiennych sterujących. Dzięki permutacji przypisania zmiennych "
        "do linii adresowych (np. umieszczenie zmiennej x3 i x5 na wejściach adresowych) maksymalizowana jest liczba wejść informacyjnych "
        "będących bezpośrednio stanami stałymi (0 lub 1) lub pojedynczymi literałami. Zauważmy, że w strukturze MUX 16:1 aż 12 wejść "
        "danych podłączonych jest bezpośrednio do szyn sygnałowych bez żadnych bramek pośredniczących!\n\n"
        "3. Analiza drzewa komutatorów i struktur DMUX-MUX:\n"
        "• Drzewo MUX 4-bitowych (Rys. 2.5) jest strukturą unikalną, ponieważ CAŁKOWICIE eliminuje bramki logiczne. Całość funkcji logicznej "
        "została zrealizowana wyłącznie na komutatorach 4:1 i 2:1, gdzie wejścia danych pierwszego stopnia podłączone są do stałych 0, 1 "
        "lub bezpośrednich sygnałów x0, x1. Jest to ogromna zaleta w technologii FPGA i ASIC, gdzie bloki LUT są komutatorami.\n"
        "• Struktury DMUX-MUX (Rys. 2.4a i 2.4b) wykorzystują demultiplekser jako wstępny dekoder mintermów wybranych zmiennych, a "
        "multiplekser jako selektor bloków logicznych. Wariant z DMUX 1:16 + MUX 4:1 redukuje opóźnienia wielostopniowe kosztem szerszego "
        "dekodera wejściowego."
    )

    # 4. Zadanie 3
    add_sec_heading("4. Zadanie 3: Projektowanie licznika szeregowo-równoległego (Program SP-Counters)")
    add_sub_heading("4.1. Treść zadania i specyfikacja cyklu")
    doc.add_paragraph(
        "Zgodnie z wymaganiami zadania przygotowano unikalną definicję cyklu zliczania licznika:\n"
        "• Liczba bitów licznika: 4 (wyjścia Q3, Q2, Q1, Q0),\n"
        "• Długość cyklu: 6 stanów (L ≥ 5),\n"
        "• Cykl jest nieliniowy i nie stanowi sekwencyjnego ciągu liczb binarnych,\n"
        "• Typ przerzutnika: typ D z wyzwalaniem zboczem narastającym (ET+, Edge-Triggered Positive),\n"
        "• Struktura wynikowa: szeregowo-równoległa (przynajmniej jeden stopień równoległy i jeden szeregowy).\n\n"
        "Zaprojektowany cykl zliczania (kolejne stany w cyklu):\n"
        "S₀(2) → S₁(5) → S₂(12) → S₃(10) → S₄(8) → S₅(3) → S₀(2)"
    )

    # Tabela cyklu
    t_cyk = doc.add_table(rows=7, cols=6)
    t_cyk.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_cyk)
    cyk_hdrs = ["Stan", "Wartość dziesiętna", "Q3", "Q2", "Q1", "Q0"]
    for idx, c in enumerate(t_cyk.rows[0].cells):
        set_cell_background(c, "E2E8F0")
        set_cell_margins(c, 80, 80, 100, 100)
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run(cyk_hdrs[idx]).font.bold = True
        
    cyk_rows = [
        ("S₀", "2", "0", "0", "1", "0"),
        ("S₁", "5", "0", "1", "0", "1"),
        ("S₂", "12", "1", "1", "0", "0"),
        ("S₃", "10", "1", "0", "1", "0"),
        ("S₄", "8", "1", "0", "0", "0"),
        ("S₅", "3", "0", "0", "1", "1")
    ]
    for r_idx, row_data in enumerate(cyk_rows, start=1):
        for c_idx, val in enumerate(row_data):
            cell = t_cyk.rows[r_idx].cells[c_idx]
            set_cell_margins(cell, 60, 60, 80, 80)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.add_run(val).font.size = Pt(10)

    add_sub_heading("4.2. Dokumentacja kroków syntezy w programie SP-Counters")
    add_img("lab12/schematy/zad3_1_parametry.png", "Rysunek 3.1: Parametry początkowe licznika i wprowadzona tabela cyklu KOD")
    add_img("lab12/schematy/zad3_2_warunek1.png", "Rysunek 3.2: Etap 1 - Sprawdzenie Warunku 1 i podział na stopnie równoległe (zielone Q1, Q0) i szeregowe (czerwone Q3, Q2)")
    add_img("lab12/schematy/zad3_3_warunek2.png", "Rysunek 3.3: Etap 2 - Weryfikacja Warunku 2 (aktywność stopni równoległych w każdym takcie zegara)")
    add_img("lab12/schematy/zad3_4_zegary.png", "Rysunek 3.4: Etap 3 - Wyznaczenie stanów sygnałów taktujących C3 i C2 dla stopni szeregowych")
    add_img("lab12/schematy/zad3_5_syg_informacyjne.png", "Rysunek 3.5: Etap 4 - Wyznaczenie funkcji wzbudzeń sygnałów informacyjnych D dla wszystkich stopni")
    add_img("lab12/schematy/zad3_6_minimalizacja.png", "Rysunek 3.6: Etap 5 - Minimalizacja funkcji wzbudzeń metodą siatek Karnaugha")
    add_img("lab12/schematy/zad3_7_podsumowanie.png", "Rysunek 3.7: Etap 6 - Końcowe podsumowanie syntezy: zminimalizowane równania wzbudzeń i sygnałów zegarowych")

    add_sub_heading("4.3. Zestawienie zsyntetyzowanych funkcji wzbudzeń")
    doc.add_paragraph(
        "Zgodnie z podsumowaniem syntezy uzyskano następujące minimalne równania logiczne sterujące przerzutnikami typu D (ET+):\n"
        "• Stopień Q3 (szeregowy):\n"
        "   C₃ = Q₂·~Q₀ + Q₁·Q₀\n"
        "   D₃ = Q₂\n\n"
        "• Stopień Q2 (szeregowy):\n"
        "   C₂ = ~Q₁·Q₀ + Q₃·Q₁\n"
        "   D₂ = ~Q₃\n\n"
        "• Stopień Q1 (równoległy):\n"
        "   C₁ = x  (zegar systemowy)\n"
        "   D₁ = ~Q₁·~Q₀ + Q₁·Q₀\n\n"
        "• Stopień Q0 (równoległy):\n"
        "   C₀ = x  (zegar systemowy)\n"
        "   D₀ = ~Q₃·~Q₀ + ~Q₂·~Q₁"
    )

    add_commentary(
        "1. Teoretyczna zasada realizacji licznika szeregowo-równoległego:\n"
        "W tradycyjnych licznikach równoległych wszystkie przerzutniki taktowane są jednym sygnałem zegara systemowego (C=x), "
        "co eliminuje zjawisko tętnienia (ripple effect), lecz wymaga rozbudowanej logiki kombinacyjnej dla wejść informacyjnych. "
        "W licznikach czysto szeregowych z kolei sygnał zegarowy kolejnego stopnia generowany jest z wyjścia stopnia poprzedniego, "
        "co powoduje kumulację opóźnień propagacji i stwarza ryzyko wystąpienia hazardu dynamicznego. "
        "Struktura szeregowo-równoległa łączy zalety obu podejść: wybrane stopnie pracują synchronicznie (równolegle), a pozostałe "
        "są wyzwalane asynchronicznie (szeregowo) funkcjami logicznymi wyjść automatu.\n\n"
        "2. Analityczna weryfikacja Warunku 1:\n"
        "Warunek 1 wyklucza z realizacji szeregowej te stopnie, na których w 3 kolejnych stanach cyklu pojawia się pojedynczy impuls: "
        "sekwencja 0 → 1 → 0 lub 1 → 0 → 1. Taki stan wymagałby wyzwolenia i natychmiastowego powrotu, co jest niemożliwe do stabilnego "
        "wysterowania zboczem z innego przerzutnika bez dodatkowego zegara.\n"
        "• Wyjście Q3: ciąg [0, 0, 1, 1, 1, 0] - brak oscylacji 0→1→0 i 1→0→1. Może być realizowane SZEREGOWO (kolor czerwony).\n"
        "• Wyjście Q2: ciąg [0, 1, 1, 0, 0, 0] - brak oscylacji 0→1→0 i 1→0→1. Może być realizowane SZEREGOWO (kolor czerwony).\n"
        "• Wyjście Q1: ciąg [1, 0, 0, 1, 0, 1] - występuje sekwencja 0 → 1 → 0 (stany S₂→S₃→S₄). Musi być RÓWNOLEGŁE (kolor zielony).\n"
        "• Wyjście Q0: ciąg [0, 1, 0, 0, 0, 1] - występuje sekwencja 0 → 1 → 0 (stany S₀→S₁→S₂). Musi być RÓWNOLEGŁE (kolor zielony).\n"
        "Dzięki temu uzyskaliśmy pożądany, zrównoważony podział: dwa stopnie równoległe (Q1, Q0) i dwa szeregowe (Q3, Q2).\n\n"
        "3. Analityczna weryfikacja Warunku 2:\n"
        "Warunek 2 wymaga, aby przy każdym kolejnym przejściu automatu przynajmniej jeden stopień równoległy zmieniał swój stan. "
        "Ponieważ zegary stopni szeregowych (C₃ i C₂) są funkcjami wyjść automatu, zmiana stanu przerzutnika szeregowego może nastąpić "
        "WYŁĄCZNIE wtedy, gdy nastąpi zmiana na stopniu równoległym. Brak zmiany na stopniach równoległych oznaczałby brak zbocza taktującego "
        "i zablokowanie całego automatu. Analiza każdego z 6 przejść naszego cyklu wykazała zmianę Q1 lub Q0 w każdym kroku, "
        "co potwierdziła zielona plansza kreatora (Rys. 3.3).\n\n"
        "4. Analiza sygnałów zegarowych C i wzbudzeń D:\n"
        "Dla wyzwalania zboczem narastającym (ET+), zbocze aktywne pojawia się przy przejściu sygnału zegarowego z 0 na 1. "
        "Przerzutnik Q3 zmienia stan przy przejściach S₁→S₂ oraz S₄→S₅. Program dobrał funkcję zegarową C₃ = Q₂·~Q₀ + Q₁·Q₀, która "
        "generuje zbocze narastające dokładnie w tych dwóch chwilach! Co więcej, dzięki asynchronicznemu taktowaniu, funkcja wejścia "
        "danych uprościła się do postaci pojedynczej zmiennej: D₃ = Q₂ oraz D₂ = ~Q₃, co stanowi ogromną oszczędność bramek logicznych."
    )

    # 5. Podsumowanie
    add_sec_heading("5. Podsumowanie i wnioski końcowe")
    p_pod = doc.add_paragraph(
        "1. Ćwiczenie laboratoryjne pozwoliło na praktyczne przetestowanie narzędzi wspomagających komputerowe projektowanie "
        "automatów cyfrowych (CAD) na przykładzie algorytmu Kazakova, syntezy komutatorowej w programie DMUX-MUX oraz kreatora "
        "liczników szeregowo-równoległych SP-Counters.\n"
        "2. Metoda Kazakova okazała się wysoce efektywna dla zdefiniowanej funkcji 6 zmiennych o 52 stanach nieokreślonych. "
        "W przeciwieństwie do siatek Karnaugha, które dla n ≥ 5 stają się nieczytelne, zaimplementowany algorytm szybko wyznaczył "
        "optymalne pokrycie minimalne {1, 3, 5}, prawidłowo odrzucając zbędne implikanty proste.\n"
        "3. Analiza realizacji komutatorowych w programie DMUX-MUX dowiodła, że dobór kolejności zmiennych na liniach adresowych "
        "(metoda macierzowa) ma decydujący wpływ na liczbę dodatkowych bramek logicznych. Szczególnie korzystna okazała się struktura "
        "drzewa multiplekserów 4-bitowych, która w całości wyeliminowała konieczność stosowania bramek zewnętrznych.\n"
        "4. Projekt licznika w programie SP-Counters wykazał poprawność teoretycznych założeń Warunku 1 i Warunku 2 dla struktur "
        "szeregowo-równoległych. Wydzielenie stopni szybkozmiennych (Q1, Q0) jako równoległych oraz stopni wolnozmiennych (Q3, Q2) "
        "jako szeregowych pozwoliło na zminimalizowanie funkcji wzbudzeń wejść informacyjnych (D₃ = Q₂, D₂ = ~Q₃) przy zachowaniu "
        "pełnej stabilności cyklu zliczania."
    )
    p_pod.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    # Zapis pliku DOCX
    out_path = "lab12/Sprawozdanie_Cwiczenie_12.docx"
    doc.save(out_path)
    print(f"Plik wygenerowany pomyślnie: {out_path}")

if __name__ == "__main__":
    build_docx()
