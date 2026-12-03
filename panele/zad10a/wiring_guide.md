# Instrukcja okablowania: Lab 6 - Zadanie 10a: Sumator 5-bitowy w zapisie modułowym (SM)

Liczba paneli: **8** | Liczba przewodów: **44**

Projekt 5-bitowego sumatora SM na dwóch sumatorach 47A bez znaku: Ez = A4^B4, ADD1 = |A| + (|B|^Ez) + Ez -> (C4, W), K = Ez*~C4, ADD2 = (W^K) + K -> |S|, S4 = A4^K, V = ~Ez*C4.

**Mapowanie wejść:** `A4` -> `35#1.Z1`, `A3` -> `35#1.Z2`, `A2` -> `35#1.Z3`, `A1` -> `35#1.Z4`, `A0` -> `35#1.Z5`, `B4` -> `35#2.Z1`, `B3` -> `35#2.Z2`, `B2` -> `35#2.Z3`, `B1` -> `35#2.Z4`, `B0` -> `35#2.Z5`
**Sygnały wyjściowe:** `V` ← `AND2.Y`, `S4` ← `XOR2.Y`, `S3` ← `ADD2.S3`, `S2` ← `ADD2.S2`, `S1` ← `ADD2.S1`, `S0` ← `ADD2.S0`

## Etap 1: Zasilanie i masa (połączenia bazowe 0V / +5V)

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **1** | `ADD2_B_GND` | szary (0V / masa) | Panel 47A#2 [Szyna 0V / masa (0)] (gniazdo 1) | Panel 47A#2 [Sumator 4-bitowy ADD2, wejście B2] (gniazdo 1) |
| **2** | `ADD2_B_GND` | szary (0V / masa) | Panel 47A#2 [Sumator 4-bitowy ADD2, wejście B2] (gniazdo 2) | Panel 47A#2 [Sumator 4-bitowy ADD2, wejście B1] (gniazdo 2) |
| **3** | `ADD2_B_GND` | szary (0V / masa) | Panel 47A#2 [Sumator 4-bitowy ADD2, wejście B1] (gniazdo 1) | Panel 47A#2 [Sumator 4-bitowy ADD2, wejście B0] (gniazdo 1) |
| **4** | `ADD2_B_GND` | szary (0V / masa) | Panel 47A#2 [Sumator 4-bitowy ADD2, wejście B0] (gniazdo 2) | Panel 47A#2 [Sumator 4-bitowy ADD2, wejście B3] (gniazdo 2) |

## Etap 2: Sygnały wejściowe z Panelu 35 (Zadajniki)

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **5** | `A4` | czerwony | Panel 35#1 [Zadajnik 1, wyjście Z] (gniazdo 2) | Panel 36W#2 [Slot 1 (XOR2 XOR1), wejście A] (gniazdo 1) |
| **6** | `A4` | czerwony | Panel 36W#2 [Slot 1 (XOR2 XOR1), wejście A] (gniazdo 2) | Panel 36W#2 [Slot 4 (XOR2 XOR2), wejście A] (gniazdo 2) |
| **7** | `A3` | #e67e22 | Panel 35#1 [Zadajnik 2, wyjście Z] (gniazdo 2) | Panel 47A#1 [Sumator 4-bitowy ADD1, wejście A3] (gniazdo 1) |
| **8** | `A2` | #f59e0b | Panel 35#1 [Zadajnik 3, wyjście Z] (gniazdo 2) | Panel 47A#1 [Sumator 4-bitowy ADD1, wejście A2] (gniazdo 1) |
| **9** | `A1` | żółty | Panel 35#1 [Zadajnik 4, wyjście Z] (gniazdo 2) | Panel 47A#1 [Sumator 4-bitowy ADD1, wejście A1] (gniazdo 1) |
| **10** | `A0` | czerwony (+5V) | Panel 35#1 [Zadajnik 5, wyjście Z] (gniazdo 2) | Panel 47A#1 [Sumator 4-bitowy ADD1, wejście A0] (gniazdo 1) |
| **11** | `B4` | niebieski | Panel 35#2 [Zadajnik 1, wyjście Z] (gniazdo 2) | Panel 36W#2 [Slot 1 (XOR2 XOR1), wejście B] (gniazdo 1) |
| **12** | `B3` | turkusowy | Panel 35#2 [Zadajnik 2, wyjście Z] (gniazdo 2) | Panel 36W#1 [Slot 4 (XOR2 XB3), wejście A] (gniazdo 1) |
| **13** | `B2` | zielony | Panel 35#2 [Zadajnik 3, wyjście Z] (gniazdo 2) | Panel 36W#1 [Slot 3 (XOR2 XB2), wejście A] (gniazdo 1) |
| **14** | `B1` | niebieski | Panel 35#2 [Zadajnik 4, wyjście Z] (gniazdo 2) | Panel 36W#1 [Slot 2 (XOR2 XB1), wejście A] (gniazdo 1) |
| **15** | `B0` | fioletowy | Panel 35#2 [Zadajnik 5, wyjście Z] (gniazdo 2) | Panel 36W#1 [Slot 1 (XOR2 XB0), wejście A] (gniazdo 1) |

## Etap 3: Logika wewnętrzna i pętle sprzężeń

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **16** | `Ez` | pomarańczowy | Panel 36W#2 [Slot 1 (XOR2 XOR1), wyjście Y] (gniazdo 1) | Panel 36W#2 [Slot 3 (AND2 AND1), wejście A] (gniazdo 2) |
| **17** | `Ez` | pomarańczowy | Panel 36W#2 [Slot 3 (AND2 AND1), wejście A] (gniazdo 1) | Panel 36W#1 [Slot 3 (XOR2 XB2), wejście B] (gniazdo 2) |
| **18** | `Ez` | pomarańczowy | Panel 36W#1 [Slot 3 (XOR2 XB2), wejście B] (gniazdo 1) | Panel 36W#1 [Slot 2 (XOR2 XB1), wejście B] (gniazdo 1) |
| **19** | `Ez` | pomarańczowy | Panel 36W#1 [Slot 2 (XOR2 XB1), wejście B] (gniazdo 2) | Panel 36W#1 [Slot 1 (XOR2 XB0), wejście B] (gniazdo 2) |
| **20** | `Ez` | pomarańczowy | Panel 36W#1 [Slot 1 (XOR2 XB0), wejście B] (gniazdo 1) | Panel 36W#1 [Slot 4 (XOR2 XB3), wejście B] (gniazdo 1) |
| **21** | `Ez` | pomarańczowy | Panel 36W#2 [Slot 1 (XOR2 XOR1), wyjście Y] (gniazdo 2) | Panel 47A#1 [Sumator 4-bitowy ADD1, przeniesienie wejściowe C0] (gniazdo 1) |
| **22** | `Ez` | pomarańczowy | Panel 47A#1 [Sumator 4-bitowy ADD1, przeniesienie wejściowe C0] (gniazdo 2) | Panel 36W#4 [Slot 1 (NOT NOT2), wejście A] (gniazdo 1) |
| **23** | `B3_eff` | turkusowy | Panel 36W#1 [Slot 4 (XOR2 XB3), wyjście Y] (gniazdo 2) | Panel 47A#1 [Sumator 4-bitowy ADD1, wejście B3] (gniazdo 1) |
| **24** | `B2_eff` | zielony | Panel 36W#1 [Slot 3 (XOR2 XB2), wyjście Y] (gniazdo 2) | Panel 47A#1 [Sumator 4-bitowy ADD1, wejście B2] (gniazdo 1) |
| **25** | `B1_eff` | niebieski | Panel 36W#1 [Slot 2 (XOR2 XB1), wyjście Y] (gniazdo 2) | Panel 47A#1 [Sumator 4-bitowy ADD1, wejście B1] (gniazdo 1) |
| **26** | `B0_eff` | fioletowy | Panel 36W#1 [Slot 1 (XOR2 XB0), wyjście Y] (gniazdo 2) | Panel 47A#1 [Sumator 4-bitowy ADD1, wejście B0] (gniazdo 1) |
| **27** | `C4_1` | magentowy | Panel 47A#1 [Sumator 4-bitowy ADD1, przeniesienie wyjściowe C4] (gniazdo 2) | Panel 36W#2 [Slot 2 (NOT NOT1), wejście A] (gniazdo 2) |
| **28** | `C4_1` | magentowy | Panel 47A#1 [Sumator 4-bitowy ADD1, przeniesienie wyjściowe C4] (gniazdo 1) | Panel 36W#4 [Slot 2 (AND2 AND2), wejście B] (gniazdo 1) |
| **29** | `not_C4` | magentowy | Panel 36W#2 [Slot 2 (NOT NOT1), wyjście Y] (gniazdo 1) | Panel 36W#2 [Slot 3 (AND2 AND1), wejście B] (gniazdo 2) |
| **30** | `K_kor` | biały | Panel 36W#2 [Slot 3 (AND2 AND1), wyjście Y] (gniazdo 1) | Panel 36W#2 [Slot 4 (XOR2 XOR2), wejście B] (gniazdo 2) |
| **31** | `K_kor` | biały | Panel 36W#2 [Slot 3 (AND2 AND1), wyjście Y] (gniazdo 2) | Panel 36W#3 [Slot 3 (XOR2 XW2), wejście B] (gniazdo 1) |
| **32** | `K_kor` | biały | Panel 36W#3 [Slot 3 (XOR2 XW2), wejście B] (gniazdo 2) | Panel 36W#3 [Slot 2 (XOR2 XW1), wejście B] (gniazdo 2) |
| **33** | `K_kor` | biały | Panel 36W#3 [Slot 2 (XOR2 XW1), wejście B] (gniazdo 1) | Panel 36W#3 [Slot 1 (XOR2 XW0), wejście B] (gniazdo 1) |
| **34** | `K_kor` | biały | Panel 36W#3 [Slot 1 (XOR2 XW0), wejście B] (gniazdo 2) | Panel 36W#3 [Slot 4 (XOR2 XW3), wejście B] (gniazdo 2) |
| **35** | `K_kor` | biały | Panel 36W#3 [Slot 4 (XOR2 XW3), wejście B] (gniazdo 1) | Panel 47A#2 [Sumator 4-bitowy ADD2, przeniesienie wejściowe C0] (gniazdo 1) |
| **36** | `W3` | #e67e22 | Panel 47A#1 [Sumator 4-bitowy ADD1, wyjście S3] (gniazdo 2) | Panel 36W#3 [Slot 4 (XOR2 XW3), wejście A] (gniazdo 1) |
| **37** | `W2` | #f59e0b | Panel 47A#1 [Sumator 4-bitowy ADD1, wyjście S2] (gniazdo 2) | Panel 36W#3 [Slot 3 (XOR2 XW2), wejście A] (gniazdo 1) |
| **38** | `W1` | żółty | Panel 47A#1 [Sumator 4-bitowy ADD1, wyjście S1] (gniazdo 2) | Panel 36W#3 [Slot 2 (XOR2 XW1), wejście A] (gniazdo 1) |
| **39** | `W0` | czerwony (+5V) | Panel 47A#1 [Sumator 4-bitowy ADD1, wyjście S0] (gniazdo 2) | Panel 36W#3 [Slot 1 (XOR2 XW0), wejście A] (gniazdo 1) |

## Etap 4: Wyjścia końcowe i sygnalizacja LED

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **40** | `W3_kor` | turkusowy | Panel 36W#3 [Slot 4 (XOR2 XW3), wyjście Y] (gniazdo 2) | Panel 47A#2 [Sumator 4-bitowy ADD2, wejście A3] (gniazdo 1) |
| **41** | `W2_kor` | zielony | Panel 36W#3 [Slot 3 (XOR2 XW2), wyjście Y] (gniazdo 2) | Panel 47A#2 [Sumator 4-bitowy ADD2, wejście A2] (gniazdo 1) |
| **42** | `W1_kor` | niebieski | Panel 36W#3 [Slot 2 (XOR2 XW1), wyjście Y] (gniazdo 2) | Panel 47A#2 [Sumator 4-bitowy ADD2, wejście A1] (gniazdo 1) |
| **43** | `W0_kor` | fioletowy | Panel 36W#3 [Slot 1 (XOR2 XW0), wyjście Y] (gniazdo 2) | Panel 47A#2 [Sumator 4-bitowy ADD2, wejście A0] (gniazdo 1) |
| **44** | `not_Ez` | biały | Panel 36W#4 [Slot 1 (NOT NOT2), wyjście Y] (gniazdo 1) | Panel 36W#4 [Slot 2 (AND2 AND2), wejście A] (gniazdo 2) |
