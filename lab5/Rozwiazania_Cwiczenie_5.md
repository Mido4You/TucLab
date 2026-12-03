# TUC Lab 5 — Synchroniczne automaty sekwencyjne
## Kompletne opracowanie: grafy przejść, tablice wzbudzeń dla przerzutników D i JK, siatki Karnaugha oraz zweryfikowane schematy na panelach laboratoryjnych

> **Przedmiot:** Teoria Układów Cyfrowych (TUC)  
> **Ćwiczenie 5:** Synchroniczne automaty sekwencyjne  
> **Dostępne elementy na stanowisku:**
> * **Panel 35:** Zadajniki stanów logicznych ($X, P, CLK, \overline{RST}$)
> * **Panel 36W / 36B / 36D:** Bramki logiczne (`AND`, `OR`, `XOR`, `NAND`, `NOR`, `NOT`)
> * **Panel 37:** Przerzutniki synchroniczne **JK-MS** (wyzwalane zboczem opadającym $C\downarrow$ oraz asynchronicznym $\overline{S}, \overline{R}$)
> * **Panel 38:** Przerzutniki synchroniczne typu **D** (wyzwalane zboczem narastającym $C\uparrow$ oraz asynchronicznym $\overline{S}, \overline{R}$)

---

## Polecenia z instrukcji laboratoryjnej (dosłowne źródło)

1. *Zaprojektuj układ synchroniczny wykrywający nieparzystą liczbę jedynek logicznych w 2-bitowych słowach podawanych na szeregowe wejście X. Wykrycie powinno być sygnalizowane poprzez ustawienie wyjścia na czas nie dłuższy niż jeden takt zegara.*
2. *Zaprojektuj układ synchroniczny wykrywający, że liczba binarna, tworzona przez 2-bitowe słowo podawane na szeregowe wejście X, jest liczbą nieparzystą. Pierwszy bit słowa jest bardziej znaczący. Wykrycie powinno być sygnalizowane poprzez ustawienie wyjścia na czas nie dłuższy niż jeden takt zegara.*
3. *Zaprojektuj układ synchroniczny wykrywający, że liczba binarna, tworzona przez 2-bitowe słowo podawane na szeregowe wejście X, jest liczbą nieparzystą. Pierwszy bit słowa jest mniej znaczący. Wykrycie powinno być sygnalizowane poprzez ustawienie wyjścia na czas nie dłuższy niż jeden takt zegara.*
4. *Zaprojektuj synchroniczny programowany dzielnik częstotliwości o wypełnieniu sygnału ½. Dla wartości sygnału programującego 0 powinno następować dzielenie przez 2, a dla wartości 1 dzielenie przez 4.*
5. *Zaprojektuj synchroniczny programowany dzielnik częstotliwości o najmniejszym możliwym wypełnieniu sygnału. Dla wartości sygnału programującego 0 powinno następować dzielenie przez 2, a dla wartości 1 dzielenie przez 4.*
6. *Zaprojektuj synchroniczny programowany dzielnik częstotliwości o największym możliwym wypełnieniu sygnału. Dla wartości sygnału programującego 0 powinno następować dzielenie przez 2, a dla wartości 1 dzielenie przez 4.*
7. *Zaprojektuj układ synchroniczny realizujący operację mnożenia przez 2 dla N-bitowej liczby binarnej, podawanej na szeregowe wejście X od bitu najmniej znaczącego.*

---

## 0. Teoria w pigułce: Automaty Mealy’ego vs Moore’a i wzbudzenia D / JK

1. **Brak wyścigów i hazardu:** W układzie synchronicznym przejścia zachodzą wyłącznie w takt aktywnego zbocza zegara $CLK$. Hazardy kombinacyjne zdążą zaniknąć przed kolejnym taktem, więc kodowanie stanów można dobrać pod minimalizację liczby bramek (nie trzeba kodu Graya ani sklejeń redundantnych).
2. **Automat Mealy'ego vs Moore'a:**
   * **Mealy ($Y = g(Q, X)$):** wyjście reaguje natychmiast na zmianę wejścia $X$ w bieżącym stanie (mniejsza liczba stanów, np. 2 stany w Zad. 2).
   * **Moore ($Y = g(Q)$):** wyjście zależy wyłącznie od stanu przerzutników, więc jest wolne od krótkich szpilek przy zmianie $X$ między zboczami zegara (np. Zad. 3 i Zad. 7).
3. **Tablice wzbudzeń przerzutników:**
   * **Przerzutnik D:** $D = Q^+$ (funkcja wzbudzenia równa wprost funkcji przejścia stanu następnego).
   * **Przerzutnik JK:**
     * $0 \to 0$: $J = 0, K = d$
     * $0 \to 1$: $J = 1, K = d$
     * $1 \to 0$: $J = d, K = 1$
     * $1 \to 1$: $J = d, K = 0$

---

## Zadanie 1: Wykrywacz nieparzystej liczby jedynek w słowach 2-bitowych

> *Zaprojektuj układ synchroniczny wykrywający nieparzystą liczbę jedynek logicznych w 2-bitowych słowach podawanych na szeregowe wejście X. Wykrycie powinno być sygnalizowane poprzez ustawienie wyjścia na czas nie dłuższy niż jeden takt zegara.*

### 1. Analiza i kodowanie stanów (model Mealy'ego):
Słowo jest podawane parami bitów ($b_0$, potem $b_1$). Automat potrzebuje zapamiętać numer bitu w parze oraz wartość pierwszego bitu:
* **Stan $S_0$ ($Q_1 Q_2 = 00$ lub $01$):** Oczekiwanie na **1. bit słowa** ($Q_1 = 0$, $Y = 0$). Po 1. bicie przechodzimy do $Q_1 = 1$ i pamiętamy $Q_2 = X$.
* **Stan $S_1$ ($Q_1 Q_2 = 10$):** Odebrano **1. bit = 0**, oczekiwanie na 2. bit. Jeśli $X=1 \implies Y=1$ (słowo `01` ma 1 jedynkę); jeśli $X=0 \implies Y=0$.
* **Stan $S_2$ ($Q_1 Q_2 = 11$):** Odebrano **1. bit = 1**, oczekiwanie na 2. bit. Jeśli $X=0 \implies Y=1$ (słowo `10` ma 1 jedynkę); jeśli $X=1 \implies Y=0$.

*(Uwaga: jeśli na labie prowadzący woli model Moore'a — wymaga on 4 stanów z $Y=1$ na osobny takt po zakończeniu słowa: $D_1=\overline{Q_1}$, $D_2=\overline{Q_1}X + Q_1(Q_2\oplus X)$, wyjście w dodatkowym takcie).*

### 2. Tablica przejść, wzbudzeń D/JK i wyjść:
| Stan obecny $Q_1 Q_2$ | Wejście $X$ | Stan następny $Q_1^+ Q_2^+$ | $D_1 D_2$ | $J_1 K_1$ | $J_2 K_2$ | Wyjście $Y$ |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| $00$ (1. bit) | $0$ | $10$ | $1\ 0$ | $1\ d$ | $0\ d$ | **0** |
| $00$ (1. bit) | $1$ | $11$ | $1\ 1$ | $1\ d$ | $1\ d$ | **0** |
| $01$ (=1. bit) | $0$ | $10$ | $1\ 0$ | $1\ d$ | $d\ 1$ | **0** |
| $01$ (=1. bit) | $1$ | $11$ | $1\ 1$ | $1\ d$ | $d\ 0$ | **0** |
| $10$ (2. bit, $b_0=0$) | $0$ | $00$ | $0\ 0$ | $d\ 1$ | $0\ d$ | **0** |
| $10$ (2. bit, $b_0=0$) | $1$ | $01$ | $0\ 1$ | $d\ 1$ | $1\ d$ | **1** |
| $11$ (2. bit, $b_0=1$) | $0$ | $00$ | $0\ 0$ | $d\ 1$ | $d\ 1$ | **1** |
| $11$ (2. bit, $b_0=1$) | $1$ | $01$ | $0\ 1$ | $d\ 1$ | $d\ 0$ | **0** |

### 3. Siatki Karnaugha i równania:
* **Dla $D_1 = Q_1^+$:**
  | $Q_1 Q_2 \backslash X$ | 0 | 1 |
  |:---:|:---:|:---:|
  | **00** | **1** | **1** |
  | **01** | **1** | **1** |
  | **11** | 0 | 0 |
  | **10** | 0 | 0 |
  $$D_1 = \overline{Q_1}, \qquad J_1 = 1, \quad K_1 = 1$$
* **Dla $D_2 = Q_2^+$:**
  | $Q_1 Q_2 \backslash X$ | 0 | 1 |
  |:---:|:---:|:---:|
  | **00** | 0 | **1** |
  | **01** | 0 | **1** |
  | **11** | 0 | **1** |
  | **10** | 0 | **1** |
  $$D_2 = X, \qquad J_2 = X, \quad K_2 = \overline{X}$$
* **Wyjście $Y$:**
  | $Q_1 Q_2 \backslash X$ | 0 | 1 |
  |:---:|:---:|:---:|
  | **00** | 0 | 0 |
  | **01** | 0 | 0 |
  | **11** | **1** | 0 |
  | **10** | 0 | **1** |
  $$Y = Q_1 \cdot \overline{Q_2} \cdot X + Q_1 \cdot Q_2 \cdot \overline{X} = Q_1 \cdot (Q_2 \oplus X)$$

### 4. Graf stanów i przebiegi czasowe:
![Graf stanów i przebiegi Zadanie 1](schematy/zad1.svg)

### 5. Realizacja na panelach (`tuc_panel_studio`):
* **Wariant 1 (Panele `35` + `38 #1` + `36W #1`, bramka XOR2+AND2):**
  * ![Panele Zadanie 1](panele/zad1/board.png)
  * [Symulator HTML](panele/zad1/interactive.html) • [Instrukcja podłączenia](panele/zad1/wiring_guide.md)
* **Wariant 2 — Przerzutniki typu D + czyste bramki NAND (Panele `35` + `38 #1` + `36B #1`):**
  * $D_1 = \overline{Q_1}$, $D_2 = X$, a funkcja wyjścia w czystej bazie NAND (bez bramki XOR):
    $$Y = \overline{\overline{(Q_1 \cdot Q_2 \cdot \overline{X})} \cdot \overline{(Q_1 \cdot \overline{Q_2} \cdot X)}}$$
    *(zrealizowana na dwóch bramkach 4-wejściowych `NAND4`, `NAND5` oraz jednej bramce `NAND1` na Panelu `36B`)*.
  * ![Panele Zadanie 1 Wariant D+NAND](panele/zad1_d/board.png)
  * [Symulator HTML (Wariant D + NAND)](panele/zad1_d/interactive.html) • [Instrukcja podłączenia](panele/zad1_d/wiring_guide.md)

---

## Zadanie 2: Liczba 2-bitowa nieparzysta (1. bit bardziej znaczący — MSB)

> *Zaprojektuj układ synchroniczny wykrywający, że liczba binarna, tworzona przez 2-bitowe słowo podawane na szeregowe wejście X, jest liczbą nieparzystą. Pierwszy bit słowa jest bardziej znaczący. Wykrycie powinno być sygnalizowane poprzez ustawienie wyjścia na czas nie dłuższy niż jeden takt zegara.*

### 1. Analiza i minimalizacja do 2 stanów (Mealy):
Liczba binarna $(b_1 b_0)_2$ jest nieparzysta dokładnie wtedy, gdy jej **najmłodszy bit $b_0 = 1$**. Ponieważ jako pierwszy podawany jest bit starszy ($b_1$), w takcie 1. bitu wystarczy przejść ze stanu $S_0(0)$ do $S_1(1)$, ignorując wartość $b_1$. Dopiero w stanie $S_1$ (takt 2. bitu $b_0$) ustawiamy $Y = 1$, jeśli $X = 1$.

### 2. Tablica przejść, wzbudzeń i wyjść:
| Stan $Q_1$ | Wejście $X$ | Stan następny $Q_1^+$ | $D_1$ | $J_1 K_1$ | Wyjście $Y$ |
|:---:|:---:|:---:|:---:|:---:|:---:|
| $0$ ($S_0$: 1. bit MSB) | $0$ | $1$ | **1** | $1\ d$ | **0** |
| $0$ ($S_0$: 1. bit MSB) | $1$ | $1$ | **1** | $1\ d$ | **0** |
| $1$ ($S_1$: 2. bit LSB) | $0$ | $0$ | **0** | $d\ 1$ | **0** |
| $1$ ($S_1$: 2. bit LSB) | $1$ | $0$ | **0** | $d\ 1$ | **1** |

### 3. Siatki Karnaugha i równania (1 przerzutnik + 1 bramka AND2!):
$$D_1 = \overline{Q_1}, \qquad J_1 = 1, \quad K_1 = 1$$
$$Y = Q_1 \cdot X$$

### 4. Graf stanów i przebiegi czasowe:
![Graf stanów i przebiegi Zadanie 2](schematy/zad2.svg)

### 5. Realizacja na panelach (`tuc_panel_studio`):
* **Wariant 1 — Automat Mealy'ego (Panele `35` + `38 #1` + `36W #1`, $D_1=\overline{Q_1}, Y=Q_1\cdot X$):**
  * ![Panele Zadanie 2](panele/zad2/board.png)
  * [Symulator HTML](panele/zad2/interactive.html) • [Instrukcja podłączenia](panele/zad2/wiring_guide.md)
* **Wariant 2 — Przerzutniki typu D + bramki `NAND2+NOT` w modelu Moore'a (Panele `35` + `38 #1` + `36B #1`):**
  * 3-stanowy automat Moore'a wolny od szpilek przy zmianie $X$ między taktami zegara:
    $$D_1 = \overline{Q_1}, \qquad D_2 = \overline{\overline{Q_1 \cdot X}} = Q_1 \cdot X, \qquad Y = Q_2$$
  * ![Panele Zadanie 2 Wariant D+bramki](panele/zad2_d/board.png)
  * [Symulator HTML (Wariant D + bramki)](panele/zad2_d/interactive.html) • [Instrukcja podłączenia](panele/zad2_d/wiring_guide.md)

---

## Zadanie 3: Liczba 2-bitowa nieparzysta (1. bit mniej znaczący — LSB)

> *Zaprojektuj układ synchroniczny wykrywający, że liczba binarna, tworzona przez 2-bitowe słowo podawane na szeregowe wejście X, jest liczbą nieparzystą. Pierwszy bit słowa jest mniej znaczący. Wykrycie powinno być sygnalizowane poprzez ustawienie wyjścia na czas nie dłuższy niż jeden takt zegara.*

### 1. Analiza i wybór modelu Moore'a:
Jako pierwszy podawany jest bit **najmniej znaczący $b_0$**. Już po 1. takcie wiadomo, czy liczba jest nieparzysta ($b_0 = 1$), ale trzeba to wyjście wystawić w kolejnym takcie (podczas odbierania 2. bitu $b_1$) niezależnie od bieżącego $X$:
* **$S_0$ ($Q_1 Q_2 = 00$, $Y=0$):** Oczekiwanie na 1. bit LSB.
* **$S_1$ ($Q_1 Q_2 = 10$, $Y=0$):** Odebrano LSB $= 0$ (liczba parzysta). Po 2. bicie powrót do $Q_1=0$.
* **$S_2$ ($Q_1 Q_2 = 11$, $Y=1$):** Odebrano LSB $= 1$ (liczba **nieparzysta**!). Wyjście $Y=1$ trwa dokładnie przez cały 1 takt podczas podawania 2. bitu. Po 2. bicie powrót do $Q_1=0$ ($Y$ gaśnie).

### 2. Tablica przejść i wzbudzeń D / JK:
| Stan obecny $Q_1 Q_2$ | $X$ | Stan następny $Q_1^+ Q_2^+$ | $D_1 D_2$ | $J_1 K_1$ | $J_2 K_2$ | Wyjście $Y$ |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| $00$ (1. bit LSB) | $0$ | $10$ | $1\ 0$ | $1\ d$ | $0\ d$ | **0** |
| $00$ (1. bit LSB) | $1$ | $11$ | $1\ 1$ | $1\ d$ | $1\ d$ | **0** |
| $01$ (=1. bit LSB) | $0$ | $10$ | $1\ 0$ | $1\ d$ | $d\ 1$ | **0** |
| $01$ (=1. bit LSB) | $1$ | $11$ | $1\ 1$ | $1\ d$ | $d\ 0$ | **0** |
| $10$ (2. bit, parzysta) | $0$ | $00$ | $0\ 0$ | $d\ 1$ | $0\ d$ | **0** |
| $10$ (2. bit, parzysta) | $1$ | $01$ | $0\ 1$ | $d\ 1$ | $1\ d$ | **0** |
| $11$ (2. bit, nieparz.) | $0$ | $00$ | $0\ 0$ | $d\ 1$ | $d\ 1$ | **1** |
| $11$ (2. bit, nieparz.) | $1$ | $01$ | $0\ 1$ | $d\ 1$ | $d\ 0$ | **1** |

### 3. Równania logiczne:
* **Dla przerzutników D:** $D_1 = \overline{Q_1}$, $D_2 = X$
* **Dla przerzutników JK:** $J_1 = 1,\ K_1 = 1$, $J_2 = X,\ K_2 = \overline{X}$
* **Wyjście Moore'a:** $Y = Q_1 \cdot Q_2$

### 4. Graf stanów i przebiegi czasowe:
![Graf stanów i przebiegi Zadanie 3](schematy/zad3.svg)

### 5. Realizacja na panelach (`tuc_panel_studio`):
* **Wariant 1 — Ze stanem `01` jako don't care (Panele `35` + `38 #1` + `36W #1`, $D_2=X, Y=Q_1\cdot Q_2$):**
  * ![Panele Zadanie 3](panele/zad3/board.png)
  * [Symulator HTML](panele/zad3/interactive.html) • [Instrukcja podłączenia](panele/zad3/wiring_guide.md)
* **Wariant 2 — Przerzutniki typu D + bramki `NAND2+NOT` bez stanu `01` (Panele `35` + `38 #1` + `36B #1`):**
  * Pełny automat Moore'a wracający po każdym 2. bicie bezpośrednio do `00` (wyjście wprost z `FF2.Q`):
    $$D_1 = \overline{Q_1}, \qquad D_2 = \overline{Q_1} \cdot X, \qquad Y = Q_2$$
  * ![Panele Zadanie 3 Wariant D+bramki](panele/zad3_d/board.png)
  * [Symulator HTML (Wariant D + bramki)](panele/zad3_d/interactive.html) • [Instrukcja podłączenia](panele/zad3_d/wiring_guide.md)

---

## Wspólna część zadań 4, 5 i 6: Licznik synchroniczny modulo-4

W zadaniach 4–6 najwygodniej (i z minimalną liczbą bramek!) użyć **jednego wspólnego licznika synchronicznego modulo-4** z wejściem programującym $P$ na dekoderze wyjść (`00 → 01 → 10 → 11 → 00`):

| Stan obecny $Q_1 Q_0$ | Stan następny $Q_1^+ Q_0^+$ | $D_1 D_0$ | $J_1 K_1$ | $J_0 K_0$ | $Y_{\text{Zad.4}}$ ($P=0 / 1$) | $Y_{\text{Zad.5}}$ ($P=0 / 1$) | $Y_{\text{Zad.6}}$ ($P=0 / 1$) |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| $00$ | $01$ | $0\ 1$ | $0\ d$ | $1\ d$ | **0 / 0** | **0 / 0** | **0 / 0** |
| $01$ | $10$ | $1\ 0$ | $1\ d$ | $d\ 1$ | **1 / 0** | **1 / 0** | **1 / 1** |
| $10$ | $11$ | $1\ 1$ | $d\ 0$ | $1\ d$ | **0 / 1** | **0 / 0** | **0 / 1** |
| $11$ | $00$ | $0\ 0$ | $d\ 1$ | $d\ 1$ | **1 / 1** | **1 / 1** | **1 / 1** |

* **Wzbudzenia licznika JK-MS (Panel 37 — 0 bramek!):**  
  $$J_0 = 1,\quad K_0 = 1, \qquad J_1 = Q_0,\quad K_1 = Q_0$$
* **Wzbudzenia licznika na przerzutnikach D:**  
  $$D_0 = \overline{Q_0}, \qquad D_1 = Q_1 \oplus Q_0$$

---

## Zadanie 4: Programowany dzielnik częstotliwości o wypełnieniu ½

> *Zaprojektuj synchroniczny programowany dzielnik częstotliwości o wypełnieniu sygnału ½. Dla wartości sygnału programującego 0 powinno następować dzielenie przez 2, a dla wartości 1 dzielenie przez 4.*

### 1. Siatka Karnaugha i funkcja wyjścia $Y(P, Q_1, Q_0)$:
* Gdy $P = 0$: dzielenie przez 2 o wypełnieniu $\frac{1}{2}$ (`0, 1, 0, 1`), czyli $Y = Q_0$.
* Gdy $P = 1$: dzielenie przez 4 o wypełnieniu $\frac{2}{4} = \frac{1}{2}$ (`0, 0, 1, 1`), czyli $Y = Q_1$.

| $P \backslash Q_1 Q_0$ | 00 | 01 | 11 | 10 |
|:---:|:---:|:---:|:---:|:---:|
| **0 ($\div 2$)** | 0 | **1** | **1** | 0 |
| **1 ($\div 4$)** | 0 | 0 | **1** | **1** |

$$Y = \overline{P} \cdot Q_0 + P \cdot Q_1$$

### 2. Graf stanów i przebiegi czasowe:
![Graf stanów i przebiegi Zadanie 4](schematy/zad4.svg)

### 3. Realizacja na panelach (`tuc_panel_studio`):
* **Wariant 1 — Licznik mod-4 na JK-MS (Panele `35` + `37 #1` + `36W #1`):**
  * ![Panele Zadanie 4](panele/zad4/board.png)
  * [Symulator HTML](panele/zad4/interactive.html) • [Instrukcja podłączenia](panele/zad4/wiring_guide.md)
* **Wariant 2 — Przerzutniki typu D + bramki (Panele `35` + `38 #1` + `36W #1`):**
  * Licznik synchroniczny mod-4 na przerzutnikach `D`: $D_0 = \overline{Q_0}$, $D_1 = Q_1 \oplus Q_0$ (`XOR2`), wyjście $Y = \overline{P}\cdot Q_0 + P\cdot Q_1$.
  * ![Panele Zadanie 4 Wariant D+bramki](panele/zad4_d/board.png)
  * [Symulator HTML (Wariant D + bramki)](panele/zad4_d/interactive.html) • [Instrukcja podłączenia](panele/zad4_d/wiring_guide.md)

---

## Zadanie 5: Programowany dzielnik o najmniejszym możliwym wypełnieniu

> *Zaprojektuj synchroniczny programowany dzielnik częstotliwości o najmniejszym możliwym wypełnieniu sygnału. Dla wartości sygnału programującego 0 powinno następować dzielenie przez 2, a dla wartości 1 dzielenie przez 4.*

### 1. Siatka Karnaugha i funkcja wyjścia $Y(P, Q_1, Q_0)$:
Najmniejsze niezerowe wypełnienie przy okresie $N$ to $\frac{1}{N}$ (jeden impuls wysoki na cały cykl):
* $P = 0$ ($\div 2$): wypełnienie $\frac{1}{2}$ (`0, 1, 0, 1`).
* $P = 1$ ($\div 4$): wypełnienie $\frac{1}{4}$ (`0, 0, 0, 1` — wyjście wysokie wyłącznie w stanie $11$).

| $P \backslash Q_1 Q_0$ | 00 | 01 | 11 | 10 |
|:---:|:---:|:---:|:---:|:---:|
| **0 ($\div 2$)** | 0 | **1** | **1** | 0 |
| **1 ($\div 4$)** | 0 | 0 | **1** | 0 |

$$Y = \overline{P} \cdot Q_0 + P \cdot Q_1 \cdot Q_0 = Q_0 \cdot (\overline{P} + Q_1)$$

### 2. Graf stanów i przebiegi czasowe:
![Graf stanów i przebiegi Zadanie 5](schematy/zad5.svg)

### 3. Realizacja na panelach (`tuc_panel_studio`):
* **Wariant 1 — Licznik mod-4 na JK-MS (Panele `35` + `37 #1` + `36W #1`):**
  * ![Panele Zadanie 5](panele/zad5/board.png)
  * [Symulator HTML](panele/zad5/interactive.html) • [Instrukcja podłączenia](panele/zad5/wiring_guide.md)
* **Wariant 2 — Przerzutniki typu D + bramki (Panele `35` + `38 #1` + `36W #1`):**
  * Licznik mod-4 na `D` ($D_0 = \overline{Q_0}$, $D_1 = Q_1 \oplus Q_0$) + bramki $Y = Q_0 \cdot (\overline{P} + Q_1)$.
  * ![Panele Zadanie 5 Wariant D+bramki](panele/zad5_d/board.png)
  * [Symulator HTML (Wariant D + bramki)](panele/zad5_d/interactive.html) • [Instrukcja podłączenia](panele/zad5_d/wiring_guide.md)

---

## Zadanie 6: Programowany dzielnik o największym możliwym wypełnieniu

> *Zaprojektuj synchroniczny programowany dzielnik częstotliwości o największym możliwym wypełnieniu sygnału. Dla wartości sygnału programującego 0 powinno następować dzielenie przez 2, a dla wartości 1 dzielenie przez 4.*

### 1. Siatka Karnaugha i funkcja wyjścia $Y(P, Q_1, Q_0)$:
Największe wypełnienie (nie będące stałą jedynką) przy okresie $N$ to $\frac{N-1}{N}$:
* $P = 0$ ($\div 2$): wypełnienie $\frac{1}{2}$ (`0, 1, 0, 1`).
* $P = 1$ ($\div 4$): wypełnienie $\frac{3}{4}$ (`0, 1, 1, 1` — tylko stan $00$ ma wyjście niskie).

| $P \backslash Q_1 Q_0$ | 00 | 01 | 11 | 10 |
|:---:|:---:|:---:|:---:|:---:|
| **0 ($\div 2$)** | 0 | **1** | **1** | 0 |
| **1 ($\div 4$)** | 0 | **1** | **1** | **1** |

$$Y = Q_0 + P \cdot Q_1$$

### 2. Graf stanów i przebiegi czasowe:
![Graf stanów i przebiegi Zadanie 6](schematy/zad6.svg)

### 3. Realizacja na panelach (`tuc_panel_studio`):
* **Wariant 1 — Licznik mod-4 na JK-MS (Panele `35` + `37 #1` + `36W #1`):**
  * ![Panele Zadanie 6](panele/zad6/board.png)
  * [Symulator HTML](panele/zad6/interactive.html) • [Instrukcja podłączenia](panele/zad6/wiring_guide.md)
* **Wariant 2 — Przerzutniki typu D + bramki (Panele `35` + `38 #1` + `36W #1`):**
  * Licznik mod-4 na `D` ($D_0 = \overline{Q_0}$, $D_1 = Q_1 \oplus Q_0$) + bramki $Y = Q_0 + P \cdot Q_1$.
  * ![Panele Zadanie 6 Wariant D+bramki](panele/zad6_d/board.png)
  * [Symulator HTML (Wariant D + bramki)](panele/zad6_d/interactive.html) • [Instrukcja podłączenia](panele/zad6_d/wiring_guide.md)

---

## Zadanie 7: Mnożenie przez 2 dla N-bitowej liczby podawanej szeregowo od LSB

> *Zaprojektuj układ synchroniczny realizujący operację mnożenia przez 2 dla N-bitowej liczby binarnej, podawanej na szeregowe wejście X od bitu najmniej znaczącego.*

### 1. Idea (przesunięcie bitowe o 1 pozycję w lewo):
Mnożenie dowolnej $N$-bitowej liczby binarnej przez $2$ polega na dopisaniu zera jako najmłodszego bitu LSB i przesunięciu wszystkich dotychczasowych bitów o 1 pozycję wyżej:
$$2 \cdot (b_{N-1}\dots b_1 b_0)_2 = (b_{N-1}\dots b_1 b_0\, 0)_2$$
Ponieważ bity podajemy **od najmniej znaczącego ($b_0$)**, układ ma w 1. takcie wystawić $0$ (zapamiętane przed startem liczby przez zerowanie $\overline{R}=0$), a w każdym następnym takcie wystawić bit poprzedni — czyli jest to **1-bitowy rejestr przesuwający (linia opóźniająca o 1 takt)**!

### 2. Tablica przejść, wzbudzeń i wyjść:
| Stan obecny $Q$ | Wejście $X$ | Stan następny $Q^+$ | $D$ | $J\ K$ | Wyjście $Y$ |
|:---:|:---:|:---:|:---:|:---:|:---:|
| $0$ ($S_0$) | $0$ | $0$ | **0** | $0\ d$ | **0** |
| $0$ ($S_0$) | $1$ | $1$ | **1** | $1\ d$ | **0** |
| $1$ ($S_1$) | $0$ | $0$ | **0** | $d\ 1$ | **1** |
| $1$ ($S_1$) | $1$ | $1$ | **1** | $d\ 0$ | **1** |

* **Przerzutnik D (0 bramek!):** $D = X,\quad Y = Q$
* **Przerzutnik JK:** $J = X,\quad K = \overline{X},\quad Y = Q$

### 3. Graf stanów i przebiegi czasowe:
![Graf stanów i przebiegi Zadanie 7](schematy/zad7.svg)

### 4. Realizacja na panelach (`tuc_panel_studio`):
* **Wariant 1 — Minimalny bez bramek (Panele `35` + `38 #1`, $D=X, Y=Q$, zerowanie przez $\overline{R}$):**
  * ![Panele Zadanie 7](panele/zad7/board.png)
  * [Symulator HTML](panele/zad7/interactive.html) • [Instrukcja podłączenia](panele/zad7/wiring_guide.md)
* **Wariant 2 — Przerzutnik D + bramka synchronicznego startu LSB (Panele `35` + `38 #1` + `36B #1`):**
  * Przerzutnik `D` pamięta poprzedni bit ($D = X$), a bramka wyjściowa na Panelu `36B` (`NAND2 + NOT`) realizuje funkcję $Y = \overline{\text{START}} \cdot Q$ — podanie $\text{START}=1$ podczas 1. bitu nowej liczby wstawia `0` na LSB bez potrzeby resetu asynchronicznego!
  * ![Panele Zadanie 7 Wariant D+bramki](panele/zad7_d/board.png)
  * [Symulator HTML (Wariant D + bramki)](panele/zad7_d/interactive.html) • [Instrukcja podłączenia](panele/zad7_d/wiring_guide.md)

---

## 8. Ściągawka laboratoryjna (Panele 35, 36W, 37, 38)

1. **Zasilanie:** Połącz `+5V` i `0V` z Panelu 35 do badanych paneli przed rozpoczęciem testów.
2. **Zbocza zegara (ważne!):**
   * Panel **38 (Przerzutniki D)** wyzwala się **zboczem narastającym** $C: 0 \to 1$.
   * Panel **37 (Przerzutniki JK-MS)** ma symbol `○>` — stan wyjścia $Q$ zmienia się na **zboczu opadającym** $C: 1 \to 0$ (przy $C=1$ ładuje się tylko stopień Master).
3. **Asynchroniczne zerowanie przed testem:** Krótki impuls `0` na wejściu $\overline{R}$ (`Z3=0 → 1`) przed podaniem pierwszego słowa/liczby gwarantuje znany stan startowy `00`.
