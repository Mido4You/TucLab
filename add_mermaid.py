mermaid_blocks = {
    1: '''
```mermaid
graph LR
    subgraph Wejscia ["Sygnały wejściowe"]
        nA0["~A0"]
        nB0["~B0"]
        A0["A0"]
        B0["B0"]
        nA1["~A1"]
        B1["B1"]
        A1["A1"]
        nB1["~B1"]
    end
    subgraph Warstwa1 ["Bramki NAND wejściowe"]
        U1["U1: NAND2"]
        U2["U2: NAND2"]
        U3["U3: NAND2"]
        U4["U4: NAND2"]
    end
    subgraph Warstwa2 ["Bramka wyjściowa"]
        U5["U5: NAND4"]
    end
    nA0 --> U1
    nB0 --> U1
    A0 --> U2
    B0 --> U2
    nA1 --> U3
    B1 --> U3
    A1 --> U4
    nB1 --> U4
    U1 --> U5
    U2 --> U5
    U3 --> U5
    U4 --> U5
    U5 --> Y["Y (Wielokrotność 2 lub 3)"]
```
''',
    2: '''
```mermaid
graph LR
    subgraph Wejscia ["Sygnały wejściowe"]
        nA0["~A0"]
        nB0["~B0"]
        A0["A0"]
        B0["B0"]
        A1["A1"]
        B1["B1"]
    end
    subgraph Warstwa1 ["Bramki NAND wejściowe"]
        U1["U1: NAND2"]
        U2["U2: NAND2"]
        U3["U3: NAND2"]
    end
    subgraph Warstwa2 ["Bramka wyjściowa"]
        U4["U4: NAND3"]
    end
    nA0 --> U1
    nB0 --> U1
    A0 --> U2
    B0 --> U2
    A1 --> U3
    B1 --> U3
    U1 --> U4
    U2 --> U4
    U3 --> U4
    U4 --> Y["Y (0 gdy potęga 3, 1 w p.p.)"]
```
''',
    3: '''
```mermaid
graph LR
    subgraph Wejscia ["Sygnały wejściowe"]
        nA1["~A1"]
        A0["A0"]
        nB1["~B1"]
        B0["B0"]
    end
    subgraph Bramka ["Pojedyncza bramka"]
        U1["U1: NAND4"]
    end
    nA1 --> U1
    A0 --> U1
    nB1 --> U1
    B0 --> U1
    U1 --> Y["Y (Wielokrotność 2 lub 3)"]
```
''',
    4: '''
```mermaid
graph LR
    subgraph Wejscia ["Sygnały wejściowe"]
        nA1["~A1"]
        nA0["~A0"]
        A1["A1"]
        A0["A0"]
        nB1["~B1"]
        nB0["~B0"]
        B1["B1"]
        B0["B0"]
    end
    subgraph Warstwa1 ["Bramki NAND wejściowe"]
        U1["U1: NAND2"]
        U2["U2: NAND2"]
        U3["U3: NAND2"]
        U4["U4: NAND2"]
    end
    subgraph Warstwa2 ["Bramka wyjściowa"]
        U5["U5: NAND4"]
    end
    nA1 --> U1
    nA0 --> U1
    A1 --> U2
    A0 --> U2
    nB1 --> U3
    nB0 --> U3
    B1 --> U4
    B0 --> U4
    U1 --> U5
    U2 --> U5
    U3 --> U5
    U4 --> U5
    U5 --> Y["Y (0 gdy potęga 2, 1 w p.p.)"]
```
''',
    5: '''
```mermaid
graph LR
    subgraph Wejscia ["Sygnały wejściowe Gray+3"]
        G3["G3"]
        G2_inv["~G2"]
        G1["G1"]
        G1_inv["~G1"]
        G0["G0"]
        G0_inv["~G0"]
    end
    subgraph Logika ["Bramki"]
        U1["U1: NOR2"]
        U2["U2: NAND2"]
        U3["U3: NOR2"]
    end
    subgraph Wyjscia ["Wyjścia Watts"]
        W3["W3"]
        W2["W2"]
        W1["W1"]
        W0["W0"]
    end
    G3 === W3
    G1 --> U1
    G0 --> U1
    U1 --> W2
    G1 --> U2
    G0_inv --> U2
    U2 --> W1
    G2_inv --> U3
    G1_inv --> U3
    U3 --> W0
```
''',
    6: '''
```mermaid
graph LR
    subgraph Wejscia ["Sygnały wejściowe Watts"]
        W3["W3"]
        W2["W2"]
        nW1["~W1"]
        W1["W1"]
        nW0["~W0"]
    end
    subgraph Logika ["Bramki"]
        U1["U1: NAND2"]
        U2["U2: NAND2"]
        U3["U3: NOR2"]
    end
    subgraph Wyjscia ["Wyjścia Gray+3"]
        G3["G3"]
        G2["G2"]
        G1["G1"]
        G0["G0"]
    end
    W3 === G3
    nW1 --> U1
    nW0 --> U1
    U1 --> G2
    W1 --> U2
    nW0 --> U2
    U2 --> G1
    W2 --> U3
    nW1 --> U3
    U3 --> G0
```
''',
    7: '''
```mermaid
graph LR
    subgraph Wejscia ["Sygnały sterujące i dane"]
        np["~p"]
        q["q"]
        a["a"]
        b["b"]
    end
    subgraph Detektor ["Wybór operacji (p=q)"]
        U1["U1: XOR2 (~p ⊕ q)"]
    end
    subgraph LogikaNAND ["Bramki NAND"]
        U2["U2: NAND2 (eq, a)"]
        U3["U3: NAND2 (eq, b)"]
        U4["U4: NAND2 (a, b)"]
        U5["U5: NAND3"]
    end
    np --> U1
    q --> U1
    U1 -- "eq" --> U2
    U1 -- "eq" --> U3
    a --> U2
    b --> U3
    a --> U4
    b --> U4
    U2 --> U5
    U3 --> U5
    U4 --> U5
    U5 --> Y["Y (Wyjście)"]
```
''',
    8: '''
```mermaid
graph LR
    subgraph Wejscia ["Wejścia BCD 8421"]
        A["A (MSB)"]
        B["B"]
        C["C"]
        nD["~D (LSB zanegowane)"]
    end
    subgraph Bramki ["Bramki logiczne"]
        U1["U1: NOR3 (A+B+C)"]
        U2["U2: XOR2 (B ⊕ C)"]
    end
    subgraph Wyjscia ["Wyjścia Uzupełnienie do 9"]
        Y3["Y3 (MSB)"]
        Y2["Y2"]
        Y1["Y1"]
        Y0["Y0 (LSB)"]
    end
    A --> U1
    B --> U1
    C --> U1
    U1 --> Y3
    B --> U2
    C --> U2
    U2 --> Y2
    C === Y1
    nD === Y0
```
'''
}

with open('lab1/Rozwiazania_Zadan_1-8.md', 'r', encoding='utf-8') as f:
    text = f.read()

# Insert mermaid blocks into each section
for zad in range(1, 9):
    hdr = f"## Zadanie {zad}:"
    next_hdr = f"## Zadanie {zad+1}:" if zad < 8 else "## Podsumowanie zużycia"
    p1 = text.find(hdr)
    p2 = text.find(next_hdr, p1)
    sec = text[p1:p2]
    # append before end of section
    img_link = f"\n#### Schemat połączeń na bramkach:\n![Schemat Zadanie {zad}](schematy/zad{zad}.svg)\n\n"
    new_sec = sec.rstrip() + img_link + mermaid_blocks[zad] + "\n\n"
    text = text[:p1] + new_sec + text[p2:]

with open('lab1/Rozwiazania_Zadan_1-8.md', 'w', encoding='utf-8') as f:
    f.write(text)

print('Updated lab1/Rozwiazania_Zadan_1-8.md with Mermaid diagrams and SVG links!')
