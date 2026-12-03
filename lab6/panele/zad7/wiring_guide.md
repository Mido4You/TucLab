# Instrukcja okablowania: Lab 6 - Zadanie 7: Szeregowy sumator (Full Adder + przerzutnik D)

Liczba paneli: **4** | Liczba przewodów: **14**

Szeregowy sumator binarny (dane A, B podawane od LSB do MSB): pełny sumator 1-bitowy (36W#1 + 36W#2) połączony z przerzutnikiem D (38#1 FF1) zapamiętującym przeniesienie.

**Mapowanie wejść:** `A` -> Panel 35 `Z1`, `B` -> Panel 35 `Z2`, `CLK` -> Panel 35 `Z3`, `RST_bar` -> Panel 35 `Z4`
**Sygnały wyjściowe:** `S` ← `XOR2.Y`, `C` ← `FF1.Q`, `Cout` ← `OR1.Y`

## Etap 1: Zasilanie i masa (połączenia bazowe 0V / +5V)

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **1** | `S_bar_V5` | ciemnoczerwony (+5V) | Panel 38#1 [Szyna +5V (1)] (gniazdo 1) | Panel 38#1 [Przerzutnik FF1, wejście ustawiające S̄] (gniazdo 1) |
| **2** | `RST_bar` | szary (0V / masa) | Panel 35 [Zadajnik 4, wyjście Z] (gniazdo 2) | Panel 38#1 [Przerzutnik FF1, wejście zerujące R̄] (gniazdo 1) |

## Etap 2: Sygnały wejściowe z Panelu 35 (Zadajniki)

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **3** | `A` | czerwony | Panel 35 [Zadajnik 1, wyjście Z] (gniazdo 2) | Panel 36W#1 [Slot 1 (XOR2 XOR1), wejście A] (gniazdo 1) |
| **4** | `A` | czerwony | Panel 36W#1 [Slot 1 (XOR2 XOR1), wejście A] (gniazdo 2) | Panel 36W#1 [Slot 3 (AND2 AND1), wejście A] (gniazdo 2) |
| **5** | `B` | turkusowy | Panel 35 [Zadajnik 2, wyjście Z] (gniazdo 2) | Panel 36W#1 [Slot 1 (XOR2 XOR1), wejście B] (gniazdo 1) |
| **6** | `B` | turkusowy | Panel 36W#1 [Slot 1 (XOR2 XOR1), wejście B] (gniazdo 2) | Panel 36W#1 [Slot 3 (AND2 AND1), wejście B] (gniazdo 2) |
| **7** | `CLK` | niebieski | Panel 35 [Zadajnik 3, wyjście Z] (gniazdo 2) | Panel 38#1 [Przerzutnik FF1, wejście zegarowe C] (gniazdo 1) |

## Etap 3: Logika wewnętrzna i pętle sprzężeń

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **8** | `P_prop` | pomarańczowy | Panel 36W#1 [Slot 1 (XOR2 XOR1), wyjście Y] (gniazdo 1) | Panel 36W#1 [Slot 2 (XOR2 XOR2), wejście A] (gniazdo 2) |
| **9** | `P_prop` | pomarańczowy | Panel 36W#1 [Slot 2 (XOR2 XOR2), wejście A] (gniazdo 1) | Panel 36W#1 [Slot 4 (AND2 AND2), wejście A] (gniazdo 1) |
| **10** | `Cin_Q` | zielony | Panel 38#1 [Przerzutnik FF1, wyjście Q] (gniazdo 2) | Panel 36W#1 [Slot 2 (XOR2 XOR2), wejście B] (gniazdo 1) |
| **11** | `Cin_Q` | zielony | Panel 36W#1 [Slot 2 (XOR2 XOR2), wejście B] (gniazdo 2) | Panel 36W#1 [Slot 4 (AND2 AND2), wejście B] (gniazdo 2) |
| **12** | `A_B` | fioletowy | Panel 36W#1 [Slot 3 (AND2 AND1), wyjście Y] (gniazdo 2) | Panel 36W#2 [Slot 1 (OR2 OR1), wejście A] (gniazdo 1) |
| **13** | `P_C` | żółty | Panel 36W#1 [Slot 4 (AND2 AND2), wyjście Y] (gniazdo 2) | Panel 36W#2 [Slot 1 (OR2 OR1), wejście B] (gniazdo 1) |

## Etap 4: Wyjścia końcowe i sygnalizacja LED

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **14** | `D_carry` | biały | Panel 36W#2 [Slot 1 (OR2 OR1), wyjście Y] (gniazdo 1) | Panel 38#1 [Przerzutnik FF1, wejście D] (gniazdo 2) |
