import os
import itertools

# Read SVGs
svgs = {}
for i in range(1, 4):
    with open(f'lab11/schematy/zad{i}.svg', 'r', encoding='utf-8') as f:
        svgs[i] = f.read()

def kmap_html(val_dict, r_names=("x1", "x2"), c_names=("x3", "x4")):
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

def kmap_md(val_dict, r_names=("x1", "x2"), c_names=("x3", "x4")):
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

# Zadanie 1 Data:
t1_rows = []
k1_dict = {}
for m in range(16):
    a1, a0, b1, b0 = (m>>3)&1, (m>>2)&1, (m>>1)&1, m&1
    A = (a1<<1) | a0
    B = (b1<<1) | b0
    eq = (A == B)
    y = 0 if eq else 1
    t1_rows.append((m, a1, a0, b1, b0, A, B, "TAK" if eq else "NIE", y))
    k1_dict[m] = str(y)

# Zadanie 2 Data:
# Z1, Z2, Z3, Z4
terms_Z1 = [{1:0, 2:1, 3:1, 4:0}, {1:1, 2:0, 3:1}, {1:1, 3:0, 4:0}]
terms_Z2 = [{2:1, 3:1, 4:0}, {1:1, 2:1}, {1:0, 2:0, 3:0, 4:1}]
terms_Z3 = [{1:1, 2:0, 3:1, 4:1}, {1:1, 4:0}, {1:1, 2:0, 3:1, 4:0}]
terms_Z4 = [{1:0, 2:1, 3:1}, {1:0, 3:1, 4:0}, {1:1, 2:1, 3:0, 4:1}]

def match(term, bits):
    return all(bits[k-1] == v for k, v in term.items())

t2_rows = []
k2_dicts = [{}, {}, {}, {}] # Z1, Z2, Z3, Z4
for m in range(16):
    bits = ((m>>3)&1, (m>>2)&1, (m>>1)&1, m&1)
    z1 = 1 if any(match(t, bits) for t in terms_Z1) else 0
    z2 = 1 if any(match(t, bits) for t in terms_Z2) else 0
    z3 = 1 if any(match(t, bits) for t in terms_Z3) else 0
    z4 = 1 if any(match(t, bits) for t in terms_Z4) else 0
    t2_rows.append((m, bits[0], bits[1], bits[2], bits[3], z1, z2, z3, z4))
    k2_dicts[0][m] = str(z1)
    k2_dicts[1][m] = str(z2)
    k2_dicts[2][m] = str(z3)
    k2_dicts[3][m] = str(z4)

# Zadanie 3 Data:
# Z = ~x1 x2 ~x3 x4 + x1 ~x2 x3 + ~x1 ~x2 x3 x5 + ~x1 x2 x3 ~x4 ~x5
terms_Z3 = [
    {1:0, 2:1, 3:0, 4:1},
    {1:1, 2:0, 3:1},
    {1:0, 2:0, 3:1, 5:1},
    {1:0, 2:1, 3:1, 4:0, 5:0}
]

def eval_Z3(x1, x2, x3, x4, x5):
    bits = {1:x1, 2:x2, 3:x3, 4:x4, 5:x5}
    return 1 if any(all(bits[k] == v for k, v in t.items()) for t in terms_Z3) else 0

t3_rows = []
k3_dict_x5_0 = {}
k3_dict_x5_1 = {}
t3_mux_table = []

for i in range(16):
    x1, x2, x3, x4 = (i>>3)&1, (i>>2)&1, (i>>1)&1, i&1
    z0 = eval_Z3(x1, x2, x3, x4, 0)
    z1 = eval_Z3(x1, x2, x3, x4, 1)
    k3_dict_x5_0[i] = str(z0)
    k3_dict_x5_1[i] = str(z1)
    if z0 == 0 and z1 == 0:
        di_val = "0 (GND)"
        di_sym = "0"
    elif z0 == 1 and z1 == 1:
        di_val = "1 (Vcc)"
        di_sym = "1"
    elif z0 == 0 and z1 == 1:
        di_val = "x5"
        di_sym = "x5"
    elif z0 == 1 and z1 == 0:
        di_val = "~x5"
        di_sym = "~x5"
    t3_mux_table.append((i, x1, x2, x3, x4, z0, z1, di_val, di_sym))

print("Data structures ready.")

# ==================== WRITE MARKDOWN ====================
with open('lab11/Rozwiazania_Cwiczenie_11.md', 'w', encoding='utf-8') as f:
    f.write("# Technika Układów Cyfrowych (TUC) — Laboratorium 11\n")
    f.write("## Komutatory: Multipleksery i Demultipleksery (Zadania 1–3)\n\n")
    f.write("Niniejszy dokument zawiera kompletne opracowanie teoretyczne i praktyczne do wszystkich zadań z instrukcji laboratoryjnej **Ćwiczenie 11: Komutatory (multipleksery i demultipleksery)**.\n\n")
    f.write("### Dostępne elementy na stanowisku laboratoryjnym:\n")
    f.write("- **Komutatory:** pojedynczy MUX 16-bitowy (16:1), pojedynczy DMUX 16-bitowy (1:16), pojedynczy MUX 4-bitowy (4:1), pojedynczy DMUX 4-bitowy (1:4).\n")
    f.write("- **Bramki logiczne:** bramki NAND, NOR, NOT.\n")
    f.write("- **Sygnały wejściowe:** zadajniki podające sygnały proste i zanegowane (np. $x_5$ i $\\overline{x_5}$).\n")
    f.write("- **Wskaźniki:** diody LED przy zadajnikach i wyjściach komutatorów/bramek.\n\n")
    f.write("---\n\n")

    # Zadanie 1 MD
    f.write("## Zadanie 1: Komparator 2-bitowy na multiplekserze 16-bitowym (MUX 16:1)\n\n")
    f.write("### 1. Treść zadania\n")
    f.write("Przygotuj realizację za pomocą multipleksera 16-bitowego dla układu porównującego dwie liczby binarne 2-bitowe, generujące 0 na wyjściu gdy liczby są równe, oraz 1 w przeciwnym przypadku.\n\n")
    f.write("### 2. Analiza teoretyczna i zasada działania MUX w strukturze prostej\n")
    f.write("Mamy dwie liczby 2-bitowe: $A = (A_1, A_0)_2$ oraz $B = (B_1, B_0)_2$.\n")
    f.write("Liczba wejść układu wynosi $2 + 2 = 4$. Multiplekser 16:1 posiada dokładnie $n = 4$ wejścia adresowe ($2^4 = 16$). Mamy zatem do czynienia ze **strukturą prostą** (liczba zmiennych wejściowych odpowiada liczbie wejść adresowych MUX).\n")
    f.write("W strukturze prostej funkcja **nie jest minimalizowana** — do realizacji wystarcza postać kanoniczna (pełna suma mintermów):\n")
    f.write("- Zmienne podłączamy bezpośrednio do wejść adresowych: $S_3 = A_1$, $S_2 = A_0$, $S_1 = B_1$, $S_0 = B_0$.\n")
    f.write("- Adres wybierany w MUX to $i = 8 A_1 + 4 A_0 + 2 B_1 + B_0 = m$.\n")
    f.write("- Wejście danych $D_i$ odpowiada wartości funkcji dla mintermu $m_i$:\n")
    f.write("  - Gdy $A = B$ ($m \\in \\{0, 5, 10, 15\\}$) $\\implies Y = 0$, więc $D_i = 0$ (GND).\n")
    f.write("  - Gdy $A \\neq B$ (pozostałe 12 mintermów) $\\implies Y = 1$, więc $D_i = 1$ ($V_{CC}$).\n\n")

    f.write("### 3. Tabela prawdy i przypisanie wejść MUX\n")
    f.write("| $m$ | $A_1$ | $A_0$ | $B_1$ | $B_0$ | $A_{10}$ | $B_{10}$ | $A = B$ | Wyjście $Y$ | Podłączenie wejścia MUX $D_i$ |\n")
    f.write("| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |\n")
    for r in t1_rows:
        conn = "**0 (GND)**" if r[8] == 0 else "1 (Vcc)"
        f.write(f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5]} | {r[6]} | {r[7]} | **{r[8]}** | {conn} |\n")

    f.write("\n### 4. Postać kanoniczna i siatka Karnaugha\n")
    f.write("Postać kanoniczna sumy (mintermów):\n")
    f.write("$$Y = \\sum m(1, 2, 3, 4, 6, 7, 8, 9, 11, 12, 13, 14)$$\n")
    f.write("Zera funkcji (główna przekątna siatki): $m \\in \\{0, 5, 10, 15\\}$.\n\n")
    f.write(kmap_md(k1_dict, ("A1", "A0"), ("B1", "B0")))

    f.write("\n### 5. Konfiguracja sprzętowa MUX 16:1\n")
    f.write("- **Wejścia adresowe:** $S_3 = A_1$, $S_2 = A_0$, $S_1 = B_1$, $S_0 = B_0$.\n")
    f.write("- **Wejście strobujące (Enable):** $\\overline{E} = 0$ (połączone z GND, stan aktywny).\n")
    f.write("- **Wejścia danych $D_i$:**\n")
    f.write("  - $D_0 = D_5 = D_{10} = D_{15} = 0$ (podłączone do szyny masy GND)\n")
    f.write("  - $D_1 = D_2 = D_3 = D_4 = D_6 = D_7 = D_8 = D_9 = D_{11} = D_{12} = D_{13} = D_{14} = 1$ (podłączone do zasilania $V_{CC}$)\n")
    f.write("- **Wyjście:** $Y$ daje bezpośrednio sygnał detekcji nierówności liczb $A \\neq B$.\n\n")
    f.write("*(Uwaga: w przypadku układu MUX 16:1 o wyjściu zanegowanym, np. 74150 gdzie $W = \\overline{D_i}$, stany wejść $D_i$ odwraca się: $D_0, D_5, D_{10}, D_{15} = 1$, pozostałe $D_i = 0$).*\n\n")

    f.write("#### Schemat połączeń na komutatorze MUX 16:1:\n")
    f.write("![Schemat Zadanie 1](schematy/zad1.svg)\n\n")
    f.write("```mermaid\ngraph LR\n    subgraph Zadajniki [\"Zmienne wejściowe\"]\n        A1[\"A1\"] --> S3[\"S3 (Adres MSB)\"]\n        A0[\"A0\"] --> S2[\"S2\"]\n        B1[\"B1\"] --> S1[\"S1\"]\n        B0[\"B0\"] --> S0[\"S0 (Adres LSB)\"]\n    end\n    subgraph Zasilanie [\"Poziomy logiczne\"]\n        GND[\"GND (Logiczne 0)\"]\n        VCC[\"VCC (Logiczne 1)\"]\n    end\n    subgraph MUX [\"Multiplekser MUX 16:1\"]\n        S3\n        S2\n        S1\n        S0\n        D0[\"D0, D5, D10, D15\"]\n        Dothers[\"D1-D4, D6-D9, D11-D14\"]\n        EN[\"~E (Strob)\"]\n        Yout[\"Y\"]\n    end\n    GND --> D0\n    GND --> EN\n    VCC --> Dothers\n    Yout --> Y[\"Y = (A != B)\"]\n```\n\n")
    f.write("---\n\n")

    # Zadanie 2 MD
    f.write("## Zadanie 2: Układ wielowyjściowy na demultiplekserze 16-bitowym (DMUX 1:16)\n\n")
    f.write("### 1. Treść zadania\n")
    f.write("Przygotuj realizację za pomocą demultipleksera 16-bitowego dla układu wielowyjściowego, zdefiniowanego za pomocą podanych wyrażeń logicznych:\n")
    f.write("$$Z_1 = \\overline{x_1} x_2 x_3 \\overline{x_4} + x_1 \\overline{x_2} x_3 + x_1 \\overline{x_3}\\,\\overline{x_4}$$\n")
    f.write("$$Z_2 = x_2 x_3 \\overline{x_4} + x_1 x_2 + \\overline{x_1}\\,\\overline{x_2}\\,\\overline{x_3} x_4$$\n")
    f.write("$$Z_3 = x_1 \\overline{x_2} x_3 x_4 + x_1 \\overline{x_4} + x_1 \\overline{x_2} x_3 \\overline{x_4}$$\n")
    f.write("$$Z_4 = \\overline{x_1} x_2 x_3 + \\overline{x_1} x_3 \\overline{x_4} + x_1 x_2 \\overline{x_3} x_4$$\n\n")

    f.write("### 2. Rozwinięcie funkcji do pełnej postaci kanonicznej mintermów\n")
    f.write("Demultiplekser 1:16 dekoduje 4 bity adresowe ($x_1, x_2, x_3, x_4$) i aktywuje dokładnie jedno z 16 wyjść $Y_i$, odpowiadające mintermowi $m_i$. Aby zrealizować funkcję wielowyjściową, każde wyrażenie należy rozwinąć do kanonicznej sumy mintermów:\n\n")

    f.write("1. **Funkcja $Z_1$:**\n")
    f.write("   - $\\overline{x_1} x_2 x_3 \\overline{x_4} = m_6$ (0110)\n")
    f.write("   - $x_1 \\overline{x_2} x_3 = x_1 \\overline{x_2} x_3 (x_4 + \\overline{x_4}) = m_{11} (1011) + m_{10} (1010)$\n")
    f.write("   - $x_1 \\overline{x_3}\\,\\overline{x_4} = x_1 (x_2 + \\overline{x_2}) \\overline{x_3}\\,\\overline{x_4} = m_{12} (1100) + m_8 (1000)$\n")
    f.write("   $$\\mathbf{Z_1 = \\sum m(6, 8, 10, 11, 12)}$$\n\n")

    f.write("2. **Funkcja $Z_2$:**\n")
    f.write("   - $x_2 x_3 \\overline{x_4} = (x_1 + \\overline{x_1}) x_2 x_3 \\overline{x_4} = m_{14} (1110) + m_6 (0110)$\n")
    f.write("   - $x_1 x_2 = x_1 x_2 (x_3 + \\overline{x_3})(x_4 + \\overline{x_4}) = m_{12} + m_{13} + m_{14} + m_{15}$\n")
    f.write("   - $\\overline{x_1}\\,\\overline{x_2}\\,\\overline{x_3} x_4 = m_1$ (0001)\n")
    f.write("   $$\\mathbf{Z_2 = \\sum m(1, 6, 12, 13, 14, 15)}$$\n\n")

    f.write("3. **Funkcja $Z_3$:**\n")
    f.write("   - $x_1 \\overline{x_2} x_3 x_4 = m_{11}$ (1011)\n")
    f.write("   - $x_1 \\overline{x_4} = x_1 (x_2 + \\overline{x_2})(x_3 + \\overline{x_3})\\overline{x_4} = m_8 + m_{10} + m_{12} + m_{14}$\n")
    f.write("   - $x_1 \\overline{x_2} x_3 \\overline{x_4} = m_{10}$ (składnik zawarty już w $x_1 \\overline{x_4}$)\n")
    f.write("   $$\\mathbf{Z_3 = \\sum m(8, 10, 11, 12, 14)}$$\n\n")

    f.write("4. **Funkcja $Z_4$:**\n")
    f.write("   - $\\overline{x_1} x_2 x_3 = \\overline{x_1} x_2 x_3 (x_4 + \\overline{x_4}) = m_6 (0110) + m_7 (0111)$\n")
    f.write("   - $\\overline{x_1} x_3 \\overline{x_4} = \\overline{x_1} (x_2 + \\overline{x_2}) x_3 \\overline{x_4} = m_6 (0110) + m_2 (0010)$\n")
    f.write("   - $x_1 x_2 \\overline{x_3} x_4 = m_{13}$ (1101)\n")
    f.write("   $$\\mathbf{Z_4 = \\sum m(2, 6, 7, 13)}$$\n\n")

    f.write("### 3. Tabela prawdy dla wszystkich czterech wyjść\n")
    f.write("| $m$ | $x_1$ | $x_2$ | $x_3$ | $x_4$ | $Z_1$ | $Z_2$ | $Z_3$ | $Z_4$ |\n")
    f.write("| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |\n")
    for r in t2_rows:
        f.write(f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | **{r[5]}** | **{r[6]}** | **{r[7]}** | **{r[8]}** |\n")

    f.write("\n### 4. Realizacja sprzętowa na DMUX 1:16\n")
    f.write("- **Wejścia adresowe DMUX:** $S_3 = x_1$, $S_2 = x_2$, $S_1 = x_3$, $S_0 = x_4$.\n")
    f.write("- **Wejście danych/strobujące $E$:** podłączone na stałe do stanu aktywnego.\n\n")
    f.write("W technice cyfrowej i układach scalonych MSI (np. popularny scalak **74154** — dekoder/demultiplekser 4:16) **wyjścia są aktywne w stanie niskim** ($\overline{Y_i} = \overline{m_i}$).\n")
    f.write("Na mocy prawa De Morgana:\n")
    f.write("$$Z_k = \\sum m_i = \\overline{ \\prod \\overline{m_i} } = \\text{NAND}(\\overline{Y_{i_1}}, \\overline{Y_{i_2}}, \\dots)$$\n\n")
    f.write("Dlatego wyjścia łączymy za pomocą **dostępnych w laboratorium bramek NAND**:\n")
    f.write("- **$Z_1$:** 1 bramka NAND 5-wejściowa podłączona do wyjść: $\\overline{Y_6}, \\overline{Y_8}, \\overline{Y_{10}}, \\overline{Y_{11}}, \\overline{Y_{12}}$\n")
    f.write("- **$Z_2$:** 1 bramka NAND 6-wejściowa podłączona do wyjść: $\\overline{Y_1}, \\overline{Y_6}, \\overline{Y_{12}}, \\overline{Y_{13}}, \\overline{Y_{14}}, \\overline{Y_{15}}$\n")
    f.write("- **$Z_3$:** 1 bramka NAND 5-wejściowa podłączona do wyjść: $\\overline{Y_8}, \\overline{Y_{10}}, \\overline{Y_{11}}, \\overline{Y_{12}}, \\overline{Y_{14}}$\n")
    f.write("- **$Z_4$:** 1 bramka NAND 4-wejściowa podłączona do wyjść: $\\overline{Y_2}, \\overline{Y_6}, \\overline{Y_7}, \\overline{Y_{13}}$\n\n")
    f.write("*(W przypadku teoretycznego DMUX o wyjściach aktywnych w stanie wysokim $Y_i$, funkcje realizuje się za pomocą bramek OR: $Z_k = \\text{OR}(Y_{i_1}, Y_{i_2}, \\dots)$).* \n\n")

    f.write("#### Schemat połączeń na komutatorze DMUX 1:16:\n")
    f.write("![Schemat Zadanie 2](schematy/zad2.svg)\n\n")
    f.write("```mermaid\ngraph LR\n    subgraph Wejscia [\"Adresy wejściowe\"]\n        x1[\"x1\"] --> S3[\"S3\"]\n        x2[\"x2\"] --> S2[\"S2\"]\n        x3[\"x3\"] --> S1[\"S1\"]\n        x4[\"x4\"] --> S0[\"S0\"]\n    end\n    subgraph DMUX [\"DMUX 1:16 (74154)\"]\n        S3\n        S2\n        S1\n        S0\n        Y1[\"~Y1\"]\n        Y2[\"~Y2\"]\n        Y6[\"~Y6\"]\n        Y7[\"~Y7\"]\n        Y8[\"~Y8\"]\n        Y10[\"~Y10\"]\n        Y11[\"~Y11\"]\n        Y12[\"~Y12\"]\n        Y13[\"~Y13\"]\n        Y14[\"~Y14\"]\n        Y15[\"~Y15\"]\n    end\n    subgraph Bramki [\"Bramki wyjściowe NAND\"]\n        G1[\"NAND5\"]\n        G2[\"NAND6\"]\n        G3[\"NAND5\"]\n        G4[\"NAND4\"]\n    end\n    Y6 --> G1\n    Y8 --> G1\n    Y10 --> G1\n    Y11 --> G1\n    Y12 --> G1\n    G1 --> Z1[\"Z1\"]\n    Y1 --> G2\n    Y6 --> G2\n    Y12 --> G2\n    Y13 --> G2\n    Y14 --> G2\n    Y15 --> G2\n    G2 --> Z2[\"Z2\"]\n    Y8 --> G3\n    Y10 --> G3\n    Y11 --> G3\n    Y12 --> G3\n    Y14 --> G3\n    G3 --> Z3[\"Z3\"]\n    Y2 --> G4\n    Y6 --> G4\n    Y7 --> G4\n    Y13 --> G4\n    G4 --> Z4[\"Z4\"]\n```\n\n")
    f.write("---\n\n")

    # Zadanie 3 MD
    f.write("## Zadanie 3: Realizacja funkcji 5 zmiennych na MUX 16:1\n\n")
    f.write("### 1. Treść zadania\n")
    f.write("Przygotuj realizację układu opisanego za pomocą podanej funkcji logicznej w oparciu o MUX 16-bitowy:\n")
    f.write("$$Z = \\overline{x_1} x_2 \\overline{x_3} x_4 + x_1 \\overline{x_2} x_3 + \\overline{x_1}\\,\\overline{x_2} x_3 x_5 + \\overline{x_1} x_2 x_3 \\overline{x_4}\\,\\overline{x_5}$$\n\n")

    f.write("### 2. Metoda dekompozycji Shannona (Struktura zaawansowana)\n")
    f.write("Funkcja $Z$ jest funkcją **5 zmiennych** ($x_1, x_2, x_3, x_4, x_5$), podczas gdy MUX 16:1 posiada tylko **4 wejścia adresowe** ($S_3, S_2, S_1, S_0$).\n")
    f.write("Stosujemy uogólnione rozwinięcie Shannona względem pierwszych czterech zmiennych:\n")
    f.write("$$Z(x_1, x_2, x_3, x_4, x_5) = \\sum_{i=0}^{15} m_i(x_1, x_2, x_3, x_4) \\cdot D_i(x_5)$$\n\n")
    f.write("Podłączamy:\n")
    f.write("- **Wejścia adresowe:** $S_3 = x_1$, $S_2 = x_2$, $S_1 = x_3$, $S_0 = x_4$.\n")
    f.write("- **Wejścia danych $D_i$:** każde wejście $D_i$ sterowane jest funkcją piątej zmiennej $x_5$. Zgodnie z algebrą Boole'a funkcja jednej zmiennej $D_i(x_5)$ może przyjmować wyłącznie jedną z 4 wartości:\n")
    f.write("  $$D_i \\in \\{0, 1, x_5, \\overline{x_5}\\}$$\n\n")

    f.write("### 3. Tabela wyznaczania sygnałów dla wejść danych $D_i$\n")
    f.write("Dla każdej z 16 kombinacji adresowych $(x_1, x_2, x_3, x_4)$ badamy wartość funkcji $Z$ dla $x_5 = 0$ oraz $x_5 = 1$:\n\n")
    f.write("| Adres $i$ | $x_1$ | $x_2$ | $x_3$ | $x_4$ | $Z(x_5 = 0)$ | $Z(x_5 = 1)$ | Funkcja $D_i(x_5)$ | Podłączenie wejścia danych $D_i$ |\n")
    f.write("| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |\n")
    for r in t3_mux_table:
        f.write(f"| **D_{r[0]}** | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5]} | {r[6]} | **{r[8]}** | `{r[7]}` |\n")

    f.write("\n### 4. Analiza rozbicia mintermów 5-zmiennych\n")
    f.write("W pełnej przestrzeni 5 zmiennych funkcja $Z$ obejmuje 9 mintermów 5-bitowych:\n")
    f.write("$$Z = \\sum m_{32}(5, 7, 10, 11, 12, 20, 21, 22, 23)$$\n\n")
    f.write("- $i = 2$ ($0010_2$): $Z=1$ tylko dla $x_5=1$ (minterm 5: 00101) $\\implies D_2 = x_5$\n")
    f.write("- $i = 3$ ($0011_2$): $Z=1$ tylko dla $x_5=1$ (minterm 7: 00111) $\\implies D_3 = x_5$\n")
    f.write("- $i = 5$ ($0101_2$): $Z=1$ dla obu wartości $x_5$ (mintermy 10, 11) $\\implies D_5 = 1$\n")
    f.write("- $i = 6$ ($0110_2$): $Z=1$ tylko dla $x_5=0$ (minterm 12: 01100) $\\implies D_6 = \\overline{x_5}$\n")
    f.write("- $i = 10, 11$ ($1010_2, 1011_2$): $Z=1$ dla obu wartości $x_5$ (mintermy 20, 21, 22, 23) $\\implies D_{10} = 1, D_{11} = 1$\n")
    f.write("- Pozostałe 10 wejść: $Z=0$ dla obu $x_5$ $\\implies D_i = 0$\n\n")

    f.write("### 5. Schemat i podsumowanie sprzętowe\n")
    f.write("Ponieważ na stanowisku laboratoryjnym zadajniki wejściowe udostępniają **zarówno sygnał prosty $x_5$, jak i zanegowany $\\overline{x_5}$**, układ nie wymaga **żadnej dodatkowej bramki logicznej**!\n")
    f.write("- **1 scalak MUX 16:1**\n")
    f.write("- **0 bramek zewnętrznych!**\n\n")

    f.write("#### Schemat połączeń na komutatorze MUX 16:1 (5 zmiennych):\n")
    f.write("![Schemat Zadanie 3](schematy/zad3.svg)\n\n")
    f.write("```mermaid\ngraph LR\n    subgraph WejsciaAdresowe [\"Zmienne adresowe\"]\n        x1[\"x1\"] --> S3[\"S3\"]\n        x2[\"x2\"] --> S2[\"S2\"]\n        x3[\"x3\"] --> S1[\"S1\"]\n        x4[\"x4\"] --> S0[\"S0\"]\n    end\n    subgraph WejsciaDanych [\"Wejścia informacyjne\"]\n        GND[\"GND (0)\"]\n        VCC[\"VCC (1)\"]\n        x5[\"x5\"]\n        nx5[\"~x5\"]\n    end\n    subgraph MUX [\"MUX 16:1\"]\n        S3\n        S2\n        S1\n        S0\n        D0[\"D0, D1, D4, D7, D8, D9, D12, D13, D14, D15\"]\n        D1[\"D5, D10, D11\"]\n        D2[\"D2, D3\"]\n        D6[\"D6\"]\n        Yout[\"Y\"]\n    end\n    GND --> D0\n    VCC --> D1\n    x5 --> D2\n    nx5 --> D6\n    Yout --> Z[\"Z (Wyjście układu)\"]\n```\n\n")
    f.write("---\n\n")

    # Podsumowanie MD
    f.write("## Podsumowanie zbiorcze ćwiczenia 11\n\n")
    f.write("| Zadanie | Układ docelowy | Wykorzystany komutator | Wejścia adresowe | Bramki dodatkowe | Uwagi sprzętowe |\n")
    f.write("| :--- | :--- | :---: | :---: | :---: | :--- |\n")
    f.write("| **Zadanie 1** | Komparator 2b ($A=B \\to 0, A\\neq B \\to 1$) | 1x MUX 16:1 | $S_3..S_0 = A_1, A_0, B_1, B_0$ | 0 bramek | $D_0, D_5, D_{10}, D_{15} = 0$, pozostałe 12 to 1 |\n")
    f.write("| **Zadanie 2** | Układ wielowyjściowy ($Z_1, Z_2, Z_3, Z_4$) | 1x DMUX 1:16 | $S_3..S_0 = x_1, x_2, x_3, x_4$ | 4 bramki NAND | Realizacja wielowyjściowa z dekoderem 74154 |\n")
    f.write("| **Zadanie 3** | Funkcja 5-zmienna $Z(x_1..x_5)$ | 1x MUX 16:1 | $S_3..S_0 = x_1, x_2, x_3, x_4$ | 0 bramek | Dekompozycja Shannona względem $x_5$ i $\\overline{x_5}$ |\n")

print("Generated Markdown successfully!")

# ==================== WRITE HTML ====================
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
      --dc-bg: #fff3cd;
      --dc-text: #856404;
    }
    body {
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      line-height: 1.6;
      color: var(--text);
      background-color: var(--bg);
      margin: 0;
      padding: 20px;
    }
    .container {
      max-width: 1050px;
      margin: 0 auto;
    }
    header {
      background: linear-gradient(135deg, var(--primary), var(--primary-light));
      color: white;
      padding: 40px;
      border-radius: 14px;
      margin-bottom: 30px;
      box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    }
    header h1 { margin: 0 0 10px 0; font-size: 28px; }
    header p { margin: 0; font-size: 16px; opacity: 0.9; }
    .badge {
      display: inline-block;
      background: rgba(255,255,255,0.2);
      padding: 4px 12px;
      border-radius: 20px;
      font-size: 13px;
      margin-top: 15px;
    }
    .card {
      background: var(--card-bg);
      border-radius: 12px;
      padding: 30px;
      margin-bottom: 35px;
      border: 1px solid var(--border);
      box-shadow: 0 2px 8px rgba(0,0,0,0.04);
    }
    .card h2 {
      color: var(--primary);
      border-bottom: 2px solid var(--border);
      padding-bottom: 12px;
      margin-top: 0;
    }
    .card h3 { color: var(--primary-light); margin-top: 25px; margin-bottom: 10px; font-size: 18px; }
    table.data-table {
      width: 100%;
      border-collapse: collapse;
      margin: 15px 0;
      font-size: 14px;
    }
    table.data-table th, table.data-table td {
      padding: 8px 12px;
      border: 1px solid var(--border);
      text-align: center;
    }
    table.data-table th {
      background: #edf2f7;
      color: var(--primary);
      font-weight: 600;
    }
    table.data-table tr:hover {
      background-color: #f1f5f9;
    }
    .kmap-wrapper {
      display: flex;
      flex-wrap: wrap;
      gap: 20px;
      margin: 15px 0;
    }
    table.kmap-table {
      border-collapse: collapse;
      margin: 10px 0;
      font-size: 13px;
      background: white;
      box-shadow: 0 1px 4px rgba(0,0,0,0.08);
      border-radius: 8px;
      overflow: hidden;
    }
    table.kmap-table th, table.kmap-table td {
      width: 55px;
      height: 48px;
      text-align: center;
      border: 1px solid #cbd5e1;
      position: relative;
    }
    table.kmap-table th { background: #e2e8f0; font-weight: bold; color: var(--primary); }
    .k-val { font-size: 16px; font-weight: bold; display: block; }
    .k-idx { font-size: 9px; color: #94a3b8; position: absolute; bottom: 2px; right: 4px; }
    .k-one { background: var(--one-bg); color: var(--one-text); }
    .k-zero { background: var(--zero-bg); color: var(--zero-text); }
    .schematic-box {
      background: white;
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 15px;
      margin: 20px 0;
      text-align: center;
      overflow-x: auto;
    }
    .formula-box {
      background: #f1f5f9;
      border-left: 4px solid var(--primary-light);
      padding: 15px 20px;
      border-radius: 4px;
      margin: 15px 0;
      font-size: 15px;
    }
    .alert-info {
      background: #e0f2fe;
      border-left: 4px solid #0284c7;
      padding: 12px 18px;
      border-radius: 4px;
      font-size: 14px;
      color: #0369a1;
      margin: 15px 0;
    }
    .nav-toc {
      background: white;
      padding: 20px;
      border-radius: 8px;
      border: 1px solid var(--border);
      margin-bottom: 25px;
    }
    .nav-toc ul { list-style-type: none; padding-left: 0; display: grid; grid-template-columns: 1fr; gap: 8px; }
    .nav-toc a { color: var(--primary-light); text-decoration: none; font-weight: 500; }
    .nav-toc a:hover { text-decoration: underline; color: var(--accent); }
    @media print {
      body { background: white; padding: 0; }
      .card { box-shadow: none; border: 1px solid #ccc; page-break-inside: avoid; }
      header { background: #1d3557; -webkit-print-color-adjust: exact; }
    }
  </style>
</head>
<body>

<div class="container">
  <header>
    <h1>Technika Układów Cyfrowych — Laboratorium 11</h1>
    <p>Komutatory: Multipleksery i Demultipleksery (Zadania 1–3)</p>
    <div class="badge">Elementy MSI: MUX 16:1, DMUX 1:16, bramki NAND | Wejścia proste i zanegowane</div>
  </header>

  <nav class="nav-toc">
    <strong>Spis zadań:</strong>
    <ul>
      <li><a href="#zad1">Zadanie 1: Komparator 2-bitowy na multiplekserze 16-bitowym (MUX 16:1)</a></li>
      <li><a href="#zad2">Zadanie 2: Układ wielowyjściowy (Z1..Z4) na demultiplekserze 16-bitowym (DMUX 1:16)</a></li>
      <li><a href="#zad3">Zadanie 3: Realizacja funkcji 5 zmiennych na MUX 16:1 (Dekompozycja Shannona)</a></li>
      <li><a href="#podsumowanie">Podsumowanie zbiorcze ćwiczenia</a></li>
    </ul>
  </nav>
''')

    # Zadanie 1 HTML
    f.write('''
  <section id="zad1" class="card">
    <h2>Zadanie 1: Komparator 2-bitowy na multiplekserze 16-bitowym (MUX 16:1)</h2>
    <p><strong>Treść zadania:</strong> Przygotuj realizację za pomocą multipleksera 16-bitowego dla układu porównującego dwie liczby binarne 2-bitowe, generujące 0 na wyjściu gdy liczby są równe, oraz 1 w przeciwnym przypadku.</p>
    <div class="alert-info">
      <strong>Zasada realizacji:</strong> Liczba wejść komparatora wynosi 4 ($A_1, A_0, B_1, B_0$). Liczba wejść adresowych MUX 16:1 wynosi $n = 4$ ($2^4 = 16$). W strukturze prostej funkcja nie jest minimalizowana — wejścia danych $D_i$ łączymy bezpośrednio ze stałymi poziomami logicznymi: dla liczb równych ($A=B$) podajemy 0 (GND), dla liczb różnych ($A \\neq B$) podajemy 1 ($V_{CC}$).
    </div>
    <h3>Tabela prawdy i konfiguracja wejść MUX</h3>
    <table class="data-table">
      <thead>
        <tr><th>m</th><th>A1</th><th>A0</th><th>B1</th><th>B0</th><th>A (dec)</th><th>B (dec)</th><th>A == B</th><th>Wyjście Y</th><th>Wejście MUX Di</th></tr>
      </thead>
      <tbody>
''')
    for r in t1_rows:
        conn = "<strong style='color:#1d3557;'>0 (GND)</strong>" if r[8] == 0 else "<strong style='color:#e63946;'>1 (Vcc)</strong>"
        f.write(f"<tr><td>{r[0]}</td><td>{r[1]}</td><td>{r[2]}</td><td>{r[3]}</td><td>{r[4]}</td><td>{r[5]}</td><td>{r[6]}</td><td>{r[7]}</td><td><strong>{r[8]}</strong></td><td>{conn}</td></tr>\n")
    f.write('''
      </tbody>
    </table>
    <h3>Siatka Karnaugha</h3>
    <div class="kmap-wrapper">
      {kmap_html(k1_dict, ("A1", "A0"), ("B1", "B0"))}
    </div>
    <div class="formula-box">
      <strong>Postać kanoniczna sumy (mintermów):</strong><br>
      $$Y = \\sum m(1, 2, 3, 4, 6, 7, 8, 9, 11, 12, 13, 14)$$<br>
      <strong>Konfiguracja wejść informacyjnych MUX:</strong><br>
      $$D_0 = D_5 = D_{10} = D_{15} = 0 \\quad (\\text{połączone z GND})$$<br>
      $$D_1, D_2, D_3, D_4, D_6, D_7, D_8, D_9, D_{11}, D_{12}, D_{13}, D_{14} = 1 \\quad (\\text{połączone z } V_{CC})$$
    </div>
    <h3>Wektorowy schemat połączeń</h3>
    <div class="schematic-box">
      {svgs[1]}
    </div>
  </section>
''')

    # Zadanie 2 HTML
    f.write('''
  <section id="zad2" class="card">
    <h2>Zadanie 2: Układ wielowyjściowy na demultiplekserze 16-bitowym (DMUX 1:16)</h2>
    <p><strong>Treść zadania:</strong> Przygotuj realizację za pomocą demultipleksera 16-bitowego dla układu wielowyjściowego, zdefiniowanego za pomocą podanych wyrażeń logicznych:</p>
    <div class="formula-box">
      $$Z_1 = \\overline{x_1} x_2 x_3 \\overline{x_4} + x_1 \\overline{x_2} x_3 + x_1 \\overline{x_3}\\,\\overline{x_4}$$$$Z_2 = x_2 x_3 \\overline{x_4} + x_1 x_2 + \\overline{x_1}\\,\\overline{x_2}\\,\\overline{x_3} x_4$$$$Z_3 = x_1 \\overline{x_2} x_3 x_4 + x_1 \\overline{x_4} + x_1 \\overline{x_2} x_3 \\overline{x_4}$$$$Z_4 = \\overline{x_1} x_2 x_3 + \\overline{x_1} x_3 \\overline{x_4} + x_1 x_2 \\overline{x_3} x_4$$
    </div>
    <div class="alert-info">
      <strong>Zasada działania DMUX:</strong> Demultiplekser 1:16 (dekoder 4:16) generuje na 16 wyjściach pełny zestaw mintermów $m_0 \\dots m_{15}$. W standardowych układach scalonych MSI (np. 74154) wyjścia są aktywne w stanie niskim ($\\overline{Y_i}$). Zgodnie z prawami De Morgana suma mintermów realizowana jest bezpośrednio za pomocą <strong>bramek NAND</strong>: $Z_k = \\text{NAND}(\\overline{Y_{i_1}}, \\overline{Y_{i_2}}, \\dots)$.
    </div>
    <h3>Rozwinięcie do postaci kanonicznych mintermów</h3>
    <ul>
      <li><strong>Z1:</strong> $m_6 + (m_{10} + m_{11}) + (m_8 + m_{12}) \\implies \\mathbf{Z_1 = \\sum m(6, 8, 10, 11, 12)}$</li>
      <li><strong>Z2:</strong> $(m_6 + m_{14}) + (m_{12} + m_{13} + m_{14} + m_{15}) + m_1 \\implies \\mathbf{Z_2 = \\sum m(1, 6, 12, 13, 14, 15)}$</li>
      <li><strong>Z3:</strong> $m_{11} + (m_8 + m_{10} + m_{12} + m_{14}) + m_{10} \\implies \\mathbf{Z_3 = \\sum m(8, 10, 11, 12, 14)}$</li>
      <li><strong>Z4:</strong> $(m_6 + m_7) + (m_2 + m_6) + m_{13} \\implies \\mathbf{Z_4 = \\sum m(2, 6, 7, 13)}$</li>
    </ul>
    <h3>Tabela prawdy dla wyjść Z1..Z4</h3>
    <table class="data-table">
      <thead>
        <tr><th>m</th><th>x1</th><th>x2</th><th>x3</th><th>x4</th><th>Z1</th><th>Z2</th><th>Z3</th><th>Z4</th></tr>
      </thead>
      <tbody>
''')
    for r in t2_rows:
        f.write(f"<tr><td>{r[0]}</td><td>{r[1]}</td><td>{r[2]}</td><td>{r[3]}</td><td>{r[4]}</td><td><strong>{r[5]}</strong></td><td><strong>{r[6]}</strong></td><td><strong>{r[7]}</strong></td><td><strong>{r[8]}</strong></td></tr>\n")
    f.write('''
      </tbody>
    </table>
    <h3>Siatki Karnaugha dla wyjść Z1..Z4</h3>
    <div class="kmap-wrapper">
      <div><h4>Z1</h4>{kmap_html(k2_dicts[0])}</div>
      <div><h4>Z2</h4>{kmap_html(k2_dicts[1])}</div>
      <div><h4>Z3</h4>{kmap_html(k2_dicts[2])}</div>
      <div><h4>Z4</h4>{kmap_html(k2_dicts[3])}</div>
    </div>
    <h3>Wektorowy schemat połączeń</h3>
    <div class="schematic-box">
      {svgs[2]}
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
      <strong>Struktura zaawansowana (Dekompozycja Shannona):</strong> Funkcja zależy od 5 zmiennych ($x_1..x_5$), a komutator posiada 4 wejścia adresowe. Podłączamy $S_3=x_1, S_2=x_2, S_1=x_3, S_0=x_4$. Wejścia danych $D_i$ sterowane są piątą zmienną $x_5$. Zgodnie z algebrą Boole'a: $D_i \\in \\{0, 1, x_5, \\overline{x_5}\\}$. Ponieważ zadajniki udostępniają $x_5$ i $\\overline{x_5}$, układ nie wymaga żadnych dodatkowych bramek!
    </div>
    <h3>Tabela pobudzeń wejść danych Di MUX 16:1</h3>
    <table class="data-table">
      <thead>
        <tr><th>Wejście MUX</th><th>x1</th><th>x2</th><th>x3</th><th>x4</th><th>Z (dla x5=0)</th><th>Z (dla x5=1)</th><th>Funkcja Di(x5)</th><th>Podłączenie sprzętowe</th></tr>
      </thead>
      <tbody>
''')
    for r in t3_mux_table:
        col = "#2a9d8f" if r[8] in ["x5", "~x5"] else ("#e63946" if r[8] == "1" else "#1d3557")
        f.write(f"<tr><td><strong>D_{r[0]}</strong></td><td>{r[1]}</td><td>{r[2]}</td><td>{r[3]}</td><td>{r[4]}</td><td>{r[5]}</td><td>{r[6]}</td><td><strong style='color:{col};'>{r[8]}</strong></td><td><code>{r[7]}</code></td></tr>\n")
    f.write('''
      </tbody>
    </table>
    <h3>Siatki Karnaugha dla x5=0 oraz x5=1</h3>
    <div class="kmap-wrapper">
      <div><h4>Dla x5 = 0</h4>{kmap_html(k3_dict_x5_0)}</div>
      <div><h4>Dla x5 = 1</h4>{kmap_html(k3_dict_x5_1)}</div>
    </div>
    <h3>Wektorowy schemat połączeń</h3>
    <div class="schematic-box">
      {svgs[3]}
    </div>
  </section>
''')

    # Podsumowanie HTML
    f.write('''
  <section id="podsumowanie" class="card">
    <h2>Podsumowanie zbiorcze ćwiczenia 11</h2>
    <table class="data-table">
      <thead>
        <tr><th>Zadanie</th><th>Układ docelowy</th><th>Komutator</th><th>Wejścia adresowe</th><th>Bramki dodatkowe</th><th>Uwagi konstrukcyjne</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>Zadanie 1</strong></td><td>Komparator 2b (A=B &rarr; 0, A&ne;B &rarr; 1)</td><td>1x MUX 16:1</td><td>S3..S0 = A1, A0, B1, B0</td><td>0 bramek</td><td>D0, D5, D10, D15 = 0; pozostałe = 1</td></tr>
        <tr><td><strong>Zadanie 2</strong></td><td>Układ wielowyjściowy (Z1..Z4)</td><td>1x DMUX 1:16</td><td>S3..S0 = x1, x2, x3, x4</td><td>4x NAND</td><td>Dekoder 74154 z wyjściami aktywnymi w zerze</td></tr>
        <tr><td><strong>Zadanie 3</strong></td><td>Funkcja 5 zmiennych Z(x1..x5)</td><td>1x MUX 16:1</td><td>S3..S0 = x1, x2, x3, x4</td><td>0 bramek</td><td>Dekompozycja Shannona: Di &isin; {0, 1, x5, ~x5}</td></tr>
      </tbody>
    </table>
  </section>
</div>
</body>
</html>
''')

print("Generated HTML successfully!")
