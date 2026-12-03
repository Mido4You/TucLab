# Instrukcja okablowania: Lab 6 - Zadanie 8: Szeregowy komparator (od LSB do MSB)

Liczba paneli: **4** | Liczba przewodów: **25**

Automat Moore'a porównujący liczby bit po bicie od LSB do MSB: X=~(A^B), D_G = A*~B + X*Q_G, D_L = ~A*B + X*Q_L, EQ = ~(Q_G + Q_L).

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
| **5** | `A` | czerwony | Panel 35 [Zadajnik 1, wyjście Z] (gniazdo 2) | Panel 36W#1 [Slot 1 (XOR2 XOR1), wejście A] (gniazdo 1) |
| **6** | `A` | czerwony | Panel 36W#1 [Slot 1 (XOR2 XOR1), wejście A] (gniazdo 2) | Panel 36W#1 [Slot 2 (AND2 AND1), wejście A] (gniazdo 2) |
| **7** | `A_bar` | #e67e22 | Panel 35 [Zadajnik 1, wyjście Z̄] (gniazdo 2) | Panel 36W#1 [Slot 3 (AND2 AND2), wejście A] (gniazdo 1) |
| **8** | `B` | turkusowy | Panel 35 [Zadajnik 2, wyjście Z] (gniazdo 2) | Panel 36W#1 [Slot 1 (XOR2 XOR1), wejście B] (gniazdo 1) |
| **9** | `B` | turkusowy | Panel 36W#1 [Slot 1 (XOR2 XOR1), wejście B] (gniazdo 2) | Panel 36W#1 [Slot 3 (AND2 AND2), wejście B] (gniazdo 2) |
| **10** | `B_bar` | niebieski | Panel 35 [Zadajnik 2, wyjście Z̄] (gniazdo 2) | Panel 36W#1 [Slot 2 (AND2 AND1), wejście B] (gniazdo 1) |
| **11** | `CLK` | niebieski | Panel 35 [Zadajnik 3, wyjście Z] (gniazdo 2) | Panel 38#1 [Przerzutnik FF1, wejście zegarowe C] (gniazdo 1) |
| **12** | `CLK` | niebieski | Panel 38#1 [Przerzutnik FF1, wejście zegarowe C] (gniazdo 2) | Panel 38#1 [Przerzutnik FF2, wejście zegarowe C] (gniazdo 2) |

## Etap 3: Logika wewnętrzna i pętle sprzężeń

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **13** | `AxorB` | żółty | Panel 36W#1 [Slot 1 (XOR2 XOR1), wyjście Y] (gniazdo 1) | Panel 38#1 [Wbudowany inwerter NOT, wejście A] (gniazdo 2) |
| **14** | `X_eq` | pomarańczowy | Panel 38#1 [Wbudowany inwerter NOT, wyjście Y] (gniazdo 2) | Panel 36W#2 [Slot 2 (AND2 AND4), wejście A] (gniazdo 1) |
| **15** | `X_eq` | pomarańczowy | Panel 36W#2 [Slot 2 (AND2 AND4), wejście A] (gniazdo 2) | Panel 36W#2 [Slot 1 (AND2 AND3), wejście A] (gniazdo 2) |
| **16** | `Q_G` | zielony | Panel 38#1 [Przerzutnik FF1, wyjście Q] (gniazdo 2) | Panel 36W#2 [Slot 1 (AND2 AND3), wejście B] (gniazdo 1) |
| **17** | `Q_G` | zielony | Panel 36W#2 [Slot 1 (AND2 AND3), wejście B] (gniazdo 2) | Panel 36W#2 [Slot 4 (NOR2 NOR1), wejście A] (gniazdo 2) |
| **18** | `Q_L` | fioletowy | Panel 38#1 [Przerzutnik FF2, wyjście Q] (gniazdo 2) | Panel 36W#2 [Slot 4 (NOR2 NOR1), wejście B] (gniazdo 1) |
| **19** | `Q_L` | fioletowy | Panel 36W#2 [Slot 4 (NOR2 NOR1), wejście B] (gniazdo 2) | Panel 36W#2 [Slot 2 (AND2 AND4), wejście B] (gniazdo 2) |
| **20** | `AgtB` | czerwony (+5V) | Panel 36W#1 [Slot 2 (AND2 AND1), wyjście Y] (gniazdo 1) | Panel 36W#1 [Slot 4 (OR2 OR1), wejście A] (gniazdo 2) |
| **21** | `X_QG` | zielony | Panel 36W#2 [Slot 1 (AND2 AND3), wyjście Y] (gniazdo 1) | Panel 36W#1 [Slot 4 (OR2 OR1), wejście B] (gniazdo 2) |
| **22** | `AltB` | magentowy | Panel 36W#1 [Slot 3 (AND2 AND2), wyjście Y] (gniazdo 2) | Panel 36W#2 [Slot 3 (OR2 OR2), wejście A] (gniazdo 1) |
| **23** | `X_QL` | fioletowy | Panel 36W#2 [Slot 2 (AND2 AND4), wyjście Y] (gniazdo 1) | Panel 36W#2 [Slot 3 (OR2 OR2), wejście B] (gniazdo 2) |

## Etap 4: Wyjścia końcowe i sygnalizacja LED

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **24** | `D_G` | biały | Panel 36W#1 [Slot 4 (OR2 OR1), wyjście Y] (gniazdo 1) | Panel 38#1 [Przerzutnik FF1, wejście D] (gniazdo 2) |
| **25** | `D_L` | biały | Panel 36W#2 [Slot 3 (OR2 OR2), wyjście Y] (gniazdo 1) | Panel 38#1 [Przerzutnik FF2, wejście D] (gniazdo 2) |
