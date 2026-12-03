import os
import itertools

# Read SVGs
svgs = {}
for i in range(1, 9):
    with open(f'lab1/schematy/zad{i}.svg', 'r', encoding='utf-8') as f:
        svgs[i] = f.read()

def kmap_html(val_dict, r_names=("A1", "A0"), c_names=("B1", "B0")):
    gray = [(0,0), (0,1), (1,1), (1,0)]
    gray_labels = ["00", "01", "11", "10"]
    html = f'''<table class="kmap-table">
    <thead>
      <tr>
        <th class="kmap-corner">{r_names[0]}{r_names[1]} \\ {c_names[0]}{c_names[1]}</th>
        <th>00</th><th>01</th><th>11</th><th>10</th>
      </tr>
    </thead>
    <tbody>'''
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
    md = f'| {r_names[0]}{r_names[1]} \\ {c_names[0]}{c_names[1]} | **00** | **01** | **11** | **10** |\n'
    md += '| :---: | :---: | :---: | :---: | :---: |\n'
    for r_idx, (r1, r0) in enumerate(gray):
        row_vals = []
        for c_idx, (c1, c0) in enumerate(gray):
            m = (r1<<3) | (r0<<2) | (c1<<1) | c0
            val = str(val_dict.get(m, '0'))
            row_vals.append(f'**{val}** <sub style="color:#888">m{m}</sub>')
        md += f'| **{gray_labels[r_idx]}** | ' + ' | '.join(row_vals) + ' |\n'
    return md

# ==================== DATA GENERATION ====================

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

# Zad 5: Gray+3 -> Watts
gray_plus_3 = [2, 6, 7, 5, 4, 12, 13, 15, 14, 10]
watts = [0, 1, 3, 2, 6, 14, 10, 11, 9, 8]
t5_rows = []
for d in range(10):
    g = gray_plus_3[d]
    w = watts[d]
    g_bin = bin(g)[2:].zfill(4)
    w_bin = bin(w)[2:].zfill(4)
    t5_rows.append((d, g, g_bin, w, w_bin))

k5_dicts = [{}, {}, {}, {}] # W3, W2, W1, W0
for m in range(16):
    if m in gray_plus_3:
        d = gray_plus_3.index(m)
        w = watts[d]
        for b in range(4):
            k5_dicts[3-b][m] = str((w >> b) & 1)
    else:
        for b in range(4):
            k5_dicts[3-b][m] = 'X'

# Zad 6: Watts -> Gray+3
t6_rows = []
for d in range(10):
    w = watts[d]
    g = gray_plus_3[d]
    w_bin = bin(w)[2:].zfill(4)
    g_bin = bin(g)[2:].zfill(4)
    t6_rows.append((d, w, w_bin, g, g_bin))

k6_dicts = [{}, {}, {}, {}] # G3, G2, G1, G0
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

# Zad 8: BCD -> U9
t8_rows = []
for d in range(10):
    bcd_bin = bin(d)[2:].zfill(4)
    comp = 9 - d
    comp_bin = bin(comp)[2:].zfill(4)
    t8_rows.append((d, bcd_bin, comp, comp_bin))

k8_dicts = [{}, {}, {}, {}] # Y3, Y2, Y1, Y0
for m in range(16):
    if m < 10:
        c = 9 - m
        for b in range(4):
            k8_dicts[3-b][m] = str((c >> b) & 1)
    else:
        for b in range(4):
            k8_dicts[3-b][m] = 'X'

print("All tables and K-maps prepared successfully.")

# ==================== BUILD MARKDOWN ====================
md = """# Technika Układów Cyfrowych (TUC) — Laboratorium 1
## Kompleksowy projekt i analiza układów kombinacyjnych (Zadania 1–8)

Niniejszy dokument zawiera pełne opracowanie teoretyczne i praktyczne do wszystkich 8 zadań z instrukcji laboratoryjnej **Ćwiczenie 1: Układy kombinacyjne**.

### Założenia sprzętowe i dostępne zasoby:
- **Dostępne bramki:** duża liczba bramek **NAND** oraz **NOR** (o różnej liczbie wejść: 2, 3, 4), **1 bramka XOR** oraz **kilka bramek NOT**.
- **Sygnały wejściowe:** podawane z zadajników (przełączników), **dostępne zarówno w postaci prostej, jak i zanegowanej** (np. $A_1$ i $\\overline{A_1}$). Oznacza to brak konieczności stosowania dodatkowych inwerterów do negacji wejść!
- **Wskaźniki:** diody LED wbudowane na płycie laboratoryjnej przy zadajnikach i wyjściach bramek.

---

## SPIS TREŚCI
1. [Zadanie 1: Sumator 2-bitowy z detektorem wielokrotności 2 lub 3](#zadanie-1)
2. [Zadanie 2: Sumator 2-bitowy z detektorem potęgi liczby 3](#zadanie-2)
3. [Zadanie 3: Układ mnożący 2-bitowy z detektorem wielokrotności 2 lub 3](#zadanie-3)
4. [Zadanie 4: Układ mnożący 2-bitowy z detektorem potęgi liczby 2](#zadanie-4)
5. [Zadanie 5: Translator 4-bitowy: Kod Graya+3 na kod Wattsa](#zadanie-5)
6. [Zadanie 6: Translator 4-bitowy: Kod Wattsa na kod Graya+3](#zadanie-6)
7. [Zadanie 7: Układ programowalny sumy/iloczynu logicznego (p, q, a, b)](#zadanie-7)
8. [Zadanie 8: Translator z kodu BCD 8421 na kod uzupełnienia do 9](#zadanie-8)
9. [Podsumowanie zużycia bramek i układów scalonych](#podsumowanie-sprzetowe)

---

<a name="zadanie-1"></a>
## Zadanie 1: Sumator 2-bitowy z detektorem wielokrotności 2 lub 3

### 1. Sformułowanie zadania
Zaprojektować układ dodający dwie 2-bitowe liczby binarne $A = (A_1 A_0)_2$ oraz $B = (B_1 B_0)_2$ podane w naturalnym kodzie dwójkowym (NKB).
Kiedy suma $S = A + B$ jest **wielokrotnością liczby 2 lub 3**, wyjście $Y$ powinno przyjmować wartość **1**, w przeciwnym przypadku **0**.

### 2. Analiza matematyczna
Liczby wejściowe: $A, B \\in \\{0, 1, 2, 3\\}$. Suma $S = A + B$ przyjmuje wartości z zakresu $S \\in \\{0, 1, 2, 3, 4, 5, 6\\}$.
W matematyce liczba $0$ jest wielokrotnością każdej liczby całkowitej ($0 = 0 \\cdot 2 = 0 \\cdot 3$).
- Wielokrotności 2 lub 3 w tym zakresie: **0, 2, 3, 4, 6** $\\implies Y = 1$.
- Wartości niebędące wielokrotnościami: **1, 5** $\\implies Y = 0$.

### 3. Tabela prawdy
| $m$ | $A_1$ | $A_0$ | $B_1$ | $B_0$ | $A_{10}$ | $B_{10}$ | Suma $S$ | $S_2 S_1 S_0$ | $Y$ (Wielokrotność 2 lub 3) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
"""
for r in t1_rows:
    md += f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5]} | {r[6]} | {r[7]} | `{r[8]}` | **{r[9]}** |\n"

md += f"""
### 4. Siatka Karnaugha
Postać kanoniczna sumy (mintermów):
$$Y = \\sum m(0, 2, 3, 5, 6, 7, 8, 9, 10, 12, 13, 15)$$
Miejsca zerowe (maxtermy):
$$Y = \\prod M(1, 4, 11, 14)$$

{kmap_md(k1_dict)}

### 5. Minimalizacja funkcji (SOP)
Z siatki Karnaugha łączymy jedynki w 4 czwórki sąsiadujących pól:
1. Składnik 1 (narożniki i brzegi): $\\overline{A_0} \\cdot \\overline{B_0}$ (obejmuje $m_0, m_2, m_8, m_{10}$)
2. Składnik 2: $A_0 \\cdot B_0$ (obejmuje $m_5, m_7, m_{13}, m_{15}$)
3. Składnik 3: $\\overline{A_1} \\cdot B_1$ (obejmuje $m_2, m_3, m_6, m_7$)
4. Składnik 4: $A_1 \\cdot \\overline{B_1}$ (obejmuje $m_8, m_9, m_{12}, m_{13}$)

Otrzymujemy minimalną postać sumy iloczynów (SOP):
$$Y = \\overline{A_0}\\,\\overline{B_0} + A_0 B_0 + \\overline{A_1} B_1 + A_1 \\overline{B_1}$$

Zauważmy elegancką strukturę symetrii:
$$Y = \\overline{A_0 \\oplus B_0} + (A_1 \\oplus B_1)$$

### 6. Przekształcenie do struktury NAND-NAND (De Morgan)
Stosując dwukrotną negację i prawa De Morgana:
$$Y = \\overline{ \\overline{\\overline{A_0}\\,\\overline{B_0}} \\cdot \\overline{A_0 B_0} \\cdot \\overline{\\overline{A_1} B_1} \\cdot \\overline{A_1 \\overline{B_1}} }$$

### 7. Realizacja sprzętowa (Schemat)
- **Warstwa wejściowa:** 4 bramki NAND dwuwejściowe:
  - $U_1 = \\text{NAND}(\\overline{A_0}, \\overline{B_0})$
  - $U_2 = \\text{NAND}(A_0, B_0)$
  - $U_3 = \\text{NAND}(\\overline{A_1}, B_1)$
  - $U_4 = \\text{NAND}(A_1, \\overline{B_1})$
- **Warstwa wyjściowa:** 1 bramka NAND czterowejściowa (lub drzewo dwóch NAND-2 i jednego NOR):
  - $Y = \\text{NAND}(U_1, U_2, U_3, U_4)$
- **Łączna liczba bramek:** 5 bramek NAND. (Wejścia zanegowane $\\overline{A_0}, \\overline{B_0}, \\overline{A_1}, \\overline{B_1}$ pobieramy bezpośrednio z zadajników).

*(Wariant alternatywny: Gdyby prowadzący wykluczył 0 z wielokrotności, wówczas $m_0$ przybiera wartość 0, a zminimalizowana funkcja przyjmuje postać $Y = A_0 B_0 + \\overline{A_1} B_1 + A_1 \\overline{B_1} + \\overline{A_0} B_1 \\overline{B_0}$).*

---

<a name="zadanie-2"></a>
## Zadanie 2: Sumator 2-bitowy z detektorem potęgi liczby 3

### 1. Sformułowanie zadania
Zaprojektować układ dodający dwie 2-bitowe liczby binarne $A$ i $B$.
Kiedy suma $S = A + B$ jest **potęgą liczby 3**, wyjście powinno przyjmować wartość **0**, w przeciwnym przypadku **1**.

### 2. Analiza matematyczna
Suma $S \\in \\{0, 1, 2, 3, 4, 5, 6\\}$.
Potęgi liczby 3 w tym przedziale to:
- $3^0 = 1$
- $3^1 = 3$
($3^2 = 9 > 6$ poza zakresem).
Warunek zadania mówi:
- Dla $S \\in \\{1, 3\\} \\implies Y = 0$
- Dla $S \\in \\{0, 2, 4, 5, 6\\} \\implies Y = 1$

### 3. Tabela prawdy
| $m$ | $A_1$ | $A_0$ | $B_1$ | $B_0$ | $A$ | $B$ | Suma $S$ | $S_2 S_1 S_0$ | Czy potęga 3? | $Y$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
"""
for r in t2_rows:
    md += f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5]} | {r[6]} | {r[7]} | `{r[8]}` | {r[9]} | **{r[10]}** |\n"

md += f"""
### 4. Siatka Karnaugha
Mintermy jedynkowe:
$$Y = \\sum m(0, 2, 5, 7, 8, 10, 11, 13, 14, 15)$$
Miejsca zerowe:
$$Y = 0 \\iff m \\in \\{1, 3, 4, 6, 9, 12\\}$$

{kmap_md(k2_dict)}

### 5. Minimalizacja funkcji (SOP)
Grupując jedynki na siatce Karnaugha:
1. Grupa 4 pól: $\\overline{A_0}\\,\\overline{B_0}$ (pola $m_0, m_2, m_8, m_{10}$)
2. Grupa 4 pól: $A_0 B_0$ (pola $m_5, m_7, m_{13}, m_{15}$)
3. Grupa 4 pól: $A_1 B_1$ (pola $m_{10}, m_{11}, m_{14}, m_{15}$)

Minimalna postać SOP:
$$Y = \\overline{A_0}\\,\\overline{B_0} + A_0 B_0 + A_1 B_1$$

### 6. Realizacja na bramkach NAND
$$Y = \\overline{ \\overline{\\overline{A_0}\\,\\overline{B_0}} \\cdot \\overline{A_0 B_0} \\cdot \\overline{A_1 B_1} }$$
- **Warstwa 1:** 3 bramki NAND dwuwejściowe:
  - $U_1 = \\text{NAND}(\\overline{A_0}, \\overline{B_0})$
  - $U_2 = \\text{NAND}(A_0, B_0)$
  - $U_3 = \\text{NAND}(A_1, B_1)$
- **Warstwa 2:** 1 bramka NAND trzywejściowa:
  - $Y = \\text{NAND}(U_1, U_2, U_3)$
- **Łączna liczba bramek:** TYLKO 4 BRAMKI NAND!

---

<a name="zadanie-3"></a>
## Zadanie 3: Układ mnożący 2-bitowy z detektorem wielokrotności 2 lub 3

### 1. Sformułowanie zadania
Zaprojektować układ mnożący dwie 2-bitowe liczby binarne $A$ i $B$.
Kiedy iloczyn $P = A \\cdot B$ jest **wielokrotnością 2 lub 3**, wyjście powinno przyjmować wartość **1**, w przeciwnym przypadku **0**.

### 2. Analiza matematyczna
Możliwe wartości iloczynu $P = A \\cdot B$ dla $A, B \\in \\{0, 1, 2, 3\\}$:
$$\\{0, 1, 2, 3, 4, 6, 9\\}$$
Sprawdźmy podzielność:
- $0 = 0 \\cdot 2 = 0 \\cdot 3$ (wielokrotność 2 i 3) $\\implies Y = 1$
- $1$ — **NIE jest wielokrotnością 2 ani 3** $\\implies Y = 0$
- $2 = 1 \\cdot 2$ (wielokrotność 2) $\\implies Y = 1$
- $3 = 1 \\cdot 3$ (wielokrotność 3) $\\implies Y = 1$
- $4 = 2 \\cdot 2$ (wielokrotność 2) $\\implies Y = 1$
- $6 = 3 \\cdot 2 = 2 \\cdot 3$ (wielokrotność 2 i 3) $\\implies Y = 1$
- $9 = 3 \\cdot 3$ (wielokrotność 3) $\\implies Y = 1$

Jedynym przypadkiem dającym $Y = 0$ jest $P = 1$, co zachodzi **wyłącznie** dla $A = 1$ i $B = 1$, czyli kombinacji $(0, 1, 0, 1)_2 = m_5$!

### 3. Tabela prawdy
| $m$ | $A_1$ | $A_0$ | $B_1$ | $B_0$ | $A$ | $B$ | Iloczyn $P$ | $P_3 P_2 P_1 P_0$ | Wielokrotność 2 lub 3? | $Y$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
"""
for r in t3_rows:
    md += f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5]} | {r[6]} | {r[7]} | `{r[8]}` | {r[9]} | **{r[10]}** |\n"

md += f"""
### 4. Siatka Karnaugha
Postać kanoniczna:
$$Y = \\sum m(0, 1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15)$$
Pojedyncze zero występuje w komórce $m_5$:

{kmap_md(k3_dict)}

### 5. Minimalizacja funkcji i realizacja sprzętowa
Ponieważ na siatce występuje tylko jedno zero w polu $m_5 = \\overline{A_1} A_0 \\overline{B_1} B_0$, funkcja $Y$ jest po prostu negacją tego mintermu:
$$Y = \\overline{m_5} = \\overline{\\overline{A_1} \\cdot A_0 \\cdot \\overline{B_1} \\cdot B_0}$$

Jest to definicja **pojedynczej bramki NAND 4-wejściowej**!
- Wejścia bramki: $\\overline{A_1}$, $A_0$, $\\overline{B_1}$, $B_0$ (wszystkie dostępne bezpośrednio na stanowisku laboratoryjnym).
- Wyjście: $Y$.
- **Łączna liczba bramek:** DOKŁADNIE 1 BRAMKA NAND-4!

*(Wariant alternatywny: Gdyby 0 nie było wielokrotnością, czyli $P \\in \\{2, 3, 4, 6, 9\\}$, wtedy jedynki to $m \\in \\{6, 7, 9, 10, 11, 13, 14, 15\\}$, a minimalna postać to $Y = A_0 B_1 + A_1 B_0 + A_1 B_1$, co realizuje się na 3 bramkach NAND-2 i 1 bramce NAND-3).*

---

<a name="zadanie-4"></a>
## Zadanie 4: Układ mnożący 2-bitowy z detektorem potęgi liczby 2

### 1. Sformułowanie zadania
Zaprojektować układ mnożący dwie 2-bitowe liczby binarne $A$ i $B$.
Kiedy iloczyn $P = A \\cdot B$ jest **potęgą liczby 2**, wyjście powinno przyjmować wartość **0**, w przeciwnym przypadku **1**.

### 2. Analiza matematyczna
Możliwe wartości iloczynu $P \\in \\{0, 1, 2, 3, 4, 6, 9\\}$.
Potęgi liczby 2 w tym zbiorze to:
- $2^0 = 1$
- $2^1 = 2$
- $2^2 = 4$
Warunek wyjścia:
- Dla $P \\in \\{1, 2, 4\\} \\implies Y = 0$
- Dla $P \\in \\{0, 3, 6, 9\\} \\implies Y = 1$

Przypadki, w których iloczyn daje potęgę 2:
- $P = 1$: $A=1, B=1 \\implies m_5 = (0, 1, 0, 1)$
- $P = 2$: $A=1, B=2 \\implies m_6 = (0, 1, 1, 0)$ oraz $A=2, B=1 \\implies m_9 = (1, 0, 0, 1)$
- $P = 4$: $A=2, B=2 \\implies m_{10} = (1, 0, 1, 0)$
Zatem zera funkcji to zbiór mintermów: $\\{5, 6, 9, 10\\}$.

### 3. Tabela prawdy
| $m$ | $A_1$ | $A_0$ | $B_1$ | $B_0$ | $A$ | $B$ | Iloczyn $P$ | $P_3 P_2 P_1 P_0$ | Czy potęga 2? | $Y$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
"""
for r in t4_rows:
    md += f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5]} | {r[6]} | {r[7]} | `{r[8]}` | {r[9]} | **{r[10]}** |\n"

md += f"""
### 4. Siatka Karnaugha
Jedynki obejmują 12 mintermów:
$$Y = \\sum m(0, 1, 2, 3, 4, 7, 8, 11, 12, 13, 14, 15)$$

{kmap_md(k4_dict)}

### 5. Minimalizacja funkcji (SOP)
Zauważmy, że zera $\\{5, 6, 9, 10\\}$ tworzą centralny kwadrat $2 \\times 2$ na siatce Karnaugha.
Wszystkie pozostałe pola są jedynkami! Grupujemy jedynki w 4 czwórki:
1. Wiersz 1 ($A = 0$): $\\overline{A_1}\\,\\overline{A_0}$
2. Wiersz 3 ($A = 3$): $A_1 A_0$
3. Kolumna 1 ($B = 0$): $\\overline{B_1}\\,\\overline{B_0}$
4. Kolumna 3 ($B = 3$): $B_1 B_0$

Minimalna postać SOP:
$$Y = \\overline{A_1}\\,\\overline{A_0} + A_1 A_0 + \\overline{B_1}\\,\\overline{B_0} + B_1 B_0$$

Faktoryzacja za pomocą XNOR:
$$Y = \\overline{A_1 \\oplus A_0} + \\overline{B_1 \\oplus B_0}$$

### 6. Realizacja na bramkach NAND
$$Y = \\overline{ \\overline{\\overline{A_1}\\,\\overline{A_0}} \\cdot \\overline{A_1 A_0} \\cdot \\overline{\\overline{B_1}\\,\\overline{B_0}} \\cdot \\overline{B_1 B_0} }$$
- **Warstwa 1:** 4 bramki NAND dwuwejściowe:
  - $U_1 = \\text{NAND}(\\overline{A_1}, \\overline{A_0})$
  - $U_2 = \\text{NAND}(A_1, A_0)$
  - $U_3 = \\text{NAND}(\\overline{B_1}, \\overline{B_0})$
  - $U_4 = \\text{NAND}(B_1, B_0)$
- **Warstwa 2:** 1 bramka NAND czterowejściowa:
  - $Y = \\text{NAND}(U_1, U_2, U_3, U_4)$
- **Łączna liczba bramek:** 5 bramek NAND.

---

<a name="zadanie-5"></a>
## Zadanie 5: 4-bitowy translator z kodu Graya+3 na kod Wattsa

### 1. Definicja kodów
- **Kod Graya+3 (Excess-3 Gray):** 10-słowowy cykliczny kod BCD o odległości Hamminga równej 1, powstały przez wybranie słów kodu Graya odpowiadających wartościom od 3 do 12 ($D + 3$).
- **Kod Wattsa:** Niewagowy, cykliczny kod BCD o odległości Hamminga równej 1 (dla przejścia $9 \\to 0$ również różni się tylko 1 bitem).
- Sześć pozostałych kombinacji 4-bitowych ($m \\in \\{0, 1, 3, 8, 9, 11\\}$) to **stany zabronione (Don't Care, $\\times$)**, które wykorzystujemy do optymalnej minimalizacji!

### 2. Tabela przekodowania
| Cyfra $D_{10}$ | Kod Graya+3 ($G_3 G_2 G_1 G_0$) | $m$ | Kod Wattsa ($W_3 W_2 W_1 W_0$) |
| :---: | :---: | :---: | :---: |
"""
for r in t5_rows:
    md += f"| {r[0]} | `{r[2]}` | {r[1]} | `{r[4]}` |\n"

md += f"""
### 3. Siatki Karnaugha dla wyjść $W_3, W_2, W_1, W_0$
Wejścia układu: $G_3, G_2, G_1, G_0$. Stany obojętne: $\\times$ w polach $\\{0, 1, 3, 8, 9, 11\\}$.

#### Wyjście $W_3$:
{kmap_md(k5_dicts[3], ("G3", "G2"), ("G1", "G0"))}
- **Minimalizacja:** Jedynki i stany $\\times$ pokrywają całą dolną połowę siatki ($G_3 = 1$).
- $$W_3 = G_3$$ *(Połączenie bezpośrednie drutem, 0 bramek!)*

#### Wyjście $W_2$:
{kmap_md(k5_dicts[2], ("G3", "G2"), ("G1", "G0"))}
- **Minimalizacja:** Jedynki w polach $m_4, m_{12}$, stany $\\times$ w $m_0, m_8$. Tworzą czwórkę kolumny 00:
- $$W_2 = \\overline{G_1}\\,\\overline{G_0} = \\overline{G_1 + G_0} = \\text{NOR2}(G_1, G_0)$$ *(1 bramka NOR-2)*

#### Wyjście $W_1$:
{kmap_md(k5_dicts[1], ("G3", "G2"), ("G1", "G0"))}
- **Minimalizacja:** Dwie grupy 8 pól: $\\overline{G_1}$ oraz $G_0$:
- $$W_1 = \\overline{G_1} + G_0 = \\overline{G_1 \\overline{G_0}} = \\text{NAND2}(G_1, \\overline{G_0})$$ *(1 bramka NAND-2)*

#### Wyjście $W_0$:
{kmap_md(k5_dicts[0], ("G3", "G2"), ("G1", "G0"))}
- **Minimalizacja:** Czwórka pól $m_6, m_7, m_{14}, m_{15}$:
- $$W_0 = G_2 G_1 = \\overline{\\overline{G_2} + \\overline{G_1}} = \\text{NOR2}(\\overline{G_2}, \\overline{G_1})$$ *(1 bramka NOR-2)*

### 4. Podsumowanie sprzętowe Zadania 5
- $W_3 = G_3$ (połączenie bezpośrednie)
- $W_2 = \\text{NOR2}(G_1, G_0)$
- $W_1 = \\text{NAND2}(G_1, \\overline{G_0})$
- $W_0 = \\text{NOR2}(\\overline{G_2}, \\overline{G_1})$
- **Łączna liczba bramek:** ZALEDWIE 3 BRAMKI (2 bramki NOR-2 i 1 bramka NAND-2)!

---

<a name="zadanie-6"></a>
## Zadanie 6: 4-bitowy translator z kodu Wattsa na kod Graya+3

### 1. Definicja i tabela przekodowania
Jest to zadanie odwrotne do Zadania 5.
Wejścia: $W_3, W_2, W_1, W_0$ (wartości w kodzie Wattsa).
Stany zabronione: mintermy niebędące słowami kodu Wattsa: $\\{4, 5, 7, 12, 13, 15\\}$.

| Cyfra $D_{10}$ | Kod Wattsa ($W_3 W_2 W_1 W_0$) | $m$ | Kod Graya+3 ($G_3 G_2 G_1 G_0$) |
| :---: | :---: | :---: | :---: |
"""
for r in t6_rows:
    md += f"| {r[0]} | `{r[2]}` | {r[1]} | `{r[4]}` |\n"

md += f"""
### 2. Siatki Karnaugha dla wyjść $G_3, G_2, G_1, G_0$
Wejścia układu: $W_3, W_2, W_1, W_0$. Stany obojętne: $\\times$ w polach $\\{4, 5, 7, 12, 13, 15\\}$.

#### Wyjście $G_3$:
{kmap_md(k6_dicts[3], ("W3", "W2"), ("W1", "W0"))}
- **Minimalizacja:** Pokrywa dolne wiersze ($W_3 = 1$):
- $$G_3 = W_3$$ *(Połączenie bezpośrednie drutem, 0 bramek!)*

#### Wyjście $G_2$:
{kmap_md(k6_dicts[2], ("W3", "W2"), ("W1", "W0"))}
- **Minimalizacja:** Dwie ósemki pól: $W_1 + W_0$:
- $$G_2 = W_1 + W_0 = \\overline{\\overline{W_1} \\cdot \\overline{W_0}} = \\text{NAND2}(\\overline{W_1}, \\overline{W_0})$$ *(1 bramka NAND-2)*

#### Wyjście $G_1$:
{kmap_md(k6_dicts[1], ("W3", "W2"), ("W1", "W0"))}
- **Minimalizacja:** Dwie ósemki pól: $\\overline{W_1} + W_0$:
- $$G_1 = \\overline{W_1} + W_0 = \\overline{W_1 \\overline{W_0}} = \\text{NAND2}(W_1, \\overline{W_0})$$ *(1 bramka NAND-2)*

#### Wyjście $G_0$:
{kmap_md(k6_dicts[0], ("W3", "W2"), ("W1", "W0"))}
- **Minimalizacja:** Czwórka pól $m_2, m_3, m_6, m_7$ (uwzględniając $\\times$ w $m_7$):
- $$G_0 = \\overline{W_2} W_1 = \\overline{W_2 + \\overline{W_1}} = \\text{NOR2}(W_2, \\overline{W_1})$$ *(1 bramka NOR-2)*

### 3. Podsumowanie sprzętowe Zadania 6
- $G_3 = W_3$ (połączenie bezpośrednie)
- $G_2 = \\text{NAND2}(\\overline{W_1}, \\overline{W_0})$
- $G_1 = \\text{NAND2}(W_1, \\overline{W_0})$
- $G_0 = \\text{NOR2}(W_2, \\overline{W_1})$
- **Łączna liczba bramek:** ZALEDWIE 3 BRAMKI (2 bramki NAND-2 i 1 bramka NOR-2)!

---

<a name="zadanie-7"></a>
## Zadanie 7: Układ programowalny sumy/iloczynu logicznego (p, q, a, b)

### 1. Sformułowanie zadania
Zaprojektować układ o dwóch wejściach programujących $p$ oraz $q$, oraz dwóch wejściach danych $a$ oraz $b$.
- Gdy $p = q$, układ realizuje **sumę logiczną** (OR): $Y = a + b$.
- Gdy $p \\neq q$, układ realizuje **iloczyn logiczny** (AND): $Y = a \\cdot b$.

### 2. Tabela prawdy
| $m$ | $p$ | $q$ | $a$ | $b$ | Realizowana operacja | Wyjście $Y$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
"""
for r in t7_rows:
    md += f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | `{r[5]}` | **{r[6]}** |\n"

md += f"""
### 3. Siatka Karnaugha
Jedynki: $\\sum m(1, 2, 3, 7, 11, 13, 14, 15)$.

{kmap_md(k7_dict, ("p", "q"), ("a", "b"))}

### 4. Minimalizacja i wykorzystanie 1 bramki XOR
Standardowa postać SOP:
$$Y = \\overline{p}\\,\\overline{q}\\,a + \\overline{p}\\,\\overline{q}\\,b + p\\,q\\,a + p\\,q\\,b + a\\,b$$
Faktoryzując:
$$Y = (\\overline{p}\\,\\overline{q} + p\\,q)(a + b) + a\\,b$$

Zauważmy kluczową własność: wyrażenie $\\overline{p}\\,\\overline{q} + p\\,q$ to **ekwiwalencja** (funkcja XNOR, oznaczająca $p = q$).
Możemy zrealizować ją za pomocą **jednej dostępnej bramki XOR**, podając na jej wejścia sygnał zanegowany $\\overline{p}$ oraz prosty $q$:
$$eq = \\overline{p} \\oplus q$$
Sprawdzenie działania:
- Dla $p = 0, q = 0 \\implies \\overline{0} \\oplus 0 = 1 \\oplus 0 = 1$ (TAK, $p=q$)
- Dla $p = 1, q = 1 \\implies \\overline{1} \\oplus 1 = 0 \\oplus 1 = 1$ (TAK, $p=q$)
- Dla $p = 0, q = 1 \\implies \\overline{0} \\oplus 1 = 1 \\oplus 1 = 0$ (TAK, $p \\neq q$)
- Dla $p = 1, q = 0 \\implies \\overline{1} \\oplus 0 = 0 \\oplus 0 = 0$ (TAK, $p \\neq q$)

Dzięki temu **pojedyncza bramka XOR generuje sygnał $eq$ bez żadnych dodatkowych inwerterów!**

Mając sygnał $eq$, funkcja wyjściowa przyjmuje postać:
$$Y = eq \\cdot a + eq \\cdot b + a \\cdot b$$

W technologii NAND-NAND:
$$Y = \\overline{ \\overline{eq \\cdot a} \\cdot \\overline{eq \\cdot b} \\cdot \\overline{a \\cdot b} }$$

### 5. Realizacja sprzętowa
- **1 bramka XOR dwuwejściowa:** $eq = \\text{XOR}(\\overline{p}, q)$
- **3 bramki NAND dwuwejściowe:**
  - $U_2 = \\text{NAND}(eq, a)$
  - $U_3 = \\text{NAND}(eq, b)$
  - $U_4 = \\text{NAND}(a, b)$
- **1 bramka NAND trzywejściowa:**
  - $Y = \\text{NAND}(U_2, U_3, U_4)$
- **Łączna liczba bramek:** Dokładnie 1 bramka XOR + 4 bramki NAND!

---

<a name="zadanie-8"></a>
## Zadanie 8: Translator z kodu BCD 8421 na kod uzupełnienia do 9

### 1. Sformułowanie zadania
Zaprojektować układ konwertujący 4-bitową cyfrę dziesiętną $D \\in \\{0, \\dots, 9\\}$ zapisaną w kodzie BCD 8421 ($A, B, C, D$) na kod jej uzupełnienia do 9 ($9 - D$).
Kombinacje od 10 do 15 ($m_{10} \\dots m_{15}$) są stanami zabronionymi w kodzie BCD (Don't Care, $\\times$).

### 2. Tabela przekodowania
| Cyfra $D_{10}$ | Wejście BCD ($A B C D$) | $m$ | $9 - D_{10}$ | Wyjście U9 ($Y_3 Y_2 Y_1 Y_0$) |
| :---: | :---: | :---: | :---: | :---: |
"""
for r in t8_rows:
    md += f"| {r[0]} | `{r[1]}` | {r[0]} | {r[2]} | `{r[3]}` |\n"

md += f"""
### 3. Siatki Karnaugha dla wyjść $Y_3, Y_2, Y_1, Y_0$
Stany obojętne: $\\times$ w polach $10, 11, 12, 13, 14, 15$.

#### Wyjście $Y_3$ (MSB):
{kmap_md(k8_dicts[3], ("A", "B"), ("C", "D"))}
- **Minimalizacja:** Jedynki w $m_0, m_1$:
- $$Y_3 = \\overline{A}\\,\\overline{B}\\,\\overline{C} = \\overline{A + B + C} = \\text{NOR3}(A, B, C)$$ *(1 bramka NOR 3-wejściowa)*

#### Wyjście $Y_2$:
{kmap_md(k8_dicts[2], ("A", "B"), ("C", "D"))}
- **Minimalizacja:** Grupy tworzą funkcję alternatywy rozłącznej zmiennych $B$ i $C$:
- $$Y_2 = \\overline{B} C + B \\overline{C} = B \\oplus C = \\text{XOR}(B, C)$$ *(1 bramka XOR 2-wejściowa)*

#### Wyjście $Y_1$:
{kmap_md(k8_dicts[1], ("A", "B"), ("C", "D"))}
- **Minimalizacja:** Jedynki w polach gdzie $C = 1$:
- $$Y_1 = C$$ *(Połączenie bezpośrednie drutem, 0 bramek!)*

#### Wyjście $Y_0$ (LSB):
{kmap_md(k8_dicts[0], ("A", "B"), ("C", "D"))}
- **Minimalizacja:** Jedynki w kolumnach gdzie $D = 0$:
- $$Y_0 = \\overline{D}$$ *(Dostępne bezpośrednio z wejścia zanegowanego, 0 bramek!)*

### 4. Podsumowanie sprzętowe Zadania 8
- $Y_3 = \\text{NOR3}(A, B, C)$
- $Y_2 = \\text{XOR}(B, C)$
- $Y_1 = C$
- $Y_0 = \\overline{D}$
- **Łączna liczba bramek:** GENIALNIE PROSTE: DOKŁADNIE 1 BRAMKA XOR I 1 BRAMKA NOR!

---

<a name="podsumowanie-sprzetowe"></a>
## Podsumowanie zużycia bramek i układów scalonych

Zestawienie liczby elementów niezbędnych do zrealizowania każdego z zadań:

| Zadanie | Realizowana funkcja | Bramki NAND | Bramki NOR | Bramki XOR | Inwertery NOT | Połączenia bezpośrednie |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Zadanie 1** | Sumator 2b $\\to$ wielokrotność 2 lub 3 | 4x NAND2, 1x NAND4 | — | — | 0 | — |
| **Zadanie 2** | Sumator 2b $\\to$ potęga 3 ($Y=0$) | 3x NAND2, 1x NAND3 | — | — | 0 | — |
| **Zadanie 3** | Mnożnik 2b $\\to$ wielokrotność 2 lub 3 | 1x NAND4 | — | — | 0 | — |
| **Zadanie 4** | Mnożnik 2b $\\to$ potęga 2 ($Y=0$) | 4x NAND2, 1x NAND4 | — | — | 0 | — |
| **Zadanie 5** | Translator Gray+3 $\\to$ Watts | 1x NAND2 | 2x NOR2 | — | 0 | 1 ($W_3 = G_3$) |
| **Zadanie 6** | Translator Watts $\\to$ Gray+3 | 2x NAND2 | 1x NOR2 | — | 0 | 1 ($G_3 = W_3$) |
| **Zadanie 7** | Układ programowalny $p, q, a, b$ | 3x NAND2, 1x NAND3 | — | **1x XOR2** | 0 | — |
| **Zadanie 8** | Translator BCD 8421 $\\to$ Uzupełnienie do 9 | — | 1x NOR3 | **1x XOR2** | 0 | 2 ($Y_1=C, Y_0=\\overline{D}$) |

### Kluczowe obserwacje projektowe:
1. **Wykorzystanie zasobów:** Wszystkie zadania zostały zoptymalizowane pod kątem bazy bramek NAND i NOR oraz pojedynczego elementu XOR.
2. **Eliminacja bramek NOT:** Dzięki dostępności sygnałów prostych i zanegowanych na wejściu, żaden z projektów nie wymaga stosowania bramek NOT dla wejść pierwotnych.
3. **Bramka XOR:** Została idealnie wykorzystana w Zadaniu 7 (detekcja równości $p=q$ jako $\\overline{p} \\oplus q$) oraz w Zadaniu 8 ($Y_2 = B \\oplus C$), redukując liczbę bramek do absolutnego minimum.
4. **Wektorowe schematy graficzne:** Pliki SVG dla każdego zadania znajdują się w katalogu `lab1/schematy/` (`zad1.svg` do `zad8.svg`) oraz w interaktywnym dokumencie `lab1/Rozwiazania_Zadan_1-8.html`.
"""

with open('lab1/Rozwiazania_Zadan_1-8.md', 'w', encoding='utf-8') as f:
    f.write(md)
print("Wrote lab1/Rozwiazania_Zadan_1-8.md")

# ==================== BUILD HTML ====================
html = f'''<!DOCTYPE html>
<html lang="pl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>TUC Lab 1 — Rozwiązania Zadań 1–8 (Układy Kombinacyjne)</title>
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.8/dist/katex.min.css">
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.8/dist/katex.min.js"></script>
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.8/dist/contrib/auto-render.min.js"
    onload="renderMathInElement(document.body);"></script>
  <style>
    :root {{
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
      --dc-bg: #fff3cd;
      --dc-text: #856404;
    }}
    body {{
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      line-height: 1.6;
      color: var(--text);
      background-color: var(--bg);
      margin: 0;
      padding: 20px;
    }}
    .container {{
      max-width: 1050px;
      margin: 0 auto;
    }}
    header {{
      background: linear-gradient(135deg, var(--primary), var(--primary-light));
      color: white;
      padding: 40px;
      border-radius: 14px;
      margin-bottom: 30px;
      box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    }}
    header h1 {{ margin: 0 0 10px 0; font-size: 28px; }}
    header p {{ margin: 0; font-size: 16px; opacity: 0.9; }}
    .badge {{
      display: inline-block;
      background: rgba(255,255,255,0.2);
      padding: 4px 12px;
      border-radius: 20px;
      font-size: 13px;
      margin-top: 15px;
    }}
    .card {{
      background: var(--card-bg);
      border-radius: 12px;
      padding: 30px;
      margin-bottom: 35px;
      border: 1px solid var(--border);
      box-shadow: 0 2px 8px rgba(0,0,0,0.04);
    }}
    .card h2 {{
      color: var(--primary);
      border-bottom: 2px solid var(--border);
      padding-bottom: 12px;
      margin-top: 0;
      display: flex;
      justify-content: space-between;
      align-items: center;
    }}
    .card h3 {{ color: var(--primary-light); margin-top: 25px; margin-bottom: 10px; font-size: 18px; }}
    table.data-table {{
      width: 100%;
      border-collapse: collapse;
      margin: 15px 0;
      font-size: 14px;
    }}
    table.data-table th, table.data-table td {{
      padding: 8px 12px;
      border: 1px solid var(--border);
      text-align: center;
    }}
    table.data-table th {{
      background: #edf2f7;
      color: var(--primary);
      font-weight: 600;
    }}
    table.data-table tr:hover {{
      background-color: #f1f5f9;
    }}
    .kmap-wrapper {{
      display: flex;
      flex-wrap: wrap;
      gap: 20px;
      margin: 15px 0;
    }}
    table.kmap-table {{
      border-collapse: collapse;
      margin: 10px 0;
      font-size: 13px;
      background: white;
      box-shadow: 0 1px 4px rgba(0,0,0,0.08);
      border-radius: 8px;
      overflow: hidden;
    }}
    table.kmap-table th, table.kmap-table td {{
      width: 55px;
      height: 48px;
      text-align: center;
      border: 1px solid #cbd5e1;
      position: relative;
    }}
    table.kmap-table th {{ background: #e2e8f0; font-weight: bold; color: var(--primary); }}
    .k-val {{ font-size: 16px; font-weight: bold; display: block; }}
    .k-idx {{ font-size: 9px; color: #94a3b8; position: absolute; bottom: 2px; right: 4px; }}
    .k-one {{ background: var(--one-bg); color: var(--one-text); }}
    .k-zero {{ background: var(--zero-bg); color: var(--zero-text); }}
    .k-dc {{ background: var(--dc-bg); color: var(--dc-text); }}
    .schematic-box {{
      background: white;
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 15px;
      margin: 20px 0;
      text-align: center;
      overflow-x: auto;
    }}
    .formula-box {{
      background: #f1f5f9;
      border-left: 4px solid var(--primary-light);
      padding: 15px 20px;
      border-radius: 4px;
      margin: 15px 0;
      font-family: monospace;
      font-size: 15px;
    }}
    .alert-info {{
      background: #e0f2fe;
      border-left: 4px solid #0284c7;
      padding: 12px 18px;
      border-radius: 4px;
      font-size: 14px;
      color: #0369a1;
      margin: 15px 0;
    }}
    .nav-toc {{
      background: white;
      padding: 20px;
      border-radius: 8px;
      border: 1px solid var(--border);
      margin-bottom: 25px;
    }}
    .nav-toc ul {{ list-style-type: none; padding-left: 0; display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }}
    .nav-toc a {{ color: var(--primary-light); text-decoration: none; font-weight: 500; }}
    .nav-toc a:hover {{ text-decoration: underline; color: var(--accent); }}
    @media print {{
      body {{ background: white; padding: 0; }}
      .card {{ box-shadow: none; border: 1px solid #ccc; page-break-inside: avoid; }}
      header {{ background: #1d3557; -webkit-print-color-adjust: exact; }}
    }}
  </style>
</head>
<body>

<div class="container">
  <header>
    <h1>Technika Układów Cyfrowych — Laboratorium 1</h1>
    <p>Kompleksowy projekt i synteza układów kombinacyjnych (Zadania 1–8)</p>
    <div class="badge">Baza elementów: NAND, NOR, 1x XOR, NOT | Wejścia proste i zanegowane</div>
  </header>

  <nav class="nav-toc">
    <strong>Spis zadań:</strong>
    <ul>
      <li><a href="#zad1">Zadanie 1: Sumator 2b &rarr; wielokrotność 2 lub 3</a></li>
      <li><a href="#zad2">Zadanie 2: Sumator 2b &rarr; potęga 3</a></li>
      <li><a href="#zad3">Zadanie 3: Mnożnik 2b &rarr; wielokrotność 2 lub 3</a></li>
      <li><a href="#zad4">Zadanie 4: Mnożnik 2b &rarr; potęga 2</a></li>
      <li><a href="#zad5">Zadanie 5: Translator Gray+3 &rarr; Watts</a></li>
      <li><a href="#zad6">Zadanie 6: Translator Watts &rarr; Gray+3</a></li>
      <li><a href="#zad7">Zadanie 7: Układ programowalny p, q, a, b</a></li>
      <li><a href="#zad8">Zadanie 8: Translator BCD 8421 &rarr; Uzupełnienie do 9</a></li>
      <li><a href="#podsumowanie">Podsumowanie zużycia bramek</a></li>
    </ul>
  </nav>

  <!-- ==================== ZADANIE 1 ==================== -->
  <section id="zad1" class="card">
    <h2>Zadanie 1: Sumator 2-bitowy &mdash; detekcja wielokrotności 2 lub 3</h2>
    <p><strong>Treść zadania:</strong> Zaprojektuj układ dodający dwie 2-bitowe liczby binarne (w NKB). Kiedy suma jest wielokrotnością 2 lub 3, wyjście powinno przyjmować wartość 1, w przeciwnym przypadku 0.</p>
    
    <div class="alert-info">
      <strong>Analiza matematyczna:</strong> Zakres sumy dwóch liczb 2-bitowych $A, B \\in \\{0,1,2,3\\}$ wynosi $S \\in \\{0, \\dots, 6\\}$. Liczba $0$ jest wielokrotnością każdej liczby ($0 = 0 \\cdot 2 = 0 \\cdot 3$). Zatem wielokrotnościami są $\\{0, 2, 3, 4, 6\\}$ ($Y=1$). Wartościami dającymi $0$ są wyłącznie $S=1$ oraz $S=5$.
    </div>

    <h3>Tabela prawdy</h3>
    <table class="data-table">
      <thead>
        <tr><th>m</th><th>A1</th><th>A0</th><th>B1</th><th>B0</th><th>A (dec)</th><th>B (dec)</th><th>Suma S</th><th>S2 S1 S0</th><th>Wyjście Y</th></tr>
      </thead>
      <tbody>
'''
for r in t1_rows:
    html += f"<tr><td>{r[0]}</td><td>{r[1]}</td><td>{r[2]}</td><td>{r[3]}</td><td>{r[4]}</td><td>{r[5]}</td><td>{r[6]}</td><td>{r[7]}</td><td><code>{r[8]}</code></td><td><strong>{r[9]}</strong></td></tr>\n"

html += f'''
      </tbody>
    </table>

    <h3>Siatka Karnaugha</h3>
    <div class="kmap-wrapper">
      {kmap_html(k1_dict)}
    </div>

    <h3>Minimalizacja i postać logiczna</h3>
    <div class="formula-box">
      <strong>Postać SOP (Suma iloczynów):</strong><br>
      $$Y = \\overline{A_0}\\,\\overline{B_0} + A_0 B_0 + \\overline{A_1} B_1 + A_1 \\overline{B_1} = \\overline{A_0 \\oplus B_0} + (A_1 \\oplus B_1)$$<br><br>
      <strong>Postać NAND-NAND (do realizacji):</strong><br>
      $$Y = \\overline{ \\overline{\\overline{A_0}\\,\\overline{B_0}} \\cdot \\overline{A_0 B_0} \\cdot \\overline{\\overline{A_1} B_1} \\cdot \\overline{A_1 \\overline{B_1}} }$$
    </div>

    <h3>Schemat logiczny na bramkach</h3>
    <div class="schematic-box">
      {svgs[1]}
    </div>
    <p><em>Zastosowano: 4 bramki NAND-2 oraz 1 bramkę NAND-4. Wejścia zanegowane pobierane bezpośrednio z zadajników.</em></p>
  </section>

  <!-- ==================== ZADANIE 2 ==================== -->
  <section id="zad2" class="card">
    <h2>Zadanie 2: Sumator 2-bitowy &mdash; detekcja potęgi liczby 3</h2>
    <p><strong>Treść zadania:</strong> Zaprojektuj układ dodający dwie 2-bitowe liczby binarne. Kiedy suma jest potęgą 3, wyjście powinno przyjmować wartość 0, w przeciwnym przypadku 1.</p>
    
    <div class="alert-info">
      <strong>Analiza matematyczna:</strong> W zakresie sum $S \\in \\{0, \\dots, 6\\}$ potęgami liczby 3 są $3^0 = 1$ oraz $3^1 = 3$. Zatem wyjście $Y = 0$ dla $S \\in \\{1, 3\\}$, a dla pozostałych wartości sumy $Y = 1$.
    </div>

    <h3>Tabela prawdy</h3>
    <table class="data-table">
      <thead>
        <tr><th>m</th><th>A1</th><th>A0</th><th>B1</th><th>B0</th><th>A</th><th>B</th><th>Suma S</th><th>S2 S1 S0</th><th>Potęga 3?</th><th>Wyjście Y</th></tr>
      </thead>
      <tbody>
'''
for r in t2_rows:
    html += f"<tr><td>{r[0]}</td><td>{r[1]}</td><td>{r[2]}</td><td>{r[3]}</td><td>{r[4]}</td><td>{r[5]}</td><td>{r[6]}</td><td>{r[7]}</td><td><code>{r[8]}</code></td><td>{r[9]}</td><td><strong>{r[10]}</strong></td></tr>\n"

html += f'''
      </tbody>
    </table>

    <h3>Siatka Karnaugha</h3>
    <div class="kmap-wrapper">
      {kmap_html(k2_dict)}
    </div>

    <h3>Minimalizacja i postać logiczna</h3>
    <div class="formula-box">
      <strong>Postać SOP:</strong><br>
      $$Y = \\overline{A_0}\\,\\overline{B_0} + A_0 B_0 + A_1 B_1 = \\overline{A_0 \\oplus B_0} + A_1 B_1$$<br><br>
      <strong>Postać NAND-NAND:</strong><br>
      $$Y = \\overline{ \\overline{\\overline{A_0}\\,\\overline{B_0}} \\cdot \\overline{A_0 B_0} \\cdot \\overline{A_1 B_1} }$$
    </div>

    <h3>Schemat logiczny na bramkach</h3>
    <div class="schematic-box">
      {svgs[2]}
    </div>
    <p><em>Zastosowano: 3 bramki NAND-2 oraz 1 bramkę NAND-3. Łącznie 4 bramki NAND.</em></p>
  </section>

  <!-- ==================== ZADANIE 3 ==================== -->
  <section id="zad3" class="card">
    <h2>Zadanie 3: Mnożnik 2-bitowy &mdash; detekcja wielokrotności 2 lub 3</h2>
    <p><strong>Treść zadania:</strong> Zaprojektuj układ mnożący dwie 2-bitowe liczby binarne. Kiedy iloczyn jest wielokrotnością 2 lub 3, wyjście powinno przyjmować wartość 1, w przeciwnym przypadku 0.</p>
    
    <div class="alert-info">
      <strong>Analiza matematyczna:</strong> Iloczyn $P \\in \\{0, 1, 2, 3, 4, 6, 9\\}$. Wszystkie wartości oprócz $P=1$ są wielokrotnością 2 lub 3 ($0, 2, 3, 4, 6, 9$). Wynik $P=1$ powstaje wyłącznie dla $A=1$ i $B=1$ ($m_5 = 0101$). Zatem wyjście jest równe 0 TYLKO dla mintermu $m_5$!
    </div>

    <h3>Tabela prawdy</h3>
    <table class="data-table">
      <thead>
        <tr><th>m</th><th>A1</th><th>A0</th><th>B1</th><th>B0</th><th>A</th><th>B</th><th>Iloczyn P</th><th>P3..P0</th><th>Wielokrotność 2 lub 3?</th><th>Wyjście Y</th></tr>
      </thead>
      <tbody>
'''
for r in t3_rows:
    html += f"<tr><td>{r[0]}</td><td>{r[1]}</td><td>{r[2]}</td><td>{r[3]}</td><td>{r[4]}</td><td>{r[5]}</td><td>{r[6]}</td><td>{r[7]}</td><td><code>{r[8]}</code></td><td>{r[9]}</td><td><strong>{r[10]}</strong></td></tr>\n"

html += f'''
      </tbody>
    </table>

    <h3>Siatka Karnaugha</h3>
    <div class="kmap-wrapper">
      {kmap_html(k3_dict)}
    </div>

    <h3>Minimalizacja i realizacja sprzętowa</h3>
    <div class="formula-box">
      <strong>Równanie wyjściowe:</strong><br>
      $$Y = \\overline{m_5} = \\overline{\\overline{A_1} \\cdot A_0 \\cdot \\overline{B_1} \\cdot B_0}$$<br>
      Układ jest bezpośrednią realizacją <strong>pojedynczej bramki NAND 4-wejściowej</strong>!
    </div>

    <h3>Schemat logiczny na bramkach</h3>
    <div class="schematic-box">
      {svgs[3]}
    </div>
    <p><em>Zastosowano: DOKŁADNIE 1 BRAMKĘ NAND-4.</em></p>
  </section>

  <!-- ==================== ZADANIE 4 ==================== -->
  <section id="zad4" class="card">
    <h2>Zadanie 4: Mnożnik 2-bitowy &mdash; detekcja potęgi liczby 2</h2>
    <p><strong>Treść zadania:</strong> Zaprojektuj układ mnożący dwie 2-bitowe liczby binarne. Kiedy iloczyn jest potęgą 2, wyjście powinno przyjmować wartość 0, w przeciwnym przypadku 1.</p>
    
    <div class="alert-info">
      <strong>Analiza matematyczna:</strong> Potęgami liczby 2 w zbiorze iloczynów są $2^0 = 1, 2^1 = 2, 2^2 = 4$. Zera wyjściowe pojawiają się dla mintermów $\\{5, 6, 9, 10\\}$ (gdy $A, B \\in \\{1, 2\\}$). Dla pozostałych 12 mintermów $Y = 1$.
    </div>

    <h3>Tabela prawdy</h3>
    <table class="data-table">
      <thead>
        <tr><th>m</th><th>A1</th><th>A0</th><th>B1</th><th>B0</th><th>A</th><th>B</th><th>Iloczyn P</th><th>P3..P0</th><th>Potęga 2?</th><th>Wyjście Y</th></tr>
      </thead>
      <tbody>
'''
for r in t4_rows:
    html += f"<tr><td>{r[0]}</td><td>{r[1]}</td><td>{r[2]}</td><td>{r[3]}</td><td>{r[4]}</td><td>{r[5]}</td><td>{r[6]}</td><td>{r[7]}</td><td><code>{r[8]}</code></td><td>{r[9]}</td><td><strong>{r[10]}</strong></td></tr>\n"

html += f'''
      </tbody>
    </table>

    <h3>Siatka Karnaugha</h3>
    <div class="kmap-wrapper">
      {kmap_html(k4_dict)}
    </div>

    <h3>Minimalizacja i postać logiczna</h3>
    <div class="formula-box">
      <strong>Postać SOP:</strong><br>
      $$Y = \\overline{A_1}\\,\\overline{A_0} + A_1 A_0 + \\overline{B_1}\\,\\overline{B_0} + B_1 B_0 = \\overline{A_1 \\oplus A_0} + \\overline{B_1 \\oplus B_0}$$<br><br>
      <strong>Postać NAND-NAND:</strong><br>
      $$Y = \\overline{ \\overline{\\overline{A_1}\\,\\overline{A_0}} \\cdot \\overline{A_1 A_0} \\cdot \\overline{\\overline{B_1}\\,\\overline{B_0}} \\cdot \\overline{B_1 B_0} }$$
    </div>

    <h3>Schemat logiczny na bramkach</h3>
    <div class="schematic-box">
      {svgs[4]}
    </div>
    <p><em>Zastosowano: 4 bramki NAND-2 oraz 1 bramkę NAND-4. Łącznie 5 bramek NAND.</em></p>
  </section>

  <!-- ==================== ZADANIE 5 ==================== -->
  <section id="zad5" class="card">
    <h2>Zadanie 5: 4-bitowy translator z kodu Graya+3 na kod Wattsa</h2>
    <p><strong>Treść zadania:</strong> Zaprojektuj 4-bitowy translator z kodu Graya+3 na kod Wattsa.</p>
    
    <div class="alert-info">
      <strong>Stany nieistotne (Don't Care):</strong> W kodzie Graya+3 wykorzystuje się 10 słów kodowych ($m \\in \\{2, 4, 5, 6, 7, 10, 12, 13, 14, 15\\}$). Pozostałe 6 kombinacji: $m \\in \\{0, 1, 3, 8, 9, 11\\}$ są stanami zabronionymi (X), co pozwala na drastyczną minimalizację układu!
    </div>

    <h3>Tabela przekodowania</h3>
    <table class="data-table">
      <thead>
        <tr><th>Cyfra dec</th><th>Gray+3 (G3 G2 G1 G0)</th><th>m</th><th>Watts (W3 W2 W1 W0)</th></tr>
      </thead>
      <tbody>
'''
for r in t5_rows:
    html += f"<tr><td>{r[0]}</td><td><code>{r[2]}</code></td><td>{r[1]}</td><td><code>{r[4]}</code></td></tr>\n"

html += f'''
      </tbody>
    </table>

    <h3>Siatki Karnaugha dla wyjść</h3>
    <div class="kmap-wrapper">
      <div><h4>W3 (MSB): W3 = G3</h4>{kmap_html(k5_dicts[3], ("G3", "G2"), ("G1", "G0"))}</div>
      <div><h4>W2: W2 = NOR(G1, G0)</h4>{kmap_html(k5_dicts[2], ("G3", "G2"), ("G1", "G0"))}</div>
      <div><h4>W1: W1 = NAND(G1, ~G0)</h4>{kmap_html(k5_dicts[1], ("G3", "G2"), ("G1", "G0"))}</div>
      <div><h4>W0 (LSB): W0 = NOR(~G2, ~G1)</h4>{kmap_html(k5_dicts[0], ("G3", "G2"), ("G1", "G0"))}</div>
    </div>

    <h3>Minimalne równania wyjściowe</h3>
    <div class="formula-box">
      $$W_3 = G_3$$ <em>(połączenie bezpośrednie drutem)</em><br>
      $$W_2 = \\overline{G_1}\\,\\overline{G_0} = \\overline{G_1 + G_0} = \\text{NOR2}(G_1, G_0)$$<br>
      $$W_1 = \\overline{G_1} + G_0 = \\overline{G_1 \\overline{G_0}} = \\text{NAND2}(G_1, \\overline{G_0})$<br>
      $$W_0 = G_2 G_1 = \\overline{\\overline{G_2} + \\overline{G_1}} = \\text{NOR2}(\\overline{G_2}, \\overline{G_1})$$
    </div>

    <h3>Schemat logiczny na bramkach</h3>
    <div class="schematic-box">
      {svgs[5]}
    </div>
    <p><em>Zastosowano: TYLKO 3 BRAMKI (2 bramki NOR-2 i 1 bramka NAND-2)!</em></p>
  </section>

  <!-- ==================== ZADANIE 6 ==================== -->
  <section id="zad6" class="card">
    <h2>Zadanie 6: 4-bitowy translator z kodu Wattsa na kod Graya+3</h2>
    <p><strong>Treść zadania:</strong> Zaprojektuj 4-bitowy translator z kodu Wattsa na kod Graya+3.</p>
    
    <div class="alert-info">
      <strong>Stany nieistotne (Don't Care):</strong> W kodzie Wattsa stany dopuszczalne to $m \\in \\{0, 1, 2, 3, 6, 8, 9, 10, 11, 14\\}$. Stany zabronione (X): $m \\in \\{4, 5, 7, 12, 13, 15\\}$.
    </div>

    <h3>Tabela przekodowania</h3>
    <table class="data-table">
      <thead>
        <tr><th>Cyfra dec</th><th>Watts (W3 W2 W1 W0)</th><th>m</th><th>Gray+3 (G3 G2 G1 G0)</th></tr>
      </thead>
      <tbody>
'''
for r in t6_rows:
    html += f"<tr><td>{r[0]}</td><td><code>{r[2]}</code></td><td>{r[1]}</td><td><code>{r[4]}</code></td></tr>\n"

html += f'''
      </tbody>
    </table>

    <h3>Siatki Karnaugha dla wyjść</h3>
    <div class="kmap-wrapper">
      <div><h4>G3 (MSB): G3 = W3</h4>{kmap_html(k6_dicts[3], ("W3", "W2"), ("W1", "W0"))}</div>
      <div><h4>G2: G2 = NAND(~W1, ~W0)</h4>{kmap_html(k6_dicts[2], ("W3", "W2"), ("W1", "W0"))}</div>
      <div><h4>G1: G1 = NAND(W1, ~W0)</h4>{kmap_html(k6_dicts[1], ("W3", "W2"), ("W1", "W0"))}</div>
      <div><h4>G0 (LSB): G0 = NOR(W2, ~W1)</h4>{kmap_html(k6_dicts[0], ("W3", "W2"), ("W1", "W0"))}</div>
    </div>

    <h3>Minimalne równania wyjściowe</h3>
    <div class="formula-box">
      $$G_3 = W_3$$ <em>(połączenie bezpośrednie drutem)</em><br>
      $$G_2 = W_1 + W_0 = \\overline{\\overline{W_1} \\cdot \\overline{W_0}} = \\text{NAND2}(\\overline{W_1}, \\overline{W_0})$<br>
      $$G_1 = \\overline{W_1} + W_0 = \\overline{W_1 \\overline{W_0}} = \\text{NAND2}(W_1, \\overline{W_0})$<br>
      $$G_0 = \\overline{W_2} W_1 = \\overline{W_2 + \\overline{W_1}} = \\text{NOR2}(W_2, \\overline{W_1})$$
    </div>

    <h3>Schemat logiczny na bramkach</h3>
    <div class="schematic-box">
      {svgs[6]}
    </div>
    <p><em>Zastosowano: TYLKO 3 BRAMKI (2 bramki NAND-2 i 1 bramka NOR-2)!</em></p>
  </section>

  <!-- ==================== ZADANIE 7 ==================== -->
  <section id="zad7" class="card">
    <h2>Zadanie 7: Układ programowalny sumy/iloczynu logicznego (p, q, a, b)</h2>
    <p><strong>Treść zadania:</strong> Zaprojektuj układ o dwóch wejściach programujących p oraz q, oraz dwóch wejściach danych a oraz b. Gdy sygnały programujące mają taką samą wartość (p = q) układ powinien realizować operację sumy logicznej (OR), a w przypadku przeciwnym operację iloczynu logicznego (AND).</p>
    
    <div class="alert-info">
      <strong>Kluczowe wykorzystanie 1 bramki XOR:</strong> Warunek równości $p = q$ to funkcja ekwiwalencji. Wykorzystując zanegowane wejście $\\overline{p}$, pojedyncza bramka XOR generuje dokładnie sygnał wyboru: $eq = \\overline{p} \\oplus q$ bez konieczności stosowania negatora!
    </div>

    <h3>Tabela prawdy</h3>
    <table class="data-table">
      <thead>
        <tr><th>m</th><th>p</th><th>q</th><th>a</th><th>b</th><th>Realizowana operacja</th><th>Wyjście Y</th></tr>
      </thead>
      <tbody>
'''
for r in t7_rows:
    html += f"<tr><td>{r[0]}</td><td>{r[1]}</td><td>{r[2]}</td><td>{r[3]}</td><td>{r[4]}</td><td><code>{r[5]}</code></td><td><strong>{r[6]}</strong></td></tr>\n"

html += f'''
      </tbody>
    </table>

    <h3>Siatka Karnaugha</h3>
    <div class="kmap-wrapper">
      {kmap_html(k7_dict, ("p", "q"), ("a", "b"))}
    </div>

    <h3>Równania logiczne i synteza</h3>
    <div class="formula-box">
      Sygnał równości: $$eq = \\overline{p} \\oplus q$$ <em>(1 bramka XOR)</em><br>
      Funkcja wyjściowa: $$Y = eq \\cdot a + eq \\cdot b + a \\cdot b$$<br>
      Postać NAND-NAND: $$Y = \\overline{ \\overline{eq \\cdot a} \\cdot \\overline{eq \\cdot b} \\cdot \\overline{a \\cdot b} }$$
    </div>

    <h3>Schemat logiczny na bramkach</h3>
    <div class="schematic-box">
      {svgs[7]}
    </div>
    <p><em>Zastosowano: Dokładnie 1 bramkę XOR, 3 bramki NAND-2 oraz 1 bramkę NAND-3.</em></p>
  </section>

  <!-- ==================== ZADANIE 8 ==================== -->
  <section id="zad8" class="card">
    <h2>Zadanie 8: Translator z kodu BCD 8421 na kod uzupełnienia do 9</h2>
    <p><strong>Treść zadania:</strong> Zaprojektuj translator z kodu BCD 8421 na kod uzupełnienia do 9.</p>
    
    <div class="alert-info">
      <strong>Zasada działania:</strong> Dla cyfry $D \\in \\{0, \\dots, 9\\}$ układ wyznacza $9 - D$ w kodzie BCD 8421. Mintermy 10..15 są stanami zabronionymi (Don't Care). Układ osiąga niesamowitą prostotę: wymaga zaledwie 1 bramki XOR i 1 bramki NOR!
    </div>

    <h3>Tabela przekodowania</h3>
    <table class="data-table">
      <thead>
        <tr><th>Cyfra dec</th><th>Wejście BCD (A B C D)</th><th>m</th><th>9 - D (dec)</th><th>Wyjście U9 (Y3 Y2 Y1 Y0)</th></tr>
      </thead>
      <tbody>
'''
for r in t8_rows:
    html += f"<tr><td>{r[0]}</td><td><code>{r[1]}</code></td><td>{r[0]}</td><td>{r[2]}</td><td><code>{r[3]}</code></td></tr>\n"

html += f'''
      </tbody>
    </table>

    <h3>Siatki Karnaugha dla wyjść</h3>
    <div class="kmap-wrapper">
      <div><h4>Y3 (MSB): Y3 = NOR3(A, B, C)</h4>{kmap_html(k8_dicts[3], ("A", "B"), ("C", "D"))}</div>
      <div><h4>Y2: Y2 = XOR(B, C)</h4>{kmap_html(k8_dicts[2], ("A", "B"), ("C", "D"))}</div>
      <div><h4>Y1: Y1 = C</h4>{kmap_html(k8_dicts[1], ("A", "B"), ("C", "D"))}</div>
      <div><h4>Y0 (LSB): Y0 = ~D</h4>{kmap_html(k8_dicts[0], ("A", "B"), ("C", "D"))}</div>
    </div>

    <h3>Minimalne równania wyjściowe</h3>
    <div class="formula-box">
      $$Y_3 = \\overline{A}\\,\\overline{B}\\,\\overline{C} = \\overline{A + B + C} = \\text{NOR3}(A, B, C)$$<br>
      $$Y_2 = B \\oplus C = \\text{XOR2}(B, C)$$<br>
      $$Y_1 = C$$ <em>(połączenie bezpośrednie)</em><br>
      $$Y_0 = \\overline{D}$$ <em>(z wejścia zanegowanego)</em>
    </div>

    <h3>Schemat logiczny na bramkach</h3>
    <div class="schematic-box">
      {svgs[8]}
    </div>
    <p><em>Zastosowano: DOKŁADNIE 1 BRAMKĘ XOR ORAZ 1 BRAMKĘ NOR-3! Wyjścia Y1 i Y0 nie wymagają żadnych bramek.</em></p>
  </section>

  <!-- ==================== PODSUMOWANIE ==================== -->
  <section id="podsumowanie" class="card">
    <h2>Podsumowanie sprzętowe i zestawienie elementów</h2>
    <table class="data-table">
      <thead>
        <tr><th>Zadanie</th><th>Bramki NAND</th><th>Bramki NOR</th><th>Bramki XOR</th><th>Inwertery NOT</th><th>Połączenia bezpośrednie</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>Zadanie 1</strong></td><td>4x NAND2, 1x NAND4</td><td>—</td><td>—</td><td>0</td><td>—</td></tr>
        <tr><td><strong>Zadanie 2</strong></td><td>3x NAND2, 1x NAND3</td><td>—</td><td>—</td><td>0</td><td>—</td></tr>
        <tr><td><strong>Zadanie 3</strong></td><td>1x NAND4</td><td>—</td><td>—</td><td>0</td><td>—</td></tr>
        <tr><td><strong>Zadanie 4</strong></td><td>4x NAND2, 1x NAND4</td><td>—</td><td>—</td><td>0</td><td>—</td></tr>
        <tr><td><strong>Zadanie 5</strong></td><td>1x NAND2</td><td>2x NOR2</td><td>—</td><td>0</td><td>1 (W3 = G3)</td></tr>
        <tr><td><strong>Zadanie 6</strong></td><td>2x NAND2</td><td>1x NOR2</td><td>—</td><td>0</td><td>1 (G3 = W3)</td></tr>
        <tr><td><strong>Zadanie 7</strong></td><td>3x NAND2, 1x NAND3</td><td>—</td><td><strong>1x XOR2</strong></td><td>0</td><td>—</td></tr>
        <tr><td><strong>Zadanie 8</strong></td><td>—</td><td>1x NOR3</td><td><strong>1x XOR2</strong></td><td>0</td><td>2 (Y1 = C, Y0 = ~D)</td></tr>
      </tbody>
    </table>
  </section>
</div>

</body>
</html>
'''

with open('lab1/Rozwiazania_Zadan_1-8.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("Wrote lab1/Rozwiazania_Zadan_1-8.html")
