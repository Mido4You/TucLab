#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import docx
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = docx.Document('lab12/Sprawozdanie_Cwiczenie_12.docx')

# Znajdź indeksy akapitów starego wstępu: od 'Wstęp' do akapitu przed 'Zadanie 1'
p_zad1_idx = None
p_intro_start_idx = None

for i, p in enumerate(doc.paragraphs):
    if "Wstęp" in p.text and p_intro_start_idx is None:
        p_intro_start_idx = i
    if "Zadanie 1" in p.text:
        p_zad1_idx = i
        break

print(f"Intro start idx: {p_intro_start_idx}, Zadanie 1 idx: {p_zad1_idx}")

# Usuń stare akapity wstępu
# W python-docx usuwanie akapitu: p._p.getparent().remove(p._p)
if p_intro_start_idx is not None and p_zad1_idx is not None:
    to_remove = doc.paragraphs[p_intro_start_idx:p_zad1_idx]
    for p in to_remove:
        p._p.getparent().remove(p._p)

# Teraz p_target to akapit 'Zadanie 1'
p_target = None
for p in doc.paragraphs:
    if "Zadanie 1" in p.text:
        p_target = p
        break

# Dodaj nowy prosty wstęp
# 1. Nagłówek
p_h = p_target.insert_paragraph_before()
p_h.paragraph_format.space_before = Pt(16)
p_h.paragraph_format.space_after = Pt(6)
p_h.paragraph_format.keep_with_next = True
r_h = p_h.add_run("Wstęp")
r_h.font.name = 'Noto Sans'
r_h.font.size = Pt(14)
r_h.font.bold = True

# 2. Założenie ćwiczenia
p_cel = p_target.insert_paragraph_before()
p_cel.paragraph_format.space_before = Pt(3)
p_cel.paragraph_format.space_after = Pt(6)
p_cel.paragraph_format.line_spacing = 1.15
p_cel.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
r_cel = p_cel.add_run(
    "Celem i założeniem ćwiczenia jest zapoznanie się z dedykowanymi metodami oraz narzędziami komputerowo wspomaganego "
    "projektowania (CAD) automatów cyfrowych. W ramach ćwiczenia zrealizowano trzy główne zadania projektowe: minimalizację "
    "słabo określonej funkcji logicznej wielu zmiennych, syntezę układów kombinacyjnych na bazie komutatorów oraz zaprojektowanie "
    "struktury licznika szeregowo-równoległego spełniającego wymagane warunki realizowalności."
)
r_cel.font.name = 'Noto Sans'
r_cel.font.size = Pt(11)

# 3. Użyte oprogramowanie
p_soft_hdr = p_target.insert_paragraph_before()
p_soft_hdr.paragraph_format.space_before = Pt(6)
p_soft_hdr.paragraph_format.space_after = Pt(4)
p_soft_hdr.paragraph_format.line_spacing = 1.15
r_sh = p_soft_hdr.add_run("Wszystkie zadania zrealizowano przy pomocy pakietu programów dydaktycznych:")
r_sh.font.name = 'Noto Sans'
r_sh.font.size = Pt(11)

soft_items = [
    ("KazKania (Kazakow)", "minimalizacja funkcji logicznej wielu zmiennych ze stanami nieokreślonymi metodą Kazakova."),
    ("DMUX-MUX", "synteza struktur logicznych na komutatorach (multiplekserach i demultiplekserach) z optymalizacją macierzową permutacji zmiennych adresowych."),
    ("SP-Counters (Liczniki)", "projektowanie struktury licznika szeregowo-równoległego na przerzutnikach synchronicznych typu D z wyznaczeniem funkcji sygnałów zegarowych i wzbudzeń.")
]

for name, desc in soft_items:
    p_item = p_target.insert_paragraph_before()
    p_item.paragraph_format.space_before = Pt(2)
    p_item.paragraph_format.space_after = Pt(3)
    p_item.paragraph_format.left_indent = Pt(18)
    p_item.paragraph_format.line_spacing = 1.15
    
    r_bullet = p_item.add_run("• ")
    r_bullet.font.name = 'Noto Sans'
    r_bullet.font.size = Pt(11)
    
    r_name = p_item.add_run(f"{name} - ")
    r_name.font.name = 'Noto Sans'
    r_name.font.size = Pt(11)
    r_name.font.bold = True
    
    r_desc = p_item.add_run(desc)
    r_desc.font.name = 'Noto Sans'
    r_desc.font.size = Pt(11)

# Pusty odstęp przed Zadaniem 1
p_space = p_target.insert_paragraph_before()
p_space.paragraph_format.space_before = Pt(4)
p_space.paragraph_format.space_after = Pt(4)

# Upewnij się, że w dokumencie nie ma żadnego em dash
for p in doc.paragraphs:
    for r in p.runs:
        if '—' in r.text or '–' in r.text:
            r.text = r.text.replace('—', '-').replace('–', '-')

doc.save('lab12/Sprawozdanie_Cwiczenie_12.docx')
print("Poprawiony wstęp zapisany w Sprawozdanie_Cwiczenie_12.docx!")
