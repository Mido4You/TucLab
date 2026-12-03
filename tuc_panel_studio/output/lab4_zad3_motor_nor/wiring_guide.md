# Instrukcja okablowania: Lab 4 — Zadanie 3: Sterowanie silnikiem P, L, H z blokadą przeciwnych kierunków (35 + 36W)

Liczba paneli: **4** | Liczba przewodów: **16**

Realizacja na bramkach AND, OR, NOR i NOT bez przerzutników: S1 = xP*!L, R1 = xH; S2 = xL*!P, R2 = xH; H = NOR(P, L).

**Mapowanie wejść:** `xP` → Panel 35 `Z1`, `xL` → Panel 35 `Z2`, `xH` → Panel 35 `Z3`
**Sygnały wyjściowe:** `P` ← `P_REG.Y`, `L` ← `L_REG.Y`, `H` ← `OUT_H.Y`

## Etap 2: Sygnały wejściowe z Panelu 35 (Zadajniki)

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **1** | `xP` | czerwony | Panel 35 [Zadajnik 1, wyjście Z] (gniazdo 2) | Panel 36W#1 [Slot 1 (AND2 AND_SP), wejście A] (gniazdo 1) |
| **2** | `xL` | niebieski | Panel 35 [Zadajnik 2, wyjście Z] (gniazdo 2) | Panel 36W#1 [Slot 3 (AND2 AND_SL), wejście A] (gniazdo 1) |
| **3** | `xH_bar` | turkusowy | Panel 35 [Zadajnik 3, wyjście Z̄] (gniazdo 2) | Panel 36W#2 [Slot 2 (AND2 L_REG), wejście B] (gniazdo 1) |
| **4** | `xH_bar` | turkusowy | Panel 36W#2 [Slot 2 (AND2 L_REG), wejście B] (gniazdo 2) | Panel 36W#2 [Slot 1 (AND2 P_REG), wejście B] (gniazdo 2) |

## Etap 3: Logika wewnętrzna i pętle sprzężeń

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **5** | `sp_out` | pomarańczowy | Panel 36W#1 [Slot 1 (AND2 AND_SP), wyjście Y] (gniazdo 1) | Panel 36W#1 [Slot 2 (OR2 OR_P), wejście A] (gniazdo 2) |
| **6** | `or_p_out` | #d35400 | Panel 36W#1 [Slot 2 (OR2 OR_P), wyjście Y] (gniazdo 2) | Panel 36W#2 [Slot 1 (AND2 P_REG), wejście A] (gniazdo 1) |
| **7** | `sl_out` | fioletowy | Panel 36W#1 [Slot 3 (AND2 AND_SL), wyjście Y] (gniazdo 1) | Panel 36W#1 [Slot 4 (OR2 OR_L), wejście A] (gniazdo 2) |
| **8** | `or_l_out` | #9b59b6 | Panel 36W#1 [Slot 4 (OR2 OR_L), wyjście Y] (gniazdo 2) | Panel 36W#2 [Slot 2 (AND2 L_REG), wejście A] (gniazdo 1) |
| **15** | `not_P` | żółty | Panel 36W#2 [Slot 3 (NOT INV_P), wyjście Y] (gniazdo 1) | Panel 36W#1 [Slot 3 (AND2 AND_SL), wejście B] (gniazdo 2) |
| **16** | `not_L` | zielony | Panel 36W#2 [Slot 4 (NOT INV_L), wyjście Y] (gniazdo 1) | Panel 36W#1 [Slot 1 (AND2 AND_SP), wejście B] (gniazdo 2) |

## Etap 4: Wyjścia końcowe i sygnalizacja LED

| # | Przewód / Sieć | Kolor | Skąd (Gniazdo źródłowe) | Dokąd (Gniazdo docelowe) |
|:---:|:---|:---|:---|:---|
| **9** | `P_state` | czerwony (+5V) | Panel 36W#2 [Slot 1 (AND2 P_REG), wyjście Y] (gniazdo 2) | Panel 36W#3 [Slot 1 (NOR2 OUT_H), wejście A] (gniazdo 1) |
| **10** | `P_state` | czerwony (+5V) | Panel 36W#2 [Slot 1 (AND2 P_REG), wyjście Y] (gniazdo 1) | Panel 36W#2 [Slot 3 (NOT INV_P), wejście A] (gniazdo 2) |
| **11** | `P_state` | czerwony (+5V) | Panel 36W#2 [Slot 3 (NOT INV_P), wejście A] (gniazdo 1) | Panel 36W#1 [Slot 2 (OR2 OR_P), wejście B] (gniazdo 2) |
| **12** | `L_state` | niebieski | Panel 36W#2 [Slot 2 (AND2 L_REG), wyjście Y] (gniazdo 2) | Panel 36W#3 [Slot 1 (NOR2 OUT_H), wejście B] (gniazdo 1) |
| **13** | `L_state` | niebieski | Panel 36W#2 [Slot 2 (AND2 L_REG), wyjście Y] (gniazdo 1) | Panel 36W#2 [Slot 4 (NOT INV_L), wejście A] (gniazdo 2) |
| **14** | `L_state` | niebieski | Panel 36W#2 [Slot 4 (NOT INV_L), wejście A] (gniazdo 1) | Panel 36W#1 [Slot 4 (OR2 OR_L), wejście B] (gniazdo 2) |
