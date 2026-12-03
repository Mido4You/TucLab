# Instrukcja okablowania: Lab 5 — Zadanie 7: Mnożenie przez 2 dla N-bitowej liczby szeregowej (od LSB)

Liczba paneli: **2** | Liczba przewodów: **3**

Przesunięcie bitowe w lewo realizowane 1 przerzutnikiem D (D=X, Y=Q) bez bramek dodatkowych. Po wyzerowaniu RST_bar=0 pierwszy wyjściowy bit LSB wynosi 0, kolejne powtarzają bity wejścia z opóźnieniem o 1 takt.

**Mapowanie wejść:** `X` → Panel 35 `Z1`, `CLK` → Panel 35 `Z2`, `RST_bar` → Panel 35 `Z3`
**Sygnały wyjściowe:** `Y` ← `FF1.Q`

## Etap 1: Zasilanie i masa (połączenia bazowe 0V / +5V)

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **3** | `RST_bar` | szary (0V / masa) | Panel 35 [Zadajnik 3, wyjście Z] (gniazdo 2) | Panel 38#1 [Przerzutnik FF1, wejście zerujące R̄] (gniazdo 1) |

## Etap 2: Sygnały wejściowe z Panelu 35 (Zadajniki)

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **1** | `X` | czerwony | Panel 35 [Zadajnik 1, wyjście Z] (gniazdo 2) | Panel 38#1 [Przerzutnik FF1, wejście D] (gniazdo 1) |
| **2** | `CLK` | niebieski | Panel 35 [Zadajnik 2, wyjście Z] (gniazdo 2) | Panel 38#1 [Przerzutnik FF1, wejście zegarowe C] (gniazdo 1) |
