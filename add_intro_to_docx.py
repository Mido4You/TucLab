#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Wstawia sekcję 'Wstęp teoretyczny' przed Zadaniem 1 w pliku Sprawozdanie_Cwiczenie_12.docx.
Bez em dash, bez kolorów w tytułach, z pełnym zachowaniem dotychczasowych edycji użytkownika.
"""

import docx
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = docx.Document('lab12/Sprawozdanie_Cwiczenie_12.docx')

# Znajdź akapit Zadania 1
p_target = None
for p in doc.paragraphs:
    if "Zadanie 1" in p.text:
        p_target = p
        break

if not p_target:
    print("Nie znaleziono akapitu Zadania 1!")
    exit(1)

def add_p_before(text="", is_heading=False, is_subheading=False, keep_with_next=False):
    p = p_target.insert_paragraph_before()
    p.paragraph_format.line_spacing = 1.15
    if is_heading:
        p.paragraph_format.space_before = Pt(18)
        p.paragraph_format.space_after = Pt(8)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(text)
        r.font.name = 'Noto Sans'
        r.font.size = Pt(14)
        r.font.bold = True
    elif is_subheading:
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(text)
        r.font.name = 'Noto Sans'
        r.font.size = Pt(12)
        r.font.bold = True
    else:
        p.paragraph_format.space_before = Pt(3)
        p.paragraph_format.space_after = Pt(6)
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        r = p.add_run(text)
        r.font.name = 'Noto Sans'
        r.font.size = Pt(11)
    return p

# 1. Nagłówek główny wstępu
add_p_before("Wstęp teoretyczny", is_heading=True)

# 2. Akapity wstępu
add_p_before(
    "Projektowanie nowoczesnych automatów i układów cyfrowych opiera się w przeważającej mierze na systemach komputerowo "
    "wspomaganego projektowania (ang. Computer-Aided Design - CAD). Narzędzia te umożliwiają automatyzację procesu syntezy logicznej, "
    "optymalizację struktur układowych pod kątem minimalizacji liczby elementów oraz weryfikację poprawności działania gotowych projektów. "
    "W klasycznej technice cyfrowej metody manualne, takie jak siatki Karnaugha, charakteryzują się wysoką czytelnością, jednak "
    "ich stosowalność jest ograniczona do funkcji co najwyżej 4-5 zmiennych ze względu na konieczność ludzkiego dostrzegania "
    "geometrycznych wzorców sąsiedztwa. W przypadku struktur o większej liczbie zmiennych wejściowych (n >= 6) nieodzowne stają się "
    "ścisłe, algorytmiczne metody minimalizacji i syntezy, które można zaimplementować programowo."
)

add_p_before("Metoda Kazakova do minimalizacji funkcji słabo określonych", is_subheading=True)
add_p_before(
    "Klasyczny algorytm Quine'a-McCluskeya pozwala na jednoznaczne wyznaczenie wszystkich implikantów prostych, jednak przy rosnącej liczbie "
    "zmiennych złożoność obliczeniowa gwałtownie wzrasta. W praktyce inżynierskiej wiele funkcji to funkcje słabo określone, charakteryzujące "
    "się dużą liczbą stanów nieokreślonych (tzw. stanów obojętnych, don't care, oznaczanych jako Ø). Do takich zagadnień dedykowana jest metoda "
    "Kazakova. Algorytm ten nie generuje pełnego zbioru wszystkich implikantów prostych, lecz dla każdego zdefiniowanego składnika jedynki "
    "(mintermu) poszukuje pokrywającego go implikanta prostego poprzez sukcesywną eliminację kolejnych literałów w zadanym kierunku przeszukiwania. "
    "Kluczowym warunkiem poprawności redukcji jest brak pokrycia jakiegokolwiek ze zdefiniowanych czynników zera (maksytermów). W zależności od "
    "wybranego kierunku przeszukiwania (od zmiennych najbardziej znaczących do najmniej znaczących lub odwrotnie) uzyskuje się różne podzbiory "
    "implikantów prostych. Końcowe wyrażenie minimalne w postaci sumy iloczynów (SOP) wyznaczane jest poprzez rozwiązanie problemu minimalnego "
    "pokrycia zbioru mintermów."
)

add_p_before("Synteza układów na komutatorach (multiplekserach i demultiplekserach)", is_subheading=True)
add_p_before(
    "Komutatory logiczne stanowią podstawowe bloki selekcji i dystrybucji danych w technice cyfrowej. Zgodnie z twierdzeniem o dekompozycji "
    "Shannona, dowolną funkcję n zmiennych można zrealizować za pomocą multipleksera (MUX) o k liniach adresowych, gdzie k zmiennych steruje "
    "wejściami adresowymi komutatora, a na 2^k wejść danych podawane są funkcje resztkowe zależne od pozostałych n - k zmiennych. "
    "W procesie syntezy istotną rolę odgrywa tzw. metoda macierzowa, która poprzez permutację przypisania zmiennych do linii adresowych "
    "pozwala zmaksymalizować liczbę wejść informacyjnych podłączonych na stałe do masy (0), zasilania (1) lub pojedynczych literałów, "
    "co bezpośrednio przekłada się na drastyczną redukcję liczby zewnętrznych bramek logicznych. Realizacje mogą przyjmować postać pojedynczych "
    "komutatorów z bramkami (NAND/NOR), struktur kaskadowych DMUX-MUX (gdzie demultiplekser pełni rolę wstępnego dekodera podfunkcji), "
    "bądź jednorodnych drzew multiplekserów, które całkowicie eliminują potrzebę stosowania bramek zewnętrznych i stanowią koncepcyjny "
    "odpowiednik bloków tablicowych LUT (Look-Up Table) powszechnie stosowanych w układach FPGA."
)

add_p_before("Projektowanie liczników o strukturze szeregowo-równoległej", is_subheading=True)
add_p_before(
    "W automatach sekwencyjnych liczniki mogą być realizowane jako synchroniczne (równoległe) lub asynchroniczne (szeregowe). W licznikach "
    "równoległych wszystkie stopnie taktowane są wspólnym zegarem systemowym, co eliminuje tętnienie sygnału, lecz wymaga rozbudowanej "
    "kombinacyjnej sieci wzbudzeń. W licznikach szeregowych wyjścia poprzednich stopni sterują zegarami kolejnych, co redukuje liczbę "
    "bramek, ale kumuluje opóźnienia propagacji. Struktura szeregowo-równoległa stanowi kompromis: część stopni taktowana jest synchronicznie "
    "zegarem głównym (stopnie równoległe), a część asynchronicznie zboczami sygnałów wyjściowych automatu (stopnie szeregowe).\n"
    "Realizowalność takiej struktury wymaga bezwzględnego spełnienia dwóch warunków:\n"
    "1. Warunek 1: Ze stopni szeregowych wyklucza się przerzutniki, na których w trzech kolejnych stanach zliczania pojawia się pojedynczy impuls "
    "(sekwencja 0 -> 1 -> 0 lub 1 -> 0 -> 1); stopnie te muszą pracować równolegle.\n"
    "2. Warunek 2: Każdemu przejściu automatu do następnego stanu musi towarzyszyć zmiana stanu na przynajmniej jednym stopniu równoległym, "
    "ponieważ zegary stopni szeregowych są funkcjami wyjść automatu i ich wyzwolenie zależy od aktywności stopni równoległych.\n"
    "Spełnienie tych założeń umożliwia syntezę uproszczonych funkcji sygnałów zegarowych C oraz skrajnie prostych funkcji wzbudzeń danych D."
)

# Weryfikacja: upewnij się, że nie ma żadnego em dash
for p in doc.paragraphs:
    for r in p.runs:
        if '—' in r.text or '–' in r.text:
            r.text = r.text.replace('—', '-').replace('–', '-')

doc.save('lab12/Sprawozdanie_Cwiczenie_12.docx')
print("Wstęp dodany pomyślnie do Sprawozdanie_Cwiczenie_12.docx!")
