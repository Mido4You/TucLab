#!/usr/bin/env python3
# -*- coding: utf-8 -*-

with open('lab12/Sprawozdanie_Cwiczenie_12.md', 'r', encoding='utf-8') as f:
    text = f.read()

intro_md = """## 1. Wstęp teoretyczny

Projektowanie nowoczesnych automatów i układów cyfrowych opiera się w przeważającej mierze na systemach komputerowo wspomaganego projektowania (ang. Computer-Aided Design - CAD). Narzędzia te umożliwiają automatyzację procesu syntezy logicznej, optymalizację struktur układowych pod kątem minimalizacji liczby elementów oraz weryfikację poprawności działania gotowych projektów. W klasycznej technice cyfrowej metody manualne, takie jak siatki Karnaugha, charakteryzują się wysoką czytelnością, jednak ich stosowalność jest ograniczona do funkcji co najwyżej 4-5 zmiennych ze względu na konieczność ludzkiego dostrzegania geometrycznych wzorców sąsiedztwa. W przypadku struktur o większej liczbie zmiennych wejściowych ($n \\ge 6$) nieodzowne stają się ścisłe, algorytmiczne metody minimalizacji i syntezy, które można zaimplementować programowo.

### Metoda Kazakova do minimalizacji funkcji słabo określonych
Klasyczny algorytm Quine'a-McCluskeya pozwala na jednoznaczne wyznaczenie wszystkich implikantów prostych, jednak przy rosnącej liczbie zmiennych złożoność obliczeniowa gwałtownie wzrasta. W praktyce inżynierskiej wiele funkcji to funkcje słabo określone, charakteryzujące się dużą liczbą stanów nieokreślonych (tzw. stanów obojętnych, don't care, oznaczanych jako $\\varnothing$). Do takich zagadnień dedykowana jest metoda Kazakova. Algorytm ten nie generuje pełnego zbioru wszystkich implikantów prostych, lecz dla każdego zdefiniowanego składnika jedynki (mintermu) poszukuje pokrywającego go implikanta prostego poprzez sukcesywną eliminację kolejnych literałów w zadanym kierunku przeszukiwania. Kluczowym warunkiem poprawności redukcji jest brak pokrycia jakiegokolwiek ze zdefiniowanych czynników zera (maksytermów). W zależności od wybranego kierunku przeszukiwania uzyskuje się różne podzbiory implikantów prostych. Końcowe wyrażenie minimalne w postaci sumy iloczynów (SOP) wyznaczane jest poprzez rozwiązanie problemu minimalnego pokrycia zbioru mintermów.

### Synteza układów na komutatorach (multiplekserach i demultiplekserach)
Komutatory logiczne stanowią podstawowe bloki selekcji i dystrybucji danych w technice cyfrowej. Zgodnie z twierdzeniem o dekompozycji Shannona, dowolną funkcję $n$ zmiennych można zrealizować za pomocą multipleksera (MUX) o $k$ liniach adresowych, gdzie $k$ zmiennych steruje wejściami adresowymi komutatora, a na $2^k$ wejść danych podawane są funkcje resztkowe zależne od pozostałych $n - k$ zmiennych. W procesie syntezy istotną rolę odgrywa tzw. metoda macierzowa, która poprzez permutację przypisania zmiennych do linii adresowych pozwala zmaksymalizować liczbę wejść informacyjnych podłączonych na stałe do masy (0), zasilania (1) lub pojedynczych literałów, co bezpośrednio przekłada się na drastyczną redukcję liczby zewnętrznych bramek logicznych. Realizacje mogą przyjmować postać pojedynczych komutatorów z bramkami (NAND/NOR), struktur kaskadowych DMUX-MUX, bądź jednorodnych drzew multiplekserów, które całkowicie eliminują potrzebę stosowania bramek zewnętrznych i stanowią koncepcyjny odpowiednik bloków tablicowych LUT (Look-Up Table) powszechnie stosowanych w układach FPGA.

### Projektowanie liczników o strukturze szeregowo-równoległej
W automatach sekwencyjnych liczniki mogą być realizowane jako synchroniczne (równoległe) lub asynchroniczne (szeregowe). W licznikach równoległych wszystkie stopnie taktowane są wspólnym zegarem systemowym, co eliminuje tętnienie sygnału, lecz wymaga rozbudowanej kombinacyjnej sieci wzbudzeń. W licznikach szeregowych wyjścia poprzednich stopni sterują zegarami kolejnych, co redukuje liczbę bramek, ale kumuluje opóźnienia propagacji. Struktura szeregowo-równoległa stanowi kompromis: część stopni taktowana jest synchronicznie zegarem głównym (stopnie równoległe), a część asynchronicznie zboczami sygnałów wyjściowych automatu (stopnie szeregowe).
Realizowalność takiej struktury wymaga bezwzględnego spełnienia dwóch warunków:
1. **Warunek 1:** Ze stopni szeregowych wyklucza się przerzutniki, na których w trzech kolejnych stanach zliczania pojawia się pojedynczy impuls (sekwencja $0 \\to 1 \\to 0$ lub $1 \\to 0 \\to 1$); stopnie te muszą pracować równolegle.
2. **Warunek 2:** Każdemu przejściu automatu do następnego stanu musi towarzyszyć zmiana stanu na przynajmniej jednym stopniu równoległym, ponieważ zegary stopni szeregowych są funkcjami wyjść automatu i ich wyzwolenie zależy od aktywności stopni równoległych.
Spełnienie tych założeń umożliwia syntezę uproszczonych funkcji sygnałów zegarowych $C$ oraz skrajnie prostych funkcji wzbudzeń danych $D$.
"""

# Replace Cel ćwiczenia section with intro
if "## 1. Cel i zakres ćwiczenia" in text:
    text = text.replace("## 1. Cel i zakres ćwiczenia", intro_md + "\n---\n\n## Cel i zakres ćwiczenia")
    text = text.replace('—', '-').replace('–', '-')
    with open('lab12/Sprawozdanie_Cwiczenie_12.md', 'w', encoding='utf-8') as f:
        f.write(text)
    print("MD intro updated.")
