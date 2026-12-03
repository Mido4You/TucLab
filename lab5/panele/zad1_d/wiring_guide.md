# Instrukcja okablowania: Lab 5 — Zadanie 1 (Wariant D + bramki NAND): Nieparzysta liczba jedynek (2-bit)

Liczba paneli: **3** | Liczba przewodów: **16**

Realizacja na przerzutnikach typu D (Panel 38) oraz wyłącznie bramkach NAND (Panel 36B): D1=!Q1, D2=X, Y = Q1*(Q2*!X + !Q2*X) = NAND2(NAND4(Q1,Q2,!X,1), NAND4(Q1,!Q2,X,1)).

**Mapowanie wejść:** `X` → Panel 35 `Z1`, `CLK` → Panel 35 `Z2`, `RST_bar` → Panel 35 `Z3`
**Sygnały wyjściowe:** `Q1` ← `FF1.Q`, `Q2` ← `FF2.Q`, `Y` ← `NAND1.Y`

## Etap 1: Zasilanie i masa (połączenia bazowe 0V / +5V)

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **1** | `V5_en` | ciemnoczerwony (+5V) | Panel 36B#1 [Szyna +5V (1)] (gniazdo 5) | Panel 36B#1 [Slot 6 (NAND4 NAND4), wejście D] (gniazdo 1) |
| **2** | `V5_en` | ciemnoczerwony (+5V) | Panel 36B#1 [Slot 6 (NAND4 NAND4), wejście D] (gniazdo 2) | Panel 36B#1 [Slot 7 (NAND4 NAND5), wejście D] (gniazdo 2) |
| **3** | `RST_bar` | szary (0V / masa) | Panel 35 [Zadajnik 3, wyjście Z] (gniazdo 2) | Panel 38#1 [Przerzutnik FF1, wejście zerujące R̄] (gniazdo 1) |
| **4** | `RST_bar` | szary (0V / masa) | Panel 38#1 [Przerzutnik FF1, wejście zerujące R̄] (gniazdo 2) | Panel 38#1 [Przerzutnik FF2, wejście zerujące R̄] (gniazdo 2) |

## Etap 2: Sygnały wejściowe z Panelu 35 (Zadajniki)

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **5** | `X` | czerwony | Panel 35 [Zadajnik 1, wyjście Z] (gniazdo 2) | Panel 38#1 [Przerzutnik FF2, wejście D] (gniazdo 1) |
| **6** | `X` | czerwony | Panel 38#1 [Przerzutnik FF2, wejście D] (gniazdo 2) | Panel 36B#1 [Slot 7 (NAND4 NAND5), wejście C] (gniazdo 1) |
| **7** | `X_bar` | #e67e22 | Panel 35 [Zadajnik 1, wyjście Z̄] (gniazdo 2) | Panel 36B#1 [Slot 6 (NAND4 NAND4), wejście C] (gniazdo 1) |
| **8** | `CLK` | niebieski | Panel 35 [Zadajnik 2, wyjście Z] (gniazdo 2) | Panel 38#1 [Przerzutnik FF1, wejście zegarowe C] (gniazdo 1) |
| **9** | `CLK` | niebieski | Panel 38#1 [Przerzutnik FF1, wejście zegarowe C] (gniazdo 2) | Panel 38#1 [Przerzutnik FF2, wejście zegarowe C] (gniazdo 2) |

## Etap 3: Logika wewnętrzna i pętle sprzężeń

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **10** | `D1_loop` | pomarańczowy | Panel 38#1 [Przerzutnik FF1, wyjście Q̄] (gniazdo 1) | Panel 38#1 [Przerzutnik FF1, wejście D] (gniazdo 2) |
| **11** | `Q1` | zielony | Panel 38#1 [Przerzutnik FF1, wyjście Q] (gniazdo 2) | Panel 36B#1 [Slot 6 (NAND4 NAND4), wejście A] (gniazdo 1) |
| **12** | `Q1` | zielony | Panel 36B#1 [Slot 6 (NAND4 NAND4), wejście A] (gniazdo 2) | Panel 36B#1 [Slot 7 (NAND4 NAND5), wejście A] (gniazdo 2) |
| **13** | `Q2` | fioletowy | Panel 38#1 [Przerzutnik FF2, wyjście Q] (gniazdo 2) | Panel 36B#1 [Slot 6 (NAND4 NAND4), wejście B] (gniazdo 1) |
| **14** | `Q2_bar` | turkusowy | Panel 38#1 [Przerzutnik FF2, wyjście Q̄] (gniazdo 2) | Panel 36B#1 [Slot 7 (NAND4 NAND5), wejście B] (gniazdo 1) |

## Etap 4: Wyjścia końcowe i sygnalizacja LED

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **15** | `n4_y` | biały | Panel 36B#1 [Slot 6 (NAND4 NAND4), wyjście Y] (gniazdo 1) | Panel 36B#1 [Slot 3 (NAND2 NAND1), wejście A] (gniazdo 2) |
| **16** | `n5_y` | biały | Panel 36B#1 [Slot 7 (NAND4 NAND5), wyjście Y] (gniazdo 1) | Panel 36B#1 [Slot 3 (NAND2 NAND1), wejście B] (gniazdo 2) |
