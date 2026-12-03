# Instrukcja okablowania: Lab 6 - Zadanie 1: Badanie 4-bitowego sumatora (Moduł 47A)

Liczba paneli: **2** | Liczba przewodów: **9**

Połączenie Panelu 35 (Z1..Z4 = A3..A0, Z5..Z8 = B3..B0) z sumatorem 47A (C0=0V) w celu weryfikacji działania w kodzie NKB (bez znaku).

**Mapowanie wejść:** `A3` -> Panel 35 `Z1`, `A2` -> Panel 35 `Z2`, `A1` -> Panel 35 `Z3`, `A0` -> Panel 35 `Z4`, `B3` -> Panel 35 `Z5`, `B2` -> Panel 35 `Z6`, `B1` -> Panel 35 `Z7`, `B0` -> Panel 35 `Z8`
**Sygnały wyjściowe:** `C4` ← `ADD1.C4`, `S3` ← `ADD1.S3`, `S2` ← `ADD1.S2`, `S1` ← `ADD1.S1`, `S0` ← `ADD1.S0`

## Etap 1: Zasilanie i masa (połączenia bazowe 0V / +5V)

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **1** | `C0_GND` | szary (0V / masa) | Panel 47A [Szyna 0V / masa (0)] (gniazdo 5) | Panel 47A [Sumator 4-bitowy ADD1, przeniesienie wejściowe C0] (gniazdo 1) |

## Etap 2: Sygnały wejściowe z Panelu 35 (Zadajniki)

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **2** | `A3` | czerwony | Panel 35 [Zadajnik 1, wyjście Z] (gniazdo 2) | Panel 47A [Sumator 4-bitowy ADD1, wejście A3] (gniazdo 1) |
| **3** | `A2` | #e67e22 | Panel 35 [Zadajnik 2, wyjście Z] (gniazdo 2) | Panel 47A [Sumator 4-bitowy ADD1, wejście A2] (gniazdo 1) |
| **4** | `A1` | #f59e0b | Panel 35 [Zadajnik 3, wyjście Z] (gniazdo 2) | Panel 47A [Sumator 4-bitowy ADD1, wejście A1] (gniazdo 1) |
| **5** | `A0` | żółty | Panel 35 [Zadajnik 4, wyjście Z] (gniazdo 2) | Panel 47A [Sumator 4-bitowy ADD1, wejście A0] (gniazdo 1) |
| **6** | `B3` | niebieski | Panel 35 [Zadajnik 5, wyjście Z] (gniazdo 2) | Panel 47A [Sumator 4-bitowy ADD1, wejście B3] (gniazdo 1) |
| **7** | `B2` | turkusowy | Panel 35 [Zadajnik 6, wyjście Z] (gniazdo 2) | Panel 47A [Sumator 4-bitowy ADD1, wejście B2] (gniazdo 1) |
| **8** | `B1` | zielony | Panel 35 [Zadajnik 7, wyjście Z] (gniazdo 2) | Panel 47A [Sumator 4-bitowy ADD1, wejście B1] (gniazdo 1) |
| **9** | `B0` | fioletowy | Panel 35 [Zadajnik 8, wyjście Z] (gniazdo 2) | Panel 47A [Sumator 4-bitowy ADD1, wejście B0] (gniazdo 1) |
