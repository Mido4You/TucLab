# Instrukcja okablowania: Lab 5 — Zadanie 6: Programowany dzielnik częstotliwości o największym wypełnieniu (÷2: 1/2, ÷4: 3/4)

Liczba paneli: **3** | Liczba przewodów: **12**

Synchroniczny licznik mod-4 na Panelu 37 JK-MS. Wyjście Y = Q0 + P*Q1: aktywne przez 1/2 taktu dla P=0 oraz przez 3 z 4 taktów (stany 01, 10, 11) dla P=1.

**Mapowanie wejść:** `P` → Panel 35 `Z1`, `CLK` → Panel 35 `Z2`, `RST_bar` → Panel 35 `Z3`
**Sygnały wyjściowe:** `Q0` ← `JK1.Q`, `Q1` ← `JK2.Q`, `Y` ← `OUT_Y.Y`

## Etap 1: Zasilanie i masa (połączenia bazowe 0V / +5V)

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **1** | `V5_tie` | ciemnoczerwony (+5V) | Panel 37#1 [Szyna +5V (1)] (gniazdo 1) | Panel 37#1 [Przerzutnik JK1, wejście K] (gniazdo 1) |
| **2** | `V5_tie` | ciemnoczerwony (+5V) | Panel 37#1 [Przerzutnik JK1, wejście K] (gniazdo 2) | Panel 37#1 [Przerzutnik JK1, wejście J] (gniazdo 2) |
| **6** | `RST_bar` | szary (0V / masa) | Panel 35 [Zadajnik 3, wyjście Z] (gniazdo 2) | Panel 37#1 [Przerzutnik JK1, wejście zerujące R̄] (gniazdo 1) |
| **7** | `RST_bar` | szary (0V / masa) | Panel 37#1 [Przerzutnik JK1, wejście zerujące R̄] (gniazdo 2) | Panel 37#1 [Przerzutnik JK2, wejście zerujące R̄] (gniazdo 2) |

## Etap 2: Sygnały wejściowe z Panelu 35 (Zadajniki)

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **3** | `P_high` | czerwony | Panel 35 [Zadajnik 1, wyjście Z] (gniazdo 2) | Panel 36W#1 [Slot 1 (AND2 G_AND), wejście A] (gniazdo 1) |
| **4** | `CLK` | niebieski | Panel 35 [Zadajnik 2, wyjście Z] (gniazdo 2) | Panel 37#1 [Przerzutnik JK1, wejście zegarowe C] (gniazdo 1) |
| **5** | `CLK` | niebieski | Panel 37#1 [Przerzutnik JK1, wejście zegarowe C] (gniazdo 2) | Panel 37#1 [Przerzutnik JK2, wejście zegarowe C] (gniazdo 2) |

## Etap 3: Logika wewnętrzna i pętle sprzężeń

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **8** | `Q0` | zielony | Panel 37#1 [Przerzutnik JK1, wyjście Q] (gniazdo 2) | Panel 36W#1 [Slot 2 (OR2 OUT_Y), wejście A] (gniazdo 1) |
| **9** | `Q0` | zielony | Panel 37#1 [Przerzutnik JK1, wyjście Q] (gniazdo 1) | Panel 37#1 [Przerzutnik JK2, wejście J] (gniazdo 2) |
| **10** | `Q0` | zielony | Panel 37#1 [Przerzutnik JK2, wejście J] (gniazdo 1) | Panel 37#1 [Przerzutnik JK2, wejście K] (gniazdo 1) |
| **11** | `Q1` | fioletowy | Panel 37#1 [Przerzutnik JK2, wyjście Q] (gniazdo 2) | Panel 36W#1 [Slot 1 (AND2 G_AND), wejście B] (gniazdo 1) |

## Etap 4: Wyjścia końcowe i sygnalizacja LED

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **12** | `and_out` | biały | Panel 36W#1 [Slot 1 (AND2 G_AND), wyjście Y] (gniazdo 1) | Panel 36W#1 [Slot 2 (OR2 OUT_Y), wejście B] (gniazdo 2) |
