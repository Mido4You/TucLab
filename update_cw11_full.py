import os

# Load all SVGs
svgs = {}
for name in ['zad1', 'zad2', 'zad3', 'zad1_nand2', 'zad2_nand2', 'zad2_z4_mux8']:
    with open(f'lab11/schematy/{name}.svg', 'r', encoding='utf-8') as f:
        svgs[name] = f.read()

# Load data tables and k-maps from generate_cw11_docs
import generate_cw11_docs as d

k1_md = d.kmap_md(d.k1_dict, ("A1", "A0"), ("B1", "B0"))
k1_html = d.kmap_html(d.k1_dict, ("A1", "A0"), ("B1", "B0"))

k2_md = [d.kmap_md(d.k2_dicts[i]) for i in range(4)]
k2_html = [d.kmap_html(d.k2_dicts[i]) for i in range(4)]

k3_0_md = d.kmap_md(d.k3_dict_x5_0)
k3_1_md = d.kmap_md(d.k3_dict_x5_1)
k3_0_html = d.kmap_html(d.k3_dict_x5_0)
k3_1_html = d.kmap_html(d.k3_dict_x5_1)

# Generate Markdown
print("Building updated Markdown...")
with open('lab11/Rozwiazania_Cwiczenie_11.md', 'w', encoding='utf-8') as f:
    f.write("# Technika Układów Cyfrowych (TUC) — Laboratorium 11\n")
    f.write("## Komutatory: Multipleksery i Demultipleksery (Zadania 1–3)\n")
    f.write("### Opracowanie kompleksowe: warianty standardowe oraz warianty na WYŁĄCZNIE bramkach 2-wejściowych\n\n")
    f.write("Niniejszy dokument zawiera pełne opracowanie teoretyczne i praktyczne do wszystkich zadań z instrukcji laboratoryjnej **Ćwiczenie 11: Komutatory (multipleksery i demultipleksery)**, z uwzględnieniem narzuconych ograniczeń sprzętowych:\n")
    f.write("- **Ograniczenia sprzętowe bazy bramek:** duża liczba bramek **NAND** oraz **NOR**, **1 bramka XOR**, **kilka bramek NOT**.\n")
    f.write("- **Sygnały wejściowe:** podawane z zadajników, dostępne w postaci **prostej oraz zanegowanej** (np. $x_5$ i $\\overline{x_5}$).\n")
    f.write("- **Wariant 2-wejściowy:** realizacja bloków logicznych z wykorzystaniem **wyłącznie bramek 2-wejściowych** (NAND-2 / NOR-2 / XOR-2).\n\n")
    f.write("---\n\n")

    # ==================== ZADANIE 1 ====================
    f.write("## Zadanie 1: Komparator 2-bitowy ($A = B \\to 0, A \\neq B \\to 1$)\n\n")
    f.write("### 1. Treść zadania\n")
    f.write("Przygotuj realizację za pomocą multipleksera 16-bitowego dla układu porównującego dwie liczby binarne 2-bitowe, generujące 0 na wyjściu gdy liczby są równe, oraz 1 w przeciwnym przypadku.\n\n")
    f.write("### 2. Tabela prawdy i postać kanoniczna\n")
    f.write("| $m$ | $A_1$ | $A_0$ | $B_1$ | $B_0$ | $A_{10}$ | $B_{10}$ | $A = B$ | Wyjście $Y$ | Podłączenie wejścia MUX $D_i$ |\n")
    f.write("| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |\n")
    for r in d.t1_rows:
        conn = "**0 (GND)**" if r[8] == 0 else "1 (Vcc)"
        f.write(f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5]} | {r[6]} | {r[7]} | **{r[8]}** | {conn} |\n")

    f.write("\nPostać kanoniczna sumy (mintermów):\n")
    f.write("$$Y = \\sum m(1, 2, 3, 4, 6, 7, 8, 9, 11, 12, 13, 14)$$\n")
    f.write("Zera funkcji: $m \\in \\{0, 5, 10, 15\\}$ (główna przekątna siatki Karnaugha):\n\n")
    f.write(k1_md)

    f.write("\n### 3. Realizacja na MUX 16:1 w strukturze prostej (zgodnie z instrukcją)\n")
    f.write("- **Wejścia adresowe:** $S_3 = A_1, S_2 = A_0, S_1 = B_1, S_0 = B_0$.\n")
    f.write("- **Strob / Enable:** $\\overline{E} = 0$ (GND).\n")
    f.write("- **Wejścia informacyjne:**\n")
    f.write("  - $D_0 = D_5 = D_{10} = D_{15} = 0$ (połączone z GND)\n")
    f.write("  - Pozostałe 12 wejść $D_i = 1$ (połączone z $V_{CC}$)\n")
    f.write("- **Zużycie bramek:** **0 bramek zewnętrznych** (dokładnie 1 układ scalony MUX 16:1).\n\n")
    f.write("![Schemat MUX 16:1 Zadanie 1](schematy/zad1.svg)\n\n")
    f.write("---\n\n")

    # ==================== ZADANIE 2 ====================
    f.write("## Zadanie 2: Układ wielowyjściowy ($Z_1, Z_2, Z_3, Z_4$) na DMUX 1:16\n\n")
    f.write("### 1. Treść zadania\n")
    f.write("Przygotuj realizację za pomocą demultipleksera 16-bitowego dla układu wielowyjściowego:\n")
    f.write("$$Z_1 = \\overline{x_1} x_2 x_3 \\overline{x_4} + x_1 \\overline{x_2} x_3 + x_1 \\overline{x_3}\\,\\overline{x_4}$$\n")
    f.write("$$Z_2 = x_2 x_3 \\overline{x_4} + x_1 x_2 + \\overline{x_1}\\,\\overline{x_2}\\,\\overline{x_3} x_4$$\n")
    f.write("$$Z_3 = x_1 \\overline{x_2} x_3 x_4 + x_1 \\overline{x_4} + x_1 \\overline{x_2} x_3 \\overline{x_4}$$\n")
    f.write("$$Z_4 = \\overline{x_1} x_2 x_3 + \\overline{x_1} x_3 \\overline{x_4} + x_1 x_2 \\overline{x_3} x_4$$\n\n")

    f.write("### 2. Postacie kanoniczne mintermów\n")
    f.write("- **$Z_1 = \\sum m(6, 8, 10, 11, 12)$** (5 mintermów)\n")
    f.write("- **$Z_2 = \\sum m(1, 6, 12, 13, 14, 15)$** (6 mintermów)\n")
    f.write("- **$Z_3 = \\sum m(8, 10, 11, 12, 14)$** (5 mintermów)\n")
    f.write("- **$Z_4 = \\sum m(2, 6, 7, 13)$** (4 mintermy)\n\n")

    f.write("### 3. Tabela prawdy dla wyjść $Z_1, Z_2, Z_3, Z_4$\n")
    f.write("| $m$ | $x_1$ | $x_2$ | $x_3$ | $x_4$ | $Z_1$ | $Z_2$ | $Z_3$ | $Z_4$ |\n")
    f.write("| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |\n")
    for r in d.t2_rows:
        f.write(f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | **{r[5]}** | **{r[6]}** | **{r[7]}** | **{r[8]}** |\n")

    f.write("\n### 4. Wariant A: DMUX 1:16 + bramki NAND wielowejściowe (standard 74154)\n")
    f.write("Standardowy scalak DMUX 1:16 (74154) posiada wyjścia aktywne w zerze ($\\overline{Y_i} = \\overline{m_i}$).\n")
    f.write("Na mocy De Morgana $Z_k = \\sum m_i = \\overline{\\prod \\overline{m_i}} = \\text{NAND}(\\overline{Y_{i_1}}, \\dots)$:\n")
    f.write("- $Z_1 = \\text{NAND5}(\\overline{Y_6}, \\overline{Y_8}, \\overline{Y_{10}}, \\overline{Y_{11}}, \\overline{Y_{12}})$\n")
    f.write("- $Z_2 = \\text{NAND6}(\\overline{Y_1}, \\overline{Y_6}, \\overline{Y_{12}}, \\overline{Y_{13}}, \\overline{Y_{14}}, \\overline{Y_{15}})$\n")
    f.write("- $Z_3 = \\text{NAND5}(\\overline{Y_8}, \\overline{Y_{10}}, \\overline{Y_{11}}, \\overline{Y_{12}}, \\overline{Y_{14}})$\n")
    f.write("- $Z_4 = \\text{NAND4}(\\overline{Y_2}, \\overline{Y_6}, \\overline{Y_7}, \\overline{Y_{13}})$\n\n")
    f.write("![Schemat DMUX z bramkami wielowejściowymi](schematy/zad2.svg)\n\n")

    f.write("### 5. Wariant B: DMUX 1:16 + WYŁĄCZNIE bramki NAND 2-wejściowe (NAND-2)\n")
    f.write("Gdy dysponujemy wyłącznie bramkami NAND 2-wejściowymi (np. popularnymi poczwórnymi układami **7400**), wykorzystujemy kluczową własność algebry Boole'a:\n")
    f.write("Podanie dwóch wyjść DMUX $\\overline{Y_a}$ i $\\overline{Y_b}$ na bramkę NAND-2 generuje **bezpośrednio sumę logiczną (OR) dwóch mintermów w logice dodatniej**:\n")
    f.write("$$\\text{NAND2}(\\overline{Y_a}, \\overline{Y_b}) = \\overline{ \\overline{Y_a} \\cdot \\overline{Y_b} } = Y_a + Y_b = m_a + m_b$$\n\n")
    f.write("Dzięki temu sumowanie par mintermów nie wymaga żadnych dodatkowych inwerterów! Następnie łączymy sumy cząstkowe za pomocą drzewa NAND-2:\n\n")

    f.write("#### 1. Wyjście $Z_4 = m_2 + m_6 + m_7 + m_{13}$ (4 mintermy):\n")
    f.write("- $u_1 = \\text{NAND2}(\\overline{Y_2}, \\overline{Y_6}) = m_2 + m_6$\n")
    f.write("- $u_2 = \\text{NAND2}(\\overline{Y_7}, \\overline{Y_{13}}) = m_7 + m_{13}$\n")
    f.write("- Sumowanie $u_1 + u_2$: $i_1 = \\text{NAND2}(u_1, u_1)$, $i_2 = \\text{NAND2}(u_2, u_2)$, $Z_4 = \\text{NAND2}(i_1, i_2)$.\n")
    f.write("- **Liczba bramek dla $Z_4$:** **5 bramek NAND-2**.\n\n")

    f.write("#### 2. Wyjście $Z_1 = m_6 + m_8 + m_{10} + m_{11} + m_{12}$ (5 mintermów):\n")
    f.write("- $u_1 = \\text{NAND2}(\\overline{Y_6}, \\overline{Y_8}) = m_6 + m_8$\n")
    f.write("- $u_2 = \\text{NAND2}(\\overline{Y_{10}}, \\overline{Y_{11}}) = m_{10} + m_{11}$\n")
    f.write("- $u_{12} = u_1 + u_2$ (3 bramki NAND-2)\n")
    f.write("- Dołączenie piątego mintermu $m_{12}$: ponieważ wyjście $\\overline{Y_{12}}$ jest już zanegowane z DMUX, zachodzi tożsamość:\n")
    f.write("  $$Z_1 = u_{12} + m_{12} = \\overline{ \\overline{u_{12}} \\cdot \\overline{m_{12}} } = \\text{NAND2}(\\overline{u_{12}}, \\overline{Y_{12}})$$\n")
    f.write("  gdzie $\\overline{u_{12}} = \\text{NAND2}(u_{12}, u_{12})$.\n")
    f.write("- **Liczba bramek dla $Z_1$:** **7 bramek NAND-2** (G1.1 do G1.7).\n\n")

    f.write("#### 3. Wyjście $Z_3 = m_8 + m_{10} + m_{11} + m_{12} + m_{14}$ (5 mintermów):\n")
    f.write("- Identyczna struktura jak dla $Z_1$: sumujemy pary $(\\overline{Y_8}, \\overline{Y_{10}})$ oraz $(\\overline{Y_{11}}, \\overline{Y_{12}})$, a następnie dołączamy $\\overline{Y_{14}}$ bezpośrednio bramką NAND-2.\n")
    f.write("- **Liczba bramek dla $Z_3$:** **7 bramek NAND-2** (G3.1 do G3.7).\n\n")

    f.write("#### 4. Wyjście $Z_2 = m_1 + m_6 + m_{12} + m_{13} + m_{14} + m_{15}$ (6 mintermów):\n")
    f.write("- 3 sumy cząstkowe par: $(\\overline{Y_1}, \\overline{Y_6})$, $(\\overline{Y_{12}}, \\overline{Y_{13}})$, $(\\overline{Y_{14}}, \\overline{Y_{15}})$.\n")
    f.write("- Trzypoziomowe drzewo sumujące: 3 bramki dla par + 3 bramki negujące dla par + 3 bramki łączące (G2.1 do G2.9).\n")
    f.write("- **Liczba bramek dla $Z_2$:** **9 bramek NAND-2**.\n\n")

    f.write("- **Łączne zużycie wariantu B:** **28 bramek NAND-2** (czyli dokładnie $5 + 7 + 7 + 9 = 28$ bramek, co idealnie wypełnia **7 układów scalonych 7400** bez żadnej wolnej bramki — 100% utylizacji krzemu!).\n\n")
    f.write("![Schemat DMUX z samymi bramkami NAND-2](schematy/zad2_nand2.svg)\n\n")

    f.write("```mermaid\ngraph LR\n    subgraph DMUX [\"DMUX 1:16\"]\n        Y2[\"~Y2\"]\n        Y6[\"~Y6\"]\n        Y7[\"~Y7\"]\n        Y13[\"~Y13\"]\n    end\n    subgraph DrzewoZ4 [\"Drzewo NAND-2 dla Z4\"]\n        G1[\"G1: NAND2\"]\n        G2[\"G2: NAND2\"]\n        G3[\"G3: NOT(G1)\"]\n        G4[\"G4: NOT(G2)\"]\n        G5[\"G5: NAND2\"]\n    end\n    Y2 --> G1\n    Y6 --> G1\n    Y7 --> G2\n    Y13 --> G2\n    G1 --> G3\n    G2 --> G4\n    G3 --> G5\n    G4 --> G5\n    G5 --> Z4[\"Z4 (4 mintermy / 5x NAND2)\"]\n```\n\n")

    f.write("### 6. Wariant C (Nowy podpunkt): Realizacja funkcji Z4 = \\sum m(2, 6, 7, 13) na dwóch multiplekserach 4-bitowych połączonych w MUX 8:1\n\n")
    f.write("#### 1. Zasada konstrukcji komutatora 8:1 z dwóch komutatorów 4:1 (scalak 74153)\n")
    f.write("Do realizacji wykorzystujemy podwójny 4-bitowy multiplekser **74153** (Dual 4-line to 1-line Data Selector/Multiplexer), który w pojedynczej 16-nóżkowej obudowie TTL zawiera dwa niezależne komutatory 4:1 (MUX 0 oraz MUX 1):\n")
    f.write("- Posiadają one wspólne linie adresowe: $S_1 = x_2, S_0 = x_3$.\n")
    f.write("- Posiadają niezależne wejścia strobujące (zezwolenia) aktywne w zerze: $\\overline{E_0}$ oraz $\\overline{E_1}$.\n")
    f.write("- Sterując wejścia strobujące zmienną najstarszą $x_1$:\n")
    f.write("  - Dla MUX 0: $\\overline{E_0} = x_1$ $\\implies$ układ aktywny gdy $x_1 = 0$ (adresy $0..3$ w strukturze 8:1, odpowiadające mintermom $m_0..m_7$),\n")
    f.write("  - Dla MUX 1: $\\overline{E_1} = \\overline{x_1}$ $\\implies$ układ aktywny gdy $x_1 = 1$ (adresy $4..7$ w strukturze 8:1, odpowiadające mintermom $m_8..m_{15}$),\n")
    f.write("  uzyskujemy pełny **komutator 8:1 (MUX 8:1)** o trzech liniach adresowych: $S_2 = x_1, S_1 = x_2, S_0 = x_3$.\n\n")

    f.write("#### 2. Dekompozycja Shannona funkcji Z4 względem zmiennej x4\n")
    f.write("Funkcja $Z_4$ jest funkcją 4 zmiennych, natomiast złożony komutator 8:1 posiada 3 linie adresowe. Stosujemy twierdzenie o dekompozycji Shannona:\n")
    f.write("$$Z_4(x_1, x_2, x_3, x_4) = \\sum_{i=0}^{7} m_i(x_1, x_2, x_3) \\cdot D_i(x_4)$$\n")
    f.write("Wejścia danych $D_i(x_4) \\in \\{0, 1, x_4, \\overline{x_4}\\}$ wyznaczamy na podstawie wartości funkcji $Z_4$ dla par mintermów $(2i, 2i+1)$:\n\n")
    f.write("| Adres $i$ | $x_1$ | $x_2$ | $x_3$ | Mintermy | $Z_4(x_4=0)$ | $Z_4(x_4=1)$ | Funkcja $D_i(x_4)$ | Sekcja MUX | Podłączenie fizyczne |\n")
    f.write("| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |\n")
    f.write("| **0** | 0 | 0 | 0 | $m_0, m_1$ | 0 | 0 | **0** | MUX 0 ($D_0$) | GND (0V) |\n")
    f.write("| **1** | 0 | 0 | 1 | $m_2, m_3$ | 1 ($m_2$) | 0 | **$\\overline{x_4}$** | MUX 0 ($D_1$) | Zadajnik $\\overline{x_4}$ |\n")
    f.write("| **2** | 0 | 1 | 0 | $m_4, m_5$ | 0 | 0 | **0** | MUX 0 ($D_2$) | GND (0V) |\n")
    f.write("| **3** | 0 | 1 | 1 | $m_6, m_7$ | 1 ($m_6$) | 1 ($m_7$) | **1** | MUX 0 ($D_3$) | $V_{CC}$ (+5V) |\n")
    f.write("| **4** | 1 | 0 | 0 | $m_8, m_9$ | 0 | 0 | **0** | MUX 1 ($D_0$) | GND (0V) |\n")
    f.write("| **5** | 1 | 0 | 1 | $m_{10}, m_{11}$ | 0 | 0 | **0** | MUX 1 ($D_1$) | GND (0V) |\n")
    f.write("| **6** | 1 | 1 | 0 | $m_{12}, m_{13}$ | 0 | 1 ($m_{13}$) | **$x_4$** | MUX 1 ($D_2$) | Zadajnik $x_4$ |\n")
    f.write("| **7** | 1 | 1 | 1 | $m_{14}, m_{15}$ | 0 | 0 | **0** | MUX 1 ($D_3$) | GND (0V) |\n\n")

    f.write("#### 3. Blok sumujący wyjścia MUX 0 i MUX 1\n")
    f.write("Gdy komutator 74153 jest zablokowany strobem ($\\overline{E} = 1$), na jego wyjściu panuje stan niski ($Y = 0$). Wyjście układu $Z_4$ jest więc sumą logiczną:\n")
    f.write("$$Z_4 = Y_0 + Y_1$$\n")
    f.write("Sumę tę można zrealizować w oparciu o zestaw laboratoryjny:\n")
    f.write("- **1 bramka OR** (rozwiązanie standardowe),\n")
    f.write("- **1 bramka NOR + 1 inwerter NOT** (z dostępnych w zestawie bramek NOR i NOT): $Z_4 = \\overline{\\text{NOR}(Y_0, Y_1)}$,\n")
    f.write("- **3 bramki NAND-2** (scalak 7400): $Z_4 = \\text{NAND2}(\\text{NAND2}(Y_0, Y_0), \\text{NAND2}(Y_1, Y_1))$.\n\n")

    f.write("#### 4. Bilans sprzętowy Wariantu C:\n")
    f.write("- **1 układ scalony 74153** (podwójny komutator 4:1),\n")
    f.write("- **1 bramka sumująca OR** (lub 1x NOR + 1x NOT, albo 3x NAND-2),\n")
    f.write("- Wszystkie sygnały wejściowe ($x_1, \\overline{x_1}, x_2, x_3, x_4, \\overline{x_4}$) pobierane bezpośrednio z zadajników wejściowych.\n\n")
    f.write("![Schemat Z4 na dwóch MUX 4:1](schematy/zad2_z4_mux8.svg)\n\n")
    f.write("---\n\n")

    # ==================== ZADANIE 3 ====================
    f.write("## Zadanie 3: Realizacja funkcji 5 zmiennych na MUX 16:1\n\n")
    f.write("### 1. Treść zadania\n")
    f.write("Przygotuj realizację układu opisanego za pomocą podanej funkcji logicznej w oparciu o MUX 16-bitowy:\n")
    f.write("$$Z = \\overline{x_1} x_2 \\overline{x_3} x_4 + x_1 \\overline{x_2} x_3 + \\overline{x_1}\\,\\overline{x_2} x_3 x_5 + \\overline{x_1} x_2 x_3 \\overline{x_4}\\,\\overline{x_5}$$\n\n")

    f.write("### 2. Dekompozycja Shannona względem $x_5$\n")
    f.write("Układ posiada 5 zmiennych ($x_1..x_5$), a komutator 16:1 ma 4 wejścia adresowe.\n")
    f.write("Stosując dekompozycję Shannona:\n")
    f.write("$$Z(x_1, x_2, x_3, x_4, x_5) = \\sum_{i=0}^{15} m_i(x_1, x_2, x_3, x_4) \\cdot D_i(x_5)$$\n")
    f.write("Do wejść adresowych przypisujemy: $S_3 = x_1, S_2 = x_2, S_1 = x_3, S_0 = x_4$.\n\n")

    f.write("### 3. Tabela pobudzeń wejść danych $D_i(x_5)$\n")
    f.write("| Adres $i$ | $x_1$ | $x_2$ | $x_3$ | $x_4$ | $Z(x_5 = 0)$ | $Z(x_5 = 1)$ | Funkcja $D_i(x_5)$ | Połączenie fizyczne |\n")
    f.write("| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |\n")
    for r in d.t3_mux_table:
        f.write(f"| **D_{r[0]}** | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5]} | {r[6]} | **{r[8]}** | `{r[7]}` |\n")

    f.write("\n### 4. Podsumowanie sprzętowe Zadania 3\n")
    f.write("Ponieważ sygnały $x_5$ i $\\overline{x_5}$ są dostępne bezpośrednio na stanowisku laboratoryjnym (z zadajnika wejściowego), układ realizuje całą funkcję 5 zmiennych za pomocą **DOKŁADNIE 1 UKŁADU SCALONEGO MUX 16:1 I ZERO BRAMEK ZEWNĘTRZNYCH**:\n")
    f.write("- $D_2 = x_5$, $D_3 = x_5$\n")
    f.write("- $D_6 = \\overline{x_5}$\n")
    f.write("- $D_5 = D_{10} = D_{11} = 1$ ($V_{CC}$)\n")
    f.write("- Pozostałe 10 wejść $D_i = 0$ (GND)\n\n")
    f.write("![Schemat MUX 16:1 Zadanie 3](schematy/zad3.svg)\n\n")
    f.write("---\n\n")

    # ==================== PODSUMOWANIE ====================
    f.write("## Podsumowanie zbiorcze zużycia elementów we wszystkich wariantach\n\n")
    f.write("| Zadanie | Układ docelowy | Wariant podstawowy (zgodny z instrukcją) | Wariant 2-wejściowy (NAND-2) / Alternatywny |\n")
    f.write("| :--- | :--- | :--- | :--- |\n")
    f.write("| **Zadanie 1** | Komparator 2b | 1x MUX 16:1 (0 bramek zewnętrznych) | 1x MUX 16:1 (0 bramek — realizacja w całości na MUX) |\n")
    f.write("| **Zadanie 2 (Wariant A i B)** | Układ wielowyjściowy ($Z_1..Z_4$) | 1x DMUX 1:16 + 4 bramki NAND wielowejściowe (NAND4, 2x NAND5, NAND6) | **1x DMUX 1:16 + 28 bramek NAND-2** (drzewo bramek 7400) |\n")
    f.write("| **Zadanie 2 (Wariant C: Z4)** | Funkcja $Z_4$ na 2x MUX 4:1 | — | **1x 74153 (podwójny MUX 4:1) + 1x OR** (lub NOR+NOT / 3x NAND-2) |\n")
    f.write("| **Zadanie 3** | Funkcja 5-zmienna | 1x MUX 16:1 (0 bramek zewnętrznych) | **1x MUX 16:1 (0 bramek)** dzięki bezpośredniemu $x_5$ i $\\overline{x_5}$ |\n\n")
    f.write("### Zastosowane układy scalone rodziny TTL:\n")
    f.write("- **7400** (poczwórna 2-wejściowa bramka NAND): realizuje drzewa wyjściowe DMUX w Zadaniu 2 (7 układów scalonych po 4 bramki = 28 bramek).\n")
    f.write("- **74153** (podwójny 4-bitowy multiplekser 4:1): realizuje funkcję $Z_4$ w Wariancie C (połączony kaskadowo w komutator 8:1).\n")
    f.write("- **74154** (demultiplekser/dekoder 4:16): komutator w Zadaniu 2.\n")
    f.write("- **74150** / MUX 16:1: komutator w Zadaniu 1 oraz Zadaniu 3.\n")

print("Generated Markdown successfully!")

# Generate HTML
print("Building updated HTML...")
with open('lab11/Rozwiazania_Cwiczenie_11.html', 'w', encoding='utf-8') as f:
    f.write('''<!DOCTYPE html>
<html lang="pl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>TUC Lab 11 — Komutatory (Multipleksery i Demultipleksery)</title>
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.8/dist/katex.min.css">
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.8/dist/katex.min.js"></script>
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.8/dist/contrib/auto-render.min.js"
    onload="renderMathInElement(document.body, {delimiters: [{left: '$$', right: '$$', display: true}, {left: '$', right: '$', display: false}]});"></script>
  <style>
    :root {
      --primary: #1d3557;
      --primary-light: #457b9d;
      --accent: #e63946;
      --bg: #f8f9fa;
      --card-bg: #ffffff;
      --text: #2b2d42;
      --border: #e2e8f0;
      --one-bg: #d8f3dc;
      --one-text: #1b4332;
      --zero-bg: #f8f9fa;
      --zero-text: #6c757d;
      --highlight: #fef08a;
    }
    body {
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      line-height: 1.6;
      color: var(--text);
      background-color: var(--bg);
      margin: 0;
      padding: 20px;
    }
    .container { max-width: 1080px; margin: 0 auto; }
    header {
      background: linear-gradient(135deg, var(--primary), var(--primary-light));
      color: white;
      padding: 35px 40px;
      border-radius: 14px;
      margin-bottom: 25px;
      box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    }
    header h1 { margin: 0 0 8px 0; font-size: 27px; }
    header p { margin: 0; font-size: 15px; opacity: 0.9; }
    .badge {
      display: inline-block;
      background: rgba(255,255,255,0.2);
      padding: 4px 12px;
      border-radius: 20px;
      font-size: 13px;
      margin-top: 12px;
    }
    .card {
      background: var(--card-bg);
      border-radius: 12px;
      padding: 30px;
      margin-bottom: 35px;
      border: 1px solid var(--border);
      box-shadow: 0 2px 8px rgba(0,0,0,0.04);
    }
    .card h2 { color: var(--primary); border-bottom: 2px solid var(--border); padding-bottom: 12px; margin-top: 0; }
    .card h3 { color: var(--primary-light); margin-top: 25px; margin-bottom: 10px; font-size: 18px; }
    table.data-table { width: 100%; border-collapse: collapse; margin: 15px 0; font-size: 14px; }
    table.data-table th, table.data-table td { padding: 8px 12px; border: 1px solid var(--border); text-align: center; }
    table.data-table th { background: #edf2f7; color: var(--primary); font-weight: 600; }
    table.data-table tr:hover { background-color: #f1f5f9; }
    .kmap-wrapper { display: flex; flex-wrap: wrap; gap: 20px; margin: 15px 0; }
    table.kmap-table {
      border-collapse: collapse; margin: 10px 0; font-size: 13px; background: white;
      box-shadow: 0 1px 4px rgba(0,0,0,0.08); border-radius: 8px; overflow: hidden;
    }
    table.kmap-table th, table.kmap-table td { width: 55px; height: 48px; text-align: center; border: 1px solid #cbd5e1; position: relative; }
    table.kmap-table th { background: #e2e8f0; font-weight: bold; color: var(--primary); }
    .k-val { font-size: 16px; font-weight: bold; display: block; }
    .k-idx { font-size: 9px; color: #94a3b8; position: absolute; bottom: 2px; right: 4px; }
    .k-one { background: var(--one-bg); color: var(--one-text); }
    .k-zero { background: var(--zero-bg); color: var(--zero-text); }
    .schematic-box {
      background: white; border: 1px solid var(--border); border-radius: 8px;
      padding: 15px; margin: 20px 0; text-align: center; overflow-x: auto;
    }
    .formula-box {
      background: #f1f5f9; border-left: 4px solid var(--primary-light);
      padding: 15px 20px; border-radius: 4px; margin: 15px 0; font-size: 15px;
    }
    .alert-info {
      background: #e0f2fe; border-left: 4px solid #0284c7; padding: 12px 18px;
      border-radius: 4px; font-size: 14px; color: #0369a1; margin: 15px 0;
    }
    .variant-banner {
      background: #fef9c3; border: 1px solid #facc15; color: #854d0e;
      padding: 10px 16px; border-radius: 6px; font-weight: 600; margin: 18px 0 12px 0;
    }
    .nav-toc {
      background: white; padding: 20px; border-radius: 8px; border: 1px solid var(--border); margin-bottom: 25px;
    }
    .nav-toc ul { list-style-type: none; padding-left: 0; display: grid; grid-template-columns: 1fr; gap: 8px; }
    .nav-toc a { color: var(--primary-light); text-decoration: none; font-weight: 500; }
    .nav-toc a:hover { text-decoration: underline; color: var(--accent); }
  </style>
</head>
<body>

<div class="container">
  <header>
    <h1>Technika Układów Cyfrowych — Laboratorium 11</h1>
    <p>Komutatory: Multipleksery i Demultipleksery (Zadania 1–3)</p>
    <div class="badge">Opracowanie standardowe oraz warianty na WYŁĄCZNIE bramkach 2-wejściowych (NAND-2)</div>
  </header>

  <nav class="nav-toc">
    <strong>Spis treści:</strong>
    <ul>
      <li><a href="#zad1">Zadanie 1: Komparator 2-bitowy na MUX 16:1</a></li>
      <li><a href="#zad2">Zadanie 2: Układ wielowyjściowy na DMUX 1:16 oraz MUX 4:1 (Warianty A, B, C)</a></li>
      <li><a href="#zad3">Zadanie 3: Realizacja funkcji 5 zmiennych na MUX 16:1 (Dekompozycja Shannona)</a></li>
      <li><a href="#podsumowanie">Podsumowanie zużycia układów scalonych i bramek</a></li>
    </ul>
  </nav>
''')

    # Zadanie 1 HTML
    f.write('''
  <section id="zad1" class="card">
    <h2>Zadanie 1: Komparator 2-bitowy na multiplekserze 16-bitowym (MUX 16:1)</h2>
    <p><strong>Treść zadania:</strong> Przygotuj realizację za pomocą multipleksera 16-bitowego dla układu porównującego dwie liczby binarne 2-bitowe, generujące 0 na wyjściu gdy liczby są równe, oraz 1 w przeciwnym przypadku.</p>
    <div class="alert-info">
      <strong>Analiza działania:</strong> Liczby wejściowe: $A = (A_1, A_0)_2$ oraz $B = (B_1, B_0)_2$. Wyjście $Y = 0$ gdy $A = B$ (mintermy 0, 5, 10, 15). Wyjście $Y = 1$ gdy $A \\neq B$ (pozostałe 12 mintermów).
    </div>
    <h3>Tabela prawdy</h3>
    <table class="data-table">
      <thead>
        <tr><th>m</th><th>A1</th><th>A0</th><th>B1</th><th>B0</th><th>A (dec)</th><th>B (dec)</th><th>A == B</th><th>Wyjście Y</th><th>Podłączenie MUX Di</th></tr>
      </thead>
      <tbody>
''')
    for r in d.t1_rows:
        conn = "<strong style='color:#1d3557;'>0 (GND)</strong>" if r[8] == 0 else "<strong style='color:#e63946;'>1 (Vcc)</strong>"
        f.write(f"<tr><td>{r[0]}</td><td>{r[1]}</td><td>{r[2]}</td><td>{r[3]}</td><td>{r[4]}</td><td>{r[5]}</td><td>{r[6]}</td><td>{r[7]}</td><td><strong>{r[8]}</strong></td><td>{conn}</td></tr>\n")
    f.write('''
      </tbody>
    </table>
    <h3>Siatka Karnaugha</h3>
    <div class="kmap-wrapper">
      {k1_html}
    </div>
    <h3>Realizacja na MUX 16:1 w strukturze prostej (zgodnie z instrukcją)</h3>
    <p>Wejścia adresowe łączymy z zadajnikami: $S_3=A_1, S_2=A_0, S_1=B_1, S_0=B_0$. Wejścia danych: $D_0=D_5=D_{10}=D_{15}=0$ (GND), pozostałe 12 wejść podłączone do $V_{CC}$ (1).</p>
    <div class="schematic-box">
      {svgs['zad1']}
    </div>
  </section>
''')

    # Zadanie 2 HTML
    f.write('''
  <section id="zad2" class="card">
    <h2>Zadanie 2: Układ wielowyjściowy na demultiplekserze 16-bitowym (DMUX 1:16)</h2>
    <p><strong>Treść zadania:</strong> Przygotuj realizację za pomocą demultipleksera 16-bitowego dla układu wielowyjściowego zdefiniowanego za pomocą podanych wyrażeń logicznych $Z_1, Z_2, Z_3, Z_4$.</p>
    <div class="formula-box">
      $$Z_1 = \\overline{x_1} x_2 x_3 \\overline{x_4} + x_1 \\overline{x_2} x_3 + x_1 \\overline{x_3}\\,\\overline{x_4} = \\mathbf{\\sum m(6, 8, 10, 11, 12)}$$<br>
      $$Z_2 = x_2 x_3 \\overline{x_4} + x_1 x_2 + \\overline{x_1}\\,\\overline{x_2}\\,\\overline{x_3} x_4 = \\mathbf{\\sum m(1, 6, 12, 13, 14, 15)}$$<br>
      $$Z_3 = x_1 \\overline{x_2} x_3 x_4 + x_1 \\overline{x_4} + x_1 \\overline{x_2} x_3 \\overline{x_4} = \\mathbf{\\sum m(8, 10, 11, 12, 14)}$$<br>
      $$Z_4 = \\overline{x_1} x_2 x_3 + \\overline{x_1} x_3 \\overline{x_4} + x_1 x_2 \\overline{x_3} x_4 = \\mathbf{\\sum m(2, 6, 7, 13)}$$
    </div>
    <h3>Tabela prawdy dla wyjść Z1..Z4</h3>
    <table class="data-table">
      <thead>
        <tr><th>m</th><th>x1</th><th>x2</th><th>x3</th><th>x4</th><th>Z1</th><th>Z2</th><th>Z3</th><th>Z4</th></tr>
      </thead>
      <tbody>
''')
    for r in d.t2_rows:
        f.write(f"<tr><td>{r[0]}</td><td>{r[1]}</td><td>{r[2]}</td><td>{r[3]}</td><td>{r[4]}</td><td><strong>{r[5]}</strong></td><td><strong>{r[6]}</strong></td><td><strong>{r[7]}</strong></td><td><strong>{r[8]}</strong></td></tr>\n")
    f.write('''
      </tbody>
    </table>
    <h3>Siatki Karnaugha</h3>
    <div class="kmap-wrapper">
      <div><h4>Z1</h4>{k2_html[0]}</div>
      <div><h4>Z2</h4>{k2_html[1]}</div>
      <div><h4>Z3</h4>{k2_html[2]}</div>
      <div><h4>Z4</h4>{k2_html[3]}</div>
    </div>

    <div class="variant-banner">Wariant A: DMUX 1:16 + bramki NAND wielowejściowe (standard 74154)</div>
    <p>Ponieważ dekoder/demultiplekser 74154 ma wyjścia zanegowane ($\\overline{Y_i}$), każdą funkcję sumy mintermów realizuje jedna wielowejściowa bramka NAND na mocy praw De Morgana: $Z = \\text{NAND}(\\overline{Y_{i_1}}, \\dots)$.</p>
    <div class="schematic-box">
      {svgs['zad2']}
    </div>

    <div class="variant-banner">Wariant B: DMUX 1:16 + WYŁĄCZNIE bramki NAND 2-wejściowe (NAND-2)</div>
    <div class="alert-info">
      <strong>Kluczowa własność bramek NAND-2 na wyjściach DMUX:</strong><br>
      Dwa zanegowane wyjścia DMUX $\\overline{Y_a}$ i $\\overline{Y_b}$ podane na bramkę NAND-2 dają bezpośrednio sumę logiczną dwóch mintermów w logice dodatniej:
      $$\\text{NAND2}(\\overline{Y_a}, \\overline{Y_b}) = \\overline{ \\overline{Y_a} \\cdot \\overline{Y_b} } = Y_a + Y_b = m_a + m_b$$
      Dzięki temu para mintermów sumowana jest za pomocą <strong>tylko 1 bramki NAND-2 bez żadnych inwerterów!</strong>
    </div>
    <div class="formula-box">
      &bull; <strong>Wyjście Z4 (4 mintermy):</strong> $u_1 = \text{NAND2}(\overline{Y_2}, \overline{Y_6})$, $u_2 = \text{NAND2}(\overline{Y_7}, \overline{Y_{13}})$. Połączenie $u_1 + u_2$ wymaga 3 bramek NAND-2. Razem: <strong>5 bramek NAND-2</strong>.<br>
      &bull; <strong>Wyjście Z1 (5 mintermów):</strong> 2 pary mintermów sumowane na 2 bramkach, zsumowanie par na 3 bramkach + dołączenie $\overline{Y_{12}}$ bezpośrednio bramką $\text{NAND2}(\overline{u}, \overline{Y_{12}})$. Razem: <strong>7 bramek NAND-2</strong>.<br>
      &bull; <strong>Wyjście Z3 (5 mintermów):</strong> symetrycznie jak Z1. Razem: <strong>7 bramek NAND-2</strong>.<br>
      &bull; <strong>Wyjście Z2 (6 mintermów):</strong> 3 pary mintermów sumowane na 3 bramkach + drzewo sumujące 3 składników. Razem: <strong>9 bramek NAND-2</strong>.<br>
      <strong>Łącznie dla całego bloku wielowyjściowego: dokładnie 28 bramek NAND-2 (7 scalaków 7400)!</strong>
    </div>
    <div class="schematic-box">
      {svgs['zad2_nand2']}
    </div>

    <div id="zad2_wariant_c" class="variant-banner">Wariant C (Nowy podpunkt): Realizacja funkcji Z4 = &Sigma;m(2, 6, 7, 13) na dwóch MUX 4:1 (74153) połączonych w MUX 8:1</div>
    <div class="alert-info">
      <strong>Kaskadowe łączenie komutatorów 4:1 w komutator 8:1 (scalak 74153):</strong><br>
      Układ scalony <strong>74153</strong> zawiera w jednej 16-nóżkowej obudowie dwa niezależne komutatory 4:1 ze wspólnymi liniami adresowymi $S_1 = x_2, S_0 = x_3$ oraz osobnymi wejściami strobującymi $\overline{E_0}, \overline{E_1}$.<br>
      Sterując strobami najstarszą zmienną $x_1$ ($\overline{E_0} = x_1$ oraz $\overline{E_1} = \overline{x_1}$), uzyskujemy komutator 8:1 o 3 liniach adresowych: $S_2 = x_1, S_1 = x_2, S_0 = x_3$. Czwartą zmienną $x_4$ wprowadzamy na wejścia danych $D_i(x_4)$ stosując <strong>dekompozycję Shannona</strong>.
    </div>
    <h3>Tabela pobudzeń wejść danych MUX 8:1 dla funkcji Z4</h3>
    <table class="data-table">
      <thead>
        <tr><th>Adres i</th><th>x1</th><th>x2</th><th>x3</th><th>Mintermy</th><th>Z4 (dla x4=0)</th><th>Z4 (dla x4=1)</th><th>Funkcja Di(x4)</th><th>Sekcja MUX</th><th>Podłączenie fizyczne</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>0</strong></td><td>0</td><td>0</td><td>0</td><td>m0, m1</td><td>0</td><td>0</td><td><strong style="color:#1d3557;">0</strong></td><td>MUX 0 (D0)</td><td><code>GND (0V)</code></td></tr>
        <tr style="background:#fee2e2;"><td><strong>1</strong></td><td>0</td><td>0</td><td>1</td><td><strong>m2</strong>, m3</td><td>1 (m2)</td><td>0</td><td><strong style="color:#e11d48;">~x4</strong></td><td>MUX 0 (D1)</td><td><code>Zadajnik ~x4</code></td></tr>
        <tr><td><strong>2</strong></td><td>0</td><td>1</td><td>0</td><td>m4, m5</td><td>0</td><td>0</td><td><strong style="color:#1d3557;">0</strong></td><td>MUX 0 (D2)</td><td><code>GND (0V)</code></td></tr>
        <tr style="background:#dcfce7;"><td><strong>3</strong></td><td>0</td><td>1</td><td>1</td><td><strong>m6, m7</strong></td><td>1 (m6)</td><td>1 (m7)</td><td><strong style="color:#16a34a;">1</strong></td><td>MUX 0 (D3)</td><td><code>VCC (+5V)</code></td></tr>
        <tr><td><strong>4</strong></td><td>1</td><td>0</td><td>0</td><td>m8, m9</td><td>0</td><td>0</td><td><strong style="color:#1d3557;">0</strong></td><td>MUX 1 (D0)</td><td><code>GND (0V)</code></td></tr>
        <tr><td><strong>5</strong></td><td>1</td><td>0</td><td>1</td><td>m10, m11</td><td>0</td><td>0</td><td><strong style="color:#1d3557;">0</strong></td><td>MUX 1 (D1)</td><td><code>GND (0V)</code></td></tr>
        <tr style="background:#ccfbf1;"><td><strong>6</strong></td><td>1</td><td>1</td><td>0</td><td>m12, <strong>m13</strong></td><td>0</td><td>1 (m13)</td><td><strong style="color:#0d9488;">x4</strong></td><td>MUX 1 (D2)</td><td><code>Zadajnik x4</code></td></tr>
        <tr><td><strong>7</strong></td><td>1</td><td>1</td><td>1</td><td>m14, m15</td><td>0</td><td>0</td><td><strong style="color:#1d3557;">0</strong></td><td>MUX 1 (D3)</td><td><code>GND (0V)</code></td></tr>
      </tbody>
    </table>
    <div class="formula-box">
      <strong>Blok sumujący wyjścia MUX:</strong><br>
      Ponieważ nieaktywny komutator wystawia stan niski (0), wyjście układu $Z_4$ jest sumą logiczną: $Z_4 = Y_0 + Y_1$.<br>
      Można ją zrealizować za pomocą 1 bramki OR, lub 1 bramki NOR + 1 inwertera NOT z zestawu: $Z_4 = \overline{\text{NOR}(Y_0, Y_1)}$, albo 3 bramek NAND-2 (7400).
    </div>
    <div class="schematic-box">
      {svgs['zad2_z4_mux8']}
    </div>
  </section>
''')

    # Zadanie 3 HTML
    f.write('''
  <section id="zad3" class="card">
    <h2>Zadanie 3: Realizacja funkcji 5 zmiennych na MUX 16:1</h2>
    <p><strong>Treść zadania:</strong> Przygotuj realizację układu opisanego za pomocą podanej funkcji logicznej w oparciu o MUX 16-bitowy:</p>
    <div class="formula-box">
      $$Z = \\overline{x_1} x_2 \\overline{x_3} x_4 + x_1 \\overline{x_2} x_3 + \\overline{x_1}\\,\\overline{x_2} x_3 x_5 + \\overline{x_1} x_2 x_3 \\overline{x_4}\\,\\overline{x_5}$$
    </div>
    <div class="alert-info">
      <strong>Dekompozycja Shannona:</strong> Podłączamy $S_3=x_1, S_2=x_2, S_1=x_3, S_0=x_4$. Wejścia danych $D_i$ sterowane są piątą zmienną $x_5$. Zgodnie z algebrą Boole'a: $D_i \\in \\{0, 1, x_5, \\overline{x_5}\\}$. Ponieważ zadajniki udostępniają $x_5$ i $\\overline{x_5}$, układ realizowany jest w całości na <strong>1 układzie scalonym MUX 16:1 bez żadnych bramek zewnętrznych!</strong>
    </div>
    <h3>Tabela pobudzeń wejść MUX Di(x5)</h3>
    <table class="data-table">
      <thead>
        <tr><th>Wejście MUX</th><th>x1</th><th>x2</th><th>x3</th><th>x4</th><th>Z (dla x5=0)</th><th>Z (dla x5=1)</th><th>Funkcja Di(x5)</th><th>Podłączenie sprzętowe</th></tr>
      </thead>
      <tbody>
''')
    for r in d.t3_mux_table:
        col = "#2a9d8f" if r[8] in ["x5", "~x5"] else ("#e63946" if r[8] == "1" else "#1d3557")
        f.write(f"<tr><td><strong>D_{r[0]}</strong></td><td>{r[1]}</td><td>{r[2]}</td><td>{r[3]}</td><td>{r[4]}</td><td>{r[5]}</td><td>{r[6]}</td><td><strong style='color:{col};'>{r[8]}</strong></td><td><code>{r[7]}</code></td></tr>\n")
    f.write('''
      </tbody>
    </table>
    <h3>Siatki Karnaugha dla x5=0 oraz x5=1</h3>
    <div class="kmap-wrapper">
      <div><h4>Dla x5 = 0</h4>{k3_0_html}</div>
      <div><h4>Dla x5 = 1</h4>{k3_1_html}</div>
    </div>
    <div class="schematic-box">
      {svgs['zad3']}
    </div>
  </section>
''')

    # Podsumowanie HTML
    f.write('''
  <section id="podsumowanie" class="card">
    <h2>Podsumowanie zbiorcze zużycia elementów w obu wariantach</h2>
    <table class="data-table">
      <thead>
        <tr><th>Zadanie</th><th>Układ docelowy</th><th>Wariant standardowy</th><th>Wariant na WYŁĄCZNIE bramkach 2-wejściowych</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>Zadanie 1</strong></td><td>Komparator 2b</td><td>1x MUX 16:1 (0 bramek)</td><td>1x MUX 16:1 (0 bramek — realizacja w całości na MUX)</td></tr>
        <tr><td><strong>Zadanie 2 (Wariant A i B)</strong></td><td>Układ wielowyjściowy (Z1..Z4)</td><td>1x DMUX 1:16 + 4 bramki NAND wielowejściowe</td><td><strong>1x DMUX 1:16 + 28 bramek NAND-2</strong> (7x scalak 7400)</td></tr>
        <tr><td><strong>Zadanie 2 (Wariant C: Z4)</strong></td><td>Funkcja Z4 na 2x MUX 4:1</td><td>—</td><td><strong>1x 74153 (podwójny MUX 4:1) + 1x OR</strong> (lub NOR+NOT / 3x NAND-2)</td></tr>
        <tr><td><strong>Zadanie 3</strong></td><td>Funkcja 5 zmiennych Z(x1..x5)</td><td>1x MUX 16:1 (0 bramek)</td><td><strong>1x MUX 16:1 (0 bramek)</strong> dzięki sygnałom $x_5$ i $\overline{x_5}$</td></tr>
      </tbody>
    </table>
  </section>
</div>
</body>
</html>
''')

# Now interpolate all SVGs and K-Maps cleanly without breaking LaTeX braces
with open('lab11/Rozwiazania_Cwiczenie_11.html', 'r', encoding='utf-8') as f:
    html = f.read()

replacements = {
    "{k1_html}": k1_html,
    "{svgs['zad1']}": svgs['zad1'],
    "{svgs['zad1_nand2']}": svgs['zad1_nand2'],
    "{k2_html[0]}": k2_html[0],
    "{k2_html[1]}": k2_html[1],
    "{k2_html[2]}": k2_html[2],
    "{k2_html[3]}": k2_html[3],
    "{svgs['zad2']}": svgs['zad2'],
    "{svgs['zad2_nand2']}": svgs['zad2_nand2'],
    "{svgs['zad2_z4_mux8']}": svgs['zad2_z4_mux8'],
    "{k3_0_html}": k3_0_html,
    "{k3_1_html}": k3_1_html,
    "{svgs['zad3']}": svgs['zad3'],
}

for placeholder, val in replacements.items():
    html = html.replace(placeholder, val)

with open('lab11/Rozwiazania_Cwiczenie_11.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Generated HTML successfully with all SVGs and K-maps embedded!")

