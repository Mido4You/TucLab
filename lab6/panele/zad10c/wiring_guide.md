# Instrukcja okablowania: Lab 6 - Zadanie 10c: Sumator 5-bitowy w zapisie dopełnieniowym (U2)

Liczba paneli: **5** | Liczba przewodów: **21**

Rozszerzenie sumatora 47A o 5. bit znaku w kodzie U2: pełny sumator dla bitów znaku (S4 = A4^B4^C4, C5 = A4*B4 + (A4^B4)*C4) oraz detekcja przepełnienia V = C4^C5.

**Mapowanie wejść:** `A4` -> `35#1.Z1`, `A3` -> `35#1.Z2`, `A2` -> `35#1.Z3`, `A1` -> `35#1.Z4`, `A0` -> `35#1.Z5`, `B4` -> `35#2.Z1`, `B3` -> `35#2.Z2`, `B2` -> `35#2.Z3`, `B1` -> `35#2.Z4`, `B0` -> `35#2.Z5`
**Sygnały wyjściowe:** `V` ← `XOR3.Y`, `S4` ← `XOR2.Y`, `S3` ← `ADD1.S3`, `S2` ← `ADD1.S2`, `S1` ← `ADD1.S1`, `S0` ← `ADD1.S0`

## Etap 1: Zasilanie i masa (połączenia bazowe 0V / +5V)

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **1** | `C0_GND` | szary (0V / masa) | Panel 47A#1 [Szyna 0V / masa (0)] (gniazdo 5) | Panel 47A#1 [Sumator 4-bitowy ADD1, przeniesienie wejściowe C0] (gniazdo 1) |

## Etap 2: Sygnały wejściowe z Panelu 35 (Zadajniki)

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **2** | `A4` | czerwony | Panel 35#1 [Zadajnik 1, wyjście Z] (gniazdo 2) | Panel 36W#1 [Slot 1 (XOR2 XOR1), wejście A] (gniazdo 1) |
| **3** | `A4` | czerwony | Panel 36W#1 [Slot 1 (XOR2 XOR1), wejście A] (gniazdo 2) | Panel 36W#1 [Slot 3 (AND2 AND1), wejście A] (gniazdo 2) |
| **4** | `A3` | #e67e22 | Panel 35#1 [Zadajnik 2, wyjście Z] (gniazdo 2) | Panel 47A#1 [Sumator 4-bitowy ADD1, wejście A3] (gniazdo 1) |
| **5** | `A2` | #f59e0b | Panel 35#1 [Zadajnik 3, wyjście Z] (gniazdo 2) | Panel 47A#1 [Sumator 4-bitowy ADD1, wejście A2] (gniazdo 1) |
| **6** | `A1` | żółty | Panel 35#1 [Zadajnik 4, wyjście Z] (gniazdo 2) | Panel 47A#1 [Sumator 4-bitowy ADD1, wejście A1] (gniazdo 1) |
| **7** | `A0` | czerwony (+5V) | Panel 35#1 [Zadajnik 5, wyjście Z] (gniazdo 2) | Panel 47A#1 [Sumator 4-bitowy ADD1, wejście A0] (gniazdo 1) |
| **8** | `B4` | niebieski | Panel 35#2 [Zadajnik 1, wyjście Z] (gniazdo 2) | Panel 36W#1 [Slot 1 (XOR2 XOR1), wejście B] (gniazdo 1) |
| **9** | `B4` | niebieski | Panel 36W#1 [Slot 1 (XOR2 XOR1), wejście B] (gniazdo 2) | Panel 36W#1 [Slot 3 (AND2 AND1), wejście B] (gniazdo 2) |
| **10** | `B3` | turkusowy | Panel 35#2 [Zadajnik 2, wyjście Z] (gniazdo 2) | Panel 47A#1 [Sumator 4-bitowy ADD1, wejście B3] (gniazdo 1) |
| **11** | `B2` | zielony | Panel 35#2 [Zadajnik 3, wyjście Z] (gniazdo 2) | Panel 47A#1 [Sumator 4-bitowy ADD1, wejście B2] (gniazdo 1) |
| **12** | `B1` | niebieski | Panel 35#2 [Zadajnik 4, wyjście Z] (gniazdo 2) | Panel 47A#1 [Sumator 4-bitowy ADD1, wejście B1] (gniazdo 1) |
| **13** | `B0` | fioletowy | Panel 35#2 [Zadajnik 5, wyjście Z] (gniazdo 2) | Panel 47A#1 [Sumator 4-bitowy ADD1, wejście B0] (gniazdo 1) |

## Etap 3: Logika wewnętrzna i pętle sprzężeń

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **14** | `C4` | pomarańczowy | Panel 47A#1 [Sumator 4-bitowy ADD1, przeniesienie wyjściowe C4] (gniazdo 2) | Panel 36W#1 [Slot 2 (XOR2 XOR2), wejście B] (gniazdo 1) |
| **15** | `C4` | pomarańczowy | Panel 36W#1 [Slot 2 (XOR2 XOR2), wejście B] (gniazdo 2) | Panel 36W#1 [Slot 4 (AND2 AND2), wejście B] (gniazdo 2) |
| **16** | `C4` | pomarańczowy | Panel 36W#1 [Slot 4 (AND2 AND2), wejście B] (gniazdo 1) | Panel 36W#2 [Slot 2 (XOR2 XOR3), wejście A] (gniazdo 1) |
| **17** | `P_prop` | magentowy | Panel 36W#1 [Slot 1 (XOR2 XOR1), wyjście Y] (gniazdo 1) | Panel 36W#1 [Slot 2 (XOR2 XOR2), wejście A] (gniazdo 2) |
| **18** | `P_prop` | magentowy | Panel 36W#1 [Slot 2 (XOR2 XOR2), wejście A] (gniazdo 1) | Panel 36W#1 [Slot 4 (AND2 AND2), wejście A] (gniazdo 1) |
| **19** | `A4B4` | zielony | Panel 36W#1 [Slot 3 (AND2 AND1), wyjście Y] (gniazdo 2) | Panel 36W#2 [Slot 1 (OR2 OR1), wejście A] (gniazdo 1) |
| **20** | `PC4` | niebieski | Panel 36W#1 [Slot 4 (AND2 AND2), wyjście Y] (gniazdo 2) | Panel 36W#2 [Slot 1 (OR2 OR1), wejście B] (gniazdo 1) |

## Etap 4: Wyjścia końcowe i sygnalizacja LED

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **21** | `C5` | biały | Panel 36W#2 [Slot 1 (OR2 OR1), wyjście Y] (gniazdo 1) | Panel 36W#2 [Slot 2 (XOR2 XOR3), wejście B] (gniazdo 2) |
