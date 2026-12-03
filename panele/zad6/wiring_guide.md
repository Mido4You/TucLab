# Instrukcja okablowania: Lab 6 - Zadanie 6: Pełny 1-bitowy komparator (od MSB do LSB)

Liczba paneli: **3** | Liczba przewodów: **15**

Komparator iteracyjny z porównaniem od bitów najbardziej znaczących: Gout = Gin + Ein*A*~B, Lout = Lin + Ein*~A*B, Eout = Ein*~(A xor B).

**Mapowanie wejść:** `A` -> Panel 35 `Z1`, `B` -> Panel 35 `Z2`, `Gin` -> Panel 35 `Z3`, `Ein` -> Panel 35 `Z4`, `Lin` -> Panel 35 `Z5`
**Sygnały wyjściowe:** `Gout` ← `OR1.Y`, `Eout` ← `AND3.Y`, `Lout` ← `OR2.Y`

## Etap 2: Sygnały wejściowe z Panelu 35 (Zadajniki)

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **1** | `A` | czerwony | Panel 35 [Zadajnik 1, wyjście Z] (gniazdo 2) | Panel 36W#1 [Slot 1 (AND3 AND1), wejście B] (gniazdo 1) |
| **2** | `A` | czerwony | Panel 36W#1 [Slot 1 (AND3 AND1), wejście B] (gniazdo 2) | Panel 36W#2 [Slot 1 (XOR2 XOR1), wejście A] (gniazdo 1) |
| **3** | `A_bar` | #e67e22 | Panel 35 [Zadajnik 1, wyjście Z̄] (gniazdo 2) | Panel 36W#1 [Slot 3 (AND3 AND2), wejście B] (gniazdo 1) |
| **4** | `B` | niebieski | Panel 35 [Zadajnik 2, wyjście Z] (gniazdo 2) | Panel 36W#1 [Slot 3 (AND3 AND2), wejście C] (gniazdo 1) |
| **5** | `B` | niebieski | Panel 36W#1 [Slot 3 (AND3 AND2), wejście C] (gniazdo 2) | Panel 36W#2 [Slot 1 (XOR2 XOR1), wejście B] (gniazdo 1) |
| **6** | `B_bar` | niebieski | Panel 35 [Zadajnik 2, wyjście Z̄] (gniazdo 2) | Panel 36W#1 [Slot 1 (AND3 AND1), wejście C] (gniazdo 1) |
| **7** | `Gin` | turkusowy | Panel 35 [Zadajnik 3, wyjście Z] (gniazdo 2) | Panel 36W#1 [Slot 2 (OR2 OR1), wejście A] (gniazdo 1) |
| **8** | `Ein` | zielony | Panel 35 [Zadajnik 4, wyjście Z] (gniazdo 2) | Panel 36W#1 [Slot 3 (AND3 AND2), wejście A] (gniazdo 1) |
| **9** | `Ein` | zielony | Panel 36W#1 [Slot 3 (AND3 AND2), wejście A] (gniazdo 2) | Panel 36W#1 [Slot 1 (AND3 AND1), wejście A] (gniazdo 2) |
| **10** | `Ein` | zielony | Panel 36W#1 [Slot 1 (AND3 AND1), wejście A] (gniazdo 1) | Panel 36W#2 [Slot 3 (AND2 AND3), wejście A] (gniazdo 1) |
| **11** | `Lin` | fioletowy | Panel 35 [Zadajnik 5, wyjście Z] (gniazdo 2) | Panel 36W#1 [Slot 4 (OR2 OR2), wejście A] (gniazdo 1) |

## Etap 3: Logika wewnętrzna i pętle sprzężeń

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **12** | `AxorB` | żółty | Panel 36W#2 [Slot 1 (XOR2 XOR1), wyjście Y] (gniazdo 1) | Panel 36W#2 [Slot 2 (NOT NOT1), wejście A] (gniazdo 2) |
| **13** | `X_eq` | pomarańczowy | Panel 36W#2 [Slot 2 (NOT NOT1), wyjście Y] (gniazdo 1) | Panel 36W#2 [Slot 3 (AND2 AND3), wejście B] (gniazdo 2) |

## Etap 4: Wyjścia końcowe i sygnalizacja LED

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **14** | `Ein_GT` | biały | Panel 36W#1 [Slot 1 (AND3 AND1), wyjście Y] (gniazdo 1) | Panel 36W#1 [Slot 2 (OR2 OR1), wejście B] (gniazdo 2) |
| **15** | `Ein_LT` | biały | Panel 36W#1 [Slot 3 (AND3 AND2), wyjście Y] (gniazdo 1) | Panel 36W#1 [Slot 4 (OR2 OR2), wejście B] (gniazdo 2) |
