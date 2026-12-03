# Instrukcja okablowania: Demo Panele 36B i 36D: Bramki NAND4/NAND2 oraz NOR4/NOR2

Liczba paneli: **3** | Liczba przewodów: **9**

Demonstracja stałych 7-bramkowych paneli logicznych: NAND4 + NOT (AND4) na Panelu 36B oraz NOR4 na Panelu 36D.

**Mapowanie wejść:** `x1` → Panel 35 `Z1`, `x2` → Panel 35 `Z2`, `x3` → Panel 35 `Z3`, `x4` → Panel 35 `Z4`
**Sygnały wyjściowe:** `NAND4_out` ← `NAND4.Y`, `AND4_out` ← `36B#1.NOT1.Y`, `NOR4_out` ← `NOR4.Y`

## Etap 2: Sygnały wejściowe z Panelu 35 (Zadajniki)

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **1** | `x1` | czerwony | Panel 35 [Zadajnik 1, wyjście Z] (gniazdo 2) | Panel 36B#1 [Slot 6 (NAND4 NAND4), wejście A] (gniazdo 1) |
| **2** | `x1` | czerwony | Panel 36B#1 [Slot 6 (NAND4 NAND4), wejście A] (gniazdo 2) | Panel 36D#1 [Slot 6 (NOR4 NOR4), wejście A] (gniazdo 1) |
| **3** | `x2` | niebieski | Panel 35 [Zadajnik 2, wyjście Z] (gniazdo 2) | Panel 36B#1 [Slot 6 (NAND4 NAND4), wejście B] (gniazdo 1) |
| **4** | `x2` | niebieski | Panel 36B#1 [Slot 6 (NAND4 NAND4), wejście B] (gniazdo 2) | Panel 36D#1 [Slot 6 (NOR4 NOR4), wejście B] (gniazdo 1) |
| **5** | `x3` | turkusowy | Panel 35 [Zadajnik 3, wyjście Z] (gniazdo 2) | Panel 36B#1 [Slot 6 (NAND4 NAND4), wejście C] (gniazdo 1) |
| **6** | `x3` | turkusowy | Panel 36B#1 [Slot 6 (NAND4 NAND4), wejście C] (gniazdo 2) | Panel 36D#1 [Slot 6 (NOR4 NOR4), wejście C] (gniazdo 1) |
| **7** | `x4` | fioletowy | Panel 35 [Zadajnik 4, wyjście Z] (gniazdo 2) | Panel 36B#1 [Slot 6 (NAND4 NAND4), wejście D] (gniazdo 1) |
| **8** | `x4` | fioletowy | Panel 36B#1 [Slot 6 (NAND4 NAND4), wejście D] (gniazdo 2) | Panel 36D#1 [Slot 6 (NOR4 NOR4), wejście D] (gniazdo 1) |

## Etap 4: Wyjścia końcowe i sygnalizacja LED

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **9** | `nand4_to_not` | biały | Panel 36B#1 [Slot 6 (NAND4 NAND4), wyjście Y] (gniazdo 1) | Panel 36B#1 [Slot 1 (NOT NOT1), wejście A] (gniazdo 2) |
