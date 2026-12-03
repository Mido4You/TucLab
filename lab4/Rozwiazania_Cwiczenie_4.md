# TUC Lab 4 — Asynchroniczne automaty sekwencyjne
## Kompletne opracowanie teoretyczne, synteza układów, tablice Huffmana, siatki Karnaugha i schematy na bramkach

> **Przedmiot:** Teoria Układów Cyfrowych (TUC)  
> **Ćwiczenie 4:** Asynchroniczne automaty sekwencyjne  
> **Stanowisko laboratoryjne:**
> - **Panel 35:** Zadajniki stanów logicznych (zadajniki $1 \dots 8$, przyciski impulsowe monostabilne/bistabilne, zasilacz $+5\text{ V}$, masa $0\text{ V}$)
> - **Panel 36:** Bramki logiczne (NAND, NOR, AND, OR, inwertery – pętle sprzężeń zwrotnych)
> - **Panel 37:** Przerzutniki JK-MS (wykorzystanie wejść asynchronicznych $\overline{S}, \overline{R}$)
> - **Panel 38:** Przerzutniki D (wykorzystanie wejść asynchronicznych $\overline{S}, \overline{R}$)

---

## Polecenia z instrukcji laboratoryjnej (dosłowne źródło)

> **Elementy dostępne do realizacji układu:**  
> a) przyciski (zadajniki) dla wejść,  
> b) bramki logiczne,  
> c) okablowanie,  
> d) diody sygnalizujące znajdują się zarówno przy przyciskach jak i przy wyjściach elementów logicznych, nie stosuje się więc dodatkowych zestawów dla pokazania stanu wyjść z układu,  
> e) przerzutniki synchroniczne typu D lub JK, których asynchroniczne wejścia ustawiające i zerujące umożliwiają wykorzystanie ich jako układów asynchronicznych.  
>
> **Zadania do realizacji podczas ćwiczenia:**  
> 1. **Zadanie 1:** *Zaprojektuj układ sterujący pracą zbiornika wieży ciśnień. Pompy P1 oraz P2 powinny załączać się na przemian (w danej chwili pracować może tylko jedna z nich), gdy poziom wody w zbiorniku spadnie poniżej poziomu czujnika x2 (czyli kiedy x2 = 0). Aktualnie pracująca pompa powinna się wyłączyć gdy poziom wody przekroczy czujnik x1 (kiedy x1 = 1). Należy założyć, że gdy pompy są włączone poziom wody wzrasta, a gdy żadna z pomp nie pracuje, poziom wody opada.*  
> 2. **Zadanie 2:** *Zaprojektuj układ sterujący pracą dwóch pomp. Pompy P1 oraz P2 powinny załączać się na przemian (w danej chwili pracować może tylko jedna z nich), gdy poziom wody w zbiorniku wzrośnie powyżej poziomu czujnika x1 (czyli kiedy x1 = 1). Aktualnie pracująca pompa powinna się wyłączyć gdy poziom wody spadnie poniżej czujnika x2 (kiedy x2 = 0). Należy założyć, że gdy pompy są włączone poziom wody spada, a gdy żadna z pomp nie pracuje, poziom wody wzrasta.*  
> 3. **Zadanie 3:** *Zaprojektuj układ sterujący działaniem silnika. Układ elektroniczny umożliwia ruch silnika w prawo (P=1), w lewo (L=1), oraz hamowanie (H=1). Działanie silnika zależy od stanu niestabilizowanych przycisków wejściowych (podających tylko impuls), odpowiednio xP, xL, oraz xH. Algorytm sterowania jest następujący:  
> - naciśnięcie przycisku xP (xL) przy zatrzymanym silniku (H=1) powinno spowodować uruchomienie silnika w prawo PLH=100 (odpowiednio ruch w lewo PLH=010),  
> - naciśnięcie przycisku innego niż xH podczas trwającego ruchu silnika nie powoduje żadnych zmian w pracy, jest ignorowane,  
> - naciśnięcie przycisku xH podczas ruchu silnika powinno spowodować jego zatrzymanie, a jeżeli silnik jest zatrzymany, nie zmienia to jego stanu.*  
> 4. **Zadanie 4:** *Zbiornik mieszalnika farb wyposażony jest w trzy czujniki poziomu, odpowiednio x1, x2, oraz x3. Czujnik x1 umieszczony jest najwyżej, x2 pośrodku, a x3 najniżej. Czujniki działają binarnie – jeżeli mieszanka w zbiorniku znajduje się poniżej danego czujnika, to pokazuje on 0, jeżeli mieszanka jest powyżej czujnika, to przekazywana przez niego wartość logiczna to 1. Farba uzyskiwana jest poprzez zmieszanie dwóch składników, dostarczanych przez zawory Z1 oraz Z2. Mieszanie dokonywane jest za pomocą mieszadła M. Zbiornik opróżniany jest za pomocą odpływu O.  
> Zaprojektować układ sterowania pracą zaworami doprowadzającymi składniki do mieszania farb, mieszadłem, oraz odpływem zgodnie z następującymi założeniami:  
> - gdy zbiornik jest pusty (poziom mieszanki poniżej dolnego czujnika) następuje załączenie zaworu Z1 co prowadzi do otwarcia dopływu dla pierwszego składnika,  
> - gdy poziom mieszanki osiągnie poziom środkowego czujnika, należy zamknąć zawór Z1, uruchomić mieszadło M, oraz otworzyć zawór Z2 dla drugiego składnika mieszanki,  
> - gdy mieszanka osiągnie poziom górnego czujnika, należy zamknąć zawór Z2, zatrzymać mieszadło, oraz uruchomić odpływ O,  
> - gdy poziom mieszanki w zbiorniku spadnie poniżej dolnego czujnika należy zakończyć opróżnianie mieszalnika. Następnie cykl pracy powinien się powtórzyć.*  
> 5. **Zadanie 5:** *Zbiornik wieży ciśnień jest wyposażony w dwa czujniki poziomu, x1 oraz x2, przy czym x1 umieszczony jest wyżej a x2 niżej. Czujniki działają binarnie – jeżeli woda w zbiorniku znajduje się poniżej danego czujnika, to pokazuje on 0, jeżeli woda jest powyżej czujnika, to przekazywana przez niego wartość logiczna to 1. Zbiornik napełniany jest przy pomocy dwóch pomp, P1 oraz P2. Odpływ ze zbiornika jest stały, nie podlega sterowaniu, jego wydajność jest mniejsza niż pomp (jeżeli którakolwiek z pomp pracuje, to poziom wody w zbiorniku wzrasta).  
> Zaprojektować układ sterowania pracą pomp zgodnie z następującymi założeniami:  
> - załączenie danej pompy może nastąpić tylko wtedy gdy poziom wody w zbiorniku znajduje się poniżej dolnego czujnika (zbiornik jest pusty),  
> - aktualnie pracująca pompa powinna się wyłączyć w przypadku gdy poziom wody w zbiorniku przekroczy poziom górnego czujnika (zbiornik został napełniony),  
> - gdy podczas napełniania poziom wody przekroczy poziom dolnego czujnika, aktualnie pracująca pompa powinna się wyłączyć, i jednocześnie powinna się załączyć druga pompa. Podczas następnej fazy napełniania kolejność załączania pomp powinna zostać odwrócona.*  
> 6. **Zadanie 6:** *System wentylacji wyposażony jest w dwa wentylatory, załączane i wyłączane dwoma przyciskami niestabilizowanymi, x1 oraz x2. x1 odpowiada za załączenie wentylacji na odpowiednim stopniu, za x2 wyłączenie.  
> Zaprojektować układ sterowania wentylacją zgodnie z następującymi założeniami:  
> - jednokrotne naciśnięcie przycisku x1 powoduje załączenie pierwszego wentylatora (pierwszy stopnień),  
> - drugie naciśnięcie przycisku x1 powoduje załączenie drugiego wentylatora (drugi stopień),  
> - po osiągnięciu drugiego stopnia działania wentylacji, kolejne naciśnięcia przycisku x1 są ignorowane,  
> - jeżeli żaden wentylator nie pracuje, naciśnięcie przycisku x2 nie powoduje żadnych zmian w pracy układu,  
> - jeżeli wentylacja została włączona, naciśnięcie przycisku x2 powoduje jej wyłączenie, niezależnie od tego czy pracowała na pierwszym czy drugim stopniu.*

---

## Spis treści
1. [Wprowadzenie teoretyczne: Automaty asynchroniczne i metodyka projektowania](#1-wprowadzenie-teoretyczne)
2. [Zadanie 1: Układ sterowania wieżą ciśnień (pompy P1 i P2 na przemian)](#zadanie-1-układ-sterowania-wieżą-ciśnień)
3. [Zadanie 2: Układ pomp odwadniających (przepompownia P1 i P2)](#zadanie-2-układ-pomp-odwadniających)
4. [Zadanie 3: Układ sterowania działaniem silnika (prawo, lewo, hamulec)](#zadanie-3-układ-sterowania-działaniem-silnika)
5. [Zadanie 4: Zbiornik mieszalnika farb (Z1, Z2, M, O)](#zadanie-4-zbiornik-mieszalnika-farb)
6. [Zadanie 5: Wieża ciśnień z przełączaniem pomp w połowie napełniania](#zadanie-5-wieża-ciśnień-z-przełączaniem-pomp)
7. [Zadanie 6: Układ sterowania wentylacją dwustopniową](#zadanie-6-układ-sterowania-wentylacją-dwustopniową)
8. [Ściągawka laboratoryjna: Podłączenie stanowiska i eliminacja hazardu](#8-ściągawka-laboratoryjna)

---

## 1. Wprowadzenie teoretyczne

### Różnica między automatem synchronicznym a asynchronicznym:
* **Automat synchroniczny:** Zmiany stanów wewnętrznych zachodzą wyłącznie pod wpływem zbocza wspólnego sygnału zegarowego ($CLK$).
* **Automat asynchroniczny:** Brak sygnału zegarowego. Automat reaguje bezpośrednio na zmiany poziomów logicznych sygnałów wejściowych ($x_k$). Stan pamiętany jest za pomocą pętli sprzężeń zwrotnych ($Y_i \to y_i$) w układach kombinacyjnych lub asynchronicznych przerzutników RS.

### Kluczowe zjawiska w automatach asynchronicznych:
1. **Stany stabilne i niestabilne:**
   * Stan jest **stabilny**, gdy stan następny jest równy stanowi obecnemu: $Y(y, x) = y$. W tablicy Huffmana oznaczamy go nawiasem `(y)`.
   * Stan jest **niestabilny**, gdy $Y(y, x) \neq y$. Automat samoczynnie dąży do osiągnięcia stanu stabilnego.
2. **Wyścigi (hazard dynamiczny stanów):**
   * Zjawisko jednoczesnej zmiany dwóch lub więcej zmiennych stanu (np. $00 \to 11$). Ze względu na różne czasy propagacji bramek automat może przejść przez stan pośredni ($01$ lub $10$) i wpaść w fałszywy stan stabilny (**wyścig krytyczny**).
   * **Zasada eliminacji wyścigów:** Stosujemy kodowanie stanów w **kodzie Graya**, w którym każde dopuszczalne przejście zmienia wyłącznie **jeden bit stanu**.
3. **Hazard statyczny w pętli sprzężenia zwrotnego:**
   * Zanik jedynki logicznej ($1 \to 0 \to 1$) na wyjściu funkcji podczas przełączania wejścia. W układzie asynchronicznym powoduje to skasowanie pamięci automatu!
   * **Zasada eliminacji hazardu:** Do minimalnej postaci funkcji DNF dopisujemy **sklejenia redundantne** (consensus terms) łączące sąsiadujące grupy w siatce Karnaugha.

---

## Zadanie 1: Układ sterowania wieżą ciśnień

> [!NOTE]
> **Polecenie ze źródła:**  
> *1. Zaprojektuj układ sterujący pracą zbiornika wieży ciśnień. Pompy P1 oraz P2 powinny załączać się na przemian (w danej chwili pracować może tylko jedna z nich), gdy poziom wody w zbiorniku spadnie poniżej poziomu czujnika x2 (czyli kiedy x2 = 0). Aktualnie pracująca pompa powinna się wyłączyć gdy poziom wody przekroczy czujnik x1 (kiedy x1 = 1). Należy założyć, że gdy pompy są włączone poziom wody wzrasta, a gdy żadna z pomp nie pracuje, poziom wody opada.*

### 1. Analiza sygnałów i stanów czujników:
* **Wejścia:**
  * $x_1$ – czujnik górny ($1$ gdy woda $\ge$ poziom górny, $0$ poniżej),
  * $x_2$ – czujnik dolny ($1$ gdy woda $\ge$ poziom dolny, $0$ poniżej).
  * **Kombinacje czujników:**
    * $x_1 x_2 = 00$ – zbiornik pusty (poniżej $x_2$),
    * $x_1 x_2 = 01$ – zbiornik w stanie pośrednim (pomiędzy $x_2$ a $x_1$),
    * $x_1 x_2 = 11$ – zbiornik pełny (powyżej $x_1$),
    * $x_1 x_2 = 10$ – **stan fizycznie niemożliwy** (woda nie wisi w powietrzu nad dolnym czujnikiem). Stan ten w siatkach traktujemy jako nieokreślony (*don't care* $- / d$).
* **Wyjścia:**
  * $P_1$ – sterowanie pompą 1 ($1$ = załączona, $0$ = wyłączona),
  * $P_2$ – sterowanie pompą 2 ($1$ = załączona, $0$ = wyłączona).

### 2. Wyznaczenie stanów stabilnych (kod Graya):
* **Stan A ($y_1 y_2 = 00$):** Napełnianie pompą $P_1$ ($P_1=1, P_2=0$). Poziom wody rośnie: $00 \to 01$.
* **Stan B ($y_1 y_2 = 01$):** Opadanie wody po pracy $P_1$ ($P_1=0, P_2=0$). Poziom wody opada: $11 \to 01 \to 00$.
* **Stan C ($y_1 y_2 = 11$):** Napełnianie pompą $P_2$ ($P_1=0, P_2=1$). Poziom wody rośnie: $00 \to 01$.
* **Stan D ($y_1 y_2 = 10$):** Opadanie wody po pracy $P_2$ ($P_1=0, P_2=0$). Poziom wody opada: $11 \to 01 \to 00$.

Cykl przejść: $A(00) \xrightarrow{x_1=1} B(01) \xrightarrow{x_2=0} C(11) \xrightarrow{x_1=1} D(10) \xrightarrow{x_2=0} A(00)$.

### 3. Schemat ideowy na bramkach, graf stanów i przebiegi czasowe:
![Schemat i wykres czasowy Zadanie 1](schematy/zad1_wieza_cisnien.svg)

### 4. Tablica przejść Huffmana:
| Stan $y_1 y_2$ | $x_1 x_2 = 00$ (Pusty) | $x_1 x_2 = 01$ (Środek) | $x_1 x_2 = 11$ (Pełny) | $x_1 x_2 = 10$ (d) | Wyjścia $P_1 P_2$ |
|:---:|:---:|:---:|:---:|:---:|:---:|
| **A (00)** | **(00)** | **(00)** | 01 | d | **1 0** |
| **B (01)** | 11 | **(01)** | **(01)** | d | **0 0** |
| **C (11)** | **(11)** | **(11)** | 10 | d | **0 1** |
| **D (10)** | 00 | **(10)** | **(10)** | d | **0 0** |

### 5. Siatki Karnaugha i wyprowadzenie funkcji:

#### Siatka dla zmiennej stanu $Y_1(y_1, y_2, x_1, x_2)$:
| $y_1 y_2 \ \backslash \ x_1 x_2$ | 00 | 01 | 11 | 10 (d) |
|:---:|:---:|:---:|:---:|:---:|
| **00** | 0 | 0 | 0 | d |
| **01** | **1** | 0 | 0 | d |
| **11** | **1** | **1** | **1** | d |
| **10** | 0 | **1** | **1** | d |

* Grupa 1: $\overline{x_2} \cdot y_2$ (komórki [01,00] oraz [11,00])
* Grupa 2: $y_1 \cdot x_2$ (komórki [11,01], [11,11], [10,01], [10,11])
* **Sklejenie redundantne (antystatyczne):** $y_1 \cdot y_2$ (komórki całego wiersza 11). Chroni układ przed zgaśnięciem jedynki podczas zmiany czujnika dolnego $x_2$ w stanie napełniania C.

$$Y_1 = \overline{x_2} \cdot y_2 + y_1 \cdot x_2 + \mathbf{y_1 \cdot y_2}$$

#### Siatka dla zmiennej stanu $Y_2(y_1, y_2, x_1, x_2)$:
| $y_1 y_2 \ \backslash \ x_1 x_2$ | 00 | 01 | 11 | 10 (d) |
|:---:|:---:|:---:|:---:|:---:|
| **00** | 0 | 0 | **1** | d |
| **01** | **1** | **1** | **1** | d |
| **11** | **1** | **1** | 0 | d |
| **10** | 0 | 0 | 0 | d |

* Grupa 1: $\overline{y_1} \cdot x_1$ (komórki [00,11] oraz [01,11])
* Grupa 2: $y_2 \cdot \overline{x_1}$ (komórki [01,00], [01,01], [11,00], [11,01])
* **Sklejenie redundantne (antystatyczne):** $\overline{y_1} \cdot y_2$ (komórki całego wiersza 01). Chroni układ przed hazardem przy zmianie czujnika górnego $x_1$ w stanie opadania B.

$$Y_2 = \overline{y_1} \cdot x_1 + y_2 \cdot \overline{x_1} + \mathbf{\overline{y_1} \cdot y_2}$$

#### Funkcje sterujące pompami (wyjścia):
$$P_1 = \overline{y_1} \cdot \overline{y_2} = \overline{y_1 + y_2} \quad (\text{realizowana jedną bramką NOR na Panelu 36})$$
$$P_2 = y_1 \cdot y_2 \quad (\text{realizowana jedną bramką AND na Panelu 36})$$

### 6. Realizacja sprzętowa na bramkach:
1. Blok pamięci asynchronicznej budujemy z 6 bramek AND 2-wejściowych i 2 bramek OR 3-wejściowych (lub równoważnych bramek NAND).
2. Wyjścia bramek OR ($Y_1, Y_2$) łączymy przewodami bananowymi z wejściami bramek AND ($y_1, y_2$) tworząc pętle sprzężeń zwrotnych.
3. Wyjście $P_1$ podłączamy do bramki NOR z wejściami $y_1, y_2$. Wyjście $P_2$ podłączamy do bramki AND z wejściami $y_1, y_2$.

---

## Zadanie 2: Układ pomp odwadniających

> [!NOTE]
> **Polecenie ze źródła:**  
> *2. Zaprojektuj układ sterujący pracą dwóch pomp. Pompy P1 oraz P2 powinny załączać się na przemian (w danej chwili pracować może tylko jedna z nich), gdy poziom wody w zbiorniku wzrośnie powyżej poziomu czujnika x1 (czyli kiedy x1 = 1). Aktualnie pracująca pompa powinna się wyłączyć gdy poziom wody spadnie poniżej czujnika x2 (kiedy x2 = 0). Należy założyć, że gdy pompy są włączone poziom wody spada, a gdy żadna z pomp nie pracuje, poziom wody wzrasta.*

### 1. Analiza i symetria dwoista względem Zadania 1:
Zadanie 2 jest **dwoistym (lustrzanym) odpowiednikiem Zadania 1**:
* W Zadaniu 1 pompy **napełniały** wieżę (załączenie przy pustym $x_2=0$, wyłączenie przy pełnym $x_1=1$).
* W Zadaniu 2 pompy **odwadniają** zbiornik przepompowni (załączenie przy pełnym $x_1=1$, wyłączenie przy pustym $x_2=0$).
* Struktura automatu, graf przejść i kodowanie w kodzie Graya są identyczne! Przesunięciu ulega wyłącznie interpretacja faz i chwile załączenia wyjść pomp $P_1$ i $P_2$.

### 2. Wyznaczenie stanów stabilnych:
* **Stan A ($y_1 y_2 = 00$):** Poziom ścieków rośnie (pompy wyłączone: $P_1=0, P_2=0$). Zbiornik napełnia się od $00 \to 01 \to 11$.
* **Stan B ($y_1 y_2 = 01$):** Odwadnianie pompą $P_1$ ($P_1=1, P_2=0$). Poziom cieczy spada: $11 \to 01 \to 00$.
* **Stan C ($y_1 y_2 = 11$):** Poziom ścieków rośnie (pompy wyłączone: $P_1=0, P_2=0$). Zbiornik napełnia się od $00 \to 01 \to 11$.
* **Stan D ($y_1 y_2 = 10$):** Odwadnianie pompą $P_2$ ($P_1=0, P_2=1$). Poziom cieczy spada: $11 \to 01 \to 00$.

### 3. Schemat ideowy na bramkach, graf stanów i wykres czasowy:
![Schemat i wykres czasowy Zadanie 2](schematy/zad2_pompy_odwadniajace.svg)

### 4. Tablica przejść Huffmana:
| Stan $y_1 y_2$ | Faza pracy | $x_1 x_2 = 00$ | $x_1 x_2 = 01$ | $x_1 x_2 = 11$ | $x_1 x_2 = 10$ (d) | Wyjścia $P_1 P_2$ |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| **A (00)** | Woda wzrasta przed załączeniem P1 | **(00)** | **(00)** | 01 | d | **0 0** |
| **B (01)** | Odwadnianie pompą P1 (woda opada) | 11 | **(01)** | **(01)** | d | **1 0** |
| **C (11)** | Woda wzrasta przed załączeniem P2 | **(11)** | **(11)** | 10 | d | **0 0** |
| **D (10)** | Odwadnianie pompą P2 (woda opada) | 00 | **(10)** | **(10)** | d | **0 1** |

### 5. Siatki Karnaugha i równania logiczne:

#### Siatki dla zmiennych stanu $Y_1$ i $Y_2$:
Rozkład jedynek w siatkach Karnaugha dla $Y_1$ i $Y_2$ jest **identyczny jak w Zadaniu 1**, co daje te same równania wolne od hazardu:
$$Y_1 = \overline{x_2} \cdot y_2 + y_1 \cdot x_2 + \mathbf{y_1 \cdot y_2}$$
$$Y_2 = \overline{y_1} \cdot x_1 + y_2 \cdot \overline{x_1} + \mathbf{\overline{y_1} \cdot y_2}$$

#### Siatki Karnaugha dla pomp odwadniających:
* **Pompa $P_1$ (aktywna w stanie B: $y_1 y_2 = 01$):**
  $$P_1 = \overline{y_1} \cdot y_2$$
  *(realizowana za pomocą bramki AND z inwerterem na wejściu $y_1$)*.
* **Pompa $P_2$ (aktywna w stanie D: $y_1 y_2 = 10$):**
  $$P_2 = y_1 \cdot \overline{y_2}$$
  *(realizowana za pomocą bramki AND z inwerterem na wejściu $y_2$)*.

### 6. Realizacja sprzętowa na bramkach:
Układ wykorzystuje ten sam moduł asynchroniczny z pętlami sprzężeń zwrotnych co Zadanie 1. Do wyjść $y_1, y_2$ dołączamy dwie bramki AND generujące impulsy załączenia pomp odwadniających $P_1 = \overline{y_1} y_2$ oraz $P_2 = y_1 \overline{y_2}$.

---

## Zadanie 3: Układ sterowania działaniem silnika

> [!NOTE]
> **Polecenie ze źródła:**  
> *3. Zaprojektuj układ sterujący działaniem silnika. Układ elektroniczny umożliwia ruch silnika w prawo (P=1), w lewo (L=1), oraz hamowanie (H=1). Działanie silnika zależy od stanu niestabilizowanych przycisków wejściowych (podających tylko impuls), odpowiednio xP, xL, oraz xH. Algorytm sterowania jest następujący:  
> - naciśnięcie przycisku xP (xL) przy zatrzymanym silniku (H=1) powinno spowodować uruchomienie silnika w prawo PLH=100 (odpowiednio ruch w lewo PLH=010),  
> - naciśnięcie przycisku innego niż xH podczas trwającego ruchu silnika nie powoduje żadnych zmian w pracy, jest ignorowane,  
> - naciśnięcie przycisku xH podczas ruchu silnika powinno spowodować jego zatrzymanie, a jeżeli silnik jest zatrzymany, nie zmienia to jego stanu.*

### 1. Analiza wymagań technologicznych:
* Wejścia $x_P, x_L, x_H$ są **impulsowe (niestabilizowane)** – wciśnięcie generuje $1$, puszczenie powraca do $0$.
* Stan spoczynkowy przycisków: $x_P x_L x_H = 000$. Zakładamy wciskanie jednego przycisku naraz.
* **Wymóg bezpieczeństwa (blokada sprzętowa):** Wciśnięcie przeciwnego kierunku podczas trwającego ruchu silnika musi być całkowicie zignorowane, aby wykluczyć jednoczesne załączenie mostka H silnika ($P=1$ i $L=1$), co spowodowałoby zwarcie zasilania!
* Zmiana kierunku obrotów jest możliwa wyłącznie po wcześniejszym zatrzymaniu przyciskiem $x_H$.

### 2. Kodowanie stanów automatu:
Przypisujemy zmienne stanu bezpośrednio do sygnałów ruchu:
* $y_1 = P$ (flaga ruchu w prawo),
* $y_2 = L$ (flaga ruchu w lewo).
* **Stan 00 (Stop / Hamowanie):** $P=0, L=0, H=1$.
* **Stan 10 (Prawo):** $P=1, L=0, H=0$.
* **Stan 01 (Lewo):** $P=0, L=1, H=0$.
* **Stan 11 (Niedozwolony):** Zabezpieczony sprzętowo przed wystąpieniem ($d$).

### 3. Schemat ideowy na bramkach, graf stanów i wykres czasowy:
![Schemat i wykres czasowy Zadanie 3](schematy/zad3_sterowanie_silnikiem.svg)

### 4. Tablica przejść Huffmana:
| Stan obecny $y_1 y_2$ | $x_P x_L x_H = 000$ (Spoczynek) | $100$ ($x_P$) | $010$ ($x_L$) | $001$ ($x_H$) | Wyjścia $P L H$ |
|:---:|:---:|:---:|:---:|:---:|:---:|
| **Stop (00)** | **(00)** | 10 | 01 | **(00)** | **0 0 1** |
| **Prawo (10)** | **(10)** | **(10)** | **(10)** *(ignoruj $x_L$)* | 00 | **1 0 0** |
| **Lewo (01)** | **(01)** | **(01)** *(ignoruj $x_P$)* | **(01)** | 00 | **0 1 0** |
| **Zabroniony (11)** | d | d | d | d | **d d d** |

### 5. Siatki Karnaugha i funkcje wzbudzeń zatrzasków RS:

Syntetyzujemy układ na bazie dwóch asynchronicznych zatrzasków RS (zbudowanych na skrośnych bramkach NOR lub przerzutnikach asynchronicznych z Panelu 37/38).

#### Przerzutnik RS 1 (Ruch w prawo: $P = y_1$):
* **Sygnał Set ($S_1$):** Załącza się przyciskiem $x_P$, ale tylko wtedy, gdy silnik NIE jedzie w lewo ($y_2 = 0$):
  $$S_1 = x_P \cdot \overline{y_2} = x_P \cdot \overline{L}$$
* **Sygnał Reset ($R_1$):** Kasowanie ruchu następuje przyciskiem zatrzymania:
  $$R_1 = x_H$$
* **Równanie zmiennej stanu $Y_1$:**
  $$Y_1 = (y_1 + S_1) \cdot \overline{R_1} = (y_1 + x_P \cdot \overline{y_2}) \cdot \overline{x_H}$$

#### Przerzutnik RS 2 (Ruch w lewo: $L = y_2$):
* **Sygnał Set ($S_2$):** Załącza się przyciskiem $x_L$, ale tylko wtedy, gdy silnik NIE jedzie w prawo ($y_1 = 0$):
  $$S_2 = x_L \cdot \overline{y_1} = x_L \cdot \overline{P}$$
* **Sygnał Reset ($R_2$):** Kasowanie ruchu następuje przyciskiem zatrzymania:
  $$R_2 = x_H$$
* **Równanie zmiennej stanu $Y_2$:**
  $$Y_2 = (y_2 + S_2) \cdot \overline{R_2} = (y_2 + x_L \cdot \overline{y_1}) \cdot \overline{x_H}$$

#### Funkcja wyjściowa hamulca ($H$):
Hamulec działa w stanie spoczynku, gdy nie jest załączony żaden kierunek obrotów:
$$H = \overline{y_1} \cdot \overline{y_2} = \overline{y_1 + y_2} = \overline{P + L} \quad (\text{bramka NOR na Panelu 36})$$

### 6. Realizacja na bramkach logicznych:
1. **Dwa zatrzaski RS:** Realizujemy na 4 bramkach NOR 2-wejściowych połączonych skrośnie (wyjście bramki 1 na wejście bramki 2 i odwrotnie).
2. **Blokada sprzętowa:** Dwie bramki AND 2-wejściowe blokują wejścia ustawiające:
   * Do bramki AND dla $x_P$ doprowadzamy sygnał przycisku oraz zanegowane wyjście $\overline{Q_2}$ (czyli $\overline{L}$).
   * Do bramki AND dla $x_L$ doprowadzamy sygnał przycisku oraz zanegowane wyjście $\overline{Q_1}$ (czyli $\overline{P}$).
3. **Kasowanie:** Linia przycisku $x_H$ jest podłączona równolegle do obu wejść kasujących $R_1$ i $R_2$.
4. **Sygnalizacja hamulca:** Bramka NOR pobiera sygnały $P$ i $L$, a jej wyjście steruje diodą $H$.

---

## Zadanie 4: Zbiornik mieszalnika farb

> [!NOTE]
> **Polecenie ze źródła:**  
> *4. Zbiornik mieszalnika farb wyposażony jest w trzy czujniki poziomu, odpowiednio x1, x2, oraz x3. Czujnik x1 umieszczony jest najwyżej, x2 pośrodku, a x3 najniżej. Czujniki działają binarnie – jeżeli mieszanka w zbiorniku znajduje się poniżej danego czujnika, to pokazuje on 0, jeżeli mieszanka jest powyżej czujnika, to przekazywana przez niego wartość logiczna to 1. Farba uzyskiwana jest poprzez zmieszanie dwóch składników, dostarczanych przez zawory Z1 oraz Z2. Mieszanie dokonywane jest za pomocą mieszadła M. Zbiornik opróżniany jest za pomocą odpływu O.  
> Zaprojektować układ sterowania pracą zaworami doprowadzającymi składniki do mieszania farb, mieszadłem, oraz odpływem zgodnie z następującymi założeniami:  
> - gdy zbiornik jest pusty (poziom mieszanki poniżej dolnego czujnika) następuje załączenie zaworu Z1 co prowadzi do otwarcia dopływu dla pierwszego składnika,  
> - gdy poziom mieszanki osiągnie poziom środkowego czujnika, należy zamknąć zawór Z1, uruchomić mieszadło M, oraz otworzyć zawór Z2 dla drugiego składnika mieszanki,  
> - gdy mieszanka osiągnie poziom górnego czujnika, należy zamknąć zawór Z2, zatrzymać mieszadło, oraz uruchomić odpływ O,  
> - gdy poziom mieszanki w zbiorniku spadnie poniżej dolnego czujnika należy zakończyć opróżnianie mieszalnika. Następnie cykl pracy powinien się powtórzyć.*

### 1. Analiza stanów czujników i sekwencji technologicznej:
* **Czujniki poziomu ($x_1$ góra, $x_2$ środek, $x_3$ dół):**
  * $000$ – zbiornik pusty (poniżej $x_3$),
  * $001$ – poziom pomiędzy $x_3$ a $x_2$,
  * $011$ – poziom pomiędzy $x_2$ a $x_1$,
  * $111$ – poziom powyżej $x_1$ (pełny),
  * Kombinacje $100, 101, 110, 010$ są **fizycznie niemożliwe** i stanowią stany nieokreślone ($d$).

* **Cztery kolejne fazy w kodzie Graya ($y_1 y_2$):**
  * **Faza 1 ($y_1 y_2 = 00$):** Zbiornik pusty, napełnianie składnikiem 1 ($Z_1=1, Z_2=0, M=0, O=0$). Poziom rośnie od $000 \to 001 \to 011$.
  * **Faza 2 ($y_1 y_2 = 01$):** Poziom osiągnął $x_2=1$. Zamknięcie $Z_1$, otwarcie $Z_2=1$ i start mieszadła $M=1$ ($Z_1=0, Z_2=1, M=1, O=0$). Poziom rośnie od $011 \to 111$.
  * **Faza 3 ($y_1 y_2 = 11$):** Poziom osiągnął $x_1=1$. Wyłączenie $Z_2$ i $M$, otwarcie odpływu $O=1$ ($Z_1=0, Z_2=0, M=0, O=1$). Poziom opada od $111 \to 011 \to 001$.
  * **Faza 4 ($y_1 y_2 = 10$):** Opadanie poniżej środkowego czujnika. Odpływ $O=1$ trwa aż do spadku poniżej $x_3=0$ ($000$).
  * Spadek poniżej $x_3$ ($000$) powoduje zamknięcie odpływu $O=0$ i powrót do Fazy 1 ($00$).

### 2. Schemat ideowy na bramkach, graf stanów i wykres czasowy:
![Schemat i wykres czasowy Zadanie 4](schematy/zad4_mieszalnik_farb.svg)

### 3. Tablica przejść Huffmana:
| Stan $y_1 y_2$ | $x_1 x_2 x_3 = 000$ (Pusty) | $001$ (Dół) | $011$ (Środek) | $111$ (Pełny) | Wyjścia $Z_1 Z_2 M O$ |
|:---:|:---:|:---:|:---:|:---:|:---:|
| **Faza 1 (00)** | **(00)** | **(00)** | 01 | 01 | **1 0 0 0** |
| **Faza 2 (01)** | 11 | **(01)** | **(01)** | 11 | **0 1 1 0** |
| **Faza 3 (11)** | 10 | 10 | **(11)** | **(11)** | **0 0 0 1** |
| **Faza 4 (10)** | 00 | **(10)** | **(10)** | **(10)** | **0 0 0 1** |

*(Uwaga: Kolumny dla stanów niemożliwych fizycznie $100, 101, 110, 010$ zawierają stany nieokreślone $d$ we wszystkich wierszach).*

### 4. Siatki Karnaugha i minimalizacja funkcji:

#### Siatka dla $Y_1(y_1, y_2, x_1, x_2, x_3)$:
| $y_1 y_2 \ \backslash \ x_1 x_2 x_3$ | 000 | 001 | 011 | 111 | Pozostałe (d) |
|:---:|:---:|:---:|:---:|:---:|:---:|
| **00** | 0 | 0 | 0 | 0 | d |
| **01** | 1 | 0 | 0 | **1** | d |
| **11** | 1 | 1 | **1** | **1** | d |
| **10** | 0 | **1** | **1** | **1** | d |

Grupując jedynki i wykorzystując stany $d$:
* Grupa 1: $x_1$ (obejmuje załączenie fazy opróżniania przy pełnym zbiorniku),
* Grupa 2: $y_1 \cdot x_3$ (podtrzymanie odpływu $y_1=1$ dopóki poziom nie opadnie poniżej $x_3$),
* **Sklejenie redundantne:** $y_1 \cdot x_2$ (eliminacja hazardu dynamicznego).

$$Y_1 = x_1 + y_1 \cdot x_3 + \mathbf{y_1 \cdot x_2}$$

#### Siatka dla $Y_2(y_1, y_2, x_1, x_2, x_3)$:
| $y_1 y_2 \ \backslash \ x_1 x_2 x_3$ | 000 | 001 | 011 | 111 | Pozostałe (d) |
|:---:|:---:|:---:|:---:|:---:|:---:|
| **00** | 0 | 0 | **1** | **1** | d |
| **01** | 1 | **1** | **1** | 1 | d |
| **11** | 0 | 0 | **1** | **1** | d |
| **10** | 0 | 0 | 0 | 0 | d |

Grupując jedynki:
* Grupa 1: $\overline{y_1} \cdot x_2$ (załączenie Fazy 2 po osiągnięciu czujnika środkowego),
* Grupa 2: $y_2 \cdot \overline{x_1}$ (podtrzymanie napełniania składnikiem 2),
* **Sklejenie redundantne:** $y_1 \cdot x_2$.

$$Y_2 = \overline{y_1} \cdot x_2 + y_2 \cdot \overline{x_1} + \mathbf{y_1 \cdot x_2} = x_2 + y_2 \cdot \overline{x_1}$$

#### Funkcje sterujące elementami wykonawczymi:
* **Zawór składnika 1:** $Z_1 = \overline{y_1} \cdot \overline{y_2} = \overline{y_1 + y_2} \quad (\text{bramka NOR})$
* **Zawór składnika 2 i mieszadło:** $Z_2 = M = \overline{y_1} \cdot y_2 \quad (\text{bramka AND z wejściem inwertowanym } \overline{y_1})$
* **Odpływ:** $O = y_1 \quad (\text{bezpośredni sygnał z pętli stanu } y_1)$

### 5. Realizacja na bramkach logicznych:
* Generację sygnałów $Y_1, Y_2$ realizujemy na bramkach AND, OR i inwerterach z Panelu 36 ze sprzężeniami zwrotnymi $Y_1 \to y_1$ oraz $Y_2 \to y_2$.
* Zawór $Z_1$ sterowany jest z wyjścia bramki NOR pobierającej sygnały $y_1, y_2$.
* Zawór $Z_2$ oraz mieszadło $M$ zasilane są wspólnie z wyjścia bramki AND ($\overline{y_1} \cdot y_2$).
* Zawór odpływu $O$ podłączamy bezpośrednio do wyjścia $y_1$.

---

## Zadanie 5: Wieża ciśnień z przełączaniem pomp w połowie napełniania

> [!NOTE]
> **Polecenie ze źródła:**  
> *5. Zbiornik wieży ciśnień jest wyposażony w dwa czujniki poziomu, x1 oraz x2, przy czym x1 umieszczony jest wyżej a x2 niżej. Czujniki działają binarnie – jeżeli woda w zbiorniku znajduje się poniżej danego czujnika, to pokazuje on 0, jeżeli woda jest powyżej czujnika, to przekazywana przez niego wartość logiczna to 1. Zbiornik napełniany jest przy pomocy dwóch pomp, P1 oraz P2. Odpływ ze zbiornika jest stały, nie podlega sterowaniu, jego wydajność jest mniejsza niż pomp (jeżeli którakolwiek z pomp pracuje, to poziom wody w zbiorniku wzrasta).  
> Zaprojektować układ sterowania pracą pomp zgodnie z następującymi założeniami:  
> - załączenie danej pompy może nastąpić tylko wtedy gdy poziom wody w zbiorniku znajduje się poniżej dolnego czujnika (zbiornik jest pusty),  
> - aktualnie pracująca pompa powinna się wyłączyć w przypadku gdy poziom wody w zbiorniku przekroczy poziom górnego czujnika (zbiornik został napełniony),  
> - gdy podczas napełniania poziom wody przekroczy poziom dolnego czujnika, aktualnie pracująca pompa powinna się wyłączyć, i jednocześnie powinna się załączyć druga pompa. Podczas następnej fazy napełniania kolejność załączania pomp powinna zostać odwrócona.*

### 1. Analiza sekwencji technologicznej:
Proces wymaga zapamiętania nie tylko obecnego stanu napełnienia, ale również tego, która pompa rozpoczęła dany cykl. Mamy do czynienia z **6 stanami roboczymi**:
* **Cykl A (rozpoczyna P1):**
  * Stan 1: Zbiornik pusty, napełnia P1 ($P_1=1, P_2=0$), poziom rośnie $00 \to 01$.
  * Stan 2: Przekroczenie $x_2=1$, przełączenie na P2 ($P_1=0, P_2=1$), poziom rośnie $01 \to 11$.
  * Stan 3: Osiągnięcie $x_1=1$, wyłączenie obu pomp ($P_1=0, P_2=0$), woda opada $11 \to 01 \to 00$.
* **Cykl B (rozpoczyna P2 — odwrócenie kolejności):**
  * Stan 4: Zbiornik pusty, napełnia P2 ($P_1=0, P_2=1$), poziom rośnie $00 \to 01$.
  * Stan 5: Przekroczenie $x_2=1$, przełączenie na P1 ($P_1=1, P_2=0$), poziom rośnie $01 \to 11$.
  * Stan 6: Osiągnięcie $x_1=1$, wyłączenie obu pomp ($P_1=0, P_2=0$), woda opada $11 \to 01 \to 00$.

### 2. Kodowanie stanów w kodzie Graya bez wyścigów:
Stosujemy pierścieniowy 3-bitowy kod Graya/Johnsona:
$$1(000) \xrightarrow{x_2=1} 2(001) \xrightarrow{x_1=1} 3(011) \xrightarrow{x_2=0} 4(010) \xrightarrow{x_2=1} 5(110) \xrightarrow{x_1=1} 6(100) \xrightarrow{x_2=0} 1(000)$$
Każde przejście modyfikuje dokładnie **jeden bit stanu**, co zapewnia 100% odporności na wyścigi krytyczne!

### 3. Schemat ideowy na bramkach, graf stanów i wykres czasowy:
![Schemat i wykres czasowy Zadanie 5](schematy/zad5_wieza_dwustopniowa.svg)

### 4. Tablica przejść Huffmana:
| Stan $y_1 y_2 y_3$ | Faza pracy | $x_1 x_2 = 00$ | $x_1 x_2 = 01$ | $x_1 x_2 = 11$ | $x_1 x_2 = 10$ (d) | Wyjścia $P_1 P_2$ |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| **1 (000)** | Cykl A: P1 startuje od dna | **(000)** | 001 | 001 | d | **1 0** |
| **2 (001)** | Cykl A: P2 kończy napełnianie | (001) | **(001)** | 011 | d | **0 1** |
| **3 (011)** | Cykl A: Opadanie wody | 010 | **(011)** | **(011)** | d | **0 0** |
| **4 (010)** | Cykl B: P2 startuje od dna | **(010)** | 110 | 110 | d | **0 1** |
| **5 (110)** | Cykl B: P1 kończy napełnianie | (110) | **(110)** | 100 | d | **1 0** |
| **6 (100)** | Cykl B: Opadanie wody | 000 | **(100)** | **(100)** | d | **0 0** |

### 5. Siatki Karnaugha i funkcje dekodujące wyjścia pomp:
* **Pompa P1:** pracuje w Stanie 1 ($000$) oraz w Stanie 5 ($110$):
  $$P_1 = \overline{y_1} \cdot \overline{y_2} \cdot \overline{y_3} + y_1 \cdot y_2 \cdot \overline{y_3} = (\overline{y_1} \cdot \overline{y_2} + y_1 \cdot y_2) \cdot \overline{y_3}$$
* **Pompa P2:** pracuje w Stanie 2 ($001$) oraz w Stanie 4 ($010$):
  $$P_2 = \overline{y_1} \cdot \overline{y_2} \cdot y_3 + \overline{y_1} \cdot y_2 \cdot \overline{y_3} = \overline{y_1} \cdot (\overline{y_2} \cdot y_3 + y_2 \cdot \overline{y_3})$$

### 6. Realizacja sprzętowa na bramkach:
1. Rejestr 3 zmiennych stanu $y_1, y_2, y_3$ budujemy z asynchronicznych przerzutników typu D lub JK (Panel 37/38) ze sterowaniem wejściami $\overline{S}, \overline{R}$.
2. Dekoder pomp realizujemy za pomocą bramek AND 3-wejściowych oraz bramki OR 2-wejściowej na wyjściu każdej pompy z Panelu 36.

---

## Zadanie 6: Układ sterowania wentylacją dwustopniową

> [!NOTE]
> **Polecenie ze źródła:**  
> *6. System wentylacji wyposażony jest w dwa wentylatory, załączane i wyłączane dwoma przyciskami niestabilizowanymi, x1 oraz x2. x1 odpowiada za załączenie wentylacji na odpowiednim stopniu, za x2 wyłączenie.  
> Zaprojektować układ sterowania wentylacją zgodnie z następującymi założeniami:  
> - jednokrotne naciśnięcie przycisku x1 powoduje załączenie pierwszego wentylatora (pierwszy stopnień),  
> - drugie naciśnięcie przycisku x1 powoduje załączenie drugiego wentylatora (drugi stopień),  
> - po osiągnięciu drugiego stopnia działania wentylacji, kolejne naciśnięcia przycisku x1 są ignorowane,  
> - jeżeli żaden wentylator nie pracuje, naciśnięcie przycisku x2 nie powoduje żadnych zmian w pracy układu,  
> - jeżeli wentylacja została włączona, naciśnięcie przycisku x2 powoduje jej wyłączenie, niezależnie od tego czy pracowała na pierwszym czy drugim stopniu.*

### 1. Analiza impulsów wejściowych:
* Wejścia $x_1$ i $x_2$ są **niestabilizowane (monostabilne)**.
* Automat asynchroniczny musi rozróżniać kolejne zbocza i poziomy przycisku $x_1$:
  * Pierwsze wciśnięcie $x_1=1$: załączenie $W_1=1$,
  * Pierwsze puszczenie $x_1=0$: pamięć załączenia pierwszego wentylatora,
  * Drugie wciśnięcie $x_1=1$: załączenie drugiego wentylatora $W_2=1$ (praca obu: $W_1 W_2 = 11$),
  * Kolejne naciśnięcia $x_1$: brak reakcji (ignorowane),
  * Naciśnięcie $x_2=1$: natychmiastowe zerowanie obu wentylatorów ($W_1=0, W_2=0$).

### 2. Schemat ideowy na bramkach, graf stanów i wykres czasowy:
![Schemat i wykres czasowy Zadanie 6](schematy/zad6_wentylacja.svg)

### 3. Tablica przejść Huffmana:
| Stan $Q_1 Q_2$ | Faza pracy | $x_1 x_2 = 00$ (Spoczynek) | $10$ ($x_1$) | $01$ ($x_2$ Stop) | $11$ (Niedozwolony) | Wyjścia $W_1 W_2$ |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| **00** | Wentylacja wyłączona | **(00)** | 10 | **(00)** | d | **0 0** |
| **10** | Stopień 1: Pracuje W1 | **(10)** | 11 | 00 | d | **1 0** |
| **11** | Stopień 2: Pracują W1 i W2 | **(11)** | **(11)** *(ignoruj $x_1$)* | 00 | d | **1 1** |
| **01** | Stan nieużywany | 00 | 00 | 00 | d | **d d** |

### 4. Siatki Karnaugha i funkcje wzbudzeń zatrzasków RS:

Syntetyzujemy układ na dwóch asynchronicznych przerzutnikach RS:
* **Przerzutnik RS 1 (Wentylator 1: $W_1 = Q_1$):**
  * Ustawianie: aktywowane bezpośrednio pierwszym impulsem przycisku $x_1$:
    $$S_1 = x_1$$
  * Kasowanie: aktywowane przyciskiem wyłączenia $x_2$:
    $$R_1 = x_2$$
  * Równanie wyjścia:
    $$W_1 = Q_1 = S_1 + \overline{R_1} \cdot Q_1 = x_1 + \overline{x_2} \cdot W_1$$

* **Przerzutnik RS 2 (Wentylator 2: $W_2 = Q_2$):**
  * Ustawianie: załącza się przyciskiem $x_1$, ale **wyłącznie wtedy, gdy pierwszy wentylator już pracuje ($Q_1 = 1$)**:
    $$S_2 = x_1 \cdot Q_1 = x_1 \cdot W_1$$
  * Kasowanie: aktywowane wspólnym przyciskiem wyłączenia $x_2$:
    $$R_2 = x_2$$
  * Równanie wyjścia:
    $$W_2 = Q_2 = S_2 + \overline{R_2} \cdot Q_2 = (x_1 \cdot W_1) + \overline{x_2} \cdot W_2$$

### 5. Realizacja na bramkach logicznych:
1. **Dwa zatrzaski RS:** Realizujemy z 4 bramek NOR 2-wejściowych (Panel 36).
2. **Warunek kaskadowy:** Bramka AND 2-wejściowa pobiera sygnał przycisku $x_1$ oraz wyjście $Q_1$ pierwszego przerzutnika. Jej wyjście podłączone jest do wejścia $S_2$ drugiego zatrzasku.
3. **Reset globalny:** Linia $x_2$ jest podłączona równolegle do wejść $R_1$ oraz $R_2$ obu zatrzasków, zapewniając natychmiastowe zatrzymanie układu z dowolnego stopnia.

---

## 8. Ściągawka laboratoryjna: Podłączenie stanowiska i eliminacja hazardu

### Podłączenie i weryfikacja na stanowisku (Panele 35, 36, 37, 38):
1. **Zasilanie układów scalonych:**  
   Przed przystąpieniem do łączenia logiki połącz szynę zasilania $+5\text{ V}$ oraz masę $0\text{ V}$ z Panelu 35 do gniazd zasilających badanych paneli (Panel 36 bramki, Panel 37 JK-MS, Panel 38 D).
2. **Podłączenie wejść:**  
   * Czujniki $x_1, x_2, x_3$ symulujemy zadajnikami dźwigienkowymi z Panelu 35.
   * Przyciski impulsowe $x_P, x_L, x_H, x_1, x_2$ podłączamy do przycisków monostabilnych podających stan 1 w chwili wciśnięcia.
3. **Pętle sprzężeń zwrotnych:**  
   Przewody łączące wyjścia bramek z ich wejściami ($Y_k \to y_k$) powinny być jak najkrótsze, aby minimalizować pojemności pasożytnicze i czasy propagacji.
4. **Odpowiedzi na najczęstsze pytania prowadzącego:**
   * *Dlaczego w Zadaniu 1 i 2 dodano składnik $y_1 y_2$?*  
     Jest to **sklejenie redundantne (antystatyczne)**, które pokrywa granicę dwóch sąsiednich pętli w siatce Karnaugha i eliminuje hazard statyczny typu 1 (zanik jedynki w pętli podtrzymania podczas przełączania czujnika).
   * *Dlaczego w Zadaniu 1, 2, 4 i 5 zakodowano stany w kodzie Graya?*  
     Ponieważ w kodzie Graya każde dopuszczalne przejście automatu asynchronicznego zmienia stan dokładnie **jednego bitu wewnętrznego**, co całkowicie wyklucza zjawisko wyścigów krytycznych.
   * *Dlaczego w Zadaniu 3 zastosowano blokadę $S_1 = x_P \cdot \overline{L}$?*  
     Jest to blokada sprzętowa wykluczająca załączenie przeciwnego kierunku bez uprzedniego wciśnięcia przycisku stopu $x_H$, co chroni silnik i mostek sterujący przed zwarciem zasilania.
