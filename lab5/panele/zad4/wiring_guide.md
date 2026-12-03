# Instrukcja okablowania: Lab 5 — Zadanie 4: Programowany dzielnik częstotliwości (wypełnienie 1/2: ÷2 lub ÷4)

Liczba paneli: **3** | Liczba przewodów: **14**

Synchroniczny licznik mod-4 na Panelu 37 JK-MS (J0=K0=1, J1=K1=Q0). Wyjście Y = !P*Q0 + P*Q1 daje dokładnie 50% wypełnienia dla obu trybów.

**Mapowanie wejść:** `P` → Panel 35 `Z1`, `CLK` → Panel 35 `Z2`, `RST_bar` → Panel 35 `Z3`
**Sygnały wyjściowe:** `Q0` ← `JK1.Q`, `Q1` ← `JK2.Q`, `Y` ← `OUT_Y.Y`

## Etap 1: Zasilanie i masa (połączenia bazowe 0V / +5V)

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **1** | `V5_tie` | ciemnoczerwony (+5V) | Panel 37#1 [Szyna +5V (1)] (gniazdo 1) | Panel 37#1 [Przerzutnik JK1, wejście K] (gniazdo 1) |
| **2** | `V5_tie` | ciemnoczerwony (+5V) | Panel 37#1 [Przerzutnik JK1, wejście K] (gniazdo 2) | Panel 37#1 [Przerzutnik JK1, wejście J] (gniazdo 2) |
| **7** | `RST_bar` | szary (0V / masa) | Panel 35 [Zadajnik 3, wyjście Z] (gniazdo 2) | Panel 37#1 [Przerzutnik JK1, wejście zerujące R̄] (gniazdo 1) |
| **8** | `RST_bar` | szary (0V / masa) | Panel 37#1 [Przerzutnik JK1, wejście zerujące R̄] (gniazdo 2) | Panel 37#1 [Przerzutnik JK2, wejście zerujące R̄] (gniazdo 2) |

## Etap 2: Sygnały wejściowe z Panelu 35 (Zadajniki)

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **3** | `P_high` | czerwony | Panel 35 [Zadajnik 1, wyjście Z] (gniazdo 2) | Panel 36W#1 [Slot 2 (AND2 G_D4), wejście A] (gniazdo 1) |
| **4** | `P_low` | #e67e22 | Panel 35 [Zadajnik 1, wyjście Z̄] (gniazdo 2) | Panel 36W#1 [Slot 1 (AND2 G_D2), wejście A] (gniazdo 1) |
| **5** | `CLK` | niebieski | Panel 35 [Zadajnik 2, wyjście Z] (gniazdo 2) | Panel 37#1 [Przerzutnik JK1, wejście zegarowe C] (gniazdo 1) |
| **6** | `CLK` | niebieski | Panel 37#1 [Przerzutnik JK1, wejście zegarowe C] (gniazdo 2) | Panel 37#1 [Przerzutnik JK2, wejście zegarowe C] (gniazdo 2) |

## Etap 3: Logika wewnętrzna i pętle sprzężeń

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **9** | `Q0` | zielony | Panel 37#1 [Przerzutnik JK1, wyjście Q] (gniazdo 2) | Panel 36W#1 [Slot 1 (AND2 G_D2), wejście B] (gniazdo 1) |
| **10** | `Q0` | zielony | Panel 37#1 [Przerzutnik JK1, wyjście Q] (gniazdo 1) | Panel 37#1 [Przerzutnik JK2, wejście J] (gniazdo 2) |
| **11** | `Q0` | zielony | Panel 37#1 [Przerzutnik JK2, wejście J] (gniazdo 1) | Panel 37#1 [Przerzutnik JK2, wejście K] (gniazdo 1) |
| **12** | `Q1` | fioletowy | Panel 37#1 [Przerzutnik JK2, wyjście Q] (gniazdo 2) | Panel 36W#1 [Slot 2 (AND2 G_D4), wejście B] (gniazdo 1) |

## Etap 4: Wyjścia końcowe i sygnalizacja LED

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **13** | `t_d2` | biały | Panel 36W#1 [Slot 1 (AND2 G_D2), wyjście Y] (gniazdo 1) | Panel 36W#1 [Slot 3 (OR2 OUT_Y), wejście A] (gniazdo 2) |
| **14** | `t_d4` | biały | Panel 36W#1 [Slot 2 (AND2 G_D4), wyjście Y] (gniazdo 1) | Panel 36W#1 [Slot 3 (OR2 OUT_Y), wejście B] (gniazdo 2) |
