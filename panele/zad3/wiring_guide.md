# Instrukcja okablowania: Lab 6 - Zadanie 3: Pełny 1-bitowy sumator (Full Adder)

Liczba paneli: **3** | Liczba przewodów: **10**

Realizacja pełnego 1-bitowego sumatora: P = A xor B, S = P xor Cin, Cout = (A*B) + (P*Cin) na panelach 35 + 36W#1 + 36W#2.

**Mapowanie wejść:** `A` -> Panel 35 `Z1`, `B` -> Panel 35 `Z2`, `Cin` -> Panel 35 `Z3`
**Sygnały wyjściowe:** `S` ← `XOR2.Y`, `Cout` ← `OR1.Y`

## Etap 2: Sygnały wejściowe z Panelu 35 (Zadajniki)

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **1** | `A` | czerwony | Panel 35 [Zadajnik 1, wyjście Z] (gniazdo 2) | Panel 36W#1 [Slot 1 (XOR2 XOR1), wejście A] (gniazdo 1) |
| **2** | `A` | czerwony | Panel 36W#1 [Slot 1 (XOR2 XOR1), wejście A] (gniazdo 2) | Panel 36W#1 [Slot 3 (AND2 AND1), wejście A] (gniazdo 2) |
| **3** | `B` | niebieski | Panel 35 [Zadajnik 2, wyjście Z] (gniazdo 2) | Panel 36W#1 [Slot 1 (XOR2 XOR1), wejście B] (gniazdo 1) |
| **4** | `B` | niebieski | Panel 36W#1 [Slot 1 (XOR2 XOR1), wejście B] (gniazdo 2) | Panel 36W#1 [Slot 3 (AND2 AND1), wejście B] (gniazdo 2) |
| **5** | `Cin` | turkusowy | Panel 35 [Zadajnik 3, wyjście Z] (gniazdo 2) | Panel 36W#1 [Slot 2 (XOR2 XOR2), wejście B] (gniazdo 1) |
| **6** | `Cin` | turkusowy | Panel 36W#1 [Slot 2 (XOR2 XOR2), wejście B] (gniazdo 2) | Panel 36W#1 [Slot 4 (AND2 AND2), wejście B] (gniazdo 2) |

## Etap 3: Logika wewnętrzna i pętle sprzężeń

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **7** | `P_prop` | pomarańczowy | Panel 36W#1 [Slot 1 (XOR2 XOR1), wyjście Y] (gniazdo 1) | Panel 36W#1 [Slot 2 (XOR2 XOR2), wejście A] (gniazdo 2) |
| **8** | `P_prop` | pomarańczowy | Panel 36W#1 [Slot 2 (XOR2 XOR2), wejście A] (gniazdo 1) | Panel 36W#1 [Slot 4 (AND2 AND2), wejście A] (gniazdo 1) |

## Etap 4: Wyjścia końcowe i sygnalizacja LED

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **9** | `G_gen` | fioletowy | Panel 36W#1 [Slot 3 (AND2 AND1), wyjście Y] (gniazdo 2) | Panel 36W#2 [Slot 1 (OR2 OR1), wejście A] (gniazdo 1) |
| **10** | `P_Cin` | zielony | Panel 36W#1 [Slot 4 (AND2 AND2), wyjście Y] (gniazdo 2) | Panel 36W#2 [Slot 1 (OR2 OR1), wejście B] (gniazdo 1) |
