#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generator kompletnych rozwiązań dla Ćwiczenia 3 (Automaty sekwencyjne)
Przedmiot: Teoria Układów Cyfrowych (TUC)
Zawiera dosłowne polecenia ze źródła oraz w pełni rozwinięte Zadanie 4 (asynchroniczne wejścia JK).
"""

import os

def read_svg(name):
    with open(f"lab3/schematy/{name}", "r", encoding="utf-8") as f:
        return f.read()

def generate_markdown():
    return r"""# TUC Lab 3 — Elementarne automaty sekwencyjne
## Kompletne opracowanie teoretyczne, rozwiązania zadań laboratoryjnych i wykresy czasowe

> **Przedmiot:** Teoria Układów Cyfrowych (TUC)  
> **Ćwiczenie 3:** Elementarne automaty sekwencyjne  
> **Stanowisko laboratoryjne:**
> - **Panel 35:** Zadajniki stanów logicznych (zadajniki $1 \dots 8$ z wyjściami $Z, \overline{Z}$, generator $1\text{ Hz}$, przełącznik impulsowy $\updownarrow$, zasilacz $5\text{ V}$)
> - **Panel 37:** Przerzutniki JK-MS (układ dwutaktowy Master-Slave wyzwalany zboczem opadającym $\downarrow$)
> - **Panel 38:** Przerzutniki D (zboczowe wyzwalane zboczem narastającym $\uparrow$)
> - **Panel 36:** Bramki logiczne (NAND, NOR do zadań 5 i 6)

---

## Polecenia z instrukcji laboratoryjnej (dosłowne źródło)

Zgodnie z oficjalną instrukcją ćwiczenia:

> **Elementy dostępne do realizacji układu:**  
> a) przyciski (zadajniki) dla wejść, przez co rozumie się również sygnał zegara systemowego,  
> b) bramki logiczne,  
> c) okablowanie,  
> d) diody sygnalizujące znajdują się zarówno przy przyciskach jak i przy wyjściach elementów logicznych, nie stosuje się więc dodatkowych zestawów dla pokazania stanu wyjść z układu,  
> e) przerzutniki synchroniczne typu D lub JK.  
>
> **Zadania do realizacji podczas ćwiczenia:**  
> 1. **Zadanie 1:** *Rozpoznaj sposób wyzwalania dla przerzutnika synchronicznego JK (wyzwalanie poziomem, zboczem, dwustopniowe, dwustopniowe z problemami „łapania 1” i „łapania 0”). Przygotuj wykresy czasowe umożliwiające rozpoznanie trybu wyzwalania.*  
> 2. **Zadanie 2:** *Rozpoznaj sposób wyzwalania dla przerzutnika synchronicznego D (wyzwalanie poziomem, zboczem, dwustopniowe, dwustopniowe z problemami „łapania 1” i „łapania 0”). Przygotuj wykresy czasowe umożliwiające rozpoznanie trybu wyzwalania.*  
> 3. **Zadanie 3:** *Wykorzystując jedynie asynchroniczne wejścia do przerzutnika synchronicznego typu D rozpoznaj poziom ich aktywności oraz które z nich jest dominujące. Przygotuj wykresy czasowe umożliwiające uzyskanie odpowiedzi na postawione pytania.*  
> 4. **Zadanie 4:** *Wykorzystując jedynie asynchroniczne wejścia do przerzutnika synchronicznego typu JK rozpoznaj poziom ich aktywności oraz które z nich jest dominujące. Przygotuj wykresy czasowe umożliwiające uzyskanie odpowiedzi na postawione pytania.*  
> 5. **Zadanie 5:** *Dla przerzutnika zbudowanego z połączenia dwóch bramek NAND narysuj wykres czasowy ilustrujący zachowanie układu. W oparciu o wykres określ poziom aktywności wejść, oraz które z nich ma charakter dominujący.*  
> 6. **Zadanie 6:** *Dla przerzutnika zbudowanego z połączenia dwóch bramek NOR narysuj wykres czasowy ilustrujący zachowanie układu. W oparciu o wykres określ poziom aktywności wejść, oraz które z nich ma charakter dominujący.*  

---

## Spis Treści
1. [Wprowadzenie teoretyczne](#1-wprowadzenie-teoretyczne)
2. [Zadanie 1: Rozpoznanie trybu wyzwalania przerzutnika JK](#zadanie-1-rozpoznanie-trybu-wyzwalania-przerzutnika-jk)
3. [Zadanie 2: Rozpoznanie trybu wyzwalania przerzutnika D](#zadanie-2-rozpoznanie-trybu-wyzwalania-przerzutnika-d)
4. [Zadanie 3: Asynchroniczne wejścia w przerzutniku D (Panel 38)](#zadanie-3-wejścia-asynchroniczne-w-przerzutniku-d)
5. [Zadanie 4: Asynchroniczne wejścia w przerzutniku JK (Panel 37)](#zadanie-4-wejścia-asynchroniczne-w-przerzutniku-jk)
6. [Zadanie 5: Przerzutnik RS na dwóch bramkach NAND](#zadanie-5-przerzutnik-asynchroniczny-rs-na-dwóch-bramkach-nand)
7. [Zadanie 6: Przerzutnik RS na dwóch bramkach NOR](#zadanie-6-przerzutnik-asynchroniczny-rs-na-dwóch-bramkach-nor)
8. [Ściągawka laboratoryjna (Stanowisko i układy TTL)](#8-ściągawka-laboratoryjna-stanowisko-i-układy-ttl)

---

## 1. Wprowadzenie teoretyczne

Układ sekwencyjny (automat sekwencyjny) różni się od układu kombinacyjnego obecnością **pamięci stanu wewnętrznego**. Stan wyjść w danej chwili $t$ zależy nie tylko od bieżącego stanu wejść $X(t)$, ale również od historii wcześniejszych wymuszeń zapisanej w stanie pamięci $Q(t)$:
$$Q(t+1) = \delta(X(t), Q(t)) \quad \text{(funkcja przejść)}$$
$$Y(t) = \lambda(X(t), Q(t)) \quad \text{(model Mealy'ego)} \quad \text{lub} \quad Y(t) = \lambda(Q(t)) \quad \text{(model Moore'a)}$$

### Klasyfikacja wyzwalania:
* **Wyzwalanie poziomem:** Układ reaguje na wejścia przez cały czas trwania aktywnego poziomu sygnału zegarowego ($C=1$). Układ jest *przezroczysty* (ang. *transparent*).
* **Wyzwalanie zboczem:** Reaguje wyłącznie w trakcie dynamicznego przejścia napięcia:
  * Zbocze narastające ($\uparrow$): przejście $0 \to 1$.
  * Zbocze opadające ($\downarrow$): przejście $1 \to 0$.
* **Wyzwalanie dwustopniowe (z problemem „łapania 1” i „łapania 0”):** Układ dwustopniowy (Master-Slave na Panelu 37 JK-MS). W pierwszym stopniu pobiera stan wejść przy $C=1$, a w drugim stopniu (zbocze opadające $C \to 0$) przepisuje go na wyjście.

---

## Zadanie 1: Rozpoznanie trybu wyzwalania przerzutnika JK

> [!NOTE]
> **Polecenie ze źródła (instrukcja laboratoryjna):**  
> *1. Rozpoznaj sposób wyzwalania dla przerzutnika synchronicznego JK (wyzwalanie poziomem, zboczem, dwustopniowe, dwustopniowe z problemami „łapania 1” i „łapania 0”). Przygotuj wykresy czasowe umożliwiające rozpoznanie trybu wyzwalania.*

### Równanie charakterystyczne i tabela przejść
$$Q(t+1) = J \cdot \overline{Q}(t) + \overline{K} \cdot Q(t)$$

| $J$ | $K$ | $Q(t+1)$ | Działanie przerzutnika |
|:---:|:---:|:---:|:---|
| 0 | 0 | $Q(t)$ | **Pamięć** (brak zmiany) |
| 0 | 1 | 0 | **Kasowanie** (Reset) |
| 1 | 0 | 1 | **Ustawienie** (Set) |
| 1 | 1 | $\overline{Q}(t)$ | **Negacja / Przełączanie** (Toggle) |

### Wykres czasowy umożliwiający rozpoznanie trybu wyzwalania
![Wykres czasowy wyzwalania JK](schematy/zad1_jk_wyzwalanie.svg)

### Doświadczalna procedura rozpoznania na Panelu 37 (JK-MS)
1. **Podłączenie wstępne:** Wejścia asynchroniczne $\overline{S}$ i $\overline{R}$ na Panelu 37 podłącz do czerwonego gniazda **`1` (+5V)** na listwie zasilania panelu. Wejścia $J$ i $K$ połącz z zadajnikami $Z_1, Z_2$ (Panel 35), a wejście $C$ z przyciskiem zegarowym.
2. **Krok 1: Test poziomu vs zbocza:**
   - Ustaw $C = 1$ na stałe. Zmieniaj $J$ i $K$.
   - **Wynik:** Dioda $Q$ nie reaguje na zmiany $J$ i $K$ $\implies$ wykluczono wyzwalanie poziomem (układ jest zboczowy lub dwustopniowy).
3. **Krok 2: Test polaryzacji zbocza:**
   - Ustaw $J=1, K=0$ przy $Q=0$. Naciśnij przycisk zegarowy na Panelu 35:
   - Dioda $Q$ **nie świeci w momencie wciśnięcia**, lecz **zapala się w momencie puszczenia przycisku ($1 \to 0$)**!
   - **Wniosek:** Przerzutnik na Panelu 37 realizuje **wyzwalanie zboczem opadającym ($\downarrow$)**, co potwierdza symbol $\circ\vartriangleright$ przy wejściu $C$.
4. **Krok 3: Wykrycie wyzwalania dwustopniowego z problemem „łapania 1”:**
   - Ustaw $Q=0, K=0$. Wciśnij i trzymaj $C = 1$. Podaj krótki impuls $J=1$ ($0 \to 1 \to 0$) i puść zegar $C \to 0$.
   - Dioda $Q$ zapala się na 1 mimo, że w chwili zbocza opadającego $J=0 \implies$ cecha układu **dwustopniowego z problemem „łapania 1” (Panel 37 JK-MS)**.

---

## Zadanie 2: Rozpoznanie trybu wyzwalania przerzutnika D

> [!NOTE]
> **Polecenie ze źródła (instrukcja laboratoryjna):**  
> *2. Rozpoznaj sposób wyzwalania dla przerzutnika synchronicznego D (wyzwalanie poziomem, zboczem, dwustopniowe, dwustopniowe z problemami „łapania 1” i „łapania 0”). Przygotuj wykresy czasowe umożliwiające rozpoznanie trybu wyzwalania.*

### Równanie charakterystyczne i tabela
$$Q(t+1) = D$$

| $D$ | $Q(t+1)$ | Działanie |
|:---:|:---:|:---|
| 0 | 0 | Przepisanie zera (Kasowanie) |
| 1 | 1 | Przepisanie jedynki (Ustawienie) |

### Wykres czasowy identyfikacji architektury D
![Wykres czasowy wyzwalania D](schematy/zad2_d_wyzwalanie.svg)

### Doświadczalna procedura rozpoznania na Panelu 38 (D)
1. **Podłączenie wstępne:** Podłącz $\overline{S}$ i $\overline{R}$ do `1` (+5V) na Panelu 38. Wejście $D$ do zadajnika $Z_1$, a wejście $C$ do przycisku zegarowego.
2. **Krok 1: Test przezroczystości (wyzwalanie poziomem vs zboczem):**
   - Podaj $C = 1$ na stałe. Zmieniaj wejście $D$. Wyjście $Q$ nie reaguje $\implies$ układ **nie jest wyzwalany poziomem**.
3. **Krok 2: Test polaryzacji zbocza:**
   - Ustaw $D=1$ przy zgaszonym $Q=0$. Wciśnij przycisk zegara:
   - Dioda $Q$ **zapala się natychmiast w chwili wciśnięcia przycisku ($0 \to 1$)**!
   - **Wniosek:** Układ na Panelu 38 realizuje **wyzwalanie zboczem narastającym ($\uparrow$)**, zgodnie z symbolem trójkąta $\vartriangleright$ bez negacji.
4. **Brak problemu „łapania 1”:** W przerzutniku D wejście danych steruje symetrycznie obiema gałęziami ($S$ i $R$) poprzez inwerter wewnętrzny ($D$ i $\overline{D}$), co wyklucza asymetryczne uwięzienie impulsu jedynki.

---

## Zadanie 3: Asynchroniczne wejścia w przerzutniku D (Panel 38)

> [!NOTE]
> **Polecenie ze źródła (instrukcja laboratoryjna):**  
> *3. Wykorzystując jedynie asynchroniczne wejścia do przerzutnika synchronicznego typu D rozpoznaj poziom ich aktywności oraz które z nich jest dominujące. Przygotuj wykresy czasowe umożliwiające uzyskanie odpowiedzi na postawione pytania.*

### Realizacja na Panelu 38 (Przerzutniki D)
Wejścia asynchroniczne na panelu to **$\overline{S}$** (górne gniazdo, SET) oraz **$\overline{R}$** (dolne gniazdo, CLEAR).

![Wykres czasowy wejść asynchronicznych D](schematy/zad3_d_asynchroniczne.svg)

### Odpowiedzi na pytania z polecenia:
1. **Poziom aktywności wejść:**
   - Wejścia są **aktywne poziomem niskim (stanem logicznym 0 / 0 V / zwarcie do masy)**, co symbolizuje kółko inwersji na panelu.
   - Stan spoczynkowy (brak wymuszenia): $\overline{S} = 1, \overline{R} = 1$ (+5V).
   - Wymuszenie $\overline{S} = 0 \implies$ natychmiastowe ustawienie $Q=1$.
   - Wymuszenie $\overline{R} = 0 \implies$ natychmiastowe skasowanie $Q=0$.
2. **Nadrzędność:** Wejścia asynchroniczne mają bezwzględny priorytet — działają natychmiastowo, ignorując sygnały $D$ i $C$.
3. **Które wejście jest dominujące?**
   - Przy $\overline{S} = 0$ oraz $\overline{R} = 0$ jednocześnie: $Q = 1$ oraz $\overline{Q} = 1$ (utrata komplementarności wyjść). Żadne wejście nie dominuje logicznie.
   - O stanie ustalonym po powrocie decyduje to, **które wejście zostanie zwolnione jako DRUGIE**:
     - wcześniejsze zwolnienie $\overline{S} \to 1$ $\implies$ ustala się **$Q=0$ (kasowanie)**.
     - wcześniejsze zwolnienie $\overline{R} \to 1$ $\implies$ ustala się **$Q=1$ (ustawienie)**.
     - jednoczesne zwolnienie $\implies$ hazard i stan nieustalony (stan zabroniony).

---

## Zadanie 4: Asynchroniczne wejścia w przerzutniku JK (Panel 37)

> [!NOTE]
> **Polecenie ze źródła (instrukcja laboratoryjna):**  
> *4. Wykorzystując jedynie asynchroniczne wejścia do przerzutnika synchronicznego typu JK rozpoznaj poziom ich aktywności oraz które z nich jest dominujące. Przygotuj wykresy czasowe umożliwiające uzyskanie odpowiedzi na postawione pytania.*

### Realizacja sprzętowa na stanowisku (Panel 37 JK-MS + Panel 35):
W przerzutniku synchronicznym JK wejścia asynchroniczne wyprowadzone są na panelu jako:
* **Gniazdo $\overline{S}$ (górne, z kółkiem inwersji):** asynchroniczne wejście ustawiające ($Q \to 1$),
* **Gniazdo $\overline{R}$ (dolne, z kółkiem inwersji):** asynchroniczne wejście kasujące ($Q \to 0$).

Zgodnie z treścią polecenia (*„Wykorzystując jedynie asynchroniczne wejścia...”*):
* Wejścia synchroniczne **$J, K$ oraz zegar $C$ nie biorą udziału w sterowaniu** (pozostają niepodłączone lub zwarte do masy 0 V).
* Wejście **$\overline{S}$** podłączamy kablem do wyjścia $Z$ zadajnika 1 (Panel 35).
* Wejście **$\overline{R}$** podłączamy kablem do wyjścia $Z$ zadajnika 2 (Panel 35).
* Wyjścia **$Q$** i **$\overline{Q}$** podłączamy do diod LED.

### Wykres czasowy badania wejść asynchronicznych w przerzutniku JK:
Poniższy dedykowany wykres wektorowy przedstawia przebieg badania poziomu aktywności, nadrzędności oraz testu dominacji i zwalniania wejść w układzie JK-MS:

![Wykres czasowy wejść asynchronicznych JK](schematy/zad4_jk_asynchroniczne.svg)

### Tabela stanów asynchronicznych przerzutnika JK:
| $\overline{S}$ (Zadajnik 1) | $\overline{R}$ (Zadajnik 2) | Wyjście $Q(t+1)$ | Wyjście $\overline{Q}(t+1)$ | Stan / Funkcja układu | Komentarz laboratoryjny |
|:---:|:---:|:---:|:---:|:---|:---|
| **1** | **1** | $Q(t)$ | $\overline{Q}(t)$ | **PAMIĘĆ** (Stan spoczynkowy) | Wejścia asynchroniczne nieaktywne; przerzutnik pamięta stan. |
| **0** | **1** | **1** | **0** | **USTAWIENIE (SET)** | Dioda $Q$ zapala się natychmiast bez zegara $C$. |
| **1** | **0** | **0** | **1** | **KASOWANIE (RESET)** | Dioda $Q$ gaśnie, dioda $\overline{Q}$ zapala się. |
| **0** | **0** | **1\*** | **1\*** | **STAN ZABRONIONY** | Obie diody świecą naraz! Utrata komplementarności wyjść. |

### Doświadczalna procedura laboratoryjna i odpowiedzi na pytania:

#### 1. Rozpoznanie poziomu aktywności wejść:
* **Obserwacja:** 
  * Gdy zadajniki są w stanie 1 ($\overline{S} = 1, \overline{R} = 1$), stan diod wyjściowych nie ulega zmianie (stan pamięci).
  * Przestawienie zadajnika 1 w stan 0 ($\overline{S} = 0$, przy $\overline{R}=1$) natychmiast zapala diodę $Q=1$ i gasi $\overline{Q}=0$.
  * Przestawienie zadajnika 2 w stan 0 ($\overline{R} = 0$, przy $\overline{S}=1$) natychmiast gasi diodę $Q=0$ i zapala $\overline{Q}=1$.
  * Podanie stanu wysokiego (+5 V / logiczna 1) nie wywołuje żadnej akcji.
* **Odpowiedź:** Wejścia asynchroniczne przerzutnika JK są **aktywne poziomem niskim (stanem logicznym 0 / 0 V / zwarcie do masy)**.

#### 2. Nadrzędność względem wejść synchronicznych ($J, K, C$):
* W strukturze przerzutnika JK-MS sygnały z wejść $\overline{S}$ i $\overline{R}$ są doprowadzone bezpośrednio do bramek zatrzasków wewnętrznych z pominięciem układu wejściowego Master.
* Wymuszenie stanu $\overline{S}=0$ lub $\overline{R}=0$ działa **natychmiastowo**, blokując przerzutnik w zadanym stanie i całkowicie ignorując stan na wejściach $J, K$ oraz impulsy na wejściu zegara $C$.

#### 3. Rozpoznanie wejścia dominującego:
* **Krok A — jednoczesne pobudzenie $\overline{S} = 0$ oraz $\overline{R} = 0$:**
  * Wymuszamy stan 0 na obu zadajnikach ($Z_1 = 0, Z_2 = 0$).
  * **Obserwacja fizyczna na panelu:** Świecą się **OBIE diody naraz: $Q = 1$ oraz $\overline{Q} = 1$!**
  * **Wniosek:** Podczas trwania pobudzenia **żadne z wejść nie ma charakteru dominującego logicznie** — oba wejścia równorzędnie wymuszają stan wysoki na połączonych z nimi wyjściach.
* **Krok B — test sekwencji powrotu (dominacja czasowa po zwolnieniu pobudzenia):**
  1. *Wariant 1 (zwolnienie $\overline{S}$ przed $\overline{R}$):*  
     Trzymając $\overline{R}=0$, zwalniamy $\overline{S} \to 1$. Przerzutnik widzi stan $\overline{S}=1, \overline{R}=0$, co powoduje przejście wyjścia do stanu **$Q = 0$ (kasowanie)**. Po późniejszym zwolnieniu $\overline{R} \to 1$ stan ten zostaje zapamiętany.  
     $\implies$ **Dominuje wejście $\overline{R}$ zwolnione jako drugie.**
  2. *Wariant 2 (zwolnienie $\overline{R}$ przed $\overline{S}$):*  
     Trzymając $\overline{S}=0$, zwalniamy $\overline{R} \to 1$. Przerzutnik widzi stan $\overline{S}=0, \overline{R}=1$, co powoduje przejście wyjścia do stanu **$Q = 1$ (ustawienie)**. Po późniejszym zwolnieniu $\overline{S} \to 1$ stan ten zostaje zapamiętany.  
     $\implies$ **Dominuje wejście $\overline{S}$ zwolnione jako drugie.**
  3. *Wariant 3 (jednoczesne zwolnienie $\overline{S} \to 1$ i $\overline{R} \to 1$):*  
     Wewnątrz układu scalonego występuje wyścig czasowy bramek (hazard dynamiczny i metastabilność). O stanie końcowym decydują nanosekundowe różnice w czasach propagacji elementów, przez co stan wyjściowy jest nieprzewidywalny (losowy). Z tego powodu kombinacja $\overline{S}=0, \overline{R}=0$ jest **stanem zabronionym**.

---

## Zadanie 5: Przerzutnik asynchroniczny RS na dwóch bramkach NAND

> [!NOTE]
> **Polecenie ze źródła (instrukcja laboratoryjna):**  
> *5. Dla przerzutnika zbudowanego z połączenia dwóch bramek NAND narysuj wykres czasowy ilustrujący zachowanie układu. W oparciu o wykres określ poziom aktywności wejść, oraz które z nich ma charakter dominujący.*

### Schemat ideowy, wyprowadzenia i wykres czasowy
![Schemat i wykres czasowy RS-NAND](schematy/zad5_rs_nand.svg)

### Równania logiczne i tabela stanów
$$Q = \overline{\overline{S} \cdot \overline{Q}} = S + \overline{\overline{Q}}$$
$$\overline{Q} = \overline{\overline{R} \cdot Q} = R + \overline{Q}$$

| $\overline{S}$ | $\overline{R}$ | $Q(t+1)$ | $\overline{Q}(t+1)$ | Stan / Funkcja |
|:---:|:---:|:---:|:---:|:---|
| **1** | **1** | $Q(t)$ | $\overline{Q}(t)$ | **Pamięć** (Stan spoczynkowy) |
| **0** | **1** | **1** | **0** | **Ustawienie (SET)** |
| **1** | **0** | **0** | **1** | **Kasowanie (RESET)** |
| **0** | **0** | **1\*** | **1\*** | **Stan ZABRONIONY (Sprzeczność logiczna)** |

### Odpowiedzi na pytania z polecenia:
1. **Poziom aktywności wejść:** **Niski (0 V / stan logiczny 0)**. Wynika z logiki bramki NAND: $NAND(0, x) = 1$.
2. **Sygnał dominujący:** **Zero logiczne (0)** ma charakter dominujący nad sygnałem sprzężenia zwrotnego.
3. **Realizacja sprzętowa (układ 7400):**
   - Bramka 1 (SET): Pin 1 = $\overline{S}$, Pin 2 = sprzężenie z $\overline{Q}$ (Pin 6), Pin 3 = $Q$.
   - Bramka 2 (RESET): Pin 4 = sprzężenie z $Q$ (Pin 3), Pin 5 = $\overline{R}$, Pin 6 = $\overline{Q}$.
   - Zasilanie: Pin 7 = GND, Pin 14 = VCC (+5V).

---

## Zadanie 6: Przerzutnik asynchroniczny RS na dwóch bramkach NOR

> [!NOTE]
> **Polecenie ze źródła (instrukcja laboratoryjna):**  
> *6. Dla przerzutnika zbudowanego z połączenia dwóch bramek NOR narysuj wykres czasowy ilustrujący zachowanie układu. W oparciu o wykres określ poziom aktywności wejść, oraz które z nich ma charakter dominujący.*

### Schemat ideowy, wyprowadzenia i wykres czasowy
> [!IMPORTANT]
> W architekturze RS-NOR wejście kasujące $R$ wchodzi do górnej bramki dającej wyjście $Q$, a wejście ustawiające $S$ do dolnej bramki dającej $\overline{Q}$!

![Schemat i wykres czasowy RS-NOR](schematy/zad6_rs_nor.svg)

### Równania logiczne i tabela stanów
$$Q = \overline{R + \overline{Q}} = \overline{R} \cdot Q$$
$$\overline{Q} = \overline{S + Q} = \overline{S} \cdot \overline{Q}$$

| $S$ | $R$ | $Q(t+1)$ | $\overline{Q}(t+1)$ | Stan / Funkcja |
|:---:|:---:|:---:|:---:|:---|
| **0** | **0** | $Q(t)$ | $\overline{Q}(t)$ | **Pamięć** (Stan spoczynkowy) |
| **1** | **0** | **1** | **0** | **Ustawienie (SET)** |
| **0** | **1** | **0** | **1** | **Kasowanie (RESET)** |
| **1** | **1** | **0\*** | **0\*** | **Stan ZABRONIONY (Sprzeczność logiczna)** |

### Odpowiedzi na pytania z polecenia:
1. **Poziom aktywności wejść:** **Wysoki (+5 V / stan logiczny 1)**. Wynika z logiki bramki NOR: $NOR(1, x) = 0$.
2. **Sygnał dominujący:** **Jedynka logiczna (1)** ma charakter dominujący nad sygnałem sprzężenia zwrotnego.
3. **Realizacja sprzętowa (układ 7402):**
   - **Uwaga na pinout 7402:** wyjściami są piny 1 i 4!
   - Bramka 1 (RESET): Pin 1 = $Q$, Pin 2 = $R$, Pin 3 = sprzężenie z $\overline{Q}$ (Pin 4).
   - Bramka 2 (SET): Pin 4 = $\overline{Q}$, Pin 5 = sprzężenie z $Q$ (Pin 1), Pin 6 = $S$.
   - Zasilanie: Pin 7 = GND, Pin 14 = VCC (+5V).

---

## 8. Ściągawka laboratoryjna (Stanowisko i układy TTL)

### Tabela porównawcza
| Typ przerzutnika | Wejścia | Poziom aktywny | Wyzwalanie | Stan pamięci | Stan zabroniony | Realizacja na stanowisku |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|
| **RS-NAND** | $\overline{S}, \overline{R}$ | Niski (0 V) | Asynchroniczny | $\overline{S}=1, \overline{R}=1$ | $\overline{S}=\overline{R}=0 \implies Q=\overline{Q}=1$ | Bramki NAND (Panel 36 / 7400) |
| **RS-NOR** | $S, R$ | Wysoki (+5 V) | Asynchroniczny | $S=0, R=0$ | $S=1, R=1 \implies Q=\overline{Q}=0$ | Bramki NOR (Panel 36 / 7402) |
| **D Flip-Flop** | $D, C$ | Zbocze $\uparrow$ | Zboczem narastającym | Brak impulsu C | $\overline{S}=\overline{R}=0$ (asynchroniczny) | **Panel 38 (7474)** |
| **JK Flip-Flop** | $J, K, C$ | Zbocze $\downarrow$ | Dwustopniowe ($\downarrow$) | $J=0, K=0$ | $\overline{S}=\overline{R}=0$ (asynchroniczny) | **Panel 37 (JK-MS / 7476)** |

---
*Laboratorium Teoria Układów Cyfrowych (TUC) — Ćwiczenie 3.*
"""

def generate_html_content():
    svg_zad1 = read_svg("zad1_jk_wyzwalanie.svg")
    svg_zad2 = read_svg("zad2_d_wyzwalanie.svg")
    svg_zad3 = read_svg("zad3_d_asynchroniczne.svg")
    svg_zad4 = read_svg("zad4_jk_asynchroniczne.svg")
    svg_zad5 = read_svg("zad5_rs_nand.svg")
    svg_zad6 = read_svg("zad6_rs_nor.svg")

    template = r"""<!DOCTYPE html>
<html lang="pl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>TUC Lab 3 — Elementarne automaty sekwencyjne</title>
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.8/dist/katex.min.css">
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.8/dist/katex.min.js"></script>
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.8/dist/contrib/auto-render.min.js"
    onload="renderMathInElement(document.body, {delimiters: [{left: '$$', right: '$$', display: true}, {left: '$', right: '$', display: false}]});"></script>
  <style>
    :root {
      --primary: #1d3557;
      --primary-light: #457b9d;
      --accent: #e63946;
      --bg: #f8fafc;
      --card-bg: #ffffff;
      --text: #2b2d42;
      --border: #e2e8f0;
      --one-bg: #dcfce7;
      --one-text: #166534;
      --zero-bg: #f1f5f9;
      --zero-text: #475569;
      --forbid-bg: #fee2e2;
      --forbid-text: #991b1b;
    }
    body {
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      line-height: 1.6;
      color: var(--text);
      background-color: var(--bg);
      margin: 0;
      padding: 25px;
    }
    .container { max-width: 1140px; margin: 0 auto; }
    header {
      background: linear-gradient(135deg, #1d3557, #457b9d);
      color: white;
      padding: 35px 40px;
      border-radius: 14px;
      margin-bottom: 25px;
      box-shadow: 0 4px 15px rgba(0,0,0,0.08);
    }
    header h1 { margin: 0 0 10px 0; font-size: 28px; }
    header p { margin: 0; font-size: 15px; opacity: 0.92; }
    .badge {
      display: inline-block;
      background: rgba(255,255,255,0.22);
      padding: 4px 12px;
      border-radius: 20px;
      font-size: 13px;
      margin-top: 12px;
    }
    .nav-toc {
      background: white; padding: 22px 28px; border-radius: 10px; border: 1px solid var(--border); margin-bottom: 30px;
      box-shadow: 0 2px 6px rgba(0,0,0,0.03);
    }
    .nav-toc h3 { margin-top: 0; color: var(--primary); font-size: 17px; border-bottom: 1px solid var(--border); padding-bottom: 8px; }
    .nav-toc ul { list-style-type: none; padding-left: 0; display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 10px; margin-bottom: 0; }
    .nav-toc a { color: var(--primary-light); text-decoration: none; font-weight: 500; font-size: 14.5px; display: flex; align-items: center; }
    .nav-toc a:hover { color: var(--accent); text-decoration: underline; }
    .card {
      background: var(--card-bg);
      border-radius: 12px;
      padding: 32px;
      margin-bottom: 35px;
      border: 1px solid var(--border);
      box-shadow: 0 2px 8px rgba(0,0,0,0.04);
    }
    .card h2 { color: var(--primary); border-bottom: 2px solid var(--border); padding-bottom: 12px; margin-top: 0; font-size: 22px; }
    .card h3 { color: var(--primary-light); margin-top: 25px; margin-bottom: 10px; font-size: 18px; }
    table.data-table { width: 100%; border-collapse: collapse; margin: 18px 0; font-size: 14px; background: white; }
    table.data-table th, table.data-table td { padding: 10px 14px; border: 1px solid var(--border); text-align: center; }
    table.data-table th { background: #edf2f7; color: var(--primary); font-weight: 600; }
    table.data-table tr:hover { background-color: #f8fafc; }
    .state-one { background: var(--one-bg); color: var(--one-text); font-weight: bold; }
    .state-zero { background: var(--zero-bg); color: var(--zero-text); font-weight: bold; }
    .state-forbid { background: var(--forbid-bg); color: var(--forbid-text); font-weight: bold; }
    .schematic-box {
      background: white; border: 1px solid var(--border); border-radius: 10px;
      padding: 16px; margin: 22px 0; text-align: center; overflow-x: auto;
      box-shadow: 0 1px 4px rgba(0,0,0,0.04);
    }
    .formula-box {
      background: #f8fafc; border-left: 4px solid var(--primary-light);
      padding: 14px 20px; border-radius: 4px; margin: 16px 0; font-size: 15px;
    }
    .alert-source {
      background: #fefce8; border-left: 4px solid #ca8a04; padding: 14px 18px;
      border-radius: 6px; font-size: 14px; color: #713f12; margin: 18px 0; font-style: italic;
    }
    .alert-source strong { font-style: normal; color: #854d0e; display: block; margin-bottom: 4px; }
    .alert-info {
      background: #eff6ff; border-left: 4px solid #3b82f6; padding: 14px 18px;
      border-radius: 6px; font-size: 14px; color: #1e40af; margin: 18px 0;
    }
    .alert-warning {
      background: #fef2f2; border-left: 4px solid #ef4444; padding: 14px 18px;
      border-radius: 6px; font-size: 14px; color: #991b1b; margin: 18px 0;
    }
    .alert-success {
      background: #f0fdf4; border-left: 4px solid #22c55e; padding: 14px 18px;
      border-radius: 6px; font-size: 14px; color: #166534; margin: 18px 0;
    }
    .step-box {
      background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px;
      padding: 18px 22px; margin: 15px 0;
    }
    .step-box h4 { margin: 0 0 8px 0; color: #1d3557; font-size: 15px; }
    pre.ascii-pin {
      background: #0f172a; color: #f8fafc; padding: 16px 20px; border-radius: 8px;
      font-family: "Cascadia Code", Consolas, Monaco, monospace; font-size: 12.5px;
      line-height: 1.45; overflow-x: auto;
    }
    footer {
      text-align: center; color: #94a3b8; font-size: 13px; margin: 40px 0 20px 0;
    }
  </style>
</head>
<body>
<div class="container">

<header>
  <h1>TUC Lab 3 — Elementarne automaty sekwencyjne</h1>
  <p>Kompletne opracowanie teoretyczne, rozwiązania zadań laboratoryjnych, schematy ideowe i wektorowe wykresy czasowe</p>
  <div class="badge">Teoria Układów Cyfrowych (TUC) — Laboratorium</div>
</header>

<div class="card" style="background: #fefce8; border: 1px solid #fef08a;">
  <h2 style="color: #854d0e; border-bottom-color: #fef08a; margin-top: 0;">Treść zadań z oficjalnej instrukcji ćwiczenia (źródło)</h2>
  <div style="font-size: 14px; color: #713f12; line-height: 1.7;">
    <p><strong>Elementy dostępne do realizacji układu:</strong><br>
    a) przyciski (zadajniki) dla wejść, przez co rozumie się również sygnał zegara systemowego,<br>
    b) bramki logiczne,<br>
    c) okablowanie,<br>
    d) diody sygnalizujące znajdują się zarówno przy przyciskach jak i przy wyjściach elementów logicznych, nie stosuje się więc dodatkowych zestawów dla pokazania stanu wyjść z układu,<br>
    e) przerzutniki synchroniczne typu D lub JK.</p>
    
    <p><strong>Zadania do realizacji podczas ćwiczenia:</strong></p>
    <ol style="margin-bottom: 0;">
      <li><strong>Zadanie 1:</strong> <em>Rozpoznaj sposób wyzwalania dla przerzutnika synchronicznego JK (wyzwalanie poziomem, zboczem, dwustopniowe, dwustopniowe z problemami „łapania 1” i „łapania 0”). Przygotuj wykresy czasowe umożliwiające rozpoznanie trybu wyzwalania.</em></li>
      <li><strong>Zadanie 2:</strong> <em>Rozpoznaj sposób wyzwalania dla przerzutnika synchronicznego D (wyzwalanie poziomem, zboczem, dwustopniowe, dwustopniowe z problemami „łapania 1” i „łapania 0”). Przygotuj wykresy czasowe umożliwiające rozpoznanie trybu wyzwalania.</em></li>
      <li><strong>Zadanie 3:</strong> <em>Wykorzystując jedynie asynchroniczne wejścia do przerzutnika synchronicznego typu D rozpoznaj poziom ich aktywności oraz które z nich jest dominujące. Przygotuj wykresy czasowe umożliwiające uzyskanie odpowiedzi na postawione pytania.</em></li>
      <li><strong>Zadanie 4:</strong> <em>Wykorzystując jedynie asynchroniczne wejścia do przerzutnika synchronicznego typu JK rozpoznaj poziom ich aktywności oraz które z nich jest dominujące. Przygotuj wykresy czasowe umożliwiające uzyskanie odpowiedzi na postawione pytania.</em></li>
      <li><strong>Zadanie 5:</strong> <em>Dla przerzutnika zbudowanego z połączenia dwóch bramek NAND narysuj wykres czasowy ilustrujący zachowanie układu. W oparciu o wykres określ poziom aktywności wejść, oraz które z nich ma charakter dominujący.</em></li>
      <li><strong>Zadanie 6:</strong> <em>Dla przerzutnika zbudowanego z połączenia dwóch bramek NOR narysuj wykres czasowy ilustrujący zachowanie układu. W oparciu o wykres określ poziom aktywności wejść, oraz które z nich ma charakter dominujący.</em></li>
    </ol>
  </div>
</div>

<nav class="nav-toc">
  <h3>Spis treści ćwiczenia:</h3>
  <ul>
    <li><a href="#teoria">1. Podstawy automatów sekwencyjnych</a></li>
    <li><a href="#zad1">2. Zadanie 1: Wyzwalanie przerzutnika JK (Panel 37)</a></li>
    <li><a href="#zad2">3. Zadanie 2: Wyzwalanie przerzutnika D (Panel 38)</a></li>
    <li><a href="#zad3">4. Zadanie 3: Asynchroniczne wejścia przerzutnika D (Panel 38)</a></li>
    <li><a href="#zad4">5. Zadanie 4: Asynchroniczne wejścia przerzutnika JK (Panel 37)</a></li>
    <li><a href="#zad5">6. Zadanie 5: Przerzutnik RS na bramkach NAND</a></li>
    <li><a href="#zad6">7. Zadanie 6: Przerzutnik RS na bramkach NOR</a></li>
    <li><a href="#cheat_sheet">8. Ściągawka TTL i zestawienie paneli</a></li>
  </ul>
</nav>

<!-- SEKCJA 1: TEORIA -->
<section class="card" id="teoria">
  <h2>1. Wprowadzenie teoretyczne — Podstawy sekwencyjne</h2>
  <p>Automat sekwencyjny charakteryzuje się obecnością <strong>sprzężenia zwrotnego i pamięci stanu wewnętrznego</strong>. W odróżnieniu od układu kombinacyjnego, stan wyjść w chwili $t$ zależy zarówno od aktualnych sygnałów wejściowych $X(t)$, jak i od stanu wewnętrznego automatu $Q(t)$:</p>
  
  <div class="formula-box">
    $$Q(t+1) = \delta(X(t), Q(t)) \quad \text{— funkcja przejść (nowy stan pamięci)}$$
    $$Y(t) = \lambda(X(t), Q(t)) \quad \text{— model Mealy'ego (wyjście zależy od wejść i stanu)}$$
    $$Y(t) = \lambda(Q(t)) \quad \text{— model Moore'a (wyjście zależy wyłącznie od bieżącego stanu)}$$
  </div>

  <h3>Klasyfikacja elementów pamiętających:</h3>
  <ul>
    <li><strong>Wyzwalanie poziomem:</strong> Układ reaguje na wejścia informacyjne przez cały czas trwania aktywnego poziomu zegara ($C=1$). W tym przedziale układ jest <em>przezroczysty</em> (ang. <em>transparent</em>).</li>
    <li><strong>Wyzwalanie zboczem:</strong> Układ przepisuje informację wyłącznie w momencie dynamicznego przejścia napięcia:
      <ul>
        <li><strong>Zbocze narastające ($\uparrow$):</strong> przejście ze stanu $0 \to 1$ ($0\text{ V} \to 5\text{ V}$).</li>
        <li><strong>Zbocze opadające ($\downarrow$):</strong> przejście ze stanu $1 \to 0$ ($5\text{ V} \to 0\text{ V}$).</li>
      </ul>
    </li>
    <li><strong>Wyzwalanie dwustopniowe (z problemem „łapania 1” i „łapania 0”):</strong> Układ dwustopniowy (Master-Slave na Panelu 37 JK-MS). W pierwszym stopniu pobiera stan wejść przy $C=1$, a w drugim stopniu (zbocze opadające $C \to 0$) przepisuje go na wyjście.</li>
  </ul>
</section>

<!-- SEKCJA 2: ZADANIE 1 (JK) -->
<section class="card" id="zad1">
  <h2>Zadanie 1: Rozpoznanie trybu wyzwalania przerzutnika JK (Panel 37)</h2>
  
  <div class="alert-source">
    <strong>Polecenie ze źródła (instrukcja laboratoryjna):</strong>
    „1. Rozpoznaj sposób wyzwalania dla przerzutnika synchronicznego JK (wyzwalanie poziomem, zboczem, dwustopniowe, dwustopniowe z problemami „łapania 1” i „łapania 0”). Przygotuj wykresy czasowe umożliwiające rozpoznanie trybu wyzwalania.”
  </div>

  <div class="formula-box">
    <strong>Równanie charakterystyczne przerzutnika JK:</strong>
    $$Q(t+1) = J \cdot \overline{Q}(t) + \overline{K} \cdot Q(t)$$
  </div>

  <table class="data-table">
    <thead>
      <tr><th>Wejście $J$</th><th>Wejście $K$</th><th>Stan $Q(t+1)$</th><th>Opis działania</th><th>Funkcja logiczna</th></tr>
    </thead>
    <tbody>
      <tr><td>0</td><td>0</td><td>$Q(t)$</td><td>Brak zmiany stanu</td><td><strong>PAMIĘĆ</strong></td></tr>
      <tr><td>0</td><td>1</td><td class="state-zero">0</td><td>Wymuszenie stanu niskiego</td><td><strong>KASOWANIE (Reset)</strong></td></tr>
      <tr><td>1</td><td>0</td><td class="state-one">1</td><td>Wymuszenie stanu wysokiego</td><td><strong>USTAWIENIE (Set)</strong></td></tr>
      <tr><td>1</td><td>1</td><td>$\overline{Q}(t)$</td><td>Zmiana stanu na przeciwny</td><td><strong>PRZEŁĄCZANIE (Toggle)</strong></td></tr>
    </tbody>
  </table>

  <h3>Wykres czasowy rozróżniający tryby wyzwalania:</h3>
  <div class="schematic-box">
    __SVG_ZAD1__
  </div>

  <h3>Procedura weryfikacji na stanowisku laboratoryjnym (Panel 37 + 35):</h3>
  <div class="step-box">
    <h4>Połączenie wstępne:</h4>
    <p>Połącz wejścia $\overline{S}$ i $\overline{R}$ na Panelu 37 z czerwoną szyną <strong>`1` (+5V)</strong>, aby dezaktywować wymuszenia asynchroniczne.</p>
  </div>
  <div class="step-box">
    <h4>Krok 1: Test zbocza vs poziomu (wykrycie zatrzasku)</h4>
    <p>Ustaw na wejściu zegarowym stały stan wysoki ($C = 1$). Zmieniaj wejścia $J$ i $K$ ($0 \leftrightarrow 1$):</p>
    <ul>
      <li>Dioda $Q$ nie reaguje na zmiany $J$ i $K$ przy stałym poziomie $C=1 \implies$ <strong>układ jest wyzwalany zboczem zegarowym lub dwustopniowo</strong> (wykluczono wyzwalanie poziomem).</li>
    </ul>
  </div>

  <div class="step-box">
    <h4>Krok 2: Test polaryzacji zbocza zegara ($\uparrow$ vs $\downarrow$)</h4>
    <p>Ustaw $Q=0$, a następnie wejścia informacyjne $J=1, K=0$. Użyj monostabilnego przycisku zegarowego:</p>
    <ul>
      <li>W momencie <strong>wciśnięcia przycisku</strong> ($0 \to 1$) dioda $Q$ nie zapala się.</li>
      <li>Dioda $Q$ zapala się dopiero w momencie <strong>zwolnienia przycisku</strong> ($1 \to 0$) $\implies$ <strong>zbocze opadające ($\downarrow$)</strong>!</li>
      <li>Potwierdza to symbol $\circ\vartriangleright$ na Panelu 37 (kółko negacji przed trójkątem dynamicznym).</li>
    </ul>
  </div>

  <div class="step-box">
    <h4>Krok 3: Test wyzwalania dwustopniowego z problemem „łapania 1” (Panel 37 JK-MS)</h4>
    <p>Ustaw $Q=0, K=0$. Wciśnij i trzymaj przycisk zegara ($C = 1$). W trakcie trzymania podaj krótki impuls $J=1$ ($0 \to 1 \to 0$), po czym puść przycisk zegara ($1 \to 0$):</p>
    <ul>
      <li>Dioda $Q$ zmienia stan na 1 mimo, że w chwili zbocza opadającego $J$ miało wartość 0 $\implies$ <strong>wyzwalanie dwustopniowe z problemem „łapania 1”</strong>.</li>
    </ul>
  </div>
</section>

<!-- SEKCJA 3: ZADANIE 2 (D) -->
<section class="card" id="zad2">
  <h2>Zadanie 2: Rozpoznanie trybu wyzwalania przerzutnika D (Panel 38)</h2>
  
  <div class="alert-source">
    <strong>Polecenie ze źródła (instrukcja laboratoryjna):</strong>
    „2. Rozpoznaj sposób wyzwalania dla przerzutnika synchronicznego D (wyzwalanie poziomem, zboczem, dwustopniowe, dwustopniowe z problemami „łapania 1” i „łapania 0”). Przygotuj wykresy czasowe umożliwiające rozpoznanie trybu wyzwalania.”
  </div>

  <div class="formula-box">
    <strong>Równanie charakterystyczne przerzutnika D:</strong>
    $$Q(t+1) = D$$
  </div>

  <table class="data-table">
    <thead>
      <tr><th>Wejście informacyjne $D$</th><th>Stan wyjścia $Q(t+1)$</th><th>Działanie</th></tr>
    </thead>
    <tbody>
      <tr><td>0</td><td class="state-zero">0</td><td>Przepisanie zera (Kasowanie)</td></tr>
      <tr><td>1</td><td class="state-one">1</td><td>Przepisanie jedynki (Ustawienie)</td></tr>
    </tbody>
  </table>

  <h3>Wykres czasowy identyfikacji architektury przerzutnika D:</h3>
  <div class="schematic-box">
    __SVG_ZAD2__
  </div>

  <h3>Procedura identyfikacji na Panelu 38:</h3>
  <div class="step-box">
    <h4>Połączenie wstępne:</h4>
    <p>Podłącz $\overline{S}$ i $\overline{R}$ do `1` (+5V) na Panelu 38.</p>
  </div>
  <div class="step-box">
    <h4>Krok 1: Test przezroczystości (wyzwalanie poziomem vs zboczem)</h4>
    <p>Podaj $C = 1$ na stałe. Przełączaj wejście $D$ ($0 \leftrightarrow 1$). Wyjście $Q$ nie reaguje $\implies$ badany układ to <strong>przerzutnik wyzwalany zboczem</strong>, a nie poziomem.</p>
  </div>
  <div class="step-box">
    <h4>Krok 2: Test polaryzacji zbocza (zbocze narastające)</h4>
    <p>Ustaw $D=1$ przy zgaszonym $Q=0$. Wciśnij przycisk zegara:</p>
    <ul>
      <li>Zapalenie diody następuje natychmiast w chwili wciśnięcia przycisku ($0 \to 1$) $\implies$ <strong>zbocze narastające ($\uparrow$) — standardowy układ na Panelu 38</strong>.</li>
      <li>Potwierdza to symbol czystego trójkąta $\vartriangleright$ przy wejściu $C$ na Panelu 38.</li>
    </ul>
  </div>

  <div class="alert-success">
    <strong>Brak problemu „łapania 1”:</strong><br>
    W przerzutniku D wejście danych steruje symetrycznie obiema gałęziami ($S$ i $R$) poprzez inwerter wewnętrzny ($D$ oraz $\overline{D}$). Każda zmiana sygnału $D$ natychmiast zmienia polaryzację obu gałęzi wewnętrznych, wykluczając asymetryczne "uwięzienie" impulsu jedynki.
  </div>
</section>

<!-- SEKCJA 4: ZADANIE 3 (ASYNC D) -->
<section class="card" id="zad3">
  <h2>Zadanie 3: Asynchroniczne wejścia w przerzutniku D (Panel 38)</h2>
  
  <div class="alert-source">
    <strong>Polecenie ze źródła (instrukcja laboratoryjna):</strong>
    „3. Wykorzystując jedynie asynchroniczne wejścia do przerzutnika synchronicznego typu D rozpoznaj poziom ich aktywności oraz które z nich jest dominujące. Przygotuj wykresy czasowe umożliwiające uzyskanie odpowiedzi na postawione pytania.”
  </div>

  <h3>Wykres czasowy badania wejść asynchronicznych:</h3>
  <div class="schematic-box">
    __SVG_ZAD3__
  </div>

  <h3>Odpowiedzi na pytania z instrukcji:</h3>
  <div class="step-box">
    <h4>1. Poziom aktywności wejść ($\overline{S}$ i $\overline{R}$ na Panelu 38):</h4>
    <p>Wejścia $\overline{S}$ ($\overline{\text{PRESET}}$) i $\overline{R}$ ($\overline{\text{CLEAR}}$) są <strong>aktywne poziomem niskim (stanem logicznym 0 / 0 V / zwarcie do masy)</strong>, co symbolizuje kółko inwersji na panelu. Stanem spoczynku (normalna praca) jest stan wysoki: $\overline{S} = 1, \overline{R} = 1$ (+5V).</p>
  </div>

  <div class="step-box">
    <h4>2. Nadrzędność (priorytet) względem zegara C:</h4>
    <p>Wejścia asynchroniczne posiadają <strong>bezwzględny priorytet nad wejściami synchronicznymi ($D, C$)</strong>. Podanie 0 na $\overline{S}$ lub $\overline{R}$ natychmiast wymusza stan wyjścia, całkowicie ignorując zegar taktujący.</p>
  </div>

  <div class="step-box">
    <h4>3. Które wejście jest dominujące przy $\overline{S} = 0$ i $\overline{R} = 0$?</h4>
    <p>W standardowym przerzutniku 7474 na Panelu 38:</p>
    <ul>
      <li>Podanie obu zer jednocześnie wymusza stan fizyczny: <span class="state-forbid">Q = 1 oraz ~Q = 1</span> (utrata komplementarności wyjść!).</li>
      <li>Żadne z wejść <strong>nie dominuje logicznie</strong> w czasie trwania pobudzenia.</li>
      <li>O stanie ustalonym po powrocie decyduje <strong>kolejność zwalniania wejść</strong>:
        <ul>
          <li>Wcześniejsze zwolnienie $\overline{S} \to 1$ (przy trzymanym $\overline{R}=0$) $\implies$ ustala się <strong>$Q=0$ (kasowanie)</strong>.</li>
          <li>Wcześniejsze zwolnienie $\overline{R} \to 1$ (przy trzymanym $\overline{S}=0$) $\implies$ ustala się <strong>$Q=1$ (ustawienie)</strong>.</li>
        </ul>
      </li>
      <li>Jednoczesne zwolnienie obu sygnałów prowadzi do <strong>hazardu i metastabilności</strong>. Stan ten jest stanem zabronionym!</li>
    </ul>
  </div>
</section>

<!-- SEKCJA 5: ZADANIE 4 (ASYNC JK - KOMPLETNIE ROZWINIĘTE) -->
<section class="card" id="zad4">
  <h2>Zadanie 4: Asynchroniczne wejścia w przerzutniku JK (Panel 37)</h2>
  
  <div class="alert-source">
    <strong>Polecenie ze źródła (instrukcja laboratoryjna):</strong>
    „4. Wykorzystując jedynie asynchroniczne wejścia do przerzutnika synchronicznego typu JK rozpoznaj poziom ich aktywności oraz które z nich jest dominujące. Przygotuj wykresy czasowe umożliwiające uzyskanie odpowiedzi na postawione pytania.”
  </div>

  <div class="alert-info">
    <strong>Stanowisko i podłączenie aparatury (Panel 37 + Panel 35):</strong><br>
    W przerzutniku JK-MS na <strong>Panelu 37</strong> wejścia asynchroniczne to górne gniazdo <strong>$\overline{S}$</strong> (ustawienie) oraz dolne gniazdo <strong>$\overline{R}$</strong> (kasowanie). Zgodnie z poleceniem zadania, badanie wykonuje się <strong>wyłącznie przy użyciu wejść asynchronicznych</strong> — wejścia synchroniczne $J, K$ oraz zegar $C$ nie biorą udziału w sterowaniu (pozostają niepodłączone lub zwarte do 0V). Gniazda $\overline{S}$ i $\overline{R}$ łączymy z wyjściami $Z$ zadajników 1 i 2 na <strong>Panelu 35</strong>.
  </div>

  <h3>Wykres czasowy badania asynchronicznych wejść przerzutnika JK:</h3>
  <div class="schematic-box">
    __SVG_ZAD4__
  </div>

  <h3>Tabela stanów wejść asynchronicznych w przerzutniku JK:</h3>
  <table class="data-table">
    <thead>
      <tr><th>Wejście $\overline{S}$ (Zadajnik 1)</th><th>Wejście $\overline{R}$ (Zadajnik 2)</th><th>Wyjście $Q(t+1)$</th><th>Wyjście $\overline{Q}(t+1)$</th><th>Stan automatu</th><th>Opis zachowania na panelu</th></tr>
    </thead>
    <tbody>
      <tr><td>1 (+5V)</td><td>1 (+5V)</td><td>$Q(t)$</td><td>$\overline{Q}(t)$</td><td><strong>PAMIĘĆ</strong></td><td>Stan spoczynkowy; brak wymuszenia asynchronicznego.</td></tr>
      <tr><td>0 (GND)</td><td>1 (+5V)</td><td class="state-one">1</td><td class="state-zero">0</td><td><strong>USTAWIENIE (SET)</strong></td><td>Dioda $Q$ zapala się natychmiast bez udziału zegara $C$.</td></tr>
      <tr><td>1 (+5V)</td><td>0 (GND)</td><td class="state-zero">0</td><td class="state-one">1</td><td><strong>KASOWANIE (RESET)</strong></td><td>Dioda $Q$ gaśnie, dioda $\overline{Q}$ zapala się.</td></tr>
      <tr><td>0 (GND)</td><td>0 (GND)</td><td class="state-forbid">1*</td><td class="state-forbid">1*</td><td class="state-forbid">STAN ZABRONIONY</td><td>Świecą OBIE diody naraz! Wyjścia przestają być komplementarne.</td></tr>
    </tbody>
  </table>

  <h3>Szczegółowe odpowiedzi na pytania postawione w poleceniu 4:</h3>

  <div class="step-box">
    <h4>1. Jaki jest poziom aktywności wejść asynchronicznych $\overline{S}$ i $\overline{R}$?</h4>
    <p>Wejścia asynchroniczne przerzutnika JK są <strong>aktywne poziomem niskim (stanem logicznym 0 / 0 V / zwarcie do masy)</strong>:</p>
    <ul>
      <li>Potwierdza to obecność kółka inwersji przy wyprowadzeniach $\overline{S}$ i $\overline{R}$ na symbolu Panelu 37.</li>
      <li>Gdy na wejściach panuje stan wysoki ($\overline{S} = 1, \overline{R} = 1$, czyli połączenie z +5V), wejścia są nieaktywne (stan spoczynkowy).</li>
      <li>Zwarcie wejścia $\overline{S}$ do masy (0 V) bezwarunkowo wymusza stan $Q = 1$.</li>
      <li>Zwarcie wejścia $\overline{R}$ do masy (0 V) bezwarunkowo wymusza stan $Q = 0$.</li>
    </ul>
  </div>

  <div class="step-box">
    <h4>2. Nadrzędność względem wejść synchronicznych ($J, K, C$):</h4>
    <p>Wejścia asynchroniczne mają <strong>bezwzględny priorytet nad wejściami synchronicznymi</strong>:</p>
    <ul>
      <li>W architekturze dwustopniowej JK-MS sygnały $\overline{S}$ i $\overline{R}$ wysterowują bezpośrednio bramki wewnętrznych zatrzasków (zarówno Master, jak i Slave), z pominięciem układu bramkowania wejściowego.</li>
      <li>Ustawienie lub kasowanie asynchroniczne zachodzi <strong>natychmiastowo</strong> w chwili pojawienia się zera, całkowicie ignorując stan linii $J, K$ oraz taktowanie zegara $C$.</li>
    </ul>
  </div>

  <div class="step-box">
    <h4>3. Które wejście jest dominujące?</h4>
    <p>Badanie przeprowadzamy przez jednoczesne podanie stanu aktywnego na oba wejścia: $\overline{S} = 0$ oraz $\overline{R} = 0$:</p>
    <ul>
      <li><strong>W trakcie trwania pobudzenia ($\overline{S}=0, \overline{R}=0$):</strong>  
        Na wyjściach ustala się stan fizyczny: <span class="state-forbid">Q = 1 oraz ~Q = 1</span>.  
        Obie diody LED na panelu świecą się jednocześnie. Wynika to z faktu, że obie wewnętrzne bramki otrzymują zero na wejściu dominującym.  
        <strong>Wniosek: Żadne z wejść nie dominuje logicznie nad drugim w czasie trwania pobudzenia.</strong></li>
      <li><strong>Podczas powrotu do stanu spoczynkowego (dominacja czasowa po zwolnieniu):</strong>  
        O tym, jaki stan ustali się w pamięci przerzutnika, decyduje wyłącznie <strong>kolejność powrotu wejść do stanu 1</strong>:
        <ol>
          <li>Gdy najpierw zwolnimy $\overline{S}$ ($0 \to 1$), a wejście $\overline{R}$ nadal trzymamy w stanie 0 $\implies$ układ przechodzi przez stan $\overline{S}=1, \overline{R}=0$, ustalając końcowy stan <strong>$Q = 0$ (kasowanie)</strong>. Dominuje wejście $\overline{R}$ zwolnione jako drugie!</li>
          <li>Gdy najpierw zwolnimy $\overline{R}$ ($0 \to 1$), a wejście $\overline{S}$ nadal trzymamy w stanie 0 $\implies$ układ przechodzi przez stan $\overline{S}=0, \overline{R}=1$, ustalając końcowy stan <strong>$Q = 1$ (ustawienie)</strong>. Dominuje wejście $\overline{S}$ zwolnione jako drugie!</li>
          <li>Gdy oba wejścia zostaną zwolnione idealnie jednocześnie ($\overline{S}: 0 \to 1$ oraz $\overline{R}: 0 \to 1$) $\implies$ wewnątrz układu dochodzi do <strong>wyścigu bramek (hazardu)</strong>, a stan wyjścia staje się losowy lub układ wpada w oscylacje. Z tego powodu stan $\overline{S}=0, \overline{R}=0$ jest <strong>stanem zabronionym w projektowaniu</strong>.</li>
        </ol>
      </li>
    </ul>
  </div>
</section>

<!-- SEKCJA 6: ZADANIE 5 (RS-NAND) -->
<section class="card" id="zad5">
  <h2>Zadanie 5: Przerzutnik asynchroniczny RS na dwóch bramkach NAND</h2>
  
  <div class="alert-source">
    <strong>Polecenie ze źródła (instrukcja laboratoryjna):</strong>
    „5. Dla przerzutnika zbudowanego z połączenia dwóch bramek NAND narysuj wykres czasowy ilustrujący zachowanie układu. W oparciu o wykres określ poziom aktywności wejść, oraz które z nich ma charakter dominujący.”
  </div>

  <div class="formula-box">
    <strong>Równania logiczne automatu:</strong>
    $$Q = \overline{\overline{S} \cdot \overline{Q}} = S + \overline{\overline{Q}}$$
    $$\overline{Q} = \overline{\overline{R} \cdot Q} = R + \overline{Q}$$
  </div>

  <table class="data-table">
    <thead>
      <tr><th>Wejście $\overline{S}$</th><th>Wejście $\overline{R}$</th><th>Wyjście $Q(t+1)$</th><th>Wyjście $\overline{Q}(t+1)$</th><th>Stan automatu</th></tr>
    </thead>
    <tbody>
      <tr><td>1</td><td>1</td><td>$Q(t)$</td><td>$\overline{Q}(t)$</td><td><strong>PAMIĘĆ (Stan spoczynkowy)</strong></td></tr>
      <tr><td>0</td><td>1</td><td class="state-one">1</td><td class="state-zero">0</td><td><strong>USTAWIENIE (SET)</strong></td></tr>
      <tr><td>1</td><td>0</td><td class="state-zero">0</td><td class="state-one">1</td><td><strong>KASOWANIE (RESET)</strong></td></tr>
      <tr><td>0</td><td>0</td><td class="state-forbid">1*</td><td class="state-forbid">1*</td><td class="state-forbid">STAN ZABRONIONY (Hazard przy powrocie)</td></tr>
    </tbody>
  </table>

  <h3>Schemat ideowy, wyprowadzenia i wykres czasowy:</h3>
  <div class="schematic-box">
    __SVG_ZAD5__
  </div>

  <h3>Odpowiedzi na pytania z polecenia:</h3>
  <ul>
    <li><strong>Poziom aktywny wejść:</strong> Niski ($0\text{ V}$ / stan logiczny 0). Zero na wejściu bramki NAND bezwarunkowo wymusza jedynkę na wyjściu ($\text{NAND}(0, x) = 1$).</li>
    <li><strong>Sygnał dominujący:</strong> <strong>Zero logiczne (0) dominuje</strong> nad sygnałem sprzężenia zwrotnego.</li>
    <li><strong>Realizacja na bramkach 7400 (Quad 2-Input NAND):</strong>
      <ul>
        <li><strong>Bramka 1 (SET):</strong> Pin 1 = Wejście $\overline{S}$, Pin 2 = Sprzężenie z wyjścia $\overline{Q}$ (Pin 6), Pin 3 = Wyjście $Q$.</li>
        <li><strong>Bramka 2 (RESET):</strong> Pin 4 = Sprzężenie z wyjścia $Q$ (Pin 3), Pin 5 = Wejście $\overline{R}$, Pin 6 = Wyjście $\overline{Q}$.</li>
        <li><strong>Zasilanie:</strong> Pin 7 = GND ($0\text{ V}$), Pin 14 = VCC ($+5\text{ V}$).</li>
      </ul>
    </li>
  </ul>
</section>

<!-- SEKCJA 7: ZADANIE 6 (RS-NOR) -->
<section class="card" id="zad6">
  <h2>Zadanie 6: Przerzutnik asynchroniczny RS na dwóch bramkach NOR</h2>
  
  <div class="alert-source">
    <strong>Polecenie ze źródła (instrukcja laboratoryjna):</strong>
    „6. Dla przerzutnika zbudowanego z połączenia dwóch bramek NOR narysuj wykres czasowy ilustrujący zachowanie układu. W oparciu o wykres określ poziom aktywności wejść, oraz które z nich ma charakter dominujący.”
  </div>

  <div class="alert-warning">
    <strong>UWAGA ARCHITEKTONICZNA:</strong> W przerzutniku RS-NOR górna bramka generująca wyjście $Q$ jest bramką <strong>RESET (wejście R)</strong>, a dolna bramka generująca $\overline{Q}$ jest bramką <strong>SET (wejście S)</strong>!
  </div>

  <div class="formula-box">
    <strong>Równania logiczne automatu:</strong>
    $$Q = \overline{R + \overline{Q}} = \overline{R} \cdot Q$$
    $$\overline{Q} = \overline{S + Q} = \overline{S} \cdot \overline{Q}$$
  </div>

  <table class="data-table">
    <thead>
      <tr><th>Wejście $S$</th><th>Wejście $R$</th><th>Wyjście $Q(t+1)$</th><th>Wyjście $\overline{Q}(t+1)$</th><th>Stan automatu</th></tr>
    </thead>
    <tbody>
      <tr><td>0</td><td>0</td><td>$Q(t)$</td><td>$\overline{Q}(t)$</td><td><strong>PAMIĘĆ (Stan spoczynkowy)</strong></td></tr>
      <tr><td>1</td><td>0</td><td class="state-one">1</td><td class="state-zero">0</td><td><strong>USTAWIENIE (SET)</strong></td></tr>
      <tr><td>0</td><td>1</td><td class="state-zero">0</td><td class="state-one">1</td><td><strong>KASOWANIE (RESET)</strong></td></tr>
      <tr><td>1</td><td>1</td><td class="state-forbid">0*</td><td class="state-forbid">0*</td><td class="state-forbid">STAN ZABRONIONY (Hazard przy powrocie)</td></tr>
    </tbody>
  </table>

  <h3>Schemat ideowy, wyprowadzenia i wykres czasowy:</h3>
  <div class="schematic-box">
    __SVG_ZAD6__
  </div>

  <h3>Odpowiedzi na pytania z polecenia:</h3>
  <ul>
    <li><strong>Poziom aktywny wejść:</strong> Wysoki ($+5\text{ V}$ / stan logiczny 1). Jedynka na wejściu bramki NOR bezwarunkowo wymusza zero na wyjściu ($\text{NOR}(1, x) = 0$).</li>
    <li><strong>Sygnał dominujący:</strong> <strong>Jedynka logiczna (1) dominuje</strong> nad sygnałem sprzężenia zwrotnego.</li>
    <li><strong>Nietypowy pinout układu scalonego TTL 7402:</strong>
      <ul>
        <li>W układzie 7402 <strong>WYJŚCIA TO PINY 1, 4, 10, 13</strong>, a wejściami są pary (2,3), (5,6), (8,9), (11,12)!</li>
        <li><strong>Bramka 1 (Górna - RESET):</strong> Pin 1 = Wyjście $Q$, Pin 2 = Wejście $R$, Pin 3 = Sprzężenie z $\overline{Q}$ (Pin 4).</li>
        <li><strong>Bramka 2 (Dolna - SET):</strong> Pin 4 = Wyjście $\overline{Q}$, Pin 5 = Sprzężenie z $Q$ (Pin 1), Pin 6 = Wejście $S$.</li>
        <li><strong>Zasilanie:</strong> Pin 7 = GND ($0\text{ V}$), Pin 14 = VCC ($+5\text{ V}$).</li>
      </ul>
    </li>
  </ul>
</section>

<!-- SEKCJA 8: ŚCIĄGAWKA TTL -->
<section class="card" id="cheat_sheet">
  <h2>8. Ściągawka laboratoryjna (Stanowisko i układy TTL)</h2>

  <table class="data-table">
    <thead>
      <tr><th>Typ przerzutnika</th><th>Wejścia</th><th>Poziom aktywny</th><th>Typ wyzwalania</th><th>Stan pamięci</th><th>Stan zabroniony</th><th>Realizacja na stanowisku</th></tr>
    </thead>
    <tbody>
      <tr><td><strong>RS-NAND</strong></td><td>$\overline{S}, \overline{R}$</td><td>Niski (0 V)</td><td>Asynchroniczny</td><td>$\overline{S}=1, \overline{R}=1$</td><td class="state-forbid">$\overline{S}=\overline{R}=0 \implies Q=\overline{Q}=1$</td><td>Bramki NAND (Panel 36 / 7400)</td></tr>
      <tr><td><strong>RS-NOR</strong></td><td>$S, R$</td><td>Wysoki (+5 V)</td><td>Asynchroniczny</td><td>$S=0, R=0$</td><td class="state-forbid">$S=R=1 \implies Q=\overline{Q}=0$</td><td>Bramki NOR (Panel 36 / 7402)</td></tr>
      <tr><td><strong>D Flip-Flop</strong></td><td>$D, C$</td><td>Zbocze $\uparrow$</td><td>Zboczem narastającym</td><td>Brak impulsu C</td><td>$\overline{S}=\overline{R}=0$ (asynchroniczny)</td><td><strong>Panel 38 (7474)</strong></td></tr>
      <tr><td><strong>JK Flip-Flop</strong></td><td>$J, K, C$</td><td>Zbocze $\downarrow$</td><td>Dwustopniowe ($\downarrow$)</td><td>$J=0, K=0$</td><td>$\overline{S}=\overline{R}=0$ (asynchroniczny)</td><td><strong>Panel 37 (JK-MS / 7476)</strong></td></tr>
    </tbody>
  </table>

  <h3>Rozkład pinów w obudowach DIP (układy laboratoryjne):</h3>
  <pre class="ascii-pin">
        UKŁAD 7400 (NAND)                     UKŁAD 7402 (NOR)
          +---+-+---+                           +---+-+---+
    1A -- | 1 +-+ 14| -- VCC              1Y -- | 1 +-+ 14| -- VCC  <-- WYJŚCIE!
    1B -- | 2     13| -- 4B               1A -- | 2     13| -- 4Y   <-- WEJŚCIE!
    1Y -- | 3     12| -- 4A               1B -- | 3     12| -- 4B   <-- WEJŚCIE!
    2A -- | 4     11| -- 4Y               2Y -- | 4     11| -- 4A
    2B -- | 5     10| -- 3B               2A -- | 5     10| -- 3Y
    2Y -- | 6      9| -- 3A               2B -- | 6      9| -- 3B
   GND -- | 7      8| -- 3Y              GND -- | 7      8| -- 3A
          +---------+                           +---------+

        UKŁAD 7474 (DUAL D EDGE)              UKŁAD 7476 (DUAL JK MS)
          +---+-+---+                           +---+-+---+
  1~CLR --| 1 +-+ 14| -- VCC             1CLK --| 1 +-+ 16| -- 1K
     1D --| 2     13| -- 2~CLR          1~PRE --| 2     15| -- 1Q
   1CLK --| 3     12| -- 2D             1~CLR --| 3     14| -- 1~Q
  1~PRE --| 4     11| -- 2CLK              1J --| 4     13| -- GND
     1Q --| 5     10| -- 2~PRE            VCC --| 5     12| -- 2K
    1~Q --| 6      9| -- 2Q              2CLK --| 6     11| -- 2Q
    GND --| 7      8| -- 2~Q            2~PRE --| 7     10| -- 2~Q
          +---------+                   2~CLR --| 8      9| -- 2J
                                                +---------+
  </pre>
</section>

<footer>
  Teoria Układów Cyfrowych (TUC) — Ćwiczenie 3: Elementarne automaty sekwencyjne
</footer>

</div>
</body>
</html>
"""
    html = template.replace("__SVG_ZAD1__", svg_zad1)
    html = html.replace("__SVG_ZAD2__", svg_zad2)
    html = html.replace("__SVG_ZAD3__", svg_zad3)
    html = html.replace("__SVG_ZAD4__", svg_zad4)
    html = html.replace("__SVG_ZAD5__", svg_zad5)
    html = html.replace("__SVG_ZAD6__", svg_zad6)
    return html

if __name__ == '__main__':
    os.makedirs('lab3', exist_ok=True)
    with open('lab3/Rozwiazania_Cwiczenie_3.md', 'w', encoding='utf-8') as f:
        f.write(generate_markdown())
    print("Saved lab3/Rozwiazania_Cwiczenie_3.md")

    with open('lab3/Rozwiazania_Cwiczenie_3.html', 'w', encoding='utf-8') as f:
        f.write(generate_html_content())
    print("Saved lab3/Rozwiazania_Cwiczenie_3.html")
