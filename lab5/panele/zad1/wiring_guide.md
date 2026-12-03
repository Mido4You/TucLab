# Instrukcja okablowania: Lab 5 — Zadanie 1: Wykrywacz nieparzystej liczby jedynek w słowach 2-bitowych

Liczba paneli: **3** | Liczba przewodów: **10**

Automat Mealy'ego na przerzutnikach D (Panel 38): Q1 zlicza numer bitu w słowie (D1=!Q1), Q2 zapamiętuje 1. bit (D2=X). Wyjście Y = Q1 * (Q2 XOR X).

**Mapowanie wejść:** `X` → Panel 35 `Z1`, `CLK` → Panel 35 `Z2`, `RST_bar` → Panel 35 `Z3`
**Sygnały wyjściowe:** `Q1` ← `FF1.Q`, `Q2` ← `FF2.Q`, `Y` ← `OUT_Y.Y`

## Etap 1: Zasilanie i masa (połączenia bazowe 0V / +5V)

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **5** | `RST_bar` | szary (0V / masa) | Panel 35 [Zadajnik 3, wyjście Z] (gniazdo 2) | Panel 38#1 [Przerzutnik FF1, wejście zerujące R̄] (gniazdo 1) |
| **6** | `RST_bar` | szary (0V / masa) | Panel 38#1 [Przerzutnik FF1, wejście zerujące R̄] (gniazdo 2) | Panel 38#1 [Przerzutnik FF2, wejście zerujące R̄] (gniazdo 2) |

## Etap 2: Sygnały wejściowe z Panelu 35 (Zadajniki)

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **1** | `X` | czerwony | Panel 35 [Zadajnik 1, wyjście Z] (gniazdo 2) | Panel 38#1 [Przerzutnik FF2, wejście D] (gniazdo 1) |
| **2** | `X` | czerwony | Panel 38#1 [Przerzutnik FF2, wejście D] (gniazdo 2) | Panel 36W#1 [Slot 1 (XOR2 G_XOR), wejście B] (gniazdo 1) |
| **3** | `CLK` | niebieski | Panel 35 [Zadajnik 2, wyjście Z] (gniazdo 2) | Panel 38#1 [Przerzutnik FF1, wejście zegarowe C] (gniazdo 1) |
| **4** | `CLK` | niebieski | Panel 38#1 [Przerzutnik FF1, wejście zegarowe C] (gniazdo 2) | Panel 38#1 [Przerzutnik FF2, wejście zegarowe C] (gniazdo 2) |

## Etap 3: Logika wewnętrzna i pętle sprzężeń

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **7** | `D1_loop` | pomarańczowy | Panel 38#1 [Przerzutnik FF1, wyjście Q̄] (gniazdo 1) | Panel 38#1 [Przerzutnik FF1, wejście D] (gniazdo 2) |
| **8** | `Q1` | zielony | Panel 38#1 [Przerzutnik FF1, wyjście Q] (gniazdo 2) | Panel 36W#1 [Slot 2 (AND2 OUT_Y), wejście A] (gniazdo 1) |
| **9** | `Q2` | fioletowy | Panel 38#1 [Przerzutnik FF2, wyjście Q] (gniazdo 2) | Panel 36W#1 [Slot 1 (XOR2 G_XOR), wejście A] (gniazdo 1) |

## Etap 4: Wyjścia końcowe i sygnalizacja LED

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **10** | `xor_out` | biały | Panel 36W#1 [Slot 1 (XOR2 G_XOR), wyjście Y] (gniazdo 1) | Panel 36W#1 [Slot 2 (AND2 OUT_Y), wejście B] (gniazdo 2) |
