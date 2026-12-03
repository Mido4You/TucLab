import os

# Read SVGs
svgs = {}
for i in range(1, 9):
    with open(f'lab1/schematy/zad{i}.svg', 'r', encoding='utf-8') as f:
        svgs[i] = f.read()

def kmap_html(val_dict, r_names=("A1", "A0"), c_names=("B1", "B0")):
    gray = [(0,0), (0,1), (1,1), (1,0)]
    gray_labels = ["00", "01", "11", "10"]
    html = '<table class="kmap-table"><thead><tr>'
    html += f'<th class="kmap-corner">{r_names[0]}{r_names[1]} \\\\ {c_names[0]}{c_names[1]}</th>'
    html += '<th>00</th><th>01</th><th>11</th><th>10</th></tr></thead><tbody>'
    for r_idx, (r1, r0) in enumerate(gray):
        html += f'<tr><th class="kmap-row-hdr">{gray_labels[r_idx]}</th>'
        for c_idx, (c1, c0) in enumerate(gray):
            m = (r1<<3) | (r0<<2) | (c1<<1) | c0
            val = str(val_dict.get(m, '0'))
            cls = "k-one" if val == '1' else ("k-dc" if val in ['X', 'x', '-'] else "k-zero")
            html += f'<td class="{cls}"><span class="k-val">{val}</span><span class="k-idx">m{m}</span></td>'
        html += '</tr>'
    html += '</tbody></table>'
    return html

def kmap_md(val_dict, r_names=("A1", "A0"), c_names=("B1", "B0")):
    gray = [(0,0), (0,1), (1,1), (1,0)]
    gray_labels = ["00", "01", "11", "10"]
    md = f'| {r_names[0]}{r_names[1]} \\\\ {c_names[0]}{c_names[1]} | **00** | **01** | **11** | **10** |\n'
    md += '| :---: | :---: | :---: | :---: | :---: |\n'
    for r_idx, (r1, r0) in enumerate(gray):
        row_vals = []
        for c_idx, (c1, c0) in enumerate(gray):
            m = (r1<<3) | (r0<<2) | (c1<<1) | c0
            val = str(val_dict.get(m, '0'))
            row_vals.append(f'**{val}** <sub style="color:#888">m{m}</sub>')
        md += f'| **{gray_labels[r_idx]}** | ' + ' | '.join(row_vals) + ' |\n'
    return md

# Zad 1:
t1_rows = []
k1_dict = {}
for m in range(16):
    a1, a0, b1, b0 = (m>>3)&1, (m>>2)&1, (m>>1)&1, m&1
    A = 2*a1 + a0
    B = 2*b1 + b0
    S = A + B
    s_bin = f"{(S>>2)&1}{(S>>1)&1}{S&1}"
    y = 1 if S in [0, 2, 3, 4, 6] else 0
    t1_rows.append((m, a1, a0, b1, b0, A, B, S, s_bin, y))
    k1_dict[m] = str(y)

# Zad 2:
t2_rows = []
k2_dict = {}
for m in range(16):
    a1, a0, b1, b0 = (m>>3)&1, (m>>2)&1, (m>>1)&1, m&1
    A = 2*a1 + a0
    B = 2*b1 + b0
    S = A + B
    s_bin = f"{(S>>2)&1}{(S>>1)&1}{S&1}"
    is_p3 = (S in [1, 3])
    y = 0 if is_p3 else 1
    t2_rows.append((m, a1, a0, b1, b0, A, B, S, s_bin, "TAK" if is_p3 else "NIE", y))
    k2_dict[m] = str(y)

# Zad 3:
t3_rows = []
k3_dict = {}
for m in range(16):
    a1, a0, b1, b0 = (m>>3)&1, (m>>2)&1, (m>>1)&1, m&1
    A = 2*a1 + a0
    B = 2*b1 + b0
    P = A * B
    p_bin = f"{(P>>3)&1}{(P>>2)&1}{(P>>1)&1}{P&1}"
    is_mult = (P in [0, 2, 3, 4, 6, 9])
    y = 1 if is_mult else 0
    t3_rows.append((m, a1, a0, b1, b0, A, B, P, p_bin, "TAK" if is_mult else "NIE", y))
    k3_dict[m] = str(y)

# Zad 4:
t4_rows = []
k4_dict = {}
for m in range(16):
    a1, a0, b1, b0 = (m>>3)&1, (m>>2)&1, (m>>1)&1, m&1
    A = 2*a1 + a0
    B = 2*b1 + b0
    P = A * B
    p_bin = f"{(P>>3)&1}{(P>>2)&1}{(P>>1)&1}{P&1}"
    is_p2 = (P in [1, 2, 4])
    y = 0 if is_p2 else 1
    t4_rows.append((m, a1, a0, b1, b0, A, B, P, p_bin, "TAK" if is_p2 else "NIE", y))
    k4_dict[m] = str(y)

# Zad 5:
gray_plus_3 = [2, 6, 7, 5, 4, 12, 13, 15, 14, 10]
watts = [0, 1, 3, 2, 6, 14, 10, 11, 9, 8]
t5_rows = []
for d in range(10):
    g = gray_plus_3[d]
    w = watts[d]
    g_bin = bin(g)[2:].zfill(4)
    w_bin = bin(w)[2:].zfill(4)
    t5_rows.append((d, g, g_bin, w, w_bin))

k5_dicts = [{}, {}, {}, {}]
for m in range(16):
    if m in gray_plus_3:
        d = gray_plus_3.index(m)
        w = watts[d]
        for b in range(4):
            k5_dicts[3-b][m] = str((w >> b) & 1)
    else:
        for b in range(4):
            k5_dicts[3-b][m] = 'X'

# Zad 6:
t6_rows = []
for d in range(10):
    w = watts[d]
    g = gray_plus_3[d]
    w_bin = bin(w)[2:].zfill(4)
    g_bin = bin(g)[2:].zfill(4)
    t6_rows.append((d, w, w_bin, g, g_bin))

k6_dicts = [{}, {}, {}, {}]
for m in range(16):
    if m in watts:
        d = watts.index(m)
        g = gray_plus_3[d]
        for b in range(4):
            k6_dicts[3-b][m] = str((g >> b) & 1)
    else:
        for b in range(4):
            k6_dicts[3-b][m] = 'X'

# Zad 7:
t7_rows = []
k7_dict = {}
for m in range(16):
    p, q, a, b = (m>>3)&1, (m>>2)&1, (m>>1)&1, m&1
    op = "a + b" if p == q else "a · b"
    y = (a | b) if p == q else (a & b)
    t7_rows.append((m, p, q, a, b, op, y))
    k7_dict[m] = str(y)

# Zad 8:
t8_rows = []
for d in range(10):
    bcd_bin = bin(d)[2:].zfill(4)
    comp = 9 - d
    comp_bin = bin(comp)[2:].zfill(4)
    t8_rows.append((d, bcd_bin, comp, comp_bin))

k8_dicts = [{}, {}, {}, {}]
for m in range(16):
    if m < 10:
        c = 9 - m
        for b in range(4):
            k8_dicts[3-b][m] = str((c >> b) & 1)
    else:
        for b in range(4):
            k8_dicts[3-b][m] = 'X'

print("Generating Markdown...")

with open('lab1/Rozwiazania_Zadan_1-8.md', 'w', encoding='utf-8') as f:
    f.write("# Technika Układów Cyfrowych (TUC) — Laboratorium 1\n")
    f.write("## Kompleksowy projekt i analiza układów kombinacyjnych (Zadania 1–8)\n\n")
    f.write("Niniejszy dokument zawiera pełne opracowanie teoretyczne i praktyczne do wszystkich 8 zadań z instrukcji laboratoryjnej **Ćwiczenie 1: Układy kombinacyjne**.\n\n")
    f.write("### Założenia sprzętowe i dostępne zasoby:\n")
    f.write("- **Dostępne bramki:** duża liczba bramek **NAND** oraz **NOR** (o liczbie wejść: 2, 3, 4), **1 bramka XOR** oraz **kilka bramek NOT**.\n")
    f.write("- **Sygnały wejściowe:** podawane z zadajników (przełączników), **dostępne zarówno w postaci prostej, jak i zanegowanej** (np. $A_1$ i $\\overline{A_1}$). Oznacza to brak konieczności stosowania dodatkowych inwerterów do negacji wejść!\n")
    f.write("- **Wskaźniki:** diody LED wbudowane na płycie laboratoryjnej przy zadajnikach i wyjściach bramek.\n\n")
    f.write("---\n\n")

    # Zadanie 1
    f.write("## Zadanie 1: Sumator 2-bitowy z detektorem wielokrotności 2 lub 3\n\n")
    f.write("### 1. Sformułowanie zadania\n")
    f.write("Zaprojektuj układ dodający dwie 2-bitowe liczby binarne (podane w kodzie naturalnym dwójkowym). Kiedy suma jest wielokrotnością 2 lub 3, wyjście powinno przyjmować wartość 1, w przeciwnym przypadku 0.\n\n")
    f.write("### 2. Analiza matematyczna\n")
    f.write("Wejścia: liczby $A = (A_1 A_0)_2 \\in \\{0,1,2,3\\}$ oraz $B = (B_1 B_0)_2 \\in \\{0,1,2,3\\}$. Suma $S = A + B \\in \\{0, 1, 2, 3, 4, 5, 6\\}$.\n")
    f.write("Liczba $0$ jest wielokrotnością każdej liczby całkowitej ($0 = 0 \\cdot 2 = 0 \\cdot 3$).\n")
    f.write("- Wielokrotności 2 lub 3 w tym zakresie: **0, 2, 3, 4, 6** $\\implies Y = 1$.\n")
    f.write("- Wartości niebędące wielokrotnościami: **1, 5** $\\implies Y = 0$.\n\n")
    f.write("### 3. Tabela prawdy\n")
    f.write("| $m$ | $A_1$ | $A_0$ | $B_1$ | $B_0$ | $A_{10}$ | $B_{10}$ | Suma $S$ | $S_2 S_1 S_0$ | $Y$ (Wielokrotność 2 lub 3) |\n")
    f.write("| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |\n")
    for r in t1_rows:
        f.write(f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5]} | {r[6]} | {r[7]} | `{r[8]}` | **{r[9]}** |\n")
    f.write("\n### 4. Siatka Karnaugha\n\n")
    f.write(kmap_md(k1_dict))
    f.write("\n### 5. Minimalizacja funkcji (SOP)\n")
    f.write("Z siatki Karnaugha minimalna postać sumy iloczynów (SOP):\n")
    f.write("$$Y = \\overline{A_0}\\,\\overline{B_0} + A_0 B_0 + \\overline{A_1} B_1 + A_1 \\overline{B_1}$$\n")
    f.write("Zauważmy symetrię: $Y = \\overline{A_0 \\oplus B_0} + (A_1 \\oplus B_1)$.\n\n")
    f.write("### 6. Przekształcenie do struktury NAND-NAND (De Morgan)\n")
    f.write("$$Y = \\overline{ \\overline{\\overline{A_0}\\,\\overline{B_0}} \\cdot \\overline{A_0 B_0} \\cdot \\overline{\\overline{A_1} B_1} \\cdot \\overline{A_1 \\overline{B_1}} }$$\n\n")
    f.write("### 7. Realizacja sprzętowa\n")
    f.write("- 4 bramki NAND dwuwejściowe (dla iloczynów cząstkowych)\n")
    f.write("- 1 bramka NAND czterowejściowa (łącząca wyniki)\n")
    f.write("- **Łączna liczba bramek:** 5 bramek NAND. Wejścia proste i zanegowane pobieramy bezpośrednio z zadajników.\n\n")
    f.write("*(Wariant bez 0: Gdyby prowadzący wykluczył 0 z wielokrotności, $m_0=0$, funkcja to $Y = A_0 B_0 + \\overline{A_1} B_1 + A_1 \\overline{B_1} + \\overline{A_0} B_1 \\overline{B_0}$).*\n\n")
    f.write("---\n\n")

    # Zadanie 2
    f.write("## Zadanie 2: Sumator 2-bitowy z detektorem potęgi liczby 3\n\n")
    f.write("### 1. Sformułowanie zadania\n")
    f.write("Zaprojektuj układ dodający dwie 2-bitowe liczby binarne. Kiedy suma jest potęgą 3, wyjście powinno przyjmować wartość 0, w przeciwnym przypadku 1.\n\n")
    f.write("### 2. Analiza matematyczna\n")
    f.write("Potęgi liczby 3 w zakresie sum $0..6$: $3^0 = 1$ oraz $3^1 = 3$.\n")
    f.write("- Dla $S \\in \\{1, 3\\} \\implies Y = 0$\n")
    f.write("- Dla $S \\in \\{0, 2, 4, 5, 6\\} \\implies Y = 1$\n\n")
    f.write("### 3. Tabela prawdy\n")
    f.write("| $m$ | $A_1$ | $A_0$ | $B_1$ | $B_0$ | $A$ | $B$ | Suma $S$ | $S_2 S_1 S_0$ | Czy potęga 3? | $Y$ |\n")
    f.write("| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |\n")
    for r in t2_rows:
        f.write(f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5]} | {r[6]} | {r[7]} | `{r[8]}` | {r[9]} | **{r[10]}** |\n")
    f.write("\n### 4. Siatka Karnaugha\n\n")
    f.write(kmap_md(k2_dict))
    f.write("\n### 5. Minimalizacja funkcji (SOP) i realizacja NAND\n")
    f.write("$$Y = \\overline{A_0}\\,\\overline{B_0} + A_0 B_0 + A_1 B_1$$\n")
    f.write("W strukturze NAND-NAND:\n")
    f.write("$$Y = \\overline{ \\overline{\\overline{A_0}\\,\\overline{B_0}} \\cdot \\overline{A_0 B_0} \\cdot \\overline{A_1 B_1} }$$\n")
    f.write("- 3 bramki NAND dwuwejściowe + 1 bramka NAND trzywejściowa.\n")
    f.write("- **Łączna liczba bramek:** 4 bramki NAND.\n\n")
    f.write("---\n\n")

    # Zadanie 3
    f.write("## Zadanie 3: Układ mnożący 2-bitowy z detektorem wielokrotności 2 lub 3\n\n")
    f.write("### 1. Sformułowanie zadania\n")
    f.write("Zaprojektuj układ mnożący dwie 2-bitowe liczby binarne. Kiedy iloczyn jest wielokrotnością 2 lub 3, wyjście powinno przyjmować wartość 1, w przeciwnym przypadku 0.\n\n")
    f.write("### 2. Analiza matematyczna\n")
    f.write("Wartości iloczynu $P = A \\cdot B \\in \\{0, 1, 2, 3, 4, 6, 9\\}$.\n")
    f.write("Wszystkie te liczby oprócz $P = 1$ są podzielne przez 2 lub 3 ($0, 2, 3, 4, 6, 9$).\n")
    f.write("Iloczyn $P = 1$ zachodzi wyłącznie dla $A = 1$ i $B = 1$ (minterm $m_5 = 0101_2$).\n")
    f.write("Zatem $Y = 0$ tylko dla $m_5$, dla pozostałych 15 mintermów $Y = 1$.\n\n")
    f.write("### 3. Tabela prawdy\n")
    f.write("| $m$ | $A_1$ | $A_0$ | $B_1$ | $B_0$ | $A$ | $B$ | Iloczyn $P$ | $P_3 P_2 P_1 P_0$ | Wielokrotność 2 lub 3? | $Y$ |\n")
    f.write("| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |\n")
    for r in t3_rows:
        f.write(f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5]} | {r[6]} | {r[7]} | `{r[8]}` | {r[9]} | **{r[10]}** |\n")
    f.write("\n### 4. Siatka Karnaugha\n\n")
    f.write(kmap_md(k3_dict))
    f.write("\n### 5. Realizacja sprzętowa\n")
    f.write("Funkcja wyjściowa to negacja pojedynczego mintermu $m_5$:\n")
    f.write("$$Y = \\overline{m_5} = \\overline{\\overline{A_1} \\cdot A_0 \\cdot \\overline{B_1} \\cdot B_0}$$\n")
    f.write("- **Łączna liczba bramek:** DOKŁADNIE 1 BRAMKA NAND 4-WEJŚCIOWA!\n\n")
    f.write("---\n\n")

    # Zadanie 4
    f.write("## Zadanie 4: Układ mnożący 2-bitowy z detektorem potęgi liczby 2\n\n")
    f.write("### 1. Sformułowanie zadania\n")
    f.write("Zaprojektuj układ mnożący dwie 2-bitowe liczby binarne. Kiedy iloczyn jest potęgą 2, wyjście powinno przyjmować wartość 0, w przeciwnym przypadku 1.\n\n")
    f.write("### 2. Analiza matematyczna\n")
    f.write("Potęgi liczby 2 w zbiorze iloczynów: $2^0 = 1, 2^1 = 2, 2^2 = 4$.\n")
    f.write("Zera wyjściowe występują dla: $P=1$ ($m_5$), $P=2$ ($m_6, m_9$), $P=4$ ($m_{10}$). Zbiór zer: $\\{5, 6, 9, 10\\}$. Dla pozostałych 12 mintermów $Y = 1$.\n\n")
    f.write("### 3. Tabela prawdy\n")
    f.write("| $m$ | $A_1$ | $A_0$ | $B_1$ | $B_0$ | $A$ | $B$ | Iloczyn $P$ | $P_3 P_2 P_1 P_0$ | Czy potęga 2? | $Y$ |\n")
    f.write("| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |\n")
    for r in t4_rows:
        f.write(f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5]} | {r[6]} | {r[7]} | `{r[8]}` | {r[9]} | **{r[10]}** |\n")
    f.write("\n### 4. Siatka Karnaugha\n\n")
    f.write(kmap_md(k4_dict))
    f.write("\n### 5. Minimalizacja i postać NAND-NAND\n")
    f.write("$$Y = \\overline{A_1}\\,\\overline{A_0} + A_1 A_0 + \\overline{B_1}\\,\\overline{B_0} + B_1 B_0$$\n")
    f.write("W strukturze NAND-NAND:\n")
    f.write("$$Y = \\overline{ \\overline{\\overline{A_1}\\,\\overline{A_0}} \\cdot \\overline{A_1 A_0} \\cdot \\overline{\\overline{B_1}\\,\\overline{B_0}} \\cdot \\overline{B_1 B_0} }$$\n")
    f.write("- **Łączna liczba bramek:** 4 bramki NAND dwuwejściowe + 1 bramka NAND czterowejściowa (łącznie 5 bramek NAND).\n\n")
    f.write("---\n\n")

    # Zadanie 5
    f.write("## Zadanie 5: Translator z kodu Graya+3 na kod Wattsa\n\n")
    f.write("### 1. Tabela przekodowania (z uwzględnieniem stanów nieistotnych X)\n")
    f.write("Kombinacje zabronione (stany nieistotne X): $m \\in \\{0, 1, 3, 8, 9, 11\\}$.\n\n")
    f.write("| Cyfra $D_{10}$ | Kod Graya+3 ($G_3 G_2 G_1 G_0$) | $m$ | Kod Wattsa ($W_3 W_2 W_1 W_0$) |\n")
    f.write("| :---: | :---: | :---: | :---: |\n")
    for r in t5_rows:
        f.write(f"| {r[0]} | `{r[2]}` | {r[1]} | `{r[4]}` |\n")
    f.write("\n### 2. Siatki Karnaugha i zminimalizowane funkcje wyjściowe\n")
    f.write("#### Wyjście $W_3$:\n")
    f.write(kmap_md(k5_dicts[3], ("G3", "G2"), ("G1", "G0")))
    f.write("$$W_3 = G_3$$ *(połączenie bezpośrednie drutem, 0 bramek)*\n\n")
    f.write("#### Wyjście $W_2$:\n")
    f.write(kmap_md(k5_dicts[2], ("G3", "G2"), ("G1", "G0")))
    f.write("$$W_2 = \\overline{G_1}\\,\\overline{G_0} = \\overline{G_1 + G_0} = \\text{NOR2}(G_1, G_0)$$ *(1 bramka NOR-2)*\n\n")
    f.write("#### Wyjście $W_1$:\n")
    f.write(kmap_md(k5_dicts[1], ("G3", "G2"), ("G1", "G0")))
    f.write("$$W_1 = \\overline{G_1} + G_0 = \\overline{G_1 \\overline{G_0}} = \\text{NAND2}(G_1, \\overline{G_0})$$ *(1 bramka NAND-2)*\n\n")
    f.write("#### Wyjście $W_0$:\n")
    f.write(kmap_md(k5_dicts[0], ("G3", "G2"), ("G1", "G0")))
    f.write("$$W_0 = G_2 G_1 = \\overline{\\overline{G_2} + \\overline{G_1}} = \\text{NOR2}(\\overline{G_2}, \\overline{G_1})$$ *(1 bramka NOR-2)*\n\n")
    f.write("### 3. Podsumowanie sprzętowe Zadania 5\n")
    f.write("- **Łączna liczba bramek:** ZALEDWIE 3 BRAMKI (2 bramki NOR-2 i 1 bramka NAND-2)!\n\n")
    f.write("---\n\n")

    # Zadanie 6
    f.write("## Zadanie 6: Translator z kodu Wattsa na kod Graya+3\n\n")
    f.write("### 1. Tabela przekodowania\n")
    f.write("Kombinacje zabronione (stany nieistotne X): $m \\in \\{4, 5, 7, 12, 13, 15\\}$.\n\n")
    f.write("| Cyfra $D_{10}$ | Kod Wattsa ($W_3 W_2 W_1 W_0$) | $m$ | Kod Graya+3 ($G_3 G_2 G_1 G_0$) |\n")
    f.write("| :---: | :---: | :---: | :---: |\n")
    for r in t6_rows:
        f.write(f"| {r[0]} | `{r[2]}` | {r[1]} | `{r[4]}` |\n")
    f.write("\n### 2. Siatki Karnaugha i zminimalizowane funkcje wyjściowe\n")
    f.write("#### Wyjście $G_3$:\n")
    f.write(kmap_md(k6_dicts[3], ("W3", "W2"), ("W1", "W0")))
    f.write("$$G_3 = W_3$$ *(połączenie bezpośrednie drutem, 0 bramek)*\n\n")
    f.write("#### Wyjście $G_2$:\n")
    f.write(kmap_md(k6_dicts[2], ("W3", "W2"), ("W1", "W0")))
    f.write("$$G_2 = W_1 + W_0 = \\overline{\\overline{W_1} \\cdot \\overline{W_0}} = \\text{NAND2}(\\overline{W_1}, \\overline{W_0})$$ *(1 bramka NAND-2)*\n\n")
    f.write("#### Wyjście $G_1$:\n")
    f.write(kmap_md(k6_dicts[1], ("W3", "W2"), ("W1", "W0")))
    f.write("$$G_1 = \\overline{W_1} + W_0 = \\overline{W_1 \\overline{W_0}} = \\text{NAND2}(W_1, \\overline{W_0})$$ *(1 bramka NAND-2)*\n\n")
    f.write("#### Wyjście $G_0$:\n")
    f.write(kmap_md(k6_dicts[0], ("W3", "W2"), ("W1", "W0")))
    f.write("$$G_0 = \\overline{W_2} W_1 = \\overline{W_2 + \\overline{W_1}} = \\text{NOR2}(W_2, \\overline{W_1})$$ *(1 bramka NOR-2)*\n\n")
    f.write("### 3. Podsumowanie sprzętowe Zadania 6\n")
    f.write("- **Łączna liczba bramek:** ZALEDWIE 3 BRAMKI (2 bramki NAND-2 i 1 bramka NOR-2)!\n\n")
    f.write("---\n\n")

    # Zadanie 7
    f.write("## Zadanie 7: Układ programowalny sumy/iloczynu logicznego (p, q, a, b)\n\n")
    f.write("### 1. Sformułowanie zadania\n")
    f.write("Układ o dwóch wejściach programujących $p, q$ oraz wejściach danych $a, b$. Gdy $p = q$, realizowana jest suma logiczna $Y = a + b$. Gdy $p \\neq q$, realizowany jest iloczyn logiczny $Y = a \\cdot b$.\n\n")
    f.write("### 2. Tabela prawdy\n")
    f.write("| $m$ | $p$ | $q$ | $a$ | $b$ | Realizowana operacja | Wyjście $Y$ |\n")
    f.write("| :---: | :---: | :---: | :---: | :---: | :---: | :---: |\n")
    for r in t7_rows:
        f.write(f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | `{r[5]}` | **{r[6]}** |\n")
    f.write("\n### 3. Siatka Karnaugha\n\n")
    f.write(kmap_md(k7_dict, ("p", "q"), ("a", "b")))
    f.write("\n### 4. Wykorzystanie 1 bramki XOR i minimalizacja\n")
    f.write("Relację $p = q$ realizujemy z użyciem wejścia zanegowanego $\\overline{p}$ na 1 bramce XOR:\n")
    f.write("$$eq = \\overline{p} \\oplus q$$\n")
    f.write("Następnie funkcję wyjściową $Y = eq \\cdot a + eq \\cdot b + a \\cdot b$ realizujemy w technologii NAND:\n")
    f.write("$$Y = \\overline{ \\overline{eq \\cdot a} \\cdot \\overline{eq \\cdot b} \\cdot \\overline{a \\cdot b} }$$\n")
    f.write("- **Łączna liczba bramek:** Dokładnie 1 bramka XOR oraz 4 bramki NAND (3x NAND-2 i 1x NAND-3).\n\n")
    f.write("---\n\n")

    # Zadanie 8
    f.write("## Zadanie 8: Translator z kodu BCD 8421 na kod uzupełnienia do 9\n\n")
    f.write("### 1. Sformułowanie zadania\n")
    f.write("Dla cyfry $D \\in \\{0, \\dots, 9\\}$ podanej w kodzie BCD 8421 ($A B C D$) generujemy kod $9 - D$ ($Y_3 Y_2 Y_1 Y_0$). Mintermy $10..15$ to stany zabronione (X).\n\n")
    f.write("### 2. Tabela przekodowania\n")
    f.write("| Cyfra $D_{10}$ | Wejście BCD ($A B C D$) | $m$ | $9 - D_{10}$ | Wyjście U9 ($Y_3 Y_2 Y_1 Y_0$) |\n")
    f.write("| :---: | :---: | :---: | :---: |\n")
    for r in t8_rows:
        f.write(f"| {r[0]} | `{r[1]}` | {r[0]} | {r[2]} | `{r[3]}` |\n")
    f.write("\n### 3. Siatki Karnaugha i zminimalizowane funkcje wyjściowe\n")
    f.write("#### Wyjście $Y_3$ (MSB):\n")
    f.write(kmap_md(k8_dicts[3], ("A", "B"), ("C", "D")))
    f.write("$$Y_3 = \\overline{A}\\,\\overline{B}\\,\\overline{C} = \\overline{A + B + C} = \\text{NOR3}(A, B, C)$$ *(1 bramka NOR-3)*\n\n")
    f.write("#### Wyjście $Y_2$:\n")
    f.write(kmap_md(k8_dicts[2], ("A", "B"), ("C", "D")))
    f.write("$$Y_2 = \\overline{B} C + B \\overline{C} = B \\oplus C = \\text{XOR2}(B, C)$$ *(1 bramka XOR-2)*\n\n")
    f.write("#### Wyjście $Y_1$:\n")
    f.write(kmap_md(k8_dicts[1], ("A", "B"), ("C", "D")))
    f.write("$$Y_1 = C$$ *(połączenie bezpośrednie drutem, 0 bramek)*\n\n")
    f.write("#### Wyjście $Y_0$ (LSB):\n")
    f.write(kmap_md(k8_dicts[0], ("A", "B"), ("C", "D")))
    f.write("$$Y_0 = \\overline{D}$$ *(z wejścia zanegowanego, 0 bramek)*\n\n")
    f.write("### 4. Podsumowanie sprzętowe Zadania 8\n")
    f.write("- **Łączna liczba bramek:** DOKŁADNIE 1 BRAMKA XOR ORAZ 1 BRAMKA NOR-3!\n\n")
    f.write("---\n\n")

    # Podsumowanie
    f.write("## Podsumowanie zużycia bramek i układów scalonych\n\n")
    f.write("| Zadanie | Realizowana funkcja | Bramki NAND | Bramki NOR | Bramki XOR | Inwertery NOT | Połączenia bezpośrednie |\n")
    f.write("| :--- | :--- | :---: | :---: | :---: | :---: | :---: |\n")
    f.write("| **Zadanie 1** | Sumator 2b $\\to$ wielokrotność 2 lub 3 | 4x NAND2, 1x NAND4 | — | — | 0 | — |\n")
    f.write("| **Zadanie 2** | Sumator 2b $\\to$ potęga 3 ($Y=0$) | 3x NAND2, 1x NAND3 | — | — | 0 | — |\n")
    f.write("| **Zadanie 3** | Mnożnik 2b $\\to$ wielokrotność 2 lub 3 | 1x NAND4 | — | — | 0 | — |\n")
    f.write("| **Zadanie 4** | Mnożnik 2b $\\to$ potęga 2 ($Y=0$) | 4x NAND2, 1x NAND4 | — | — | 0 | — |\n")
    f.write("| **Zadanie 5** | Translator Gray+3 $\\to$ Watts | 1x NAND2 | 2x NOR2 | — | 0 | 1 ($W_3 = G_3$) |\n")
    f.write("| **Zadanie 6** | Translator Watts $\\to$ Gray+3 | 2x NAND2 | 1x NOR2 | — | 0 | 1 ($G_3 = W_3$) |\n")
    f.write("| **Zadanie 7** | Układ programowalny $p, q, a, b$ | 3x NAND2, 1x NAND3 | — | **1x XOR2** | 0 | — |\n")
    f.write("| **Zadanie 8** | Translator BCD 8421 $\\to$ U9 | — | 1x NOR3 | **1x XOR2** | 0 | 2 ($Y_1=C, Y_0=\\overline{D}$) |\n")

print("Markdown generated successfully!")
