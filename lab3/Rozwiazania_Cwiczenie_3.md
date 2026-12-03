# TUC Lab 3 — Elementarne automaty sekwencyjne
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
