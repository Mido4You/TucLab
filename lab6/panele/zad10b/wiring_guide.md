# Instrukcja okablowania: Lab 6 - Zadanie 10b: Sumator 5-bitowy w zapisie odwrotnym (U1)

Liczba paneli: **7** | Liczba przewodów: **35**

Bezpętlowa 2-stopniowa realizacja sumatora U1 na dwóch sumatorach 47A: ADD1 dodaje młodsze 4 bity, blok znaku wylicza przeniesienie cykliczne C5, a ADD2 dodaje C5 na LSB.

**Mapowanie wejść:** `A4` -> `35#1.Z1`, `A3` -> `35#1.Z2`, `A2` -> `35#1.Z3`, `A1` -> `35#1.Z4`, `A0` -> `35#1.Z5`, `B4` -> `35#2.Z1`, `B3` -> `35#2.Z2`, `B2` -> `35#2.Z3`, `B1` -> `35#2.Z4`, `B0` -> `35#2.Z5`
**Sygnały wyjściowe:** `V` ← `AND3.Y`, `S4` ← `XOR3.Y`, `S3` ← `ADD2.S3`, `S2` ← `ADD2.S2`, `S1` ← `ADD2.S1`, `S0` ← `ADD2.S0`

## Etap 1: Zasilanie i masa (połączenia bazowe 0V / +5V)

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **1** | `ADD1_C0_GND` | szary (0V / masa) | Panel 47A#1 [Szyna 0V / masa (0)] (gniazdo 5) | Panel 47A#1 [Sumator 4-bitowy ADD1, przeniesienie wejściowe C0] (gniazdo 1) |
| **2** | `ADD2_B_GND` | szary (0V / masa) | Panel 47A#2 [Szyna 0V / masa (0)] (gniazdo 1) | Panel 47A#2 [Sumator 4-bitowy ADD2, wejście B2] (gniazdo 1) |
| **3** | `ADD2_B_GND` | szary (0V / masa) | Panel 47A#2 [Sumator 4-bitowy ADD2, wejście B2] (gniazdo 2) | Panel 47A#2 [Sumator 4-bitowy ADD2, wejście B1] (gniazdo 2) |
| **4** | `ADD2_B_GND` | szary (0V / masa) | Panel 47A#2 [Sumator 4-bitowy ADD2, wejście B1] (gniazdo 1) | Panel 47A#2 [Sumator 4-bitowy ADD2, wejście B0] (gniazdo 1) |
| **5** | `ADD2_B_GND` | szary (0V / masa) | Panel 47A#2 [Sumator 4-bitowy ADD2, wejście B0] (gniazdo 2) | Panel 47A#2 [Sumator 4-bitowy ADD2, wejście B3] (gniazdo 2) |

## Etap 2: Sygnały wejściowe z Panelu 35 (Zadajniki)

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **6** | `A4` | czerwony | Panel 35#1 [Zadajnik 1, wyjście Z] (gniazdo 2) | Panel 36W#1 [Slot 1 (XOR2 XOR1), wejście A] (gniazdo 1) |
| **7** | `A4` | czerwony | Panel 36W#1 [Slot 1 (XOR2 XOR1), wejście A] (gniazdo 2) | Panel 36W#1 [Slot 3 (AND2 AND1), wejście A] (gniazdo 2) |
| **8** | `A4` | czerwony | Panel 36W#1 [Slot 3 (AND2 AND1), wejście A] (gniazdo 1) | Panel 36W#2 [Slot 4 (XOR2 XOR4), wejście A] (gniazdo 1) |
| **9** | `A3` | #e67e22 | Panel 35#1 [Zadajnik 2, wyjście Z] (gniazdo 2) | Panel 47A#1 [Sumator 4-bitowy ADD1, wejście A3] (gniazdo 1) |
| **10** | `A2` | #f59e0b | Panel 35#1 [Zadajnik 3, wyjście Z] (gniazdo 2) | Panel 47A#1 [Sumator 4-bitowy ADD1, wejście A2] (gniazdo 1) |
| **11** | `A1` | żółty | Panel 35#1 [Zadajnik 4, wyjście Z] (gniazdo 2) | Panel 47A#1 [Sumator 4-bitowy ADD1, wejście A1] (gniazdo 1) |
| **12** | `A0` | czerwony (+5V) | Panel 35#1 [Zadajnik 5, wyjście Z] (gniazdo 2) | Panel 47A#1 [Sumator 4-bitowy ADD1, wejście A0] (gniazdo 1) |
| **13** | `B4` | niebieski | Panel 35#2 [Zadajnik 1, wyjście Z] (gniazdo 2) | Panel 36W#1 [Slot 1 (XOR2 XOR1), wejście B] (gniazdo 1) |
| **14** | `B4` | niebieski | Panel 36W#1 [Slot 1 (XOR2 XOR1), wejście B] (gniazdo 2) | Panel 36W#1 [Slot 3 (AND2 AND1), wejście B] (gniazdo 2) |
| **15** | `B3` | turkusowy | Panel 35#2 [Zadajnik 2, wyjście Z] (gniazdo 2) | Panel 47A#1 [Sumator 4-bitowy ADD1, wejście B3] (gniazdo 1) |
| **16** | `B2` | zielony | Panel 35#2 [Zadajnik 3, wyjście Z] (gniazdo 2) | Panel 47A#1 [Sumator 4-bitowy ADD1, wejście B2] (gniazdo 1) |
| **17** | `B1` | niebieski | Panel 35#2 [Zadajnik 4, wyjście Z] (gniazdo 2) | Panel 47A#1 [Sumator 4-bitowy ADD1, wejście B1] (gniazdo 1) |
| **18** | `B0` | fioletowy | Panel 35#2 [Zadajnik 5, wyjście Z] (gniazdo 2) | Panel 47A#1 [Sumator 4-bitowy ADD1, wejście B0] (gniazdo 1) |

## Etap 3: Logika wewnętrzna i pętle sprzężeń

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **19** | `W3` | #e67e22 | Panel 47A#1 [Sumator 4-bitowy ADD1, wyjście S3] (gniazdo 2) | Panel 47A#2 [Sumator 4-bitowy ADD2, wejście A3] (gniazdo 1) |
| **20** | `W2` | #f59e0b | Panel 47A#1 [Sumator 4-bitowy ADD1, wyjście S2] (gniazdo 2) | Panel 47A#2 [Sumator 4-bitowy ADD2, wejście A2] (gniazdo 1) |
| **21** | `W1` | żółty | Panel 47A#1 [Sumator 4-bitowy ADD1, wyjście S1] (gniazdo 2) | Panel 47A#2 [Sumator 4-bitowy ADD2, wejście A1] (gniazdo 1) |
| **22** | `W0` | czerwony (+5V) | Panel 47A#1 [Sumator 4-bitowy ADD1, wyjście S0] (gniazdo 2) | Panel 47A#2 [Sumator 4-bitowy ADD2, wejście A0] (gniazdo 1) |
| **23** | `C4_1` | pomarańczowy | Panel 47A#1 [Sumator 4-bitowy ADD1, przeniesienie wyjściowe C4] (gniazdo 2) | Panel 36W#1 [Slot 2 (XOR2 XOR2), wejście B] (gniazdo 1) |
| **24** | `C4_1` | pomarańczowy | Panel 36W#1 [Slot 2 (XOR2 XOR2), wejście B] (gniazdo 2) | Panel 36W#1 [Slot 4 (AND2 AND2), wejście B] (gniazdo 2) |
| **25** | `P_prop` | magentowy | Panel 36W#1 [Slot 1 (XOR2 XOR1), wyjście Y] (gniazdo 1) | Panel 36W#1 [Slot 2 (XOR2 XOR2), wejście A] (gniazdo 2) |
| **26** | `P_prop` | magentowy | Panel 36W#1 [Slot 2 (XOR2 XOR2), wejście A] (gniazdo 1) | Panel 36W#1 [Slot 4 (AND2 AND2), wejście A] (gniazdo 1) |
| **27** | `P_prop` | magentowy | Panel 36W#1 [Slot 1 (XOR2 XOR1), wyjście Y] (gniazdo 2) | Panel 36W#2 [Slot 3 (NOT NOT1), wejście A] (gniazdo 1) |
| **28** | `S4_1` | turkusowy | Panel 36W#1 [Slot 2 (XOR2 XOR2), wyjście Y] (gniazdo 2) | Panel 36W#2 [Slot 2 (XOR2 XOR3), wejście A] (gniazdo 1) |
| **29** | `A4B4` | zielony | Panel 36W#1 [Slot 3 (AND2 AND1), wyjście Y] (gniazdo 2) | Panel 36W#2 [Slot 1 (OR2 OR1), wejście A] (gniazdo 1) |
| **30** | `PC4` | niebieski | Panel 36W#1 [Slot 4 (AND2 AND2), wyjście Y] (gniazdo 2) | Panel 36W#2 [Slot 1 (OR2 OR1), wejście B] (gniazdo 1) |
| **31** | `C5_cyc` | biały | Panel 36W#2 [Slot 1 (OR2 OR1), wyjście Y] (gniazdo 2) | Panel 47A#2 [Sumator 4-bitowy ADD2, przeniesienie wejściowe C0] (gniazdo 1) |
| **32** | `C4_2` | biały | Panel 47A#2 [Sumator 4-bitowy ADD2, przeniesienie wyjściowe C4] (gniazdo 2) | Panel 36W#2 [Slot 2 (XOR2 XOR3), wejście B] (gniazdo 2) |

## Etap 4: Wyjścia końcowe i sygnalizacja LED

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **33** | `S4_fin` | biały | Panel 36W#2 [Slot 2 (XOR2 XOR3), wyjście Y] (gniazdo 1) | Panel 36W#2 [Slot 4 (XOR2 XOR4), wejście B] (gniazdo 2) |
| **34** | `not_P` | biały | Panel 36W#2 [Slot 3 (NOT NOT1), wyjście Y] (gniazdo 2) | Panel 36W#3 [Slot 1 (AND2 AND3), wejście A] (gniazdo 1) |
| **35** | `A4_xor_S4` | biały | Panel 36W#2 [Slot 4 (XOR2 XOR4), wyjście Y] (gniazdo 2) | Panel 36W#3 [Slot 1 (AND2 AND3), wejście B] (gniazdo 1) |
