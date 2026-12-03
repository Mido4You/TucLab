# Technika Układów Cyfrowych (TUC) — Laboratorium 1
## Kompleksowy projekt i analiza układów kombinacyjnych (Zadania 1–8)

Niniejszy dokument zawiera pełne opracowanie teoretyczne i praktyczne do wszystkich 8 zadań z instrukcji laboratoryjnej **Ćwiczenie 1: Układy kombinacyjne**.

### Założenia sprzętowe i dostępne zasoby:
- **Dostępne bramki:** duża liczba bramek **NAND** oraz **NOR** (o liczbie wejść: 2, 3, 4), **1 bramka XOR** oraz **kilka bramek NOT**.
- **Sygnały wejściowe:** podawane z zadajników (przełączników), **dostępne zarówno w postaci prostej, jak i zanegowanej** (np. $A_1$ i $\overline{A_1}$). Oznacza to brak konieczności stosowania dodatkowych inwerterów do negacji wejść!
- **Wskaźniki:** diody LED wbudowane na płycie laboratoryjnej przy zadajnikach i wyjściach bramek.

---

## Zadanie 1: Sumator 2-bitowy z detektorem wielokrotności 2 lub 3

### 1. Sformułowanie zadania
Zaprojektuj układ dodający dwie 2-bitowe liczby binarne (podane w kodzie naturalnym dwójkowym). Kiedy suma jest wielokrotnością 2 lub 3, wyjście powinno przyjmować wartość 1, w przeciwnym przypadku 0.

### 2. Analiza matematyczna
Wejścia: liczby $A = (A_1 A_0)_2 \in \{0,1,2,3\}$ oraz $B = (B_1 B_0)_2 \in \{0,1,2,3\}$. Suma $S = A + B \in \{0, 1, 2, 3, 4, 5, 6\}$.
Liczba $0$ jest wielokrotnością każdej liczby całkowitej ($0 = 0 \cdot 2 = 0 \cdot 3$).
- Wielokrotności 2 lub 3 w tym zakresie: **0, 2, 3, 4, 6** $\implies Y = 1$.
- Wartości niebędące wielokrotnościami: **1, 5** $\implies Y = 0$.

### 3. Tabela prawdy
| $m$ | $A_1$ | $A_0$ | $B_1$ | $B_0$ | $A_{10}$ | $B_{10}$ | Suma $S$ | $S_2 S_1 S_0$ | $Y$ (Wielokrotność 2 lub 3) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `000` | **1** |
| 1 | 0 | 0 | 0 | 1 | 0 | 1 | 1 | `001` | **0** |
| 2 | 0 | 0 | 1 | 0 | 0 | 2 | 2 | `010` | **1** |
| 3 | 0 | 0 | 1 | 1 | 0 | 3 | 3 | `011` | **1** |
| 4 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | `001` | **0** |
| 5 | 0 | 1 | 0 | 1 | 1 | 1 | 2 | `010` | **1** |
| 6 | 0 | 1 | 1 | 0 | 1 | 2 | 3 | `011` | **1** |
| 7 | 0 | 1 | 1 | 1 | 1 | 3 | 4 | `100` | **1** |
| 8 | 1 | 0 | 0 | 0 | 2 | 0 | 2 | `010` | **1** |
| 9 | 1 | 0 | 0 | 1 | 2 | 1 | 3 | `011` | **1** |
| 10 | 1 | 0 | 1 | 0 | 2 | 2 | 4 | `100` | **1** |
| 11 | 1 | 0 | 1 | 1 | 2 | 3 | 5 | `101` | **0** |
| 12 | 1 | 1 | 0 | 0 | 3 | 0 | 3 | `011` | **1** |
| 13 | 1 | 1 | 0 | 1 | 3 | 1 | 4 | `100` | **1** |
| 14 | 1 | 1 | 1 | 0 | 3 | 2 | 5 | `101` | **0** |
| 15 | 1 | 1 | 1 | 1 | 3 | 3 | 6 | `110` | **1** |

### 4. Siatka Karnaugha

| A1A0 \\ B1B0 | **00** | **01** | **11** | **10** |
| :---: | :---: | :---: | :---: | :---: |
| **00** | **1** <sub style="color:#888">m0</sub> | **0** <sub style="color:#888">m1</sub> | **1** <sub style="color:#888">m3</sub> | **1** <sub style="color:#888">m2</sub> |
| **01** | **0** <sub style="color:#888">m4</sub> | **1** <sub style="color:#888">m5</sub> | **1** <sub style="color:#888">m7</sub> | **1** <sub style="color:#888">m6</sub> |
| **11** | **1** <sub style="color:#888">m12</sub> | **1** <sub style="color:#888">m13</sub> | **1** <sub style="color:#888">m15</sub> | **0** <sub style="color:#888">m14</sub> |
| **10** | **1** <sub style="color:#888">m8</sub> | **1** <sub style="color:#888">m9</sub> | **0** <sub style="color:#888">m11</sub> | **1** <sub style="color:#888">m10</sub> |

### 5. Minimalizacja funkcji (SOP)
Z siatki Karnaugha minimalna postać sumy iloczynów (SOP):
$$Y = \overline{A_0}\,\overline{B_0} + A_0 B_0 + \overline{A_1} B_1 + A_1 \overline{B_1}$$
Zauważmy symetrię: $Y = \overline{A_0 \oplus B_0} + (A_1 \oplus B_1)$.

### 6. Przekształcenie do struktury NAND-NAND (De Morgan)
$$Y = \overline{ \overline{\overline{A_0}\,\overline{B_0}} \cdot \overline{A_0 B_0} \cdot \overline{\overline{A_1} B_1} \cdot \overline{A_1 \overline{B_1}} }$$

### 7. Realizacja sprzętowa
- 4 bramki NAND dwuwejściowe (dla iloczynów cząstkowych)
- 1 bramka NAND czterowejściowa (łącząca wyniki)
- **Łączna liczba bramek:** 5 bramek NAND. Wejścia proste i zanegowane pobieramy bezpośrednio z zadajników.

*(Wariant bez 0: Gdyby prowadzący wykluczył 0 z wielokrotności, $m_0=0$, funkcja to $Y = A_0 B_0 + \overline{A_1} B_1 + A_1 \overline{B_1} + \overline{A_0} B_1 \overline{B_0}$).*

---

## Zadanie 2: Sumator 2-bitowy z detektorem potęgi liczby 3

### 1. Sformułowanie zadania
Zaprojektuj układ dodający dwie 2-bitowe liczby binarne. Kiedy suma jest potęgą 3, wyjście powinno przyjmować wartość 0, w przeciwnym przypadku 1.

### 2. Analiza matematyczna
Potęgi liczby 3 w zakresie sum $0..6$: $3^0 = 1$ oraz $3^1 = 3$.
- Dla $S \in \{1, 3\} \implies Y = 0$
- Dla $S \in \{0, 2, 4, 5, 6\} \implies Y = 1$

### 3. Tabela prawdy
| $m$ | $A_1$ | $A_0$ | $B_1$ | $B_0$ | $A$ | $B$ | Suma $S$ | $S_2 S_1 S_0$ | Czy potęga 3? | $Y$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `000` | NIE | **1** |
| 1 | 0 | 0 | 0 | 1 | 0 | 1 | 1 | `001` | TAK | **0** |
| 2 | 0 | 0 | 1 | 0 | 0 | 2 | 2 | `010` | NIE | **1** |
| 3 | 0 | 0 | 1 | 1 | 0 | 3 | 3 | `011` | TAK | **0** |
| 4 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | `001` | TAK | **0** |
| 5 | 0 | 1 | 0 | 1 | 1 | 1 | 2 | `010` | NIE | **1** |
| 6 | 0 | 1 | 1 | 0 | 1 | 2 | 3 | `011` | TAK | **0** |
| 7 | 0 | 1 | 1 | 1 | 1 | 3 | 4 | `100` | NIE | **1** |
| 8 | 1 | 0 | 0 | 0 | 2 | 0 | 2 | `010` | NIE | **1** |
| 9 | 1 | 0 | 0 | 1 | 2 | 1 | 3 | `011` | TAK | **0** |
| 10 | 1 | 0 | 1 | 0 | 2 | 2 | 4 | `100` | NIE | **1** |
| 11 | 1 | 0 | 1 | 1 | 2 | 3 | 5 | `101` | NIE | **1** |
| 12 | 1 | 1 | 0 | 0 | 3 | 0 | 3 | `011` | TAK | **0** |
| 13 | 1 | 1 | 0 | 1 | 3 | 1 | 4 | `100` | NIE | **1** |
| 14 | 1 | 1 | 1 | 0 | 3 | 2 | 5 | `101` | NIE | **1** |
| 15 | 1 | 1 | 1 | 1 | 3 | 3 | 6 | `110` | NIE | **1** |

### 4. Siatka Karnaugha

| A1A0 \\ B1B0 | **00** | **01** | **11** | **10** |
| :---: | :---: | :---: | :---: | :---: |
| **00** | **1** <sub style="color:#888">m0</sub> | **0** <sub style="color:#888">m1</sub> | **0** <sub style="color:#888">m3</sub> | **1** <sub style="color:#888">m2</sub> |
| **01** | **0** <sub style="color:#888">m4</sub> | **1** <sub style="color:#888">m5</sub> | **1** <sub style="color:#888">m7</sub> | **0** <sub style="color:#888">m6</sub> |
| **11** | **0** <sub style="color:#888">m12</sub> | **1** <sub style="color:#888">m13</sub> | **1** <sub style="color:#888">m15</sub> | **1** <sub style="color:#888">m14</sub> |
| **10** | **1** <sub style="color:#888">m8</sub> | **0** <sub style="color:#888">m9</sub> | **1** <sub style="color:#888">m11</sub> | **1** <sub style="color:#888">m10</sub> |

### 5. Minimalizacja funkcji (SOP) i realizacja NAND
$$Y = \overline{A_0}\,\overline{B_0} + A_0 B_0 + A_1 B_1$$
W strukturze NAND-NAND:
$$Y = \overline{ \overline{\overline{A_0}\,\overline{B_0}} \cdot \overline{A_0 B_0} \cdot \overline{A_1 B_1} }$$
- 3 bramki NAND dwuwejściowe + 1 bramka NAND trzywejściowa.
- **Łączna liczba bramek:** 4 bramki NAND.

---

## Zadanie 3: Układ mnożący 2-bitowy z detektorem wielokrotności 2 lub 3

### 1. Sformułowanie zadania
Zaprojektuj układ mnożący dwie 2-bitowe liczby binarne. Kiedy iloczyn jest wielokrotnością 2 lub 3, wyjście powinno przyjmować wartość 1, w przeciwnym przypadku 0.

### 2. Analiza matematyczna
Wartości iloczynu $P = A \cdot B \in \{0, 1, 2, 3, 4, 6, 9\}$.
Wszystkie te liczby oprócz $P = 1$ są podzielne przez 2 lub 3 ($0, 2, 3, 4, 6, 9$).
Iloczyn $P = 1$ zachodzi wyłącznie dla $A = 1$ i $B = 1$ (minterm $m_5 = 0101_2$).
Zatem $Y = 0$ tylko dla $m_5$, dla pozostałych 15 mintermów $Y = 1$.

### 3. Tabela prawdy
| $m$ | $A_1$ | $A_0$ | $B_1$ | $B_0$ | $A$ | $B$ | Iloczyn $P$ | $P_3 P_2 P_1 P_0$ | Wielokrotność 2 lub 3? | $Y$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `0000` | TAK | **1** |
| 1 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | `0000` | TAK | **1** |
| 2 | 0 | 0 | 1 | 0 | 0 | 2 | 0 | `0000` | TAK | **1** |
| 3 | 0 | 0 | 1 | 1 | 0 | 3 | 0 | `0000` | TAK | **1** |
| 4 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | `0000` | TAK | **1** |
| 5 | 0 | 1 | 0 | 1 | 1 | 1 | 1 | `0001` | NIE | **0** |
| 6 | 0 | 1 | 1 | 0 | 1 | 2 | 2 | `0010` | TAK | **1** |
| 7 | 0 | 1 | 1 | 1 | 1 | 3 | 3 | `0011` | TAK | **1** |
| 8 | 1 | 0 | 0 | 0 | 2 | 0 | 0 | `0000` | TAK | **1** |
| 9 | 1 | 0 | 0 | 1 | 2 | 1 | 2 | `0010` | TAK | **1** |
| 10 | 1 | 0 | 1 | 0 | 2 | 2 | 4 | `0100` | TAK | **1** |
| 11 | 1 | 0 | 1 | 1 | 2 | 3 | 6 | `0110` | TAK | **1** |
| 12 | 1 | 1 | 0 | 0 | 3 | 0 | 0 | `0000` | TAK | **1** |
| 13 | 1 | 1 | 0 | 1 | 3 | 1 | 3 | `0011` | TAK | **1** |
| 14 | 1 | 1 | 1 | 0 | 3 | 2 | 6 | `0110` | TAK | **1** |
| 15 | 1 | 1 | 1 | 1 | 3 | 3 | 9 | `1001` | TAK | **1** |

### 4. Siatka Karnaugha

| A1A0 \\ B1B0 | **00** | **01** | **11** | **10** |
| :---: | :---: | :---: | :---: | :---: |
| **00** | **1** <sub style="color:#888">m0</sub> | **1** <sub style="color:#888">m1</sub> | **1** <sub style="color:#888">m3</sub> | **1** <sub style="color:#888">m2</sub> |
| **01** | **1** <sub style="color:#888">m4</sub> | **0** <sub style="color:#888">m5</sub> | **1** <sub style="color:#888">m7</sub> | **1** <sub style="color:#888">m6</sub> |
| **11** | **1** <sub style="color:#888">m12</sub> | **1** <sub style="color:#888">m13</sub> | **1** <sub style="color:#888">m15</sub> | **1** <sub style="color:#888">m14</sub> |
| **10** | **1** <sub style="color:#888">m8</sub> | **1** <sub style="color:#888">m9</sub> | **1** <sub style="color:#888">m11</sub> | **1** <sub style="color:#888">m10</sub> |

### 5. Realizacja sprzętowa
Funkcja wyjściowa to negacja pojedynczego mintermu $m_5$:
$$Y = \overline{m_5} = \overline{\overline{A_1} \cdot A_0 \cdot \overline{B_1} \cdot B_0}$$
- **Łączna liczba bramek:** DOKŁADNIE 1 BRAMKA NAND 4-WEJŚCIOWA!

---

## Zadanie 4: Układ mnożący 2-bitowy z detektorem potęgi liczby 2

### 1. Sformułowanie zadania
Zaprojektuj układ mnożący dwie 2-bitowe liczby binarne. Kiedy iloczyn jest potęgą 2, wyjście powinno przyjmować wartość 0, w przeciwnym przypadku 1.

### 2. Analiza matematyczna
Potęgi liczby 2 w zbiorze iloczynów: $2^0 = 1, 2^1 = 2, 2^2 = 4$.
Zera wyjściowe występują dla: $P=1$ ($m_5$), $P=2$ ($m_6, m_9$), $P=4$ ($m_{10}$). Zbiór zer: $\{5, 6, 9, 10\}$. Dla pozostałych 12 mintermów $Y = 1$.

### 3. Tabela prawdy
| $m$ | $A_1$ | $A_0$ | $B_1$ | $B_0$ | $A$ | $B$ | Iloczyn $P$ | $P_3 P_2 P_1 P_0$ | Czy potęga 2? | $Y$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `0000` | NIE | **1** |
| 1 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | `0000` | NIE | **1** |
| 2 | 0 | 0 | 1 | 0 | 0 | 2 | 0 | `0000` | NIE | **1** |
| 3 | 0 | 0 | 1 | 1 | 0 | 3 | 0 | `0000` | NIE | **1** |
| 4 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | `0000` | NIE | **1** |
| 5 | 0 | 1 | 0 | 1 | 1 | 1 | 1 | `0001` | TAK | **0** |
| 6 | 0 | 1 | 1 | 0 | 1 | 2 | 2 | `0010` | TAK | **0** |
| 7 | 0 | 1 | 1 | 1 | 1 | 3 | 3 | `0011` | NIE | **1** |
| 8 | 1 | 0 | 0 | 0 | 2 | 0 | 0 | `0000` | NIE | **1** |
| 9 | 1 | 0 | 0 | 1 | 2 | 1 | 2 | `0010` | TAK | **0** |
| 10 | 1 | 0 | 1 | 0 | 2 | 2 | 4 | `0100` | TAK | **0** |
| 11 | 1 | 0 | 1 | 1 | 2 | 3 | 6 | `0110` | NIE | **1** |
| 12 | 1 | 1 | 0 | 0 | 3 | 0 | 0 | `0000` | NIE | **1** |
| 13 | 1 | 1 | 0 | 1 | 3 | 1 | 3 | `0011` | NIE | **1** |
| 14 | 1 | 1 | 1 | 0 | 3 | 2 | 6 | `0110` | NIE | **1** |
| 15 | 1 | 1 | 1 | 1 | 3 | 3 | 9 | `1001` | NIE | **1** |

### 4. Siatka Karnaugha

| A1A0 \\ B1B0 | **00** | **01** | **11** | **10** |
| :---: | :---: | :---: | :---: | :---: |
| **00** | **1** <sub style="color:#888">m0</sub> | **1** <sub style="color:#888">m1</sub> | **1** <sub style="color:#888">m3</sub> | **1** <sub style="color:#888">m2</sub> |
| **01** | **1** <sub style="color:#888">m4</sub> | **0** <sub style="color:#888">m5</sub> | **1** <sub style="color:#888">m7</sub> | **0** <sub style="color:#888">m6</sub> |
| **11** | **1** <sub style="color:#888">m12</sub> | **1** <sub style="color:#888">m13</sub> | **1** <sub style="color:#888">m15</sub> | **1** <sub style="color:#888">m14</sub> |
| **10** | **1** <sub style="color:#888">m8</sub> | **0** <sub style="color:#888">m9</sub> | **1** <sub style="color:#888">m11</sub> | **0** <sub style="color:#888">m10</sub> |

### 5. Minimalizacja i postać NAND-NAND
$$Y = \overline{A_1}\,\overline{A_0} + A_1 A_0 + \overline{B_1}\,\overline{B_0} + B_1 B_0$$
W strukturze NAND-NAND:
$$Y = \overline{ \overline{\overline{A_1}\,\overline{A_0}} \cdot \overline{A_1 A_0} \cdot \overline{\overline{B_1}\,\overline{B_0}} \cdot \overline{B_1 B_0} }$$
- **Łączna liczba bramek:** 4 bramki NAND dwuwejściowe + 1 bramka NAND czterowejściowa (łącznie 5 bramek NAND).

---

## Zadanie 5: Translator z kodu Graya+3 na kod Wattsa

### 1. Tabela przekodowania (z uwzględnieniem stanów nieistotnych X)
Kombinacje zabronione (stany nieistotne X): $m \in \{0, 1, 3, 8, 9, 11\}$.

| Cyfra $D_{10}$ | Kod Graya+3 ($G_3 G_2 G_1 G_0$) | $m$ | Kod Wattsa ($W_3 W_2 W_1 W_0$) |
| :---: | :---: | :---: | :---: |
| 0 | `0010` | 2 | `0000` |
| 1 | `0110` | 6 | `0001` |
| 2 | `0111` | 7 | `0011` |
| 3 | `0101` | 5 | `0010` |
| 4 | `0100` | 4 | `0110` |
| 5 | `1100` | 12 | `1110` |
| 6 | `1101` | 13 | `1010` |
| 7 | `1111` | 15 | `1011` |
| 8 | `1110` | 14 | `1001` |
| 9 | `1010` | 10 | `1000` |

### 2. Siatki Karnaugha i zminimalizowane funkcje wyjściowe
#### Wyjście $W_3$:
| G3G2 \\ G1G0 | **00** | **01** | **11** | **10** |
| :---: | :---: | :---: | :---: | :---: |
| **00** | **X** <sub style="color:#888">m0</sub> | **X** <sub style="color:#888">m1</sub> | **X** <sub style="color:#888">m3</sub> | **0** <sub style="color:#888">m2</sub> |
| **01** | **0** <sub style="color:#888">m4</sub> | **0** <sub style="color:#888">m5</sub> | **1** <sub style="color:#888">m7</sub> | **1** <sub style="color:#888">m6</sub> |
| **11** | **0** <sub style="color:#888">m12</sub> | **0** <sub style="color:#888">m13</sub> | **1** <sub style="color:#888">m15</sub> | **1** <sub style="color:#888">m14</sub> |
| **10** | **X** <sub style="color:#888">m8</sub> | **X** <sub style="color:#888">m9</sub> | **X** <sub style="color:#888">m11</sub> | **0** <sub style="color:#888">m10</sub> |
$$W_3 = G_3$$ *(połączenie bezpośrednie drutem, 0 bramek)*

#### Wyjście $W_2$:
| G3G2 \\ G1G0 | **00** | **01** | **11** | **10** |
| :---: | :---: | :---: | :---: | :---: |
| **00** | **X** <sub style="color:#888">m0</sub> | **X** <sub style="color:#888">m1</sub> | **X** <sub style="color:#888">m3</sub> | **0** <sub style="color:#888">m2</sub> |
| **01** | **1** <sub style="color:#888">m4</sub> | **1** <sub style="color:#888">m5</sub> | **1** <sub style="color:#888">m7</sub> | **0** <sub style="color:#888">m6</sub> |
| **11** | **1** <sub style="color:#888">m12</sub> | **1** <sub style="color:#888">m13</sub> | **1** <sub style="color:#888">m15</sub> | **0** <sub style="color:#888">m14</sub> |
| **10** | **X** <sub style="color:#888">m8</sub> | **X** <sub style="color:#888">m9</sub> | **X** <sub style="color:#888">m11</sub> | **0** <sub style="color:#888">m10</sub> |
$$W_2 = \overline{G_1}\,\overline{G_0} = \overline{G_1 + G_0} = \text{NOR2}(G_1, G_0)$$ *(1 bramka NOR-2)*

#### Wyjście $W_1$:
| G3G2 \\ G1G0 | **00** | **01** | **11** | **10** |
| :---: | :---: | :---: | :---: | :---: |
| **00** | **X** <sub style="color:#888">m0</sub> | **X** <sub style="color:#888">m1</sub> | **X** <sub style="color:#888">m3</sub> | **0** <sub style="color:#888">m2</sub> |
| **01** | **1** <sub style="color:#888">m4</sub> | **0** <sub style="color:#888">m5</sub> | **0** <sub style="color:#888">m7</sub> | **0** <sub style="color:#888">m6</sub> |
| **11** | **1** <sub style="color:#888">m12</sub> | **0** <sub style="color:#888">m13</sub> | **0** <sub style="color:#888">m15</sub> | **0** <sub style="color:#888">m14</sub> |
| **10** | **X** <sub style="color:#888">m8</sub> | **X** <sub style="color:#888">m9</sub> | **X** <sub style="color:#888">m11</sub> | **0** <sub style="color:#888">m10</sub> |
$$W_1 = \overline{G_1} + G_0 = \overline{G_1 \overline{G_0}} = \text{NAND2}(G_1, \overline{G_0})$$ *(1 bramka NAND-2)*

#### Wyjście $W_0$:
| G3G2 \\ G1G0 | **00** | **01** | **11** | **10** |
| :---: | :---: | :---: | :---: | :---: |
| **00** | **X** <sub style="color:#888">m0</sub> | **X** <sub style="color:#888">m1</sub> | **X** <sub style="color:#888">m3</sub> | **0** <sub style="color:#888">m2</sub> |
| **01** | **0** <sub style="color:#888">m4</sub> | **0** <sub style="color:#888">m5</sub> | **0** <sub style="color:#888">m7</sub> | **0** <sub style="color:#888">m6</sub> |
| **11** | **1** <sub style="color:#888">m12</sub> | **1** <sub style="color:#888">m13</sub> | **1** <sub style="color:#888">m15</sub> | **1** <sub style="color:#888">m14</sub> |
| **10** | **X** <sub style="color:#888">m8</sub> | **X** <sub style="color:#888">m9</sub> | **X** <sub style="color:#888">m11</sub> | **1** <sub style="color:#888">m10</sub> |
$$W_0 = G_2 G_1 = \overline{\overline{G_2} + \overline{G_1}} = \text{NOR2}(\overline{G_2}, \overline{G_1})$$ *(1 bramka NOR-2)*

### 3. Podsumowanie sprzętowe Zadania 5
- **Łączna liczba bramek:** ZALEDWIE 3 BRAMKI (2 bramki NOR-2 i 1 bramka NAND-2)!

---

## Zadanie 6: Translator z kodu Wattsa na kod Graya+3

### 1. Tabela przekodowania
Kombinacje zabronione (stany nieistotne X): $m \in \{4, 5, 7, 12, 13, 15\}$.

| Cyfra $D_{10}$ | Kod Wattsa ($W_3 W_2 W_1 W_0$) | $m$ | Kod Graya+3 ($G_3 G_2 G_1 G_0$) |
| :---: | :---: | :---: | :---: |
| 0 | `0000` | 0 | `0010` |
| 1 | `0001` | 1 | `0110` |
| 2 | `0011` | 3 | `0111` |
| 3 | `0010` | 2 | `0101` |
| 4 | `0110` | 6 | `0100` |
| 5 | `1110` | 14 | `1100` |
| 6 | `1010` | 10 | `1101` |
| 7 | `1011` | 11 | `1111` |
| 8 | `1001` | 9 | `1110` |
| 9 | `1000` | 8 | `1010` |

### 2. Siatki Karnaugha i zminimalizowane funkcje wyjściowe
#### Wyjście $G_3$:
| W3W2 \\ W1W0 | **00** | **01** | **11** | **10** |
| :---: | :---: | :---: | :---: | :---: |
| **00** | **0** <sub style="color:#888">m0</sub> | **0** <sub style="color:#888">m1</sub> | **1** <sub style="color:#888">m3</sub> | **1** <sub style="color:#888">m2</sub> |
| **01** | **X** <sub style="color:#888">m4</sub> | **X** <sub style="color:#888">m5</sub> | **X** <sub style="color:#888">m7</sub> | **0** <sub style="color:#888">m6</sub> |
| **11** | **X** <sub style="color:#888">m12</sub> | **X** <sub style="color:#888">m13</sub> | **X** <sub style="color:#888">m15</sub> | **0** <sub style="color:#888">m14</sub> |
| **10** | **0** <sub style="color:#888">m8</sub> | **0** <sub style="color:#888">m9</sub> | **1** <sub style="color:#888">m11</sub> | **1** <sub style="color:#888">m10</sub> |
$$G_3 = W_3$$ *(połączenie bezpośrednie drutem, 0 bramek)*

#### Wyjście $G_2$:
| W3W2 \\ W1W0 | **00** | **01** | **11** | **10** |
| :---: | :---: | :---: | :---: | :---: |
| **00** | **1** <sub style="color:#888">m0</sub> | **1** <sub style="color:#888">m1</sub> | **1** <sub style="color:#888">m3</sub> | **0** <sub style="color:#888">m2</sub> |
| **01** | **X** <sub style="color:#888">m4</sub> | **X** <sub style="color:#888">m5</sub> | **X** <sub style="color:#888">m7</sub> | **0** <sub style="color:#888">m6</sub> |
| **11** | **X** <sub style="color:#888">m12</sub> | **X** <sub style="color:#888">m13</sub> | **X** <sub style="color:#888">m15</sub> | **0** <sub style="color:#888">m14</sub> |
| **10** | **1** <sub style="color:#888">m8</sub> | **1** <sub style="color:#888">m9</sub> | **1** <sub style="color:#888">m11</sub> | **0** <sub style="color:#888">m10</sub> |
$$G_2 = W_1 + W_0 = \overline{\overline{W_1} \cdot \overline{W_0}} = \text{NAND2}(\overline{W_1}, \overline{W_0})$$ *(1 bramka NAND-2)*

#### Wyjście $G_1$:
| W3W2 \\ W1W0 | **00** | **01** | **11** | **10** |
| :---: | :---: | :---: | :---: | :---: |
| **00** | **0** <sub style="color:#888">m0</sub> | **1** <sub style="color:#888">m1</sub> | **1** <sub style="color:#888">m3</sub> | **1** <sub style="color:#888">m2</sub> |
| **01** | **X** <sub style="color:#888">m4</sub> | **X** <sub style="color:#888">m5</sub> | **X** <sub style="color:#888">m7</sub> | **1** <sub style="color:#888">m6</sub> |
| **11** | **X** <sub style="color:#888">m12</sub> | **X** <sub style="color:#888">m13</sub> | **X** <sub style="color:#888">m15</sub> | **1** <sub style="color:#888">m14</sub> |
| **10** | **0** <sub style="color:#888">m8</sub> | **1** <sub style="color:#888">m9</sub> | **1** <sub style="color:#888">m11</sub> | **1** <sub style="color:#888">m10</sub> |
$$G_1 = \overline{W_1} + W_0 = \overline{W_1 \overline{W_0}} = \text{NAND2}(W_1, \overline{W_0})$$ *(1 bramka NAND-2)*

#### Wyjście $G_0$:
| W3W2 \\ W1W0 | **00** | **01** | **11** | **10** |
| :---: | :---: | :---: | :---: | :---: |
| **00** | **0** <sub style="color:#888">m0</sub> | **0** <sub style="color:#888">m1</sub> | **0** <sub style="color:#888">m3</sub> | **0** <sub style="color:#888">m2</sub> |
| **01** | **X** <sub style="color:#888">m4</sub> | **X** <sub style="color:#888">m5</sub> | **X** <sub style="color:#888">m7</sub> | **0** <sub style="color:#888">m6</sub> |
| **11** | **X** <sub style="color:#888">m12</sub> | **X** <sub style="color:#888">m13</sub> | **X** <sub style="color:#888">m15</sub> | **1** <sub style="color:#888">m14</sub> |
| **10** | **1** <sub style="color:#888">m8</sub> | **1** <sub style="color:#888">m9</sub> | **1** <sub style="color:#888">m11</sub> | **1** <sub style="color:#888">m10</sub> |
$$G_0 = \overline{W_2} W_1 = \overline{W_2 + \overline{W_1}} = \text{NOR2}(W_2, \overline{W_1})$$ *(1 bramka NOR-2)*

### 3. Podsumowanie sprzętowe Zadania 6
- **Łączna liczba bramek:** ZALEDWIE 3 BRAMKI (2 bramki NAND-2 i 1 bramka NOR-2)!

---

## Zadanie 7: Układ programowalny sumy/iloczynu logicznego (p, q, a, b)

### 1. Sformułowanie zadania
Układ o dwóch wejściach programujących $p, q$ oraz wejściach danych $a, b$. Gdy $p = q$, realizowana jest suma logiczna $Y = a + b$. Gdy $p \neq q$, realizowany jest iloczyn logiczny $Y = a \cdot b$.

### 2. Tabela prawdy
| $m$ | $p$ | $q$ | $a$ | $b$ | Realizowana operacja | Wyjście $Y$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 0 | 0 | 0 | 0 | 0 | `a + b` | **0** |
| 1 | 0 | 0 | 0 | 1 | `a + b` | **1** |
| 2 | 0 | 0 | 1 | 0 | `a + b` | **1** |
| 3 | 0 | 0 | 1 | 1 | `a + b` | **1** |
| 4 | 0 | 1 | 0 | 0 | `a · b` | **0** |
| 5 | 0 | 1 | 0 | 1 | `a · b` | **0** |
| 6 | 0 | 1 | 1 | 0 | `a · b` | **0** |
| 7 | 0 | 1 | 1 | 1 | `a · b` | **1** |
| 8 | 1 | 0 | 0 | 0 | `a · b` | **0** |
| 9 | 1 | 0 | 0 | 1 | `a · b` | **0** |
| 10 | 1 | 0 | 1 | 0 | `a · b` | **0** |
| 11 | 1 | 0 | 1 | 1 | `a · b` | **1** |
| 12 | 1 | 1 | 0 | 0 | `a + b` | **0** |
| 13 | 1 | 1 | 0 | 1 | `a + b` | **1** |
| 14 | 1 | 1 | 1 | 0 | `a + b` | **1** |
| 15 | 1 | 1 | 1 | 1 | `a + b` | **1** |

### 3. Siatka Karnaugha

| pq \\ ab | **00** | **01** | **11** | **10** |
| :---: | :---: | :---: | :---: | :---: |
| **00** | **0** <sub style="color:#888">m0</sub> | **1** <sub style="color:#888">m1</sub> | **1** <sub style="color:#888">m3</sub> | **1** <sub style="color:#888">m2</sub> |
| **01** | **0** <sub style="color:#888">m4</sub> | **0** <sub style="color:#888">m5</sub> | **1** <sub style="color:#888">m7</sub> | **0** <sub style="color:#888">m6</sub> |
| **11** | **0** <sub style="color:#888">m12</sub> | **1** <sub style="color:#888">m13</sub> | **1** <sub style="color:#888">m15</sub> | **1** <sub style="color:#888">m14</sub> |
| **10** | **0** <sub style="color:#888">m8</sub> | **0** <sub style="color:#888">m9</sub> | **1** <sub style="color:#888">m11</sub> | **0** <sub style="color:#888">m10</sub> |

### 4. Wykorzystanie 1 bramki XOR i minimalizacja
Relację $p = q$ realizujemy z użyciem wejścia zanegowanego $\overline{p}$ na 1 bramce XOR:
$$eq = \overline{p} \oplus q$$
Następnie funkcję wyjściową $Y = eq \cdot a + eq \cdot b + a \cdot b$ realizujemy w technologii NAND:
$$Y = \overline{ \overline{eq \cdot a} \cdot \overline{eq \cdot b} \cdot \overline{a \cdot b} }$$
- **Łączna liczba bramek:** Dokładnie 1 bramka XOR oraz 4 bramki NAND (3x NAND-2 i 1x NAND-3).

---

## Zadanie 8: Translator z kodu BCD 8421 na kod uzupełnienia do 9

### 1. Sformułowanie zadania
Dla cyfry $D \in \{0, \dots, 9\}$ podanej w kodzie BCD 8421 ($A B C D$) generujemy kod $9 - D$ ($Y_3 Y_2 Y_1 Y_0$). Mintermy $10..15$ to stany zabronione (X).

### 2. Tabela przekodowania
| Cyfra $D_{10}$ | Wejście BCD ($A B C D$) | $m$ | $9 - D_{10}$ | Wyjście U9 ($Y_3 Y_2 Y_1 Y_0$) |
| :---: | :---: | :---: | :---: |
| 0 | `0000` | 0 | 9 | `1001` |
| 1 | `0001` | 1 | 8 | `1000` |
| 2 | `0010` | 2 | 7 | `0111` |
| 3 | `0011` | 3 | 6 | `0110` |
| 4 | `0100` | 4 | 5 | `0101` |
| 5 | `0101` | 5 | 4 | `0100` |
| 6 | `0110` | 6 | 3 | `0011` |
| 7 | `0111` | 7 | 2 | `0010` |
| 8 | `1000` | 8 | 1 | `0001` |
| 9 | `1001` | 9 | 0 | `0000` |

### 3. Siatki Karnaugha i zminimalizowane funkcje wyjściowe
#### Wyjście $Y_3$ (MSB):
| AB \\ CD | **00** | **01** | **11** | **10** |
| :---: | :---: | :---: | :---: | :---: |
| **00** | **1** <sub style="color:#888">m0</sub> | **0** <sub style="color:#888">m1</sub> | **0** <sub style="color:#888">m3</sub> | **1** <sub style="color:#888">m2</sub> |
| **01** | **1** <sub style="color:#888">m4</sub> | **0** <sub style="color:#888">m5</sub> | **0** <sub style="color:#888">m7</sub> | **1** <sub style="color:#888">m6</sub> |
| **11** | **X** <sub style="color:#888">m12</sub> | **X** <sub style="color:#888">m13</sub> | **X** <sub style="color:#888">m15</sub> | **X** <sub style="color:#888">m14</sub> |
| **10** | **1** <sub style="color:#888">m8</sub> | **0** <sub style="color:#888">m9</sub> | **X** <sub style="color:#888">m11</sub> | **X** <sub style="color:#888">m10</sub> |
$$Y_3 = \overline{A}\,\overline{B}\,\overline{C} = \overline{A + B + C} = \text{NOR3}(A, B, C)$$ *(1 bramka NOR-3)*

#### Wyjście $Y_2$:
| AB \\ CD | **00** | **01** | **11** | **10** |
| :---: | :---: | :---: | :---: | :---: |
| **00** | **0** <sub style="color:#888">m0</sub> | **0** <sub style="color:#888">m1</sub> | **1** <sub style="color:#888">m3</sub> | **1** <sub style="color:#888">m2</sub> |
| **01** | **0** <sub style="color:#888">m4</sub> | **0** <sub style="color:#888">m5</sub> | **1** <sub style="color:#888">m7</sub> | **1** <sub style="color:#888">m6</sub> |
| **11** | **X** <sub style="color:#888">m12</sub> | **X** <sub style="color:#888">m13</sub> | **X** <sub style="color:#888">m15</sub> | **X** <sub style="color:#888">m14</sub> |
| **10** | **0** <sub style="color:#888">m8</sub> | **0** <sub style="color:#888">m9</sub> | **X** <sub style="color:#888">m11</sub> | **X** <sub style="color:#888">m10</sub> |
$$Y_2 = \overline{B} C + B \overline{C} = B \oplus C = \text{XOR2}(B, C)$$ *(1 bramka XOR-2)*

#### Wyjście $Y_1$:
| AB \\ CD | **00** | **01** | **11** | **10** |
| :---: | :---: | :---: | :---: | :---: |
| **00** | **0** <sub style="color:#888">m0</sub> | **0** <sub style="color:#888">m1</sub> | **1** <sub style="color:#888">m3</sub> | **1** <sub style="color:#888">m2</sub> |
| **01** | **1** <sub style="color:#888">m4</sub> | **1** <sub style="color:#888">m5</sub> | **0** <sub style="color:#888">m7</sub> | **0** <sub style="color:#888">m6</sub> |
| **11** | **X** <sub style="color:#888">m12</sub> | **X** <sub style="color:#888">m13</sub> | **X** <sub style="color:#888">m15</sub> | **X** <sub style="color:#888">m14</sub> |
| **10** | **0** <sub style="color:#888">m8</sub> | **0** <sub style="color:#888">m9</sub> | **X** <sub style="color:#888">m11</sub> | **X** <sub style="color:#888">m10</sub> |
$$Y_1 = C$$ *(połączenie bezpośrednie drutem, 0 bramek)*

#### Wyjście $Y_0$ (LSB):
| AB \\ CD | **00** | **01** | **11** | **10** |
| :---: | :---: | :---: | :---: | :---: |
| **00** | **1** <sub style="color:#888">m0</sub> | **1** <sub style="color:#888">m1</sub> | **0** <sub style="color:#888">m3</sub> | **0** <sub style="color:#888">m2</sub> |
| **01** | **0** <sub style="color:#888">m4</sub> | **0** <sub style="color:#888">m5</sub> | **0** <sub style="color:#888">m7</sub> | **0** <sub style="color:#888">m6</sub> |
| **11** | **X** <sub style="color:#888">m12</sub> | **X** <sub style="color:#888">m13</sub> | **X** <sub style="color:#888">m15</sub> | **X** <sub style="color:#888">m14</sub> |
| **10** | **0** <sub style="color:#888">m8</sub> | **0** <sub style="color:#888">m9</sub> | **X** <sub style="color:#888">m11</sub> | **X** <sub style="color:#888">m10</sub> |
$$Y_0 = \overline{D}$$ *(z wejścia zanegowanego, 0 bramek)*

### 4. Podsumowanie sprzętowe Zadania 8
- **Łączna liczba bramek:** DOKŁADNIE 1 BRAMKA XOR ORAZ 1 BRAMKA NOR-3!

---

## Podsumowanie zużycia bramek i układów scalonych

| Zadanie | Realizowana funkcja | Bramki NAND | Bramki NOR | Bramki XOR | Inwertery NOT | Połączenia bezpośrednie |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Zadanie 1** | Sumator 2b $\to$ wielokrotność 2 lub 3 | 4x NAND2, 1x NAND4 | — | — | 0 | — |
| **Zadanie 2** | Sumator 2b $\to$ potęga 3 ($Y=0$) | 3x NAND2, 1x NAND3 | — | — | 0 | — |
| **Zadanie 3** | Mnożnik 2b $\to$ wielokrotność 2 lub 3 | 1x NAND4 | — | — | 0 | — |
| **Zadanie 4** | Mnożnik 2b $\to$ potęga 2 ($Y=0$) | 4x NAND2, 1x NAND4 | — | — | 0 | — |
| **Zadanie 5** | Translator Gray+3 $\to$ Watts | 1x NAND2 | 2x NOR2 | — | 0 | 1 ($W_3 = G_3$) |
| **Zadanie 6** | Translator Watts $\to$ Gray+3 | 2x NAND2 | 1x NOR2 | — | 0 | 1 ($G_3 = W_3$) |
| **Zadanie 7** | Układ programowalny $p, q, a, b$ | 3x NAND2, 1x NAND3 | — | **1x XOR2** | 0 | — |
| **Zadanie 8** | Translator BCD 8421 $\to$ U9 | — | 1x NOR3 | **1x XOR2** | 0 | 2 ($Y_1=C, Y_0=\overline{D}$) |
