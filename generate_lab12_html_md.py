#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generator towarzyszących plików Markdown i HTML dla Ćwiczenia 12 (TUC).
"""

import os

md_content = """# Teoria Układów Cyfrowych (TUC) — Laboratorium
# Sprawozdanie z Ćwiczenia 12
## Elementy komputerowo wspomaganego projektowania automatów cyfrowych (CAD)

> **Autor:** Mikołaj Zimon  
> **Kierunek / Grupa:** Informatyka Techniczna / INF  
> **Tryb realizacji:** Zdalny asynchroniczny (oprogramowanie dedykowane PZE)  
> **Oprogramowanie:** KazKania, DMUX-MUX, SP-Counters  
> **Data:** Listopad 2026 r.  

---

## Oświadczenie o samodzielności przygotowania sprawozdania

*Oświadczam, że niniejsze sprawozdanie zostało przygotowane samodzielnie i nie zawiera nieoznaczonych zapożyczeń z cudzych prac. Narzędzia komputerowe oraz sztuczna inteligencja, jeśli zostały użyte, miały wyłącznie charakter pomocniczy i zostały odpowiednio oznaczone w tekście. Ponoszę pełną odpowiedzialność za treść sprawozdania, poprawność merytoryczną oraz za poszanowanie praw autorskich.*

| Lp. | Imię i nazwisko | Podpis |
| :---: | :--- | :---: |
| 1. | **Mikołaj Zimon** | ................................... |

---

## 1. Cel i zakres ćwiczenia

Celem ćwiczenia jest zapoznanie się z komputerowymi metodami wspomagania projektowania automatów cyfrowych (CAD) oraz weryfikacja algorytmów stosowanych w automatycznej syntezie struktur logicznych. Zakres ćwiczenia obejmuje trzy kluczowe zadania:
1. Minimalizację funkcji słabo określonej wielu zmiennych przy użyciu programowej implementacji algorytmu Kazakova (program **KazKania**).
2. Syntezę struktur logicznych w oparciu o komutatory (multipleksery i demultipleksery) dla zminimalizowanego wyrażenia logicznego (program **DMUX-MUX**).
3. Projektowanie struktury licznika szeregowo-równoległego z optymalizacją sygnałów taktujących i informacyjnych (program **SP-Counters**).

---

## 2. Zadanie 1: Minimalizacja funkcji logicznej metodą Kazakova (Program KazKania)

### 2.1. Treść zadania i wytyczne projektowe
Zgodnie z instrukcją laboratoryjną przygotowano własną unikalną definicję funkcji logicznej podlegającej minimalizacji, spełniającą następujące wytyczne:
* Liczba zmiennych wejściowych: $n = 6$ (zmienne $X_5, X_4, X_3, X_2, X_1, X_0$),
* Liczba składników jedynki (elementarnych implikantów): przynajmniej 5 (wybrano **6 składników**),
* Liczba czynników zera (elementarnych implicentów): przynajmniej 5 (wybrano **6 czynników**),
* Pozostałe 52 kombinacje spośród $2^6 = 64$ stanowią stany nieokreślone (don't care, $\varnothing$),
* W postaci minimalnej sumy iloczynów (SOP) żaden iloczyn nie może być pojedynczą zmienną oraz żadna ze zmiennych nie może ulec całkowitej redukcji (wszystkie 6 zmiennych musi występować w wyrażeniu końcowym).

### 2.2. Definicja wejściowa funkcji logicznej

| Lp. | Składniki jedynki ($F = 1$) [Mintermy] | Lp. | Czynniki zera ($F = 0$) [Maksytermy] |
| :---: | :--- | :---: | :--- |
| 1 | $m_{50} = (110010)_2 = X_5 X_4 \overline{X_3}\,\overline{X_2} X_1 \overline{X_0}$ | 1 | $M_{18} = (010010)_2 = \overline{X_5} X_4 \overline{X_3}\,\overline{X_2} X_1 \overline{X_0}$ |
| 2 | $m_{53} = (110101)_2 = X_5 X_4 \overline{X_3} X_2 \overline{X_1} X_0$ | 2 | $M_{37} = (100101)_2 = X_5 \overline{X_4}\,\overline{X_3} X_2 \overline{X_1} X_0$ |
| 3 | $m_{46} = (101110)_2 = X_5 \overline{X_4} X_3 X_2 X_1 \overline{X_0}$ | 3 | $M_{58} = (111010)_2 = X_5 X_4 X_3 \overline{X_2} X_1 \overline{X_0}$ |
| 4 | $m_{7}  = (000111)_2 = \overline{X_5}\,\overline{X_4}\,\overline{X_3} X_2 X_1 X_0$ | 4 | $M_{42} = (101010)_2 = X_5 \overline{X_4} X_3 \overline{X_2} X_1 \overline{X_0}$ |
| 5 | $m_{25} = (011001)_2 = \overline{X_5} X_4 X_3 \overline{X_2}\,\overline{X_1} X_0$ | 5 | $M_{5}  = (000101)_2 = \overline{X_5}\,\overline{X_4}\,\overline{X_3} X_2 \overline{X_1} X_0$ |
| 6 | $m_{11} = (001011)_2 = \overline{X_5}\,\overline{X_4} X_3 \overline{X_2} X_1 X_0$ | 6 | $M_{24} = (011000)_2 = \overline{X_5} X_4 X_3 \overline{X_2} X_1 \overline{X_0}$ |

![Rysunek 1.1: Okno programu Kazakow z wprowadzonymi parametrami](schematy/zad1_1_definicja.png)

### 2.3. Przebieg minimalizacji i wyniki

![Rysunek 1.2: Wynik minimalizacji metodą Kazakova](schematy/zad1_wynik.png)

#### Tabela wygenerowanych implikantów prostych:
| Nr | Implikant prosty | Zapis iloczynowy | Pokrywane mintermy | Status w pokryciu |
| :---: | :---: | :---: | :---: | :--- |
| **1** | `X5 X4 ~X3` | $X_5 X_4 \overline{X_3}$ | $m_{50}$ (1), $m_{53}$ (2) | **ISTOTNY (Essential)** — włączony do rozwiązania |
| **2** | `X3 X2` | $X_3 X_2$ | $m_{46}$ (3) | **ODRZUCONY (Redundantny)** — nadmiarowy |
| **3** | `X2 X1` | $X_2 X_1$ | $m_{46}$ (3), $m_{7}$ (4) | **ISTOTNY (Essential)** — włączony do rozwiązania |
| **4** | `X4 X0` | $X_4 X_0$ | $m_{53}$ (2), $m_{25}$ (5) | **ODRZUCONY (Redundantny)** — nadmiarowy |
| **5** | `X3 X0` | $X_3 X_0$ | $m_{25}$ (5), $m_{11}$ (6) | **ISTOTNY (Essential)** — włączony do rozwiązania |

**Końcowe zminimalizowane wyrażenie logiczne (pokrycie minimalne {1, 3, 5}):**
$$F = X_5 X_4 \overline{X_3} + X_2 X_1 + X_3 X_0$$

> **Komentarz analityczny (analiza pracy algorytmu):**  
> 1. **Zasada działania algorytmu Kazakova dla funkcji słabo określonych:**  
>    W odróżnieniu od metody Quine'a-McCluskeya generującej wszystkie możliwe implikanty proste, metoda Kazakova dedykowana jest funkcjom wielu zmiennych o dużej liczbie stanów nieokreślonych (w naszym zadaniu aż 52 stany $\varnothing$). Algorytm bierze po kolei każdy zdefiniowany składnik jedynki i bada możliwość redukcji kolejnych literałów w zadanym kierunku przeszukiwania, weryfikując jedynie, czy utworzony sześcian nie pokrywa żadnego ze zdefiniowanych czynników zera (maksytermów).  
> 2. **Uzasadnienie odrzucenia implikantów 2 ($X_3 X_2$) i 4 ($X_4 X_0$):**  
>    • Implikant 1 ($X_5 X_4 \overline{X_3}$) jest implikantem bezwzględnie istotnym, ponieważ jako jedyny pokrywa minterm $m_{50}$.  
>    • Implikant 3 ($X_2 X_1$) jest implikantem bezwzględnie istotnym, ponieważ jako jedyny pokrywa minterm $m_7$.  
>    • Implikant 5 ($X_3 X_0$) jest implikantem bezwzględnie istotnym, ponieważ jako jedyny pokrywa minterm $m_{11}$.  
>    Utworzony zbiór implikantów istotnych $\{1, 3, 5\}$ pokrywa łącznie mintermy: $m_{50}$ (przez 1), $m_{53}$ (przez 1), $m_{46}$ (przez 3), $m_7$ (przez 3), $m_{25}$ (przez 5) oraz $m_{11}$ (przez 5). Zatem wszystkie mintermy zostały w pełni pokryte! Implikant 2 pokrywał wyłącznie $m_{46}$ (już pokryty przez 3), a implikant 4 pokrywał $m_{53}$ i $m_{25}$ (już pokryte odpowiednio przez 1 i 5). Z tego względu implikanty 2 i 4 stanowiły nadmiarowość i zostały prawidłowo odrzucone przez procedurę minimalnego pokrycia.  
> 3. **Weryfikacja warunków zadania:**  
>    Wszystkie iloczyny mają długość co najmniej dwóch zmiennych (długości: 3, 2, 2). Zmienne występujące w iloczynach to $\{X_5, X_4, X_3, X_2, X_1, X_0\}$ — wszystkie 6 zmiennych występuje w rozwiązaniu, żadna nie uległa całkowitej redukcji.

---

## 3. Zadanie 2: Realizacja funkcji na komutatorach (Program DMUX-MUX)

### 3.1. Postać wprowadzona
Zminimalizowane wyrażenie logiczne z Zadania 1 zapisano w formacie literałowym programu DMUX-MUX:
`x5x4~x3 + x2x1 + x3x0`

### 3.2. Schematy wygenerowanych struktur logicznych

#### a) MUX 16-bitowy + bramki NAND
![Rysunek 2.1: MUX 16:1 z bramkami NAND](schematy/zad2_1_mux16_nand.png)

#### b) MUX 8-bitowy + bramki NAND
![Rysunek 2.2: MUX 8:1 z bramkami NAND](schematy/zad2_2_mux8_nand.png)

#### c) MUX 4-bitowy + bramki NAND
![Rysunek 2.3: MUX 4:1 z bramkami NAND](schematy/zad2_3_mux4_nand.png)

#### d) Struktury DMUX-MUX
![Rysunek 2.4a: DMUX 1:8 + MUX 8:1](schematy/zad2_4a_dmux8_mux8.png)
*Rysunek 2.4a: Pierwsza struktura DMUX-MUX (DMUX 1:8 + MUX 8:1)*

![Rysunek 2.4b: DMUX 1:16 + MUX 4:1](schematy/zad2_4b_dmux16_mux4.png)
*Rysunek 2.4b: Druga struktura DMUX-MUX (DMUX 1:16 + MUX 4:1)*

#### e) Drzewo MUX 4-bitowych
![Rysunek 2.5: Drzewo multiplekserów 4-bitowych](schematy/zad2_5_drzewo_mux4.png)

> **Komentarz analityczny (analiza pracy algorytmu):**  
> 1. **Podział zmiennych na adresowe i informacyjne:**  
>    W k-bitowym multiplekserze (o $2^k$ wejściach danych) dokładnie $k$ zmiennych funkcji steruje wejściami adresowymi $A_{k-1} \dots A_0$, dokonując podziału przestrzeni wejściowej na $2^k$ gałęzi. Na wejścia danych podawane są funkcje resztkowe pozostałych $n-k$ zmiennych.  
>    • Dla MUX 16:1 ($k=4$): linie adresowe podłączone do $x_3, x_5, x_4, x_2$. Na wejścia danych trafiają stałe 0, 1 lub sygnały zmiennych $x_1, x_0$ przez bramki NAND.  
>    • Dla MUX 8:1 ($k=3$): linie adresowe $x_3, x_5, x_4$. Pozostałe 3 zmienne ($x_2, x_1, x_0$) wymagają bardziej rozbudowanej sieci bramek wejściowych.  
>    • Dla MUX 4:1 ($k=2$): linie adresowe $x_3, x_5$. Na wejściach danych syntezowana jest logika aż 4 zmiennych, co wymusza kaskady bramek NAND i inwerterów.  
> 2. **Metoda macierzowa (optymalizacja permutacji zmiennych):**  
>    Program DMUX-MUX optymalizuje kolejność zmiennych na liniach adresowych tak, aby zmaksymalizować liczbę wejść danych podłączonych bezpośrednio do masy (0), zasilania (1) lub pojedynczych literałów. W strukturze MUX 16:1 aż 12 spośród 16 wejść podłączonych jest bezpośrednio bez żadnych bramek!  
> 3. **Zalety drzewa multiplekserów:**  
>    Drzewo MUX 4-bitowych (Rys. 2.5) całkowicie wyeliminowało konieczność stosowania zewnętrznych bramek logicznych. Cała logika realizowana jest wyłącznie na komutatorach, co idealnie odpowiada architekturze bloków LUT we współczesnych układach FPGA.

---

## 4. Zadanie 3: Projektowanie licznika szeregowo-równoległego (Program SP-Counters)

### 4.1. Definicja cyklu zliczania
Przygotowano nieliniowy 4-bitowy cykl o długości 6 stanów dla przerzutników **typu D wyzwalanych zboczem narastającym (ET+)**:
$$S_0(2) \to S_1(5) \to S_2(12) \to S_3(10) \to S_4(8) \to S_5(3) \to S_0(2)$$

| Stan | Wartość dziesiętna | $Q_3$ | $Q_2$ | $Q_1$ | $Q_0$ |
| :---: | :---: | :---: | :---: | :---: | :---: |
| $S_0$ | 2  | 0 | 0 | 1 | 0 |
| $S_1$ | 5  | 0 | 1 | 0 | 1 |
| $S_2$ | 12 | 1 | 1 | 0 | 0 |
| $S_3$ | 10 | 1 | 0 | 1 | 0 |
| $S_4$ | 8  | 1 | 0 | 0 | 0 |
| $S_5$ | 3  | 0 | 0 | 1 | 1 |

### 4.2. Przebieg syntezy w programie SP-Counters

![Rysunek 3.1: Parametry początkowe licznika](schematy/zad3_1_parametry.png)
*Rysunek 3.1: Parametry początkowe licznika i wprowadzona tabela cyklu KOD*

![Rysunek 3.2: Warunek 1](schematy/zad3_2_warunek1.png)
*Rysunek 3.2: Etap 1 — Sprawdzenie Warunku 1 i podział na stopnie równoległe (zielone $Q_1, Q_0$) i szeregowe (czerwone $Q_3, Q_2$)*

![Rysunek 3.3: Warunek 2](schematy/zad3_3_warunek2.png)
*Rysunek 3.3: Etap 2 — Weryfikacja Warunku 2 (aktywność stopni równoległych w każdym takcie zegara)*

![Rysunek 3.4: Sygnały taktujące](schematy/zad3_4_zegary.png)
*Rysunek 3.4: Etap 3 — Wyznaczenie stanów sygnałów taktujących $C_3$ i $C_2$ dla stopni szeregowych*

![Rysunek 3.5: Sygnały informacyjne](schematy/zad3_5_syg_informacyjne.png)
*Rysunek 3.5: Etap 4 — Wyznaczenie funkcji wzbudzeń sygnałów informacyjnych $D$ dla wszystkich stopni*

![Rysunek 3.6: Minimalizacja w siatkach Karnaugha](schematy/zad3_6_minimalizacja.png)
*Rysunek 3.6: Etap 5 — Minimalizacja funkcji wzbudzeń metodą siatek Karnaugha*

![Rysunek 3.7: Podsumowanie syntezy](schematy/zad3_7_podsumowanie.png)
*Rysunek 3.7: Etap 6 — Końcowe podsumowanie syntezy: zminimalizowane równania wzbudzeń i sygnałów zegarowych*

### 4.3. Zestawienie zsyntetyzowanych funkcji wzbudzeń
* **Stopień $Q_3$ (szeregowy):**
  $$C_3 = Q_2 \overline{Q_0} + Q_1 Q_0$$
  $$D_3 = Q_2$$
* **Stopień $Q_2$ (szeregowy):**
  $$C_2 = \overline{Q_1} Q_0 + Q_3 Q_1$$
  $$D_2 = \overline{Q_3}$$
* **Stopień $Q_1$ (równoległy):**
  $$C_1 = x \quad \text{(zegar systemowy)}$$
  $$D_1 = \overline{Q_1}\,\overline{Q_0} + Q_1 Q_0$$
* **Stopień $Q_0$ (równoległy):**
  $$C_0 = x \quad \text{(zegar systemowy)}$$
  $$D_0 = \overline{Q_3}\,\overline{Q_0} + \overline{Q_2}\,\overline{Q_1}$$

> **Komentarz analityczny (analiza pracy algorytmu):**  
> 1. **Uzasadnienie struktury szeregowo-równoległej:**  
>    W licznikach synchronicznych (równoległych) wszystkie przerzutniki taktowane są wspólnym zegarem, co eliminuje tętnienie, lecz wymaga rozbudowanej logiki informacyjnej. W licznikach czysto szeregowych opóźnienia kumulują się, obniżając pasmo pracy. Struktura szeregowo-równoległa optymalizuje oba parametry: szybkozmienne stopnie ($Q_1, Q_0$) taktowane są zegarem głównym, a wolnozmienne ($Q_3, Q_2$) wyzwalane zboczami sygnałów wyjściowych automatu.  
> 2. **Analiza Warunku 1:**  
>    Warunek 1 wyklucza ze stopni szeregowych przerzutniki, na których w 3 kolejnych stanach pojawia się pojedyncza oscylacja $0 \to 1 \to 0$ lub $1 \to 0 \to 1$. $Q_1$ i $Q_0$ wykonują takie oscylacje, dlatego muszą być równoległe (zielone). Na $Q_3$ i $Q_2$ takie oscylacje nie występują, więc mogą być szeregowe (czerwone).  
> 3. **Analiza Warunku 2:**  
>    Warunek 2 gwarantuje, że przy każdym przejściu cyklu co najmniej jeden stopień równoległy zmienia stan. Gdyby żaden stopień równoległy nie zmienił stanu, stopnie szeregowe nie otrzymałyby impulsu zegarowego i automat zatrzymałby się. W każdym kroku naszego cyklu zmienia się $Q_1$ lub $Q_0$, co zapewnia 100% stabilność.  
> 4. **Uproszczenie funkcji wzbudzeń danych:**  
>    Dzięki asynchronicznemu taktowaniu stopni szeregowych, wejścia danych uprościły się do postaci pojedynczych literałów: $D_3 = Q_2$ oraz $D_2 = \overline{Q_3}$, co maksymalnie redukuje liczbę bramek logicznych.

---

## 5. Podsumowanie i wnioski końcowe
1. Ćwiczenie laboratoryjne pozwoliło na praktyczną weryfikację algorytmów CAD stosowanych w syntezie automatów cyfrowych (metoda Kazakova, synteza komutatorowa DMUX-MUX oraz projektowanie liczników szeregowo-równoległych SP-Counters).
2. Metoda Kazakova okazała się bezkonkurencyjna dla funkcji słabo określonych wielu zmiennych, szybko eliminując nadmiarowe implikanty proste.
3. W syntezie komutatorowej kluczową rolę odegrała optymalizacja permutacji zmiennych adresowych (metoda macierzowa), a drzewo MUX 4-bitowych całkowicie wyeliminowało bramki logiczne.
4. W syntezie licznika szeregowo-równoległego wykazano konieczność spełnienia Warunku 1 i Warunku 2, uzyskując stabilny automat o skrajnie zminimalizowanej sieci wejść informacyjnych.
"""

with open("lab12/Sprawozdanie_Cwiczenie_12.md", "w", encoding="utf-8") as f:
    f.write(md_content)

print("Wygenerowano lab12/Sprawozdanie_Cwiczenie_12.md")
