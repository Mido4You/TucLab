# Instrukcja okablowania: Lab 5 — Zadanie 2 (Wariant D + bramki — Automat Moore'a): Nieparzysta (1. bit MSB)

Liczba paneli: **3** | Liczba przewodów: **9**

Wariant Moore'a na 2 przerzutnikach D (Panel 38) i bramkach NAND2+NOT (Panel 36B): D1=!Q1, D2=Q1*X, wyjście Y=Q2 trwa dokładnie 1 takt zegara bez szpilek.

**Mapowanie wejść:** `X` → Panel 35 `Z1`, `CLK` → Panel 35 `Z2`, `RST_bar` → Panel 35 `Z3`
**Sygnały wyjściowe:** `Q1` ← `FF1.Q`, `Q2` ← `FF2.Q`, `Y` ← `FF2.Q`

## Etap 1: Zasilanie i masa (połączenia bazowe 0V / +5V)

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **1** | `RST_bar` | szary (0V / masa) | Panel 35 [Zadajnik 3, wyjście Z] (gniazdo 2) | Panel 38#1 [Przerzutnik FF1, wejście zerujące R̄] (gniazdo 1) |
| **2** | `RST_bar` | szary (0V / masa) | Panel 38#1 [Przerzutnik FF1, wejście zerujące R̄] (gniazdo 2) | Panel 38#1 [Przerzutnik FF2, wejście zerujące R̄] (gniazdo 2) |

## Etap 2: Sygnały wejściowe z Panelu 35 (Zadajniki)

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **3** | `X` | czerwony | Panel 35 [Zadajnik 1, wyjście Z] (gniazdo 2) | Panel 36B#1 [Slot 3 (NAND2 NAND1), wejście B] (gniazdo 1) |
| **4** | `CLK` | niebieski | Panel 35 [Zadajnik 2, wyjście Z] (gniazdo 2) | Panel 38#1 [Przerzutnik FF1, wejście zegarowe C] (gniazdo 1) |
| **5** | `CLK` | niebieski | Panel 38#1 [Przerzutnik FF1, wejście zegarowe C] (gniazdo 2) | Panel 38#1 [Przerzutnik FF2, wejście zegarowe C] (gniazdo 2) |

## Etap 3: Logika wewnętrzna i pętle sprzężeń

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **6** | `D1_loop` | pomarańczowy | Panel 38#1 [Przerzutnik FF1, wyjście Q̄] (gniazdo 1) | Panel 38#1 [Przerzutnik FF1, wejście D] (gniazdo 2) |
| **7** | `Q1` | zielony | Panel 38#1 [Przerzutnik FF1, wyjście Q] (gniazdo 2) | Panel 36B#1 [Slot 3 (NAND2 NAND1), wejście A] (gniazdo 1) |
| **8** | `nand_y` | fioletowy | Panel 36B#1 [Slot 3 (NAND2 NAND1), wyjście Y] (gniazdo 1) | Panel 36B#1 [Slot 1 (NOT NOT1), wejście A] (gniazdo 2) |

## Etap 4: Wyjścia końcowe i sygnalizacja LED

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **9** | `D2_in` | biały | Panel 36B#1 [Slot 1 (NOT NOT1), wyjście Y] (gniazdo 1) | Panel 38#1 [Przerzutnik FF2, wejście D] (gniazdo 2) |
