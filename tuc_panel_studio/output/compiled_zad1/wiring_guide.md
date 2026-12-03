# Instrukcja okablowania: Lab 4 Zadanie 1 — Skompilowane automatycznie z równań Huffmana

Liczba paneli: **5** | Liczba przewodów: **24**

Układ wygenerowany automatycznie z równań logicznych.

**Mapowanie wejść:** `x1` → Panel 35 `Z1`, `x2` → Panel 35 `Z2`
**Sygnały wyjściowe:** `P1` ← `G10.Y`, `P2` ← `G12.Y`

## Etap 2: Sygnały wejściowe z Panelu 35 (Zadajniki)

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **7** | `Z1.Z_bar` | czerwony | Panel 35 [Zadajnik 1, wyjście Z̄] (gniazdo 2) | Panel 36W#1 [Slot 1 (NAND2 G7), wejście B] (gniazdo 1) |
| **13** | `Z2.Z` | niebieski | Panel 35 [Zadajnik 2, wyjście Z] (gniazdo 2) | Panel 36W#1 [Slot 2 (NAND2 G2), wejście B] (gniazdo 1) |
| **14** | `Z2.Z_bar` | niebieski | Panel 35 [Zadajnik 2, wyjście Z̄] (gniazdo 2) | Panel 36W#1 [Slot 3 (NAND2 G1), wejście A] (gniazdo 1) |
| **17** | `Z1.Z` | czerwony | Panel 35 [Zadajnik 1, wyjście Z] (gniazdo 2) | Panel 36W#3 [Slot 1 (NAND2 G6), wejście B] (gniazdo 1) |

## Etap 3: Logika wewnętrzna i pętle sprzężeń

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **1** | `G9.Y` | pomarańczowy | Panel 36W#4 [Slot 1 (NAND3 G9), wyjście Y] (gniazdo 1) | Panel 36W#4 [Slot 2 (NOR2 G10), wejście B] (gniazdo 2) |
| **2** | `G9.Y` | pomarańczowy | Panel 36W#4 [Slot 2 (NOR2 G10), wejście B] (gniazdo 1) | Panel 36W#3 [Slot 3 (NAND2 G8), wejście B] (gniazdo 2) |
| **3** | `G9.Y` | pomarańczowy | Panel 36W#3 [Slot 3 (NAND2 G8), wejście B] (gniazdo 1) | Panel 36W#2 [Slot 1 (NAND2 G3), wejście B] (gniazdo 2) |
| **4** | `G9.Y` | pomarańczowy | Panel 36W#2 [Slot 1 (NAND2 G3), wejście B] (gniazdo 1) | Panel 36W#1 [Slot 1 (NAND2 G7), wejście A] (gniazdo 2) |
| **5** | `G9.Y` | pomarańczowy | Panel 36W#1 [Slot 1 (NAND2 G7), wejście A] (gniazdo 1) | Panel 36W#1 [Slot 3 (NAND2 G1), wejście B] (gniazdo 1) |
| **6** | `G9.Y` | pomarańczowy | Panel 36W#1 [Slot 3 (NAND2 G1), wejście B] (gniazdo 2) | Panel 36W#1 [Slot 4 (NAND2 G11), wejście B] (gniazdo 2) |
| **8** | `G4.Y` | fioletowy | Panel 36W#3 [Slot 2 (NAND3 G4), wyjście Y] (gniazdo 2) | Panel 36W#4 [Slot 2 (NOR2 G10), wejście A] (gniazdo 1) |
| **9** | `G4.Y` | fioletowy | Panel 36W#3 [Slot 2 (NAND3 G4), wyjście Y] (gniazdo 1) | Panel 36W#2 [Slot 2 (NOT G5), wejście A] (gniazdo 2) |
| **10** | `G4.Y` | fioletowy | Panel 36W#2 [Slot 2 (NOT G5), wejście A] (gniazdo 1) | Panel 36W#2 [Slot 1 (NAND2 G3), wejście A] (gniazdo 1) |
| **11** | `G4.Y` | fioletowy | Panel 36W#2 [Slot 1 (NAND2 G3), wejście A] (gniazdo 2) | Panel 36W#1 [Slot 2 (NAND2 G2), wejście A] (gniazdo 2) |
| **12** | `G4.Y` | fioletowy | Panel 36W#1 [Slot 2 (NAND2 G2), wejście A] (gniazdo 1) | Panel 36W#1 [Slot 4 (NAND2 G11), wejście A] (gniazdo 1) |
| **15** | `G5.Y` | czerwony (+5V) | Panel 36W#2 [Slot 2 (NOT G5), wyjście Y] (gniazdo 2) | Panel 36W#3 [Slot 3 (NAND2 G8), wejście A] (gniazdo 1) |
| **16** | `G5.Y` | czerwony (+5V) | Panel 36W#3 [Slot 3 (NAND2 G8), wejście A] (gniazdo 2) | Panel 36W#3 [Slot 1 (NAND2 G6), wejście A] (gniazdo 2) |
| **18** | `G1.Y` | magentowy | Panel 36W#1 [Slot 3 (NAND2 G1), wyjście Y] (gniazdo 2) | Panel 36W#3 [Slot 2 (NAND3 G4), wejście A] (gniazdo 1) |
| **19** | `G2.Y` | pomarańczowy | Panel 36W#1 [Slot 2 (NAND2 G2), wyjście Y] (gniazdo 2) | Panel 36W#3 [Slot 2 (NAND3 G4), wejście B] (gniazdo 1) |
| **20** | `G3.Y` | turkusowy | Panel 36W#2 [Slot 1 (NAND2 G3), wyjście Y] (gniazdo 2) | Panel 36W#3 [Slot 2 (NAND3 G4), wejście C] (gniazdo 1) |
| **21** | `G11.Y` | fioletowy | Panel 36W#1 [Slot 4 (NAND2 G11), wyjście Y] (gniazdo 2) | Panel 36W#3 [Slot 4 (NOT G12), wejście A] (gniazdo 1) |
| **22** | `G6.Y` | zielony | Panel 36W#3 [Slot 1 (NAND2 G6), wyjście Y] (gniazdo 2) | Panel 36W#4 [Slot 1 (NAND3 G9), wejście A] (gniazdo 1) |
| **23** | `G7.Y` | żółty | Panel 36W#1 [Slot 1 (NAND2 G7), wyjście Y] (gniazdo 2) | Panel 36W#4 [Slot 1 (NAND3 G9), wejście B] (gniazdo 1) |
| **24** | `G8.Y` | czerwony (+5V) | Panel 36W#3 [Slot 3 (NAND2 G8), wyjście Y] (gniazdo 2) | Panel 36W#4 [Slot 1 (NAND3 G9), wejście C] (gniazdo 1) |
