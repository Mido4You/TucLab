# Instrukcja okablowania: Lab 4 — Zadanie 1: Wieża ciśnień (czysto na bramkach NAND/NOR/NOT bez przerzutników SR)

Liczba paneli: **4** | Liczba przewodów: **24**

Klasyczna realizacja Huffmana w kodzie Graya ze sklejeniami redundantnymi przeciw hazardowi statycznemu. Pamięć na pętlach sprzężenia Y1->y1 oraz Y2->y2.

**Mapowanie wejść:** `x1` → Panel 35 `Z1`, `x2` → Panel 35 `Z2`
**Sygnały wyjściowe:** `P1` ← `OUT_P1.Y`, `P2` ← `OUT_P2.Y`

## Etap 2: Sygnały wejściowe z Panelu 35 (Zadajniki)

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **1** | `x1` | czerwony | Panel 35 [Zadajnik 1, wyjście Z] (gniazdo 2) | Panel 36W#2 [Slot 2 (NAND2 G5), wejście B] (gniazdo 1) |
| **2** | `x1_bar` | #e67e22 | Panel 35 [Zadajnik 1, wyjście Z̄] (gniazdo 2) | Panel 36W#2 [Slot 3 (NAND2 G6), wejście B] (gniazdo 1) |
| **3** | `x2` | niebieski | Panel 35 [Zadajnik 2, wyjście Z] (gniazdo 2) | Panel 36W#1 [Slot 2 (NAND2 G2), wejście B] (gniazdo 1) |
| **4** | `x2_bar` | niebieski | Panel 35 [Zadajnik 2, wyjście Z̄] (gniazdo 2) | Panel 36W#1 [Slot 1 (NAND2 G1), wejście A] (gniazdo 1) |

## Etap 3: Logika wewnętrzna i pętle sprzężeń

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **5** | `t1_a` | #d35400 | Panel 36W#1 [Slot 1 (NAND2 G1), wyjście Y] (gniazdo 1) | Panel 36W#1 [Slot 4 (NAND3 GY1), wejście A] (gniazdo 2) |
| **6** | `t1_b` | pomarańczowy | Panel 36W#1 [Slot 2 (NAND2 G2), wyjście Y] (gniazdo 1) | Panel 36W#1 [Slot 4 (NAND3 GY1), wejście B] (gniazdo 2) |
| **7** | `t1_c` | #f39c12 | Panel 36W#1 [Slot 3 (NAND2 G3), wyjście Y] (gniazdo 1) | Panel 36W#1 [Slot 4 (NAND3 GY1), wejście C] (gniazdo 2) |
| **8** | `t2_a` | turkusowy | Panel 36W#2 [Slot 2 (NAND2 G5), wyjście Y] (gniazdo 2) | Panel 36W#3 [Slot 1 (NAND3 GY2), wejście A] (gniazdo 1) |
| **9** | `t2_b` | #1abc9c | Panel 36W#2 [Slot 3 (NAND2 G6), wyjście Y] (gniazdo 2) | Panel 36W#3 [Slot 1 (NAND3 GY2), wejście B] (gniazdo 1) |
| **10** | `t2_c` | zielony | Panel 36W#2 [Slot 4 (NAND2 G7), wyjście Y] (gniazdo 2) | Panel 36W#3 [Slot 1 (NAND3 GY2), wejście C] (gniazdo 1) |
| **11** | `y1` | czerwony (+5V) | Panel 36W#1 [Slot 4 (NAND3 GY1), wyjście Y] (gniazdo 1) | Panel 36W#1 [Slot 3 (NAND2 G3), wejście A] (gniazdo 2) |
| **12** | `y1` | czerwony (+5V) | Panel 36W#1 [Slot 3 (NAND2 G3), wejście A] (gniazdo 1) | Panel 36W#1 [Slot 2 (NAND2 G2), wejście A] (gniazdo 1) |
| **13** | `y1` | czerwony (+5V) | Panel 36W#1 [Slot 4 (NAND3 GY1), wyjście Y] (gniazdo 2) | Panel 36W#2 [Slot 1 (NOT INV_Y1), wejście A] (gniazdo 1) |
| **14** | `y1` | czerwony (+5V) | Panel 36W#2 [Slot 1 (NOT INV_Y1), wejście A] (gniazdo 2) | Panel 36W#3 [Slot 2 (NOR2 OUT_P1), wejście A] (gniazdo 1) |
| **15** | `y1` | czerwony (+5V) | Panel 36W#3 [Slot 2 (NOR2 OUT_P1), wejście A] (gniazdo 2) | Panel 36W#3 [Slot 3 (NAND2 NAND_P2), wejście A] (gniazdo 2) |
| **16** | `y1_bar` | żółty | Panel 36W#2 [Slot 1 (NOT INV_Y1), wyjście Y] (gniazdo 1) | Panel 36W#2 [Slot 2 (NAND2 G5), wejście A] (gniazdo 2) |
| **17** | `y1_bar` | żółty | Panel 36W#2 [Slot 2 (NAND2 G5), wejście A] (gniazdo 1) | Panel 36W#2 [Slot 4 (NAND2 G7), wejście A] (gniazdo 1) |
| **18** | `y2` | fioletowy | Panel 36W#3 [Slot 1 (NAND3 GY2), wyjście Y] (gniazdo 1) | Panel 36W#3 [Slot 2 (NOR2 OUT_P1), wejście B] (gniazdo 2) |
| **19** | `y2` | fioletowy | Panel 36W#3 [Slot 2 (NOR2 OUT_P1), wejście B] (gniazdo 1) | Panel 36W#3 [Slot 3 (NAND2 NAND_P2), wejście B] (gniazdo 1) |
| **20** | `y2` | fioletowy | Panel 36W#3 [Slot 3 (NAND2 NAND_P2), wejście B] (gniazdo 2) | Panel 36W#2 [Slot 3 (NAND2 G6), wejście A] (gniazdo 2) |
| **21** | `y2` | fioletowy | Panel 36W#2 [Slot 3 (NAND2 G6), wejście A] (gniazdo 1) | Panel 36W#2 [Slot 4 (NAND2 G7), wejście B] (gniazdo 1) |
| **22** | `y2` | fioletowy | Panel 36W#2 [Slot 4 (NAND2 G7), wejście B] (gniazdo 2) | Panel 36W#1 [Slot 3 (NAND2 G3), wejście B] (gniazdo 2) |
| **23** | `y2` | fioletowy | Panel 36W#1 [Slot 3 (NAND2 G3), wejście B] (gniazdo 1) | Panel 36W#1 [Slot 1 (NAND2 G1), wejście B] (gniazdo 1) |

## Etap 4: Wyjścia końcowe i sygnalizacja LED

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **24** | `p2_raw` | biały | Panel 36W#3 [Slot 3 (NAND2 NAND_P2), wyjście Y] (gniazdo 1) | Panel 36W#3 [Slot 4 (NOT OUT_P2), wejście A] (gniazdo 2) |
