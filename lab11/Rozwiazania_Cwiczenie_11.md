# Technika Układów Cyfrowych (TUC) — Laboratorium 11
## Komutatory: Multipleksery i Demultipleksery (Zadania 1–3)
### Opracowanie kompleksowe: warianty standardowe oraz warianty na WYŁĄCZNIE bramkach 2-wejściowych

Niniejszy dokument zawiera pełne opracowanie teoretyczne i praktyczne do wszystkich zadań z instrukcji laboratoryjnej **Ćwiczenie 11: Komutatory (multipleksery i demultipleksery)**, z uwzględnieniem narzuconych ograniczeń sprzętowych:
- **Ograniczenia sprzętowe bazy bramek:** duża liczba bramek **NAND** oraz **NOR**, **1 bramka XOR**, **kilka bramek NOT**.
- **Sygnały wejściowe:** podawane z zadajników, dostępne w postaci **prostej oraz zanegowanej** (np. $x_5$ i $\overline{x_5}$).
- **Wariant 2-wejściowy:** realizacja bloków logicznych z wykorzystaniem **wyłącznie bramek 2-wejściowych** (NAND-2 / NOR-2 / XOR-2).

---

## Zadanie 1: Komparator 2-bitowy ($A = B \to 0, A \neq B \to 1$)

### 1. Treść zadania
Przygotuj realizację za pomocą multipleksera 16-bitowego dla układu porównującego dwie liczby binarne 2-bitowe, generujące 0 na wyjściu gdy liczby są równe, oraz 1 w przeciwnym przypadku.

### 2. Tabela prawdy i postać kanoniczna
| $m$ | $A_1$ | $A_0$ | $B_1$ | $B_0$ | $A_{10}$ | $B_{10}$ | $A = B$ | Wyjście $Y$ | Podłączenie wejścia MUX $D_i$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | TAK | **0** | **0 (GND)** |
| 1 | 0 | 0 | 0 | 1 | 0 | 1 | NIE | **1** | 1 (Vcc) |
| 2 | 0 | 0 | 1 | 0 | 0 | 2 | NIE | **1** | 1 (Vcc) |
| 3 | 0 | 0 | 1 | 1 | 0 | 3 | NIE | **1** | 1 (Vcc) |
| 4 | 0 | 1 | 0 | 0 | 1 | 0 | NIE | **1** | 1 (Vcc) |
| 5 | 0 | 1 | 0 | 1 | 1 | 1 | TAK | **0** | **0 (GND)** |
| 6 | 0 | 1 | 1 | 0 | 1 | 2 | NIE | **1** | 1 (Vcc) |
| 7 | 0 | 1 | 1 | 1 | 1 | 3 | NIE | **1** | 1 (Vcc) |
| 8 | 1 | 0 | 0 | 0 | 2 | 0 | NIE | **1** | 1 (Vcc) |
| 9 | 1 | 0 | 0 | 1 | 2 | 1 | NIE | **1** | 1 (Vcc) |
| 10 | 1 | 0 | 1 | 0 | 2 | 2 | TAK | **0** | **0 (GND)** |
| 11 | 1 | 0 | 1 | 1 | 2 | 3 | NIE | **1** | 1 (Vcc) |
| 12 | 1 | 1 | 0 | 0 | 3 | 0 | NIE | **1** | 1 (Vcc) |
| 13 | 1 | 1 | 0 | 1 | 3 | 1 | NIE | **1** | 1 (Vcc) |
| 14 | 1 | 1 | 1 | 0 | 3 | 2 | NIE | **1** | 1 (Vcc) |
| 15 | 1 | 1 | 1 | 1 | 3 | 3 | TAK | **0** | **0 (GND)** |

Postać kanoniczna sumy (mintermów):
$$Y = \sum m(1, 2, 3, 4, 6, 7, 8, 9, 11, 12, 13, 14)$$
Zera funkcji: $m \in \{0, 5, 10, 15\}$ (główna przekątna siatki Karnaugha):

| A1A0 \\ B1B0 | **00** | **01** | **11** | **10** |
| :---: | :---: | :---: | :---: | :---: |
| **00** | **0** <sub style="color:#888">m0</sub> | **1** <sub style="color:#888">m1</sub> | **1** <sub style="color:#888">m3</sub> | **1** <sub style="color:#888">m2</sub> |
| **01** | **1** <sub style="color:#888">m4</sub> | **0** <sub style="color:#888">m5</sub> | **1** <sub style="color:#888">m7</sub> | **1** <sub style="color:#888">m6</sub> |
| **11** | **1** <sub style="color:#888">m12</sub> | **1** <sub style="color:#888">m13</sub> | **0** <sub style="color:#888">m15</sub> | **1** <sub style="color:#888">m14</sub> |
| **10** | **1** <sub style="color:#888">m8</sub> | **1** <sub style="color:#888">m9</sub> | **1** <sub style="color:#888">m11</sub> | **0** <sub style="color:#888">m10</sub> |

### 3. Realizacja na MUX 16:1 w strukturze prostej (zgodnie z instrukcją)
- **Wejścia adresowe:** $S_3 = A_1, S_2 = A_0, S_1 = B_1, S_0 = B_0$.
- **Strob / Enable:** $\overline{E} = 0$ (GND).
- **Wejścia informacyjne:**
  - $D_0 = D_5 = D_{10} = D_{15} = 0$ (połączone z GND)
  - Pozostałe 12 wejść $D_i = 1$ (połączone z $V_{CC}$)
- **Zużycie bramek:** **0 bramek zewnętrznych** (dokładnie 1 układ scalony MUX 16:1).

![Schemat MUX 16:1 Zadanie 1](schematy/zad1.svg)

---

## Zadanie 2: Układ wielowyjściowy ($Z_1, Z_2, Z_3, Z_4$) na DMUX 1:16

### 1. Treść zadania
Przygotuj realizację za pomocą demultipleksera 16-bitowego dla układu wielowyjściowego:
$$Z_1 = \overline{x_1} x_2 x_3 \overline{x_4} + x_1 \overline{x_2} x_3 + x_1 \overline{x_3}\,\overline{x_4}$$
$$Z_2 = x_2 x_3 \overline{x_4} + x_1 x_2 + \overline{x_1}\,\overline{x_2}\,\overline{x_3} x_4$$
$$Z_3 = x_1 \overline{x_2} x_3 x_4 + x_1 \overline{x_4} + x_1 \overline{x_2} x_3 \overline{x_4}$$
$$Z_4 = \overline{x_1} x_2 x_3 + \overline{x_1} x_3 \overline{x_4} + x_1 x_2 \overline{x_3} x_4$$

### 2. Postacie kanoniczne mintermów
- **$Z_1 = \sum m(6, 8, 10, 11, 12)$** (5 mintermów)
- **$Z_2 = \sum m(1, 6, 12, 13, 14, 15)$** (6 mintermów)
- **$Z_3 = \sum m(8, 10, 11, 12, 14)$** (5 mintermów)
- **$Z_4 = \sum m(2, 6, 7, 13)$** (4 mintermy)

### 3. Tabela prawdy dla wyjść $Z_1, Z_2, Z_3, Z_4$
| $m$ | $x_1$ | $x_2$ | $x_3$ | $x_4$ | $Z_1$ | $Z_2$ | $Z_3$ | $Z_4$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 0 | 0 | 0 | 0 | 0 | **0** | **0** | **0** | **0** |
| 1 | 0 | 0 | 0 | 1 | **0** | **1** | **0** | **0** |
| 2 | 0 | 0 | 1 | 0 | **0** | **0** | **0** | **1** |
| 3 | 0 | 0 | 1 | 1 | **0** | **0** | **0** | **0** |
| 4 | 0 | 1 | 0 | 0 | **0** | **0** | **0** | **0** |
| 5 | 0 | 1 | 0 | 1 | **0** | **0** | **0** | **0** |
| 6 | 0 | 1 | 1 | 0 | **1** | **1** | **0** | **1** |
| 7 | 0 | 1 | 1 | 1 | **0** | **0** | **0** | **1** |
| 8 | 1 | 0 | 0 | 0 | **1** | **0** | **1** | **0** |
| 9 | 1 | 0 | 0 | 1 | **0** | **0** | **0** | **0** |
| 10 | 1 | 0 | 1 | 0 | **1** | **0** | **1** | **0** |
| 11 | 1 | 0 | 1 | 1 | **1** | **0** | **1** | **0** |
| 12 | 1 | 1 | 0 | 0 | **1** | **1** | **1** | **0** |
| 13 | 1 | 1 | 0 | 1 | **0** | **1** | **0** | **1** |
| 14 | 1 | 1 | 1 | 0 | **0** | **1** | **1** | **0** |
| 15 | 1 | 1 | 1 | 1 | **0** | **1** | **0** | **0** |

### 4. Wariant A: DMUX 1:16 + bramki NAND wielowejściowe (standard 74154)
Standardowy scalak DMUX 1:16 (74154) posiada wyjścia aktywne w zerze ($\overline{Y_i} = \overline{m_i}$).
Na mocy De Morgana $Z_k = \sum m_i = \overline{\prod \overline{m_i}} = \text{NAND}(\overline{Y_{i_1}}, \dots)$:
- $Z_1 = \text{NAND5}(\overline{Y_6}, \overline{Y_8}, \overline{Y_{10}}, \overline{Y_{11}}, \overline{Y_{12}})$
- $Z_2 = \text{NAND6}(\overline{Y_1}, \overline{Y_6}, \overline{Y_{12}}, \overline{Y_{13}}, \overline{Y_{14}}, \overline{Y_{15}})$
- $Z_3 = \text{NAND5}(\overline{Y_8}, \overline{Y_{10}}, \overline{Y_{11}}, \overline{Y_{12}}, \overline{Y_{14}})$
- $Z_4 = \text{NAND4}(\overline{Y_2}, \overline{Y_6}, \overline{Y_7}, \overline{Y_{13}})$

![Schemat DMUX z bramkami wielowejściowymi](schematy/zad2.svg)

### 5. Wariant B: DMUX 1:16 + WYŁĄCZNIE bramki NAND 2-wejściowe (NAND-2)
Gdy dysponujemy wyłącznie bramkami NAND 2-wejściowymi (np. popularnymi poczwórnymi układami **7400**), wykorzystujemy kluczową własność algebry Boole'a:
Podanie dwóch wyjść DMUX $\overline{Y_a}$ i $\overline{Y_b}$ na bramkę NAND-2 generuje **bezpośrednio sumę logiczną (OR) dwóch mintermów w logice dodatniej**:
$$\text{NAND2}(\overline{Y_a}, \overline{Y_b}) = \overline{ \overline{Y_a} \cdot \overline{Y_b} } = Y_a + Y_b = m_a + m_b$$

Dzięki temu sumowanie par mintermów nie wymaga żadnych dodatkowych inwerterów! Następnie łączymy sumy cząstkowe za pomocą drzewa NAND-2:

#### 1. Wyjście $Z_4 = m_2 + m_6 + m_7 + m_{13}$ (4 mintermy):
- $u_1 = \text{NAND2}(\overline{Y_2}, \overline{Y_6}) = m_2 + m_6$
- $u_2 = \text{NAND2}(\overline{Y_7}, \overline{Y_{13}}) = m_7 + m_{13}$
- Sumowanie $u_1 + u_2$: $i_1 = \text{NAND2}(u_1, u_1)$, $i_2 = \text{NAND2}(u_2, u_2)$, $Z_4 = \text{NAND2}(i_1, i_2)$.
- **Liczba bramek dla $Z_4$:** **5 bramek NAND-2**.

#### 2. Wyjście $Z_1 = m_6 + m_8 + m_{10} + m_{11} + m_{12}$ (5 mintermów):
- $u_1 = \text{NAND2}(\overline{Y_6}, \overline{Y_8}) = m_6 + m_8$
- $u_2 = \text{NAND2}(\overline{Y_{10}}, \overline{Y_{11}}) = m_{10} + m_{11}$
- $u_{12} = u_1 + u_2$ (3 bramki NAND-2)
- Dołączenie piątego mintermu $m_{12}$: ponieważ wyjście $\overline{Y_{12}}$ jest już zanegowane z DMUX, zachodzi tożsamość:
  $$Z_1 = u_{12} + m_{12} = \overline{ \overline{u_{12}} \cdot \overline{m_{12}} } = \text{NAND2}(\overline{u_{12}}, \overline{Y_{12}})$$
  gdzie $\overline{u_{12}} = \text{NAND2}(u_{12}, u_{12})$.
- **Liczba bramek dla $Z_1$:** **7 bramek NAND-2** (G1.1 do G1.7).

#### 3. Wyjście $Z_3 = m_8 + m_{10} + m_{11} + m_{12} + m_{14}$ (5 mintermów):
- Identyczna struktura jak dla $Z_1$: sumujemy pary $(\overline{Y_8}, \overline{Y_{10}})$ oraz $(\overline{Y_{11}}, \overline{Y_{12}})$, a następnie dołączamy $\overline{Y_{14}}$ bezpośrednio bramką NAND-2.
- **Liczba bramek dla $Z_3$:** **7 bramek NAND-2** (G3.1 do G3.7).

#### 4. Wyjście $Z_2 = m_1 + m_6 + m_{12} + m_{13} + m_{14} + m_{15}$ (6 mintermów):
- 3 sumy cząstkowe par: $(\overline{Y_1}, \overline{Y_6})$, $(\overline{Y_{12}}, \overline{Y_{13}})$, $(\overline{Y_{14}}, \overline{Y_{15}})$.
- Trzypoziomowe drzewo sumujące: 3 bramki dla par + 3 bramki negujące dla par + 3 bramki łączące (G2.1 do G2.9).
- **Liczba bramek dla $Z_2$:** **9 bramek NAND-2**.

- **Łączne zużycie wariantu B:** **28 bramek NAND-2** (czyli dokładnie $5 + 7 + 7 + 9 = 28$ bramek, co idealnie wypełnia **7 układów scalonych 7400** bez żadnej wolnej bramki — 100% utylizacji krzemu!).

![Schemat DMUX z samymi bramkami NAND-2](schematy/zad2_nand2.svg)

```mermaid
graph LR
    subgraph DMUX ["DMUX 1:16"]
        Y2["~Y2"]
        Y6["~Y6"]
        Y7["~Y7"]
        Y13["~Y13"]
    end
    subgraph DrzewoZ4 ["Drzewo NAND-2 dla Z4"]
        G1["G1: NAND2"]
        G2["G2: NAND2"]
        G3["G3: NOT(G1)"]
        G4["G4: NOT(G2)"]
        G5["G5: NAND2"]
    end
    Y2 --> G1
    Y6 --> G1
    Y7 --> G2
    Y13 --> G2
    G1 --> G3
    G2 --> G4
    G3 --> G5
    G4 --> G5
    G5 --> Z4["Z4 (4 mintermy / 5x NAND2)"]
```

### 6. Wariant C (Nowy podpunkt): Realizacja funkcji Z4 = \sum m(2, 6, 7, 13) na dwóch multiplekserach 4-bitowych połączonych w MUX 8:1

#### 1. Zasada konstrukcji komutatora 8:1 z dwóch komutatorów 4:1 (scalak 74153)
Do realizacji wykorzystujemy podwójny 4-bitowy multiplekser **74153** (Dual 4-line to 1-line Data Selector/Multiplexer), który w pojedynczej 16-nóżkowej obudowie TTL zawiera dwa niezależne komutatory 4:1 (MUX 0 oraz MUX 1):
- Posiadają one wspólne linie adresowe: $S_1 = x_2, S_0 = x_3$.
- Posiadają niezależne wejścia strobujące (zezwolenia) aktywne w zerze: $\overline{E_0}$ oraz $\overline{E_1}$.
- Sterując wejścia strobujące zmienną najstarszą $x_1$:
  - Dla MUX 0: $\overline{E_0} = x_1$ $\implies$ układ aktywny gdy $x_1 = 0$ (adresy $0..3$ w strukturze 8:1, odpowiadające mintermom $m_0..m_7$),
  - Dla MUX 1: $\overline{E_1} = \overline{x_1}$ $\implies$ układ aktywny gdy $x_1 = 1$ (adresy $4..7$ w strukturze 8:1, odpowiadające mintermom $m_8..m_{15}$),
  uzyskujemy pełny **komutator 8:1 (MUX 8:1)** o trzech liniach adresowych: $S_2 = x_1, S_1 = x_2, S_0 = x_3$.

#### 2. Dekompozycja Shannona funkcji Z4 względem zmiennej x4
Funkcja $Z_4$ jest funkcją 4 zmiennych, natomiast złożony komutator 8:1 posiada 3 linie adresowe. Stosujemy twierdzenie o dekompozycji Shannona:
$$Z_4(x_1, x_2, x_3, x_4) = \sum_{i=0}^{7} m_i(x_1, x_2, x_3) \cdot D_i(x_4)$$
Wejścia danych $D_i(x_4) \in \{0, 1, x_4, \overline{x_4}\}$ wyznaczamy na podstawie wartości funkcji $Z_4$ dla par mintermów $(2i, 2i+1)$:

| Adres $i$ | $x_1$ | $x_2$ | $x_3$ | Mintermy | $Z_4(x_4=0)$ | $Z_4(x_4=1)$ | Funkcja $D_i(x_4)$ | Sekcja MUX | Podłączenie fizyczne |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **0** | 0 | 0 | 0 | $m_0, m_1$ | 0 | 0 | **0** | MUX 0 ($D_0$) | GND (0V) |
| **1** | 0 | 0 | 1 | $m_2, m_3$ | 1 ($m_2$) | 0 | **$\overline{x_4}$** | MUX 0 ($D_1$) | Zadajnik $\overline{x_4}$ |
| **2** | 0 | 1 | 0 | $m_4, m_5$ | 0 | 0 | **0** | MUX 0 ($D_2$) | GND (0V) |
| **3** | 0 | 1 | 1 | $m_6, m_7$ | 1 ($m_6$) | 1 ($m_7$) | **1** | MUX 0 ($D_3$) | $V_{CC}$ (+5V) |
| **4** | 1 | 0 | 0 | $m_8, m_9$ | 0 | 0 | **0** | MUX 1 ($D_0$) | GND (0V) |
| **5** | 1 | 0 | 1 | $m_{10}, m_{11}$ | 0 | 0 | **0** | MUX 1 ($D_1$) | GND (0V) |
| **6** | 1 | 1 | 0 | $m_{12}, m_{13}$ | 0 | 1 ($m_{13}$) | **$x_4$** | MUX 1 ($D_2$) | Zadajnik $x_4$ |
| **7** | 1 | 1 | 1 | $m_{14}, m_{15}$ | 0 | 0 | **0** | MUX 1 ($D_3$) | GND (0V) |

#### 3. Blok sumujący wyjścia MUX 0 i MUX 1
Gdy komutator 74153 jest zablokowany strobem ($\overline{E} = 1$), na jego wyjściu panuje stan niski ($Y = 0$). Wyjście układu $Z_4$ jest więc sumą logiczną:
$$Z_4 = Y_0 + Y_1$$
Sumę tę można zrealizować w oparciu o zestaw laboratoryjny:
- **1 bramka OR** (rozwiązanie standardowe),
- **1 bramka NOR + 1 inwerter NOT** (z dostępnych w zestawie bramek NOR i NOT): $Z_4 = \overline{\text{NOR}(Y_0, Y_1)}$,
- **3 bramki NAND-2** (scalak 7400): $Z_4 = \text{NAND2}(\text{NAND2}(Y_0, Y_0), \text{NAND2}(Y_1, Y_1))$.

#### 4. Bilans sprzętowy Wariantu C:
- **1 układ scalony 74153** (podwójny komutator 4:1),
- **1 bramka sumująca OR** (lub 1x NOR + 1x NOT, albo 3x NAND-2),
- Wszystkie sygnały wejściowe ($x_1, \overline{x_1}, x_2, x_3, x_4, \overline{x_4}$) pobierane bezpośrednio z zadajników wejściowych.

![Schemat Z4 na dwóch MUX 4:1](schematy/zad2_z4_mux8.svg)

---

## Zadanie 3: Realizacja funkcji 5 zmiennych na MUX 16:1

### 1. Treść zadania
Przygotuj realizację układu opisanego za pomocą podanej funkcji logicznej w oparciu o MUX 16-bitowy:
$$Z = \overline{x_1} x_2 \overline{x_3} x_4 + x_1 \overline{x_2} x_3 + \overline{x_1}\,\overline{x_2} x_3 x_5 + \overline{x_1} x_2 x_3 \overline{x_4}\,\overline{x_5}$$

### 2. Dekompozycja Shannona względem $x_5$
Układ posiada 5 zmiennych ($x_1..x_5$), a komutator 16:1 ma 4 wejścia adresowe.
Stosując dekompozycję Shannona:
$$Z(x_1, x_2, x_3, x_4, x_5) = \sum_{i=0}^{15} m_i(x_1, x_2, x_3, x_4) \cdot D_i(x_5)$$
Do wejść adresowych przypisujemy: $S_3 = x_1, S_2 = x_2, S_1 = x_3, S_0 = x_4$.

### 3. Tabela pobudzeń wejść danych $D_i(x_5)$
| Adres $i$ | $x_1$ | $x_2$ | $x_3$ | $x_4$ | $Z(x_5 = 0)$ | $Z(x_5 = 1)$ | Funkcja $D_i(x_5)$ | Połączenie fizyczne |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **D_0** | 0 | 0 | 0 | 0 | 0 | 0 | **0** | `0 (GND)` |
| **D_1** | 0 | 0 | 0 | 1 | 0 | 0 | **0** | `0 (GND)` |
| **D_2** | 0 | 0 | 1 | 0 | 0 | 1 | **x5** | `x5` |
| **D_3** | 0 | 0 | 1 | 1 | 0 | 1 | **x5** | `x5` |
| **D_4** | 0 | 1 | 0 | 0 | 0 | 0 | **0** | `0 (GND)` |
| **D_5** | 0 | 1 | 0 | 1 | 1 | 1 | **1** | `1 (Vcc)` |
| **D_6** | 0 | 1 | 1 | 0 | 1 | 0 | **~x5** | `~x5` |
| **D_7** | 0 | 1 | 1 | 1 | 0 | 0 | **0** | `0 (GND)` |
| **D_8** | 1 | 0 | 0 | 0 | 0 | 0 | **0** | `0 (GND)` |
| **D_9** | 1 | 0 | 0 | 1 | 0 | 0 | **0** | `0 (GND)` |
| **D_10** | 1 | 0 | 1 | 0 | 1 | 1 | **1** | `1 (Vcc)` |
| **D_11** | 1 | 0 | 1 | 1 | 1 | 1 | **1** | `1 (Vcc)` |
| **D_12** | 1 | 1 | 0 | 0 | 0 | 0 | **0** | `0 (GND)` |
| **D_13** | 1 | 1 | 0 | 1 | 0 | 0 | **0** | `0 (GND)` |
| **D_14** | 1 | 1 | 1 | 0 | 0 | 0 | **0** | `0 (GND)` |
| **D_15** | 1 | 1 | 1 | 1 | 0 | 0 | **0** | `0 (GND)` |

### 4. Podsumowanie sprzętowe Zadania 3
Ponieważ sygnały $x_5$ i $\overline{x_5}$ są dostępne bezpośrednio na stanowisku laboratoryjnym (z zadajnika wejściowego), układ realizuje całą funkcję 5 zmiennych za pomocą **DOKŁADNIE 1 UKŁADU SCALONEGO MUX 16:1 I ZERO BRAMEK ZEWNĘTRZNYCH**:
- $D_2 = x_5$, $D_3 = x_5$
- $D_6 = \overline{x_5}$
- $D_5 = D_{10} = D_{11} = 1$ ($V_{CC}$)
- Pozostałe 10 wejść $D_i = 0$ (GND)

![Schemat MUX 16:1 Zadanie 3](schematy/zad3.svg)

---

## Podsumowanie zbiorcze zużycia elementów we wszystkich wariantach

| Zadanie | Układ docelowy | Wariant podstawowy (zgodny z instrukcją) | Wariant 2-wejściowy (NAND-2) / Alternatywny |
| :--- | :--- | :--- | :--- |
| **Zadanie 1** | Komparator 2b | 1x MUX 16:1 (0 bramek zewnętrznych) | 1x MUX 16:1 (0 bramek — realizacja w całości na MUX) |
| **Zadanie 2 (Wariant A i B)** | Układ wielowyjściowy ($Z_1..Z_4$) | 1x DMUX 1:16 + 4 bramki NAND wielowejściowe (NAND4, 2x NAND5, NAND6) | **1x DMUX 1:16 + 28 bramek NAND-2** (drzewo bramek 7400) |
| **Zadanie 2 (Wariant C: Z4)** | Funkcja $Z_4$ na 2x MUX 4:1 | — | **1x 74153 (podwójny MUX 4:1) + 1x OR** (lub NOR+NOT / 3x NAND-2) |
| **Zadanie 3** | Funkcja 5-zmienna | 1x MUX 16:1 (0 bramek zewnętrznych) | **1x MUX 16:1 (0 bramek)** dzięki bezpośredniemu $x_5$ i $\overline{x_5}$ |

### Zastosowane układy scalone rodziny TTL:
- **7400** (poczwórna 2-wejściowa bramka NAND): realizuje drzewa wyjściowe DMUX w Zadaniu 2 (7 układów scalonych po 4 bramki = 28 bramek).
- **74153** (podwójny 4-bitowy multiplekser 4:1): realizuje funkcję $Z_4$ w Wariancie C (połączony kaskadowo w komutator 8:1).
- **74154** (demultiplekser/dekoder 4:16): komutator w Zadaniu 2.
- **74150** / MUX 16:1: komutator w Zadaniu 1 oraz Zadaniu 3.
