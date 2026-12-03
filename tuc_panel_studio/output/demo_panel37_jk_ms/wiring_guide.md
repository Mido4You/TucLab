# Instrukcja okablowania: Demo Panel 37: Przerzutnik JK Master-Slave (wyzwalanie zboczem opadającym C oraz S̄/R̄)

Liczba paneli: **2** | Liczba przewodów: **5**

Dowód działania JK-MS na Panelu 37: zbocze narastające 0->1 ładuje tylko stopień Master, a wyjście Q zmienia stan dopiero przy opadającym zboczu 1->0.

**Mapowanie wejść:** `C` → Panel 35 `Z1`, `S_bar` → Panel 35 `Z2`, `R_bar` → Panel 35 `Z3`
**Sygnały wyjściowe:** `Q` ← `JK1.Q`, `Q_bar` ← `JK1.Q_bar`

## Etap 1: Zasilanie i masa (połączenia bazowe 0V / +5V)

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **1** | `JK_V5` | ciemnoczerwony (+5V) | Panel 37#1 [Szyna +5V (1)] (gniazdo 1) | Panel 37#1 [Przerzutnik JK1, wejście K] (gniazdo 1) |
| **2** | `JK_V5` | ciemnoczerwony (+5V) | Panel 37#1 [Przerzutnik JK1, wejście K] (gniazdo 2) | Panel 37#1 [Przerzutnik JK1, wejście J] (gniazdo 2) |

## Etap 2: Sygnały wejściowe z Panelu 35 (Zadajniki)

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **3** | `CLK` | niebieski | Panel 35 [Zadajnik 1, wyjście Z] (gniazdo 2) | Panel 37#1 [Przerzutnik JK1, wejście zegarowe C] (gniazdo 1) |
| **4** | `S_bar` | pomarańczowy | Panel 35 [Zadajnik 2, wyjście Z] (gniazdo 2) | Panel 37#1 [Przerzutnik JK1, wejście ustawiające S̄] (gniazdo 1) |
| **5** | `R_bar` | fioletowy | Panel 35 [Zadajnik 3, wyjście Z] (gniazdo 2) | Panel 37#1 [Przerzutnik JK1, wejście zerujące R̄] (gniazdo 1) |
