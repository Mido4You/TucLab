# Instrukcja okablowania: Lab 4 — Zadanie 1: Wieża ciśnień (Przerzutniki D ze sterowaniem S̄/R̄ — układ ze screena)

Liczba paneli: **5** | Liczba przewodów: **22**

Realizacja 1:1 na Panelach 35, 36W#1, 38#1, 36W#2, 36W#4. Wejścia D i C zwarte do 0V, pamięć cyklu na asynchronicznych wejściach S̄/R̄.

**Mapowanie wejść:** `x1` → Panel 35 `Z1`, `x2` → Panel 35 `Z2`
**Sygnały wyjściowe:** `P1` ← `INV1.Y`, `P2` ← `INV2.Y`

## Etap 1: Zasilanie i masa (połączenia bazowe 0V / +5V)

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **1** | `GND_tie` | szary (0V / masa) | Panel 38#1 [Szyna 0V / masa (0)] (gniazdo 2) | Panel 38#1 [Przerzutnik FF2, wejście zegarowe C] (gniazdo 1) |
| **2** | `GND_tie` | szary (0V / masa) | Panel 38#1 [Przerzutnik FF2, wejście zegarowe C] (gniazdo 2) | Panel 38#1 [Przerzutnik FF2, wejście D] (gniazdo 2) |
| **3** | `GND_tie` | szary (0V / masa) | Panel 38#1 [Przerzutnik FF2, wejście D] (gniazdo 1) | Panel 38#1 [Przerzutnik FF1, wejście zegarowe C] (gniazdo 1) |
| **4** | `GND_tie` | szary (0V / masa) | Panel 38#1 [Przerzutnik FF1, wejście zegarowe C] (gniazdo 2) | Panel 38#1 [Przerzutnik FF1, wejście D] (gniazdo 2) |

## Etap 2: Sygnały wejściowe z Panelu 35 (Zadajniki)

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **5** | `x1` | czerwony | Panel 35 [Zadajnik 1, wyjście Z] (gniazdo 2) | Panel 36W#1 [Slot 1 (NAND2 G1), wejście A] (gniazdo 1) |
| **6** | `x1` | czerwony | Panel 36W#1 [Slot 1 (NAND2 G1), wejście A] (gniazdo 2) | Panel 36W#1 [Slot 2 (NAND2 G2), wejście A] (gniazdo 2) |
| **7** | `x2_bar` | niebieski | Panel 35 [Zadajnik 2, wyjście Z̄] (gniazdo 2) | Panel 36W#1 [Slot 3 (NAND2 G3), wejście A] (gniazdo 1) |
| **8** | `x2_bar` | niebieski | Panel 36W#1 [Slot 3 (NAND2 G3), wejście A] (gniazdo 2) | Panel 36W#1 [Slot 4 (NAND2 G4), wejście A] (gniazdo 2) |

## Etap 3: Logika wewnętrzna i pętle sprzężeń

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **9** | `S1_bar` | pomarańczowy | Panel 36W#1 [Slot 1 (NAND2 G1), wyjście Y] (gniazdo 2) | Panel 38#1 [Przerzutnik FF1, wejście ustawiające S̄] (gniazdo 1) |
| **10** | `R1_bar` | pomarańczowy | Panel 36W#1 [Slot 2 (NAND2 G2), wyjście Y] (gniazdo 2) | Panel 38#1 [Przerzutnik FF1, wejście zerujące R̄] (gniazdo 1) |
| **11** | `S2_bar` | fioletowy | Panel 36W#1 [Slot 3 (NAND2 G3), wyjście Y] (gniazdo 2) | Panel 38#1 [Przerzutnik FF2, wejście ustawiające S̄] (gniazdo 1) |
| **12** | `R2_bar` | fioletowy | Panel 36W#1 [Slot 4 (NAND2 G4), wyjście Y] (gniazdo 2) | Panel 38#1 [Przerzutnik FF2, wejście zerujące R̄] (gniazdo 1) |
| **13** | `Q1` | czerwony (+5V) | Panel 38#1 [Przerzutnik FF1, wyjście Q] (gniazdo 2) | Panel 36W#2 [Slot 2 (NAND2 G6), wejście A] (gniazdo 1) |
| **14** | `Q1` | czerwony (+5V) | Panel 38#1 [Przerzutnik FF1, wyjście Q] (gniazdo 1) | Panel 36W#1 [Slot 4 (NAND2 G4), wejście B] (gniazdo 2) |
| **15** | `Q1_bar` | żółty | Panel 38#1 [Przerzutnik FF1, wyjście Q̄] (gniazdo 2) | Panel 36W#2 [Slot 1 (NAND2 G5), wejście A] (gniazdo 1) |
| **16** | `Q1_bar` | żółty | Panel 38#1 [Przerzutnik FF1, wyjście Q̄] (gniazdo 1) | Panel 36W#1 [Slot 3 (NAND2 G3), wejście B] (gniazdo 2) |
| **17** | `Q2` | zielony | Panel 38#1 [Przerzutnik FF2, wyjście Q] (gniazdo 2) | Panel 36W#2 [Slot 1 (NAND2 G5), wejście B] (gniazdo 1) |
| **18** | `Q2` | zielony | Panel 38#1 [Przerzutnik FF2, wyjście Q] (gniazdo 1) | Panel 36W#1 [Slot 1 (NAND2 G1), wejście B] (gniazdo 2) |
| **19** | `Q2_bar` | turkusowy | Panel 38#1 [Przerzutnik FF2, wyjście Q̄] (gniazdo 2) | Panel 36W#2 [Slot 2 (NAND2 G6), wejście B] (gniazdo 1) |
| **20** | `Q2_bar` | turkusowy | Panel 38#1 [Przerzutnik FF2, wyjście Q̄] (gniazdo 1) | Panel 36W#1 [Slot 2 (NAND2 G2), wejście B] (gniazdo 2) |

## Etap 4: Wyjścia końcowe i sygnalizacja LED

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **21** | `P1_raw` | biały | Panel 36W#2 [Slot 1 (NAND2 G5), wyjście Y] (gniazdo 2) | Panel 36W#4 [Slot 1 (NOT INV1), wejście A] (gniazdo 1) |
| **22** | `P2_raw` | biały | Panel 36W#2 [Slot 2 (NAND2 G6), wyjście Y] (gniazdo 2) | Panel 36W#4 [Slot 2 (NOT INV2), wejście A] (gniazdo 1) |
