# Instrukcja okablowania: Lab 5 — Zadanie 6 (Wariant D + bramki): Dzielnik ÷2 / ÷4, największe wypełnienie

Liczba paneli: **3** | Liczba przewodów: **12**

Licznik mod-4 na przerzutnikach D (Panel 38: D0=!Q0, D1=Q1 XOR Q0) + bramki na Panelu 36W: Y = Q0 + P * Q1.

**Mapowanie wejść:** `P` → Panel 35 `Z1`, `CLK` → Panel 35 `Z2`, `RST_bar` → Panel 35 `Z3`
**Sygnały wyjściowe:** `Q0` ← `FF1.Q`, `Q1` ← `FF2.Q`, `Y` ← `OUT_Y.Y`

## Etap 1: Zasilanie i masa (połączenia bazowe 0V / +5V)

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **1** | `RST_bar` | szary (0V / masa) | Panel 35 [Zadajnik 3, wyjście Z] (gniazdo 2) | Panel 38#1 [Przerzutnik FF1, wejście zerujące R̄] (gniazdo 1) |
| **2** | `RST_bar` | szary (0V / masa) | Panel 38#1 [Przerzutnik FF1, wejście zerujące R̄] (gniazdo 2) | Panel 38#1 [Przerzutnik FF2, wejście zerujące R̄] (gniazdo 2) |

## Etap 2: Sygnały wejściowe z Panelu 35 (Zadajniki)

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **3** | `P_high` | czerwony | Panel 35 [Zadajnik 1, wyjście Z] (gniazdo 2) | Panel 36W#1 [Slot 2 (AND2 G_AND), wejście A] (gniazdo 1) |
| **4** | `CLK` | niebieski | Panel 35 [Zadajnik 2, wyjście Z] (gniazdo 2) | Panel 38#1 [Przerzutnik FF1, wejście zegarowe C] (gniazdo 1) |
| **5** | `CLK` | niebieski | Panel 38#1 [Przerzutnik FF1, wejście zegarowe C] (gniazdo 2) | Panel 38#1 [Przerzutnik FF2, wejście zegarowe C] (gniazdo 2) |

## Etap 3: Logika wewnętrzna i pętle sprzężeń

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **6** | `D0_loop` | turkusowy | Panel 38#1 [Przerzutnik FF1, wyjście Q̄] (gniazdo 1) | Panel 38#1 [Przerzutnik FF1, wejście D] (gniazdo 2) |
| **7** | `Q0` | zielony | Panel 38#1 [Przerzutnik FF1, wyjście Q] (gniazdo 2) | Panel 36W#1 [Slot 1 (XOR2 G_XOR), wejście B] (gniazdo 1) |
| **8** | `Q0` | zielony | Panel 36W#1 [Slot 1 (XOR2 G_XOR), wejście B] (gniazdo 2) | Panel 36W#1 [Slot 3 (OR2 OUT_Y), wejście A] (gniazdo 2) |
| **9** | `Q1` | fioletowy | Panel 38#1 [Przerzutnik FF2, wyjście Q] (gniazdo 2) | Panel 36W#1 [Slot 2 (AND2 G_AND), wejście B] (gniazdo 1) |
| **10** | `Q1` | fioletowy | Panel 36W#1 [Slot 2 (AND2 G_AND), wejście B] (gniazdo 2) | Panel 36W#1 [Slot 1 (XOR2 G_XOR), wejście A] (gniazdo 2) |
| **11** | `D1_in` | żółty | Panel 36W#1 [Slot 1 (XOR2 G_XOR), wyjście Y] (gniazdo 1) | Panel 38#1 [Przerzutnik FF2, wejście D] (gniazdo 2) |

## Etap 4: Wyjścia końcowe i sygnalizacja LED

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **12** | `and_out` | biały | Panel 36W#1 [Slot 2 (AND2 G_AND), wyjście Y] (gniazdo 1) | Panel 36W#1 [Slot 3 (OR2 OUT_Y), wejście B] (gniazdo 2) |
