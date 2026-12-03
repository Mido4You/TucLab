# Instrukcja okablowania: Lab 6 - Zadanie 4: Pełny 1-bitowy subtraktor (Full Subtractor)

Liczba paneli: **3** | Liczba przewodów: **11**

Realizacja pełnego 1-bitowego subtraktora: P = A xor B, D = P xor Bin, Bout = (~A * B) + (~P * Bin) z użyciem wyjścia zanegowanego Z1.Z_bar.

**Mapowanie wejść:** `A` -> Panel 35 `Z1`, `B` -> Panel 35 `Z2`, `Bin` -> Panel 35 `Z3`
**Sygnały wyjściowe:** `D` ← `XOR2.Y`, `Bout` ← `OR1.Y`

## Etap 2: Sygnały wejściowe z Panelu 35 (Zadajniki)

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **1** | `A` | czerwony | Panel 35 [Zadajnik 1, wyjście Z] (gniazdo 2) | Panel 36W#1 [Slot 1 (XOR2 XOR1), wejście A] (gniazdo 1) |
| **2** | `A_bar` | #e67e22 | Panel 35 [Zadajnik 1, wyjście Z̄] (gniazdo 2) | Panel 36W#1 [Slot 4 (AND2 AND1), wejście A] (gniazdo 1) |
| **3** | `B` | niebieski | Panel 35 [Zadajnik 2, wyjście Z] (gniazdo 2) | Panel 36W#1 [Slot 1 (XOR2 XOR1), wejście B] (gniazdo 1) |
| **4** | `B` | niebieski | Panel 36W#1 [Slot 1 (XOR2 XOR1), wejście B] (gniazdo 2) | Panel 36W#1 [Slot 4 (AND2 AND1), wejście B] (gniazdo 2) |
| **5** | `Bin` | turkusowy | Panel 35 [Zadajnik 3, wyjście Z] (gniazdo 2) | Panel 36W#1 [Slot 2 (XOR2 XOR2), wejście B] (gniazdo 1) |
| **6** | `Bin` | turkusowy | Panel 36W#1 [Slot 2 (XOR2 XOR2), wejście B] (gniazdo 2) | Panel 36W#2 [Slot 1 (AND2 AND2), wejście B] (gniazdo 1) |

## Etap 3: Logika wewnętrzna i pętle sprzężeń

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **7** | `P_xor` | żółty | Panel 36W#1 [Slot 1 (XOR2 XOR1), wyjście Y] (gniazdo 1) | Panel 36W#1 [Slot 2 (XOR2 XOR2), wejście A] (gniazdo 2) |
| **8** | `P_xor` | żółty | Panel 36W#1 [Slot 2 (XOR2 XOR2), wejście A] (gniazdo 1) | Panel 36W#1 [Slot 3 (NOT NOT1), wejście A] (gniazdo 1) |
| **9** | `P_bar` | fioletowy | Panel 36W#1 [Slot 3 (NOT NOT1), wyjście Y] (gniazdo 2) | Panel 36W#2 [Slot 1 (AND2 AND2), wejście A] (gniazdo 1) |

## Etap 4: Wyjścia końcowe i sygnalizacja LED

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **10** | `notA_B` | zielony | Panel 36W#1 [Slot 4 (AND2 AND1), wyjście Y] (gniazdo 2) | Panel 36W#2 [Slot 2 (OR2 OR1), wejście A] (gniazdo 1) |
| **11** | `notP_Bin` | biały | Panel 36W#2 [Slot 1 (AND2 AND2), wyjście Y] (gniazdo 1) | Panel 36W#2 [Slot 2 (OR2 OR1), wejście B] (gniazdo 2) |
