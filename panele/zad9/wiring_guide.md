# Instrukcja okablowania: Lab 6 - Zadanie 9: Szeregowy komparator (od MSB do LSB)

Liczba paneli: **4** | Liczba przewodów: **20**

Automat Moore'a porównujący liczby bit po bicie od MSB do LSB: E = ~(Q_G + Q_L), D_G = Q_G + E*A*~B, D_L = Q_L + E*~A*B (pierwsza różnica zatrzaskuje wynik).

**Mapowanie wejść:** `A` -> Panel 35 `Z1`, `B` -> Panel 35 `Z2`, `CLK` -> Panel 35 `Z3`, `RST_bar` -> Panel 35 `Z4`
**Sygnały wyjściowe:** `GT` ← `FF1.Q`, `EQ` ← `NOR1.Y`, `LT` ← `FF2.Q`

## Etap 1: Zasilanie i masa (połączenia bazowe 0V / +5V)

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **1** | `S_bar_V5` | ciemnoczerwony (+5V) | Panel 38#1 [Szyna +5V (1)] (gniazdo 4) | Panel 38#1 [Przerzutnik FF2, wejście ustawiające S̄] (gniazdo 1) |
| **2** | `S_bar_V5` | ciemnoczerwony (+5V) | Panel 38#1 [Szyna +5V (1)] (gniazdo 1) | Panel 38#1 [Przerzutnik FF1, wejście ustawiające S̄] (gniazdo 1) |
| **3** | `RST_bar` | szary (0V / masa) | Panel 35 [Zadajnik 4, wyjście Z] (gniazdo 2) | Panel 38#1 [Przerzutnik FF1, wejście zerujące R̄] (gniazdo 1) |
| **4** | `RST_bar` | szary (0V / masa) | Panel 38#1 [Przerzutnik FF1, wejście zerujące R̄] (gniazdo 2) | Panel 38#1 [Przerzutnik FF2, wejście zerujące R̄] (gniazdo 2) |

## Etap 2: Sygnały wejściowe z Panelu 35 (Zadajniki)

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **5** | `A` | czerwony | Panel 35 [Zadajnik 1, wyjście Z] (gniazdo 2) | Panel 36W#1 [Slot 2 (AND3 AND1), wejście B] (gniazdo 1) |
| **6** | `A_bar` | #e67e22 | Panel 35 [Zadajnik 1, wyjście Z̄] (gniazdo 2) | Panel 36W#1 [Slot 4 (AND3 AND2), wejście B] (gniazdo 1) |
| **7** | `B` | turkusowy | Panel 35 [Zadajnik 2, wyjście Z] (gniazdo 2) | Panel 36W#1 [Slot 4 (AND3 AND2), wejście C] (gniazdo 1) |
| **8** | `B_bar` | niebieski | Panel 35 [Zadajnik 2, wyjście Z̄] (gniazdo 2) | Panel 36W#1 [Slot 2 (AND3 AND1), wejście C] (gniazdo 1) |
| **9** | `CLK` | niebieski | Panel 35 [Zadajnik 3, wyjście Z] (gniazdo 2) | Panel 38#1 [Przerzutnik FF1, wejście zegarowe C] (gniazdo 1) |
| **10** | `CLK` | niebieski | Panel 38#1 [Przerzutnik FF1, wejście zegarowe C] (gniazdo 2) | Panel 38#1 [Przerzutnik FF2, wejście zegarowe C] (gniazdo 2) |

## Etap 3: Logika wewnętrzna i pętle sprzężeń

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **11** | `Q_G` | zielony | Panel 38#1 [Przerzutnik FF1, wyjście Q] (gniazdo 2) | Panel 36W#1 [Slot 1 (NOR2 NOR1), wejście A] (gniazdo 1) |
| **12** | `Q_G` | zielony | Panel 36W#1 [Slot 1 (NOR2 NOR1), wejście A] (gniazdo 2) | Panel 36W#1 [Slot 3 (OR2 OR1), wejście A] (gniazdo 2) |
| **13** | `Q_L` | fioletowy | Panel 38#1 [Przerzutnik FF2, wyjście Q] (gniazdo 2) | Panel 36W#1 [Slot 1 (NOR2 NOR1), wejście B] (gniazdo 1) |
| **14** | `Q_L` | fioletowy | Panel 36W#1 [Slot 1 (NOR2 NOR1), wejście B] (gniazdo 2) | Panel 36W#2 [Slot 1 (OR2 OR2), wejście A] (gniazdo 1) |
| **15** | `E_eq` | żółty | Panel 36W#1 [Slot 1 (NOR2 NOR1), wyjście Y] (gniazdo 1) | Panel 36W#1 [Slot 2 (AND3 AND1), wejście A] (gniazdo 2) |
| **16** | `E_eq` | żółty | Panel 36W#1 [Slot 2 (AND3 AND1), wejście A] (gniazdo 1) | Panel 36W#1 [Slot 4 (AND3 AND2), wejście A] (gniazdo 1) |
| **17** | `E_GT` | pomarańczowy | Panel 36W#1 [Slot 2 (AND3 AND1), wyjście Y] (gniazdo 1) | Panel 36W#1 [Slot 3 (OR2 OR1), wejście B] (gniazdo 2) |
| **18** | `E_LT` | czerwony (+5V) | Panel 36W#1 [Slot 4 (AND3 AND2), wyjście Y] (gniazdo 2) | Panel 36W#2 [Slot 1 (OR2 OR2), wejście B] (gniazdo 1) |

## Etap 4: Wyjścia końcowe i sygnalizacja LED

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **19** | `D_G` | biały | Panel 36W#1 [Slot 3 (OR2 OR1), wyjście Y] (gniazdo 1) | Panel 38#1 [Przerzutnik FF1, wejście D] (gniazdo 2) |
| **20** | `D_L` | biały | Panel 36W#2 [Slot 1 (OR2 OR2), wyjście Y] (gniazdo 1) | Panel 38#1 [Przerzutnik FF2, wejście D] (gniazdo 2) |
