# TUC Lab 6 - Wybrane układy arytmetyczne
## Kompletne opracowanie teoretyczne, równania, tabele prawdy oraz zweryfikowane wizualizacje okablowania paneli (Moduły 35, 36W, 38, 47A, 47B)

> **Przedmiot:** Teoria Układów Cyfrowych (TUC)  
> **Ćwiczenie 6:** Wybrane układy arytmetyczne  
> **Dostępne moduły:**
> * **Panel 35:** Zadajniki stanów logicznych (`Z1..Z8`), zasilacz `+5V / 0V`
> * **Panel 36W:** Panel własny bramek logicznych (`AND`, `OR`, `XOR`, `NOT`, `NOR`, `NAND`)
> * **Panel 38:** Przerzutniki synchroniczne typu `D` (wyzwalane zboczem narastającym $C\uparrow$) oraz wbudowany inwerter `NOT`
> * **Panel 47A:** Sumator binarny równoległy 4-bitowy (`A0..A3`, `B0..B3`, `C0`, `S0..S3`, `C4`)
> * **Panel 47B:** Komparator 4-bitowy (`A0..A3`, `B0..B3`, wejścia kaskadowe `A>B, A=B, A<B`, wyjścia `A>B, A=B, A<B`)

---

## 0. Teoria w pigułce: Reprezentacje 4-bitowych i 5-bitowych liczb binarnych

| Kod | Zasada zapisu liczby ujemnej $-X$ | Zakres 4-bitowy | Zakres 5-bitowy | Liczba `1000` (4-bit) |
|:---|:---|:---:|:---:|:---:|
| **d) NKB (bez znaku)** | Brak znaku, wagi $2^{n-1} \dots 2^0$ | $[0, 15]$ | $[0, 31]$ | **$+8$** |
| **a) SM (modułowy)** | Najstarszy bit znaku (`0`: $+$, `1`: $-$), reszta to moduł $|X|$ | $[-7, +7]$ | $[-15, +15]$ | **$-0$** |
| **b) U1 (odwrotny)** | Negacja bitowa wszystkich bitów liczby $+X$ | $[-7, +7]$ | $[-15, +15]$ | **$-7$** |
| **c) U2 (dopełnieniowy)** | $\text{U1} + 1$ (najstarszy bit ma wagę $-2^{n-1}$) | $[-8, +7]$ | $[-16, +15]$ | **$-8$** |

---

## Zadanie 1: Określenie zasady działania 4-bitowego sumatora (Moduł 47A)

> *Wykorzystując przygotowane przez siebie dane testowe (pary danych wejściowych i oczekiwanych wyników operacji), określ zasadę działania 4-bitowego sumatora względem wykorzystywanego sposobu przedstawiania liczb binarnych (SM, U1, U2, bez znaku).*

* **Ważne podłączenie:** Wejście przeniesienia `C0` na dole Panelu `47A` podłączamy na stałe do `0V` (masy).
* **Pary testowe i wynik na 47A:**

| Test | $A$ (`A3..A0`) | $B$ (`B3..B0`) | Wynik 47A (`C4 | S3..S0`) | a) SM | b) U1 | c) U2 | d) NKB (bez znaku) |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 1 | `0011` | `0010` | `0 | 0101` | $+3+(+2)=+5$ OK | $+3+(+2)=+5$ OK | $+3+(+2)=+5$ OK | $3+2=5$ OK |
| 2 | `0101` | `0100` | `0 | 1001` | nadmiar (poza $+7$) | nadmiar (poza $+7$) | nadmiar, `C4=0` | **$5+4=9$ OK** |
| 3 | `0101` | `1011` | `1 | 0000` | $+5+(-3)=+2$ (błąd) | $+5+(-4)=+1$ (błąd) | $+5+(-5)=0$ (z `C4=1`) | **$5+11=16$ OK** |
| 4 | `1011` | `1010` | `1 | 0101` | $-3+(-2)=-5$ (błąd) | nadmiar | $-5+(-6)=-11$ OK | **$11+10=21$ OK** |
| 5 | `1111` | `1111` | `1 | 1110` | nadmiar | $-0+(-0)=-0$ (błąd) | $-1+(-1)=-2$ (z `C4=1`) | **$15+15=30$ OK** |

* **Wniosek:** Moduł **47A** to sumator liczb binarnych **d) bez znaku (w kodzie NKB)**.
* ![Schemat Zadanie 1](schematy/zad1.svg)
* ![Panele Zadanie 1](panele/zad1/board.png)
* [Interaktywny symulator HTML](panele/zad1/interactive.html) • [Checklista okablowania](panele/zad1/wiring_guide.md)

---

## Zadanie 2: Określenie zasady działania 4-bitowego komparatora (Moduł 47B)

> *Wykorzystując przygotowane przez siebie dane testowe (pary danych wejściowych i oczekiwanych wyników operacji), określ zasadę działania 4-bitowego komparatora względem wykorzystywanego sposobu przedstawiania liczb binarnych (SM, U1, U2, bez znaku).*

* **Ważne podłączenie kaskadowe (prawa góra 47B):** Aby badać wyłącznie 4 bity `A3..A0` i `B3..B0`, należy ustawić stan równości z wyjścia poprzedniego stopnia: `A=B -> +5V (1)`, `A>B -> 0V (0)`, `A<B -> 0V (0)`.
* **Kluczowa para testowa `A = 1000`, `B = 0111`:**
  * W zapisie **SM**: `1000` to $-0$, `0111` to $+7$ -> oczekiwano $A < B$.
  * W zapisie **U1**: `1000` to $-7$, `0111` to $+7$ -> oczekiwano $A < B$.
  * W zapisie **U2**: `1000` to $-8$, `0111` to $+7$ -> oczekiwano $A < B$.
  * W zapisie **NKB (bez znaku)**: `1000` to $+8$, `0111` to $+7$ -> oczekiwano **$A > B$**.
* **Wynik na Panelu 47B:** Zapala się czerwona dioda **`A>B = 1`**, co jednoznacznie dowodzi pracy w kodzie **d) bez znaku (NKB)**.
* ![Schemat Zadanie 2](schematy/zad2.svg)
* ![Panele Zadanie 2](panele/zad2/board.png)
* [Interaktywny symulator HTML](panele/zad2/interactive.html) • [Checklista okablowania](panele/zad2/wiring_guide.md)

---

## Zadanie 3: Pełny 1-bitowy sumator (Full Adder)

> *Uzyskaj pełny 1-bitowy sumator.*

$$P = A \oplus B, \qquad S = P \oplus C_{in} = A \oplus B \oplus C_{in}, \qquad C_{out} = A \cdot B + P \cdot C_{in}$$

* ![Schemat Zadanie 3](schematy/zad3.svg)
* ![Panele Zadanie 3](panele/zad3/board.png)
* [Interaktywny symulator HTML](panele/zad3/interactive.html) • [Checklista okablowania](panele/zad3/wiring_guide.md)

---

## Zadanie 4: Pełny 1-bitowy subtraktor (Full Subtractor)

> *Uzyskaj pełny 1-bitowy subtraktor.*

$$P = A \oplus B, \qquad D = P \oplus B_{in} = A \oplus B \oplus B_{in}, \qquad B_{out} = \overline{A} \cdot B + \overline{P} \cdot B_{in}$$

* Wyjście $\overline{A}$ pobieramy bezpośrednio z gniazda `Z_bar` zadajnika `Z1` na Panelu 35.
* ![Schemat Zadanie 4](schematy/zad4.svg)
* ![Panele Zadanie 4](panele/zad4/board.png)
* [Interaktywny symulator HTML](panele/zad4/interactive.html) • [Checklista okablowania](panele/zad4/wiring_guide.md)

---

## Zadanie 5: Pełny 1-bitowy komparator (od bitów najmniej znaczących LSB -> MSB)

> *Uzyskaj pełny 1-bitowy komparator z porównaniem liczb od bitów najmniej znaczących.*

Jeśli bity $A$ i $B$ są różne, bieżąca pozycja (jako bardziej znacząca od już sprawdzonych niższych bitów) **nadpisuje** informację kaskadową $(G_{in}, E_{in}, L_{in})$. Gdy $A = B$ ($X = \overline{A \oplus B} = 1$), wynik jest przepisywany z wejść kaskadowych:
$$X = \overline{A \oplus B}, \qquad G_{out} = A\overline{B} + X \cdot G_{in}, \qquad L_{out} = \overline{A}B + X \cdot L_{in}, \qquad E_{out} = X \cdot E_{in}$$

* ![Schemat Zadanie 5](schematy/zad5.svg)
* ![Panele Zadanie 5](panele/zad5/board.png)
* [Interaktywny symulator HTML](panele/zad5/interactive.html) • [Checklista okablowania](panele/zad5/wiring_guide.md)

---

## Zadanie 6: Pełny 1-bitowy komparator (od bitów najbardziej znaczących MSB -> LSB)

> *Uzyskaj pełny 1-bitowy komparator z porównaniem liczb od bitów najbardziej znaczących.*

Wyższe bity ($G_{in}$ lub $L_{in}$) mają **bezwzględny priorytet**. Bieżąca para bitów $(A, B)$ decyduje wyłącznie wtedy, gdy wszystkie bity wyższe były równe ($E_{in} = 1$):
$$G_{out} = G_{in} + E_{in} \cdot A\overline{B}, \qquad L_{out} = L_{in} + E_{in} \cdot \overline{A}B, \qquad E_{out} = E_{in} \cdot \overline{A \oplus B}$$

* ![Schemat Zadanie 6](schematy/zad6.svg)
* ![Panele Zadanie 6](panele/zad6/board.png)
* [Interaktywny symulator HTML](panele/zad6/interactive.html) • [Checklista okablowania](panele/zad6/wiring_guide.md)

---

## Zadanie 7: Szeregowy sumator

> *Uzyskaj szeregowy sumator.*

Pełny 1-bitowy sumator z Zadania 3 podłączamy do przerzutnika synchronicznego `D` (Panel `38`), który pamięta przeniesienie $C(t) = Q(t)$ między kolejnymi taktami zegara (dane podawane szeregowo od **LSB do MSB**, przed startem zerowanie przez $\overline{R} = 0$):
$$S = A \oplus B \oplus Q, \qquad D = C_{out} = A \cdot B + (A \oplus B) \cdot Q$$

* ![Schemat Zadanie 7](schematy/zad7.svg)
* ![Panele Zadanie 7](panele/zad7/board.png)
* [Interaktywny symulator HTML](panele/zad7/interactive.html) • [Checklista okablowania](panele/zad7/wiring_guide.md)

---

## Zadanie 8: Szeregowy komparator (od bitów najmniej znaczących LSB -> MSB)

> *Uzyskaj szeregowy komparator z porównaniem liczb od bitów najmniej znaczących.*

Komparator z Zadania 5 sprzężony z dwoma przerzutnikami `D` (`FF1` = $Q_G$, `FF2` = $Q_L$, kodowanie: `00` = EQ, `10` = GT, `01` = LT, wyjście $EQ = \overline{Q_G + Q_L}$ na bramce `NOR2`). Nowa różnica bitów w wyższym takcie nadpisuje dotychczasowy wynik:
$$X = \overline{A \oplus B}, \qquad D_G = A\overline{B} + X \cdot Q_G, \qquad D_L = \overline{A}B + X \cdot Q_L, \qquad EQ = \overline{Q_G + Q_L}$$

* ![Schemat Zadanie 8](schematy/zad8.svg)
* ![Panele Zadanie 8](panele/zad8/board.png)
* [Interaktywny symulator HTML](panele/zad8/interactive.html) • [Checklista okablowania](panele/zad8/wiring_guide.md)

---

## Zadanie 9: Szeregowy komparator (od bitów najbardziej znaczących MSB -> LSB)

> *Uzyskaj szeregowy komparator z porównaniem liczb od bitów najbardziej znaczących.*

Komparator z Zadania 6 ze sprzężeniem zwrotnym przez 2 przerzutniki `D` (`FF1` = $Q_G$, `FF2` = $Q_L$). Pierwsza napotkana różnica (gdy $E = \overline{Q_G + Q_L} = 1$) ustawia odpowiedni przerzutnik i **zatrzaskuje** go do końca porównania (kolejne młodsze bity są ignorowane):
$$E = \overline{Q_G + Q_L}, \qquad D_G = Q_G + E \cdot A\overline{B}, \qquad D_L = Q_L + E \cdot \overline{A}B, \qquad EQ = E$$

* ![Schemat Zadanie 9](schematy/zad9.svg)
* ![Panele Zadanie 9](panele/zad9/board.png)
* [Interaktywny symulator HTML](panele/zad9/interactive.html) • [Checklista okablowania](panele/zad9/wiring_guide.md)

---

## Zadanie 10: Sumator 5-bitowy dla liczb ze znakiem (SM, U1, U2) na bazie sumatora 4-bitowego NKB

> *Bazując na 4-bitowym sumatorze liczb binarnych bez znaku zaprojektuj sumator 5-bitowy dla liczb ze znakiem w zapisie: a) modułowym, b) odwrotnym, c) dopełnieniowym.*

![Schemat blokowy Zadanie 10](schematy/zad10.svg)

### 10a) Zapis modułowy (SM), zakres $[-15, +15]$
* $E_z = A_4 \oplus B_4$ ($E_z = 0$: te same znaki -> dodawanie modułów; $E_z = 1$: przeciwne znaki -> odejmowanie $|A| - |B|$ przez dodanie w U2: $|A| + (|B| \oplus E_z) + E_z$).
* **Sumator I (`47A #1`):** $(C_4, W) = |A| + (|B| \oplus E_z) + E_z$.
* Sygnał korekty znaku przy $|A| < |B|$: $K = E_z \cdot \overline{C_4}$.
* **Sumator II (`47A #2`):** $|S| = (W \oplus K) + 0 + K$ (zamiana wyniku ujemnego U2 z powrotem na moduł).
* Znak i przepełnienie: $S_4 = A_4 \oplus K$, $V = \overline{E_z} \cdot C_4$.
* ![Panele Zadanie 10a SM](panele/zad10a/board.png)
* [Interaktywny symulator HTML (10a SM)](panele/zad10a/interactive.html) • [Checklista okablowania](panele/zad10a/wiring_guide.md)

### 10b) Zapis odwrotny (U1), zakres $[-15, +15]$
* Dodawanie w U1 wymaga dodania przeniesienia z najstarszego bitu znaku ($C_5$) z powrotem na najmłodszy bit (przeniesienie cykliczne *end-around carry*). Aby uniknąć pętli kombinacyjnej w układzie, realizujemy to bezpętlowo w 2 stopniach:
* **Sumator I (`47A #1`):** $(C_{4,1}, W) = A_{3..0} + B_{3..0} + 0$.
* **Blok znaku:** $P = A_4 \oplus B_4$, $S_{4,1} = P \oplus C_{4,1}$, $C_5 = A_4 B_4 + P \cdot C_{4,1}$.
* **Sumator II (`47A #2`):** $(C_{4,2}, S_{3..0}) = W + 0 + C_5$.
* Wynikowy bit znaku i przepełnienie: $S_4 = S_{4,1} \oplus C_{4,2}$, $V = \overline{P} \cdot (A_4 \oplus S_4)$.
* ![Panele Zadanie 10b U1](panele/zad10b/board.png)
* [Interaktywny symulator HTML (10b U1)](panele/zad10b/interactive.html) • [Checklista okablowania](panele/zad10b/wiring_guide.md)

### 10c) Zapis dopełnieniowy (U2), zakres $[-16, +15]$
* Najprostsza i najbardziej naturalna realizacja (wystarcza **jeden** sumator `47A` + 1 pełny sumator 1-bitowy dla bitu znaku):
* **Sumator (`47A`):** $(C_4, S_{3..0}) = A_{3..0} + B_{3..0} + 0$.
* **5. bit znaku:** $S_4 = A_4 \oplus B_4 \oplus C_4$, $C_5 = A_4 B_4 + (A_4 \oplus B_4) C_4$.
* **Przepełnienie (overflow):** $V = C_4 \oplus C_5$.
* ![Panele Zadanie 10c U2](panele/zad10c/board.png)
* [Interaktywny symulator HTML (10c U2)](panele/zad10c/interactive.html) • [Checklista okablowania](panele/zad10c/wiring_guide.md)
