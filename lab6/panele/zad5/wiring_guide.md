# Instrukcja okablowania: Lab 6 - Zadanie 5: Pełny 1-bitowy komparator (od LSB do MSB)

Liczba paneli: **4** | Liczba przewodów: **17**

Komparator iteracyjny z porównaniem od bitów najmniej znaczących: X = ~(A xor B), Gout = A*~B + X*Gin, Eout = X*Ein, Lout = ~A*B + X*Lin.

**Mapowanie wejść:** `A` -> Panel 35 `Z1`, `B` -> Panel 35 `Z2`, `Gin` -> Panel 35 `Z3`, `Ein` -> Panel 35 `Z4`, `Lin` -> Panel 35 `Z5`
**Sygnały wyjściowe:** `Gout` ← `OR1.Y`, `Eout` ← `AND3.Y`, `Lout` ← `OR2.Y`

## Etap 2: Sygnały wejściowe z Panelu 35 (Zadajniki)

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **1** | `A` | czerwony | Panel 35 [Zadajnik 1, wyjście Z] (gniazdo 2) | Panel 36W#1 [Slot 1 (XOR2 XOR1), wejście A] (gniazdo 1) |
| **2** | `A` | czerwony | Panel 36W#1 [Slot 1 (XOR2 XOR1), wejście A] (gniazdo 2) | Panel 36W#1 [Slot 3 (AND2 AND1), wejście A] (gniazdo 2) |
| **3** | `A_bar` | #e67e22 | Panel 35 [Zadajnik 1, wyjście Z̄] (gniazdo 2) | Panel 36W#1 [Slot 4 (AND2 AND2), wejście A] (gniazdo 1) |
| **4** | `B` | niebieski | Panel 35 [Zadajnik 2, wyjście Z] (gniazdo 2) | Panel 36W#1 [Slot 1 (XOR2 XOR1), wejście B] (gniazdo 1) |
| **5** | `B` | niebieski | Panel 36W#1 [Slot 1 (XOR2 XOR1), wejście B] (gniazdo 2) | Panel 36W#1 [Slot 4 (AND2 AND2), wejście B] (gniazdo 2) |
| **6** | `B_bar` | niebieski | Panel 35 [Zadajnik 2, wyjście Z̄] (gniazdo 2) | Panel 36W#1 [Slot 3 (AND2 AND1), wejście B] (gniazdo 1) |
| **7** | `Gin` | turkusowy | Panel 35 [Zadajnik 3, wyjście Z] (gniazdo 2) | Panel 36W#2 [Slot 2 (AND2 AND4), wejście B] (gniazdo 1) |
| **8** | `Ein` | zielony | Panel 35 [Zadajnik 4, wyjście Z] (gniazdo 2) | Panel 36W#2 [Slot 1 (AND2 AND3), wejście B] (gniazdo 1) |
| **9** | `Lin` | fioletowy | Panel 35 [Zadajnik 5, wyjście Z] (gniazdo 2) | Panel 36W#2 [Slot 3 (AND2 AND5), wejście B] (gniazdo 1) |

## Etap 3: Logika wewnętrzna i pętle sprzężeń

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **10** | `AxorB` | żółty | Panel 36W#1 [Slot 1 (XOR2 XOR1), wyjście Y] (gniazdo 1) | Panel 36W#1 [Slot 2 (NOT NOT1), wejście A] (gniazdo 2) |
| **11** | `X_eq` | pomarańczowy | Panel 36W#1 [Slot 2 (NOT NOT1), wyjście Y] (gniazdo 2) | Panel 36W#2 [Slot 2 (AND2 AND4), wejście A] (gniazdo 1) |
| **12** | `X_eq` | pomarańczowy | Panel 36W#2 [Slot 2 (AND2 AND4), wejście A] (gniazdo 2) | Panel 36W#2 [Slot 1 (AND2 AND3), wejście A] (gniazdo 2) |
| **13** | `X_eq` | pomarańczowy | Panel 36W#2 [Slot 1 (AND2 AND3), wejście A] (gniazdo 1) | Panel 36W#2 [Slot 3 (AND2 AND5), wejście A] (gniazdo 1) |

## Etap 4: Wyjścia końcowe i sygnalizacja LED

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **14** | `AgtB` | czerwony (+5V) | Panel 36W#1 [Slot 3 (AND2 AND1), wyjście Y] (gniazdo 2) | Panel 36W#2 [Slot 4 (OR2 OR1), wejście A] (gniazdo 1) |
| **15** | `X_Gin` | biały | Panel 36W#2 [Slot 2 (AND2 AND4), wyjście Y] (gniazdo 1) | Panel 36W#2 [Slot 4 (OR2 OR1), wejście B] (gniazdo 2) |
| **16** | `AltB` | magentowy | Panel 36W#1 [Slot 4 (AND2 AND2), wyjście Y] (gniazdo 2) | Panel 36W#3 [Slot 1 (OR2 OR2), wejście A] (gniazdo 1) |
| **17** | `X_Lin` | biały | Panel 36W#2 [Slot 3 (AND2 AND5), wyjście Y] (gniazdo 2) | Panel 36W#3 [Slot 1 (OR2 OR2), wejście B] (gniazdo 1) |
