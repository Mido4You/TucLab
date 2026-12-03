# Instrukcja okablowania: Demo Panel 44C: Multiplekser 16:1 (74150 z Ē) + inwerter z Panelu 36B

Liczba paneli: **3** | Liczba przewodów: **22**

Realizacja funkcji 4 zmiennych na multiplekserze 16:1 (Panel 44C) ze strobem Ē na Z5 i adresami A(LSB)..D(MSB) na Z1..Z4.

**Mapowanie wejść:** `A` → Panel 35 `Z1`, `B` → Panel 35 `Z2`, `C` → Panel 35 `Z3`, `D` → Panel 35 `Z4`, `E_bar` → Panel 35 `Z5`
**Sygnały wyjściowe:** `Y_bar` ← `MUX1.Y_bar`, `Y` ← `NOT1.Y`

## Etap 1: Zasilanie i masa (połączenia bazowe 0V / +5V)

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **1** | `data_1` | ciemnoczerwony (+5V) | Panel 44C#1 [Szyna +5V (1)] (gniazdo 4) | Panel 44C#1 [Multiplekser, pin I3] (gniazdo 1) |
| **2** | `data_1` | ciemnoczerwony (+5V) | Panel 44C#1 [Multiplekser, pin I3] (gniazdo 2) | Panel 44C#1 [Multiplekser, pin I4] (gniazdo 1) |
| **3** | `data_1` | ciemnoczerwony (+5V) | Panel 44C#1 [Multiplekser, pin I4] (gniazdo 2) | Panel 44C#1 [Multiplekser, pin I1] (gniazdo 2) |
| **4** | `data_1` | ciemnoczerwony (+5V) | Panel 44C#1 [Szyna +5V (1)] (gniazdo 7) | Panel 44C#1 [Multiplekser, pin I7] (gniazdo 1) |
| **5** | `data_1` | ciemnoczerwony (+5V) | Panel 44C#1 [Multiplekser, pin I7] (gniazdo 2) | Panel 44C#1 [Multiplekser, pin I8] (gniazdo 1) |
| **6** | `data_1` | ciemnoczerwony (+5V) | Panel 44C#1 [Multiplekser, pin I8] (gniazdo 2) | Panel 44C#1 [Multiplekser, pin I11] (gniazdo 2) |
| **7** | `data_1` | ciemnoczerwony (+5V) | Panel 44C#1 [Multiplekser, pin I11] (gniazdo 1) | Panel 44C#1 [Multiplekser, pin I12] (gniazdo 1) |
| **8** | `data_1` | ciemnoczerwony (+5V) | Panel 44C#1 [Multiplekser, pin I12] (gniazdo 2) | Panel 44C#1 [Multiplekser, pin I13] (gniazdo 2) |
| **9** | `data_1` | ciemnoczerwony (+5V) | Panel 44C#1 [Multiplekser, pin I13] (gniazdo 1) | Panel 44C#1 [Multiplekser, pin I14] (gniazdo 1) |
| **10** | `data_0` | szary (0V / masa) | Panel 44C#1 [Szyna 0V / masa (0)] (gniazdo 4) | Panel 44C#1 [Multiplekser, pin I15] (gniazdo 1) |
| **11** | `data_0` | szary (0V / masa) | Panel 44C#1 [Szyna 0V / masa (0)] (gniazdo 1) | Panel 44C#1 [Multiplekser, pin I9] (gniazdo 1) |
| **12** | `data_0` | szary (0V / masa) | Panel 44C#1 [Multiplekser, pin I9] (gniazdo 2) | Panel 44C#1 [Multiplekser, pin I10] (gniazdo 1) |
| **13** | `data_0` | szary (0V / masa) | Panel 44C#1 [Multiplekser, pin I10] (gniazdo 2) | Panel 44C#1 [Multiplekser, pin I6] (gniazdo 2) |
| **14** | `data_0` | szary (0V / masa) | Panel 44C#1 [Multiplekser, pin I6] (gniazdo 1) | Panel 44C#1 [Multiplekser, pin I5] (gniazdo 2) |
| **15** | `data_0` | szary (0V / masa) | Panel 44C#1 [Multiplekser, pin I5] (gniazdo 1) | Panel 44C#1 [Multiplekser, pin I2] (gniazdo 1) |
| **16** | `data_0` | szary (0V / masa) | Panel 44C#1 [Multiplekser, pin I2] (gniazdo 2) | Panel 44C#1 [Multiplekser, pin I0] (gniazdo 2) |

## Etap 2: Sygnały wejściowe z Panelu 35 (Zadajniki)

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **17** | `addr_A` | czerwony | Panel 35 [Zadajnik 1, wyjście Z] (gniazdo 2) | Panel 44C#1 [Multiplekser, pin A] (gniazdo 1) |
| **18** | `addr_B` | niebieski | Panel 35 [Zadajnik 2, wyjście Z] (gniazdo 2) | Panel 44C#1 [Multiplekser, pin B] (gniazdo 1) |
| **19** | `addr_C` | turkusowy | Panel 35 [Zadajnik 3, wyjście Z] (gniazdo 2) | Panel 44C#1 [Multiplekser, pin C] (gniazdo 1) |
| **20** | `addr_D` | fioletowy | Panel 35 [Zadajnik 4, wyjście Z] (gniazdo 2) | Panel 44C#1 [Multiplekser, pin D] (gniazdo 1) |
| **21** | `enable_n` | pomarańczowy | Panel 35 [Zadajnik 5, wyjście Z] (gniazdo 2) | Panel 44C#1 [Multiplekser, strob zezwolenia Ē] (gniazdo 1) |

## Etap 4: Wyjścia końcowe i sygnalizacja LED

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **22** | `mux_out` | biały | Panel 44C#1 [Multiplekser, wyjście zanegowane Ȳ] (gniazdo 2) | Panel 36B#1 [Slot 1 (NOT NOT1), wejście A] (gniazdo 1) |
