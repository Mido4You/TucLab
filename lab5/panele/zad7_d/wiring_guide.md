# Instrukcja okablowania: Lab 5 — Zadanie 7 (Wariant D + bramki): Mnożenie ×2 z bramką START

Liczba paneli: **3** | Liczba przewodów: **5**

Przerzutnik D (D=X) + bramka wyjściowa AND na NAND2+NOT (Panel 36B): Y = !START * Q. Sygnał START=1 w 1. takcie każdej nowej liczby wymusza 0 na LSB bez potrzeby używania asynchronicznego R̄.

**Mapowanie wejść:** `X` → Panel 35 `Z1`, `CLK` → Panel 35 `Z2`, `START` → Panel 35 `Z3`
**Sygnały wyjściowe:** `Q` ← `FF1.Q`, `Y` ← `NOT1.Y`

## Etap 2: Sygnały wejściowe z Panelu 35 (Zadajniki)

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **1** | `X` | czerwony | Panel 35 [Zadajnik 1, wyjście Z] (gniazdo 2) | Panel 38#1 [Przerzutnik FF1, wejście D] (gniazdo 1) |
| **2** | `CLK` | niebieski | Panel 35 [Zadajnik 2, wyjście Z] (gniazdo 2) | Panel 38#1 [Przerzutnik FF1, wejście zegarowe C] (gniazdo 1) |
| **3** | `START_bar` | turkusowy | Panel 35 [Zadajnik 3, wyjście Z̄] (gniazdo 2) | Panel 36B#1 [Slot 3 (NAND2 NAND1), wejście B] (gniazdo 1) |

## Etap 3: Logika wewnętrzna i pętle sprzężeń

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **4** | `Q_to_gate` | pomarańczowy | Panel 38#1 [Przerzutnik FF1, wyjście Q] (gniazdo 2) | Panel 36B#1 [Slot 3 (NAND2 NAND1), wejście A] (gniazdo 1) |

## Etap 4: Wyjścia końcowe i sygnalizacja LED

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **5** | `nand_y` | biały | Panel 36B#1 [Slot 3 (NAND2 NAND1), wyjście Y] (gniazdo 1) | Panel 36B#1 [Slot 1 (NOT NOT1), wejście A] (gniazdo 2) |
