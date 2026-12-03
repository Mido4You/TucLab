# Instrukcja okablowania: Lab 6 - Zadanie 2: Badanie 4-bitowego komparatora (Moduł 47B)

Liczba paneli: **2** | Liczba przewodów: **11**

Połączenie Panelu 35 (Z1..Z4 = A3..A0, Z5..Z8 = B3..B0) z komparatorem 47B (I_EQ=+5V, I_GT=0V, I_LT=0V) w celu weryfikacji pracy w kodzie NKB (bez znaku).

**Mapowanie wejść:** `A3` -> Panel 35 `Z1`, `A2` -> Panel 35 `Z2`, `A1` -> Panel 35 `Z3`, `A0` -> Panel 35 `Z4`, `B3` -> Panel 35 `Z5`, `B2` -> Panel 35 `Z6`, `B1` -> Panel 35 `Z7`, `B0` -> Panel 35 `Z8`
**Sygnały wyjściowe:** `GT` ← `CMP1.O_GT`, `EQ` ← `CMP1.O_EQ`, `LT` ← `CMP1.O_LT`

## Etap 1: Zasilanie i masa (połączenia bazowe 0V / +5V)

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **1** | `Kask_EQ_V5` | ciemnoczerwony (+5V) | Panel 47B [Szyna +5V (1)] (gniazdo 3) | Panel 47B [Komparator 4-bitowy CMP1, wejście kaskadowe A=B] (gniazdo 1) |
| **2** | `Kask_GT_LT_GND` | szary (0V / masa) | Panel 47B [Szyna 0V / masa (0)] (gniazdo 1) | Panel 47B [Komparator 4-bitowy CMP1, wejście kaskadowe A<B] (gniazdo 1) |
| **3** | `Kask_GT_LT_GND` | szary (0V / masa) | Panel 47B [Komparator 4-bitowy CMP1, wejście kaskadowe A<B] (gniazdo 2) | Panel 47B [Komparator 4-bitowy CMP1, wejście kaskadowe A>B] (gniazdo 2) |

## Etap 2: Sygnały wejściowe z Panelu 35 (Zadajniki)

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **4** | `A3` | czerwony | Panel 35 [Zadajnik 1, wyjście Z] (gniazdo 2) | Panel 47B [Komparator 4-bitowy CMP1, wejście A3] (gniazdo 1) |
| **5** | `A2` | #e67e22 | Panel 35 [Zadajnik 2, wyjście Z] (gniazdo 2) | Panel 47B [Komparator 4-bitowy CMP1, wejście A2] (gniazdo 1) |
| **6** | `A1` | #f59e0b | Panel 35 [Zadajnik 3, wyjście Z] (gniazdo 2) | Panel 47B [Komparator 4-bitowy CMP1, wejście A1] (gniazdo 1) |
| **7** | `A0` | żółty | Panel 35 [Zadajnik 4, wyjście Z] (gniazdo 2) | Panel 47B [Komparator 4-bitowy CMP1, wejście A0] (gniazdo 1) |
| **8** | `B3` | niebieski | Panel 35 [Zadajnik 5, wyjście Z] (gniazdo 2) | Panel 47B [Komparator 4-bitowy CMP1, wejście B3] (gniazdo 1) |
| **9** | `B2` | turkusowy | Panel 35 [Zadajnik 6, wyjście Z] (gniazdo 2) | Panel 47B [Komparator 4-bitowy CMP1, wejście B2] (gniazdo 1) |
| **10** | `B1` | zielony | Panel 35 [Zadajnik 7, wyjście Z] (gniazdo 2) | Panel 47B [Komparator 4-bitowy CMP1, wejście B1] (gniazdo 1) |
| **11** | `B0` | fioletowy | Panel 35 [Zadajnik 8, wyjście Z] (gniazdo 2) | Panel 47B [Komparator 4-bitowy CMP1, wejście B0] (gniazdo 1) |
