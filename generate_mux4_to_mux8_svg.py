import subprocess

def build_mux4_to_mux8_svg():
    w = 1080
    h = 700
    
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="{h}" style="background:#ffffff; font-family: 'Segoe UI', -apple-system, Arial, sans-serif;">
<defs>
  <style>
    .title {{ font-size: 18px; font-weight: bold; fill: #1d3557; }}
    .subtitle {{ font-size: 13px; fill: #457b9d; }}
    .box-title {{ font-size: 14px; font-weight: bold; }}
    .pin-name {{ font-size: 11.5px; font-weight: 600; fill: #2b2d42; }}
    .wire {{ stroke: #2b2d42; stroke-width: 2; fill: none; stroke-linecap: round; stroke-linejoin: round; }}
    .wire-addr {{ stroke: #028090; stroke-width: 2; fill: none; stroke-linecap: round; stroke-linejoin: round; }}
    .wire-strobe {{ stroke: #8338ec; stroke-width: 2; fill: none; stroke-linecap: round; stroke-linejoin: round; }}
    .wire-out {{ stroke: #e63946; stroke-width: 2.5; fill: none; stroke-linecap: round; stroke-linejoin: round; }}
    .wire-data {{ stroke: #4a5568; stroke-width: 1.8; fill: none; stroke-linecap: round; stroke-linejoin: round; }}
    .dot {{ fill: #2b2d42; }}
    .dot-addr {{ fill: #028090; }}
    .dot-strobe {{ fill: #8338ec; }}
    .dot-out {{ fill: #e63946; }}
    .out-label {{ font-size: 16px; font-weight: bold; fill: #e63946; }}
    .tag {{ font-size: 11px; font-weight: bold; fill: white; }}
  </style>
</defs>

<!-- Header -->
<text x="30" y="34" class="title">Najprostsze po&#322;&#261;czenie dw&#243;ch multiplekser&#243;w 4:1 w jeden multiplekser 8:1</text>
<text x="30" y="55" class="subtitle">Struktura uniwersalna (np. scalak TTL 74153 + 1 bramka OR oraz inwerter NOT)</text>

<!-- ==================== LEFT SIDE: ADDRESS BUS & NOT GATE ==================== -->
<!-- Bus A2, A1, A0 -->
<!-- A0 (teal) at x=50 -->
<!-- A1 (teal) at x=90 -->
<!-- A2 (purple) at x=140 -->

<!-- Rails at top -->
<line x1="50" y1="90" x2="50" y2="650" class="wire-addr"/>
<rect x="35" y="75" width="30" height="20" rx="4" fill="#028090"/>
<text x="50" y="89" class="tag" text-anchor="middle">A0</text>

<line x1="90" y1="90" x2="90" y2="650" class="wire-addr"/>
<rect x="75" y="75" width="30" height="20" rx="4" fill="#028090"/>
<text x="90" y="89" class="tag" text-anchor="middle">A1</text>

<line x1="140" y1="90" x2="140" y2="650" class="wire-strobe"/>
<rect x="125" y="75" width="30" height="20" rx="4" fill="#8338ec"/>
<text x="140" y="89" class="tag" text-anchor="middle">A2</text>

<text x="95" y="675" text-anchor="middle" style="font-size:12px; font-weight:bold; fill:#028090;">Magistrala adresowa (A2 A1 A0)</text>


<!-- Inverter NOT for A2 (at y=585 directly in line with ~E of MUX 1) -->
<!-- Branch from A2 at x=140, y=585 to NOT gate at x=190 -->
<line x1="140" y1="585" x2="190" y2="585" class="wire-strobe"/>
<circle cx="140" cy="585" r="3" class="dot-strobe"/>

<!-- NOT Gate Symbol at (190, 585) -->
<polygon points="190,572 190,598 218,585" fill="#f5f3ff" stroke="#8338ec" stroke-width="2"/>
<circle cx="222" cy="585" r="3.5" fill="none" stroke="#8338ec" stroke-width="2"/>
<text x="204" y="567" text-anchor="middle" style="font-size:10px; font-weight:bold; fill:#8338ec;">NOT</text>

<!-- NOT output wire ~A2 straight into pin ~E of MUX 1 at y=585 -->
<line x1="226" y1="585" x2="326" y2="585" class="wire-strobe"/>
<text x="255" y="578" style="font-size:11px; font-weight:bold; fill:#8338ec;">&#126;A2</text>


<!-- ==================== MUX 0 (4:1) BOX (x=330, y=110, w=190, h=230) ==================== -->
<rect x="330" y="110" width="190" height="230" rx="8" fill="#f8fafc" stroke="#1d3557" stroke-width="2.2"/>
<rect x="330" y="110" width="190" height="30" rx="8" fill="#e2e8f0"/>
<text x="425" y="131" text-anchor="middle" style="font-size:13px; font-weight:bold; fill:#1d3557;">MUX 0 (4:1) — Dolna po&#322;&#243;wka</text>

<!-- MUX 0 Data inputs D0..D3 -->
<!-- D0 at y=160 -->
<line x1="260" y1="160" x2="330" y2="160" class="wire-data"/>
<text x="250" y="164" class="pin-name" text-anchor="end">D0</text>
<text x="340" y="164" class="pin-name">D0</text>

<!-- D1 at y=185 -->
<line x1="260" y1="185" x2="330" y2="185" class="wire-data"/>
<text x="250" y="189" class="pin-name" text-anchor="end">D1</text>
<text x="340" y="189" class="pin-name">D1</text>

<!-- D2 at y=210 -->
<line x1="260" y1="210" x2="330" y2="210" class="wire-data"/>
<text x="250" y="214" class="pin-name" text-anchor="end">D2</text>
<text x="340" y="214" class="pin-name">D2</text>

<!-- D3 at y=235 -->
<line x1="260" y1="235" x2="330" y2="235" class="wire-data"/>
<text x="250" y="239" class="pin-name" text-anchor="end">D3</text>
<text x="340" y="239" class="pin-name">D3</text>

<!-- MUX 0 Address pins S1, S0 -->
<!-- S1 at y=265 -->
<line x1="90" y1="265" x2="330" y2="265" class="wire-addr"/>
<circle cx="90" cy="265" r="3" class="dot-addr"/>
<text x="340" y="269" class="pin-name" style="fill:#028090;">S1 (A1)</text>

<!-- S0 at y=290 -->
<line x1="50" y1="290" x2="330" y2="290" class="wire-addr"/>
<circle cx="50" cy="290" r="3" class="dot-addr"/>
<text x="340" y="294" class="pin-name" style="fill:#028090;">S0 (A0)</text>

<!-- MUX 0 Strobe pin ~E at y=318 -->
<line x1="140" y1="318" x2="326" y2="318" class="wire-strobe"/>
<circle cx="140" cy="318" r="3" class="dot-strobe"/>
<circle cx="330" cy="318" r="3.5" fill="none" stroke="#2b2d42" stroke-width="1.8"/>
<text x="340" y="322" class="pin-name" style="fill:#8338ec;">&#126;E (A2 = 0 &#8594; w&#322;&#261;czony)</text>

<!-- MUX 0 Output Y0 at x=520, y=210 -->
<text x="510" y="214" class="pin-name" text-anchor="end">Y0</text>


<!-- ==================== MUX 1 (4:1) BOX (x=330, y=380, w=190, h=230) ==================== -->
<rect x="330" y="380" width="190" height="230" rx="8" fill="#f8fafc" stroke="#1d3557" stroke-width="2.2"/>
<rect x="330" y="380" width="190" height="30" rx="8" fill="#e2e8f0"/>
<text x="425" y="401" text-anchor="middle" style="font-size:13px; font-weight:bold; fill:#1d3557;">MUX 1 (4:1) — G&#243;rna po&#322;&#243;wka</text>

<!-- MUX 1 Data inputs D4..D7 -->
<!-- D4 (D0 of MUX 1) at y=430 -->
<line x1="260" y1="430" x2="330" y2="430" class="wire-data"/>
<text x="250" y="434" class="pin-name" text-anchor="end">D4</text>
<text x="340" y="434" class="pin-name">D0 (D4)</text>

<!-- D5 (D1 of MUX 1) at y=455 -->
<line x1="260" y1="455" x2="330" y2="455" class="wire-data"/>
<text x="250" y="459" class="pin-name" text-anchor="end">D5</text>
<text x="340" y="459" class="pin-name">D1 (D5)</text>

<!-- D6 (D2 of MUX 1) at y=480 -->
<line x1="260" y1="480" x2="330" y2="480" class="wire-data"/>
<text x="250" y="484" class="pin-name" text-anchor="end">D6</text>
<text x="340" y="484" class="pin-name">D2 (D6)</text>

<!-- D7 (D3 of MUX 1) at y=505 -->
<line x1="260" y1="505" x2="330" y2="505" class="wire-data"/>
<text x="250" y="509" class="pin-name" text-anchor="end">D7</text>
<text x="340" y="509" class="pin-name">D3 (D7)</text>

<!-- MUX 1 Address pins S1, S0 (connected in parallel) -->
<!-- S1 at y=530 -->
<line x1="90" y1="530" x2="330" y2="530" class="wire-addr"/>
<circle cx="90" cy="530" r="3" class="dot-addr"/>
<text x="340" y="534" class="pin-name" style="fill:#028090;">S1 (A1)</text>

<!-- S0 at y=555 -->
<line x1="50" y1="555" x2="330" y2="555" class="wire-addr"/>
<circle cx="50" cy="555" r="3" class="dot-addr"/>
<text x="340" y="559" class="pin-name" style="fill:#028090;">S0 (A0)</text>

<!-- MUX 1 Strobe pin ~E at y=585 -->
<circle cx="330" cy="585" r="3.5" fill="none" stroke="#2b2d42" stroke-width="1.8"/>
<text x="340" y="589" class="pin-name" style="fill:#8338ec;">&#126;E (A2 = 1 &#8594; w&#322;&#261;czony)</text>

<!-- MUX 1 Output Y1 at x=520, y=470 -->
<text x="510" y="474" class="pin-name" text-anchor="end">Y1</text>


<!-- ==================== OUTPUT STAGE: OR GATE ==================== -->
<!-- Y0 wire from (520, 210) to (580, 210) -> (580, 325) -> OR pin 1 (610, 325) -->
<polyline points="520,210 580,210 580,325 610,325" class="wire-out"/>
<text x="540" y="202" style="font-size:12px; font-weight:bold; fill:#e63946;">Y0</text>

<!-- Y1 wire from (520, 470) to (580, 470) -> (580, 355) -> OR pin 2 (610, 355) -->
<polyline points="520,470 580,470 580,355 610,355" class="wire-out"/>
<text x="540" y="462" style="font-size:12px; font-weight:bold; fill:#e63946;">Y1</text>

<!-- OR gate symbol at (610, 315) -->
<path d="M 610,315 Q 625,340 610,365 Q 645,365 665,340 Q 645,315 610,315 Z" fill="#fee2e2" stroke="#e63946" stroke-width="2.2"/>
<text x="632" y="344" text-anchor="middle" style="font-size:11px; font-weight:bold; fill:#e63946;">OR</text>

<!-- Output Y -->
<line x1="665" y1="340" x2="735" y2="340" class="wire-out" style="stroke-width:3;"/>
<circle cx="735" cy="340" r="4.5" class="dot-out"/>
<text x="745" y="346" class="out-label">Y (wyj&#347;cie MUX 8:1)</text>


<!-- ==================== RIGHT SIDE: EXPLANATION & TRUTH TABLE ==================== -->
<rect x="730" y="95" width="325" height="545" rx="8" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>

<text x="745" y="125" class="box-title" style="fill:#1d3557;">Tabela dzia&#322;ania uk&#322;adu 8:1</text>

<!-- Truth table -->
<g style="font-size:11px;">
  <rect x="745" y="140" width="295" height="22" fill="#e2e8f0"/>
  <text x="755" y="156" style="font-weight:bold; fill:#1e293b;">A2</text>
  <text x="780" y="156" style="font-weight:bold; fill:#1e293b;">A1</text>
  <text x="805" y="156" style="font-weight:bold; fill:#1e293b;">A0</text>
  <text x="835" y="156" style="font-weight:bold; fill:#8338ec;">Aktywny</text>
  <text x="910" y="156" style="font-weight:bold; fill:#e63946;">Wyj&#347;cie Y</text>
  <text x="975" y="156" style="font-weight:bold; fill:#334155;">Stan ~E</text>

  <!-- Rows 0..3 (MUX 0) -->
  <rect x="745" y="164" width="295" height="80" fill="#f0fdfa" opacity="0.6"/>
  <text x="758" y="180" fill="#334155;">0</text><text x="783" y="180" fill="#334155;">0</text><text x="808" y="180" fill="#334155;">0</text><text x="835" y="180" font-weight="bold" fill="#028090;">MUX 0</text><text x="915" y="180" font-weight="bold" fill="#e63946;">Y = D0</text><text x="975" y="180" fill="#64748b;">~E0=0, ~E1=1</text>
  <text x="758" y="200" fill="#334155;">0</text><text x="783" y="200" fill="#334155;">0</text><text x="808" y="200" fill="#334155;">1</text><text x="835" y="200" font-weight="bold" fill="#028090;">MUX 0</text><text x="915" y="200" font-weight="bold" fill="#e63946;">Y = D1</text><text x="975" y="200" fill="#64748b;">~E0=0, ~E1=1</text>
  <text x="758" y="220" fill="#334155;">0</text><text x="783" y="220" fill="#334155;">1</text><text x="808" y="220" fill="#334155;">0</text><text x="835" y="220" font-weight="bold" fill="#028090;">MUX 0</text><text x="915" y="220" font-weight="bold" fill="#e63946;">Y = D2</text><text x="975" y="220" fill="#64748b;">~E0=0, ~E1=1</text>
  <text x="758" y="240" fill="#334155;">0</text><text x="783" y="240" fill="#334155;">1</text><text x="808" y="240" fill="#334155;">1</text><text x="835" y="240" font-weight="bold" fill="#028090;">MUX 0</text><text x="915" y="240" font-weight="bold" fill="#e63946;">Y = D3</text><text x="975" y="240" fill="#64748b;">~E0=0, ~E1=1</text>

  <!-- Divider -->
  <line x1="745" y1="246" x2="1040" y2="246" stroke="#cbd5e1" stroke-width="1.5"/>

  <!-- Rows 4..7 (MUX 1) -->
  <rect x="745" y="248" width="295" height="80" fill="#fdf4ff" opacity="0.6"/>
  <text x="758" y="265" fill="#334155;">1</text><text x="783" y="265" fill="#334155;">0</text><text x="808" y="265" fill="#334155;">0</text><text x="835" y="265" font-weight="bold" fill="#8338ec;">MUX 1</text><text x="915" y="265" font-weight="bold" fill="#e63946;">Y = D4</text><text x="975" y="265" fill="#64748b;">~E0=1, ~E1=0</text>
  <text x="758" y="285" fill="#334155;">1</text><text x="783" y="285" fill="#334155;">0</text><text x="808" y="285" fill="#334155;">1</text><text x="835" y="285" font-weight="bold" fill="#8338ec;">MUX 1</text><text x="915" y="285" font-weight="bold" fill="#e63946;">Y = D5</text><text x="975" y="285" fill="#64748b;">~E0=1, ~E1=0</text>
  <text x="758" y="305" fill="#334155;">1</text><text x="783" y="305" fill="#334155;">1</text><text x="808" y="305" fill="#334155;">0</text><text x="835" y="305" font-weight="bold" fill="#8338ec;">MUX 1</text><text x="915" y="305" font-weight="bold" fill="#e63946;">Y = D6</text><text x="975" y="305" fill="#64748b;">~E0=1, ~E1=0</text>
  <text x="758" y="325" fill="#334155;">1</text><text x="783" y="325" fill="#334155;">1</text><text x="808" y="325" fill="#334155;">1</text><text x="835" y="325" font-weight="bold" fill="#8338ec;">MUX 1</text><text x="915" y="325" font-weight="bold" fill="#e63946;">Y = D7</text><text x="975" y="325" fill="#64748b;">~E0=1, ~E1=0</text>
</g>

<!-- Clarification on A3 Box -->
<rect x="745" y="340" width="295" height="150" rx="6" fill="#fef3c7" stroke="#fcd34d" stroke-width="1.5"/>
<text x="755" y="360" style="font-size:12px; font-weight:bold; fill:#92400e;">Co ze zmienn&#261; A3? (Cz&#281;ste pytanie):</text>
<text x="755" y="380" style="font-size:10px; fill:#78350f;">1. Komutator 8:1 wymaga <tspan font-weight="bold">dok&#322;adnie 3 bit&#243;w</tspan> adresu:</text>
<text x="765" y="395" style="font-size:10px; fill:#78350f;">   A0 (LSB), A1, A2 (MSB) &#8594; 2&#179; = 8 wej&#347;&#263; danych.</text>
<text x="755" y="415" style="font-size:10px; fill:#78350f;">2. Je&#347;li w uk&#322;adzie wyst&#281;puje 4. bit adresu (np. z szyny A3..A0</text>
<text x="765" y="430" style="font-size:10px; fill:#78350f;">   lub MUX 16:1 ograniczany do 8:1):</text>
<text x="765" y="445" style="font-size:10px; font-weight:bold; fill:#b45309;">   &#8594; A3 &#322;&#261;czymy z GND (0), by wybiera&#263; z D0..D7!</text>
<text x="755" y="465" style="font-size:10px; fill:#78350f;">3. Je&#347;li A3 jest 4. zmienn&#261; funkcji logicznej F(A3,A2,A1,A0):</text>
<text x="765" y="480" style="font-size:10px; font-weight:bold; fill:#15803d;">   &#8594; podaje si&#281; j&#261; na wej&#347;cia danych D0..D7 (Shannon)!</text>

<!-- Bottom note -->
<rect x="745" y="500" width="295" height="125" rx="6" fill="#f1f5f9" stroke="#cbd5e1" stroke-width="1.2"/>
<text x="755" y="520" style="font-size:11px; font-weight:bold; fill:#1e293b;">Zastosowane elementy (Hardware):</text>
<text x="755" y="540" style="font-size:10px; fill:#334155;">&#8226; <tspan font-weight="bold">1x scalak 74153</tspan> (Dual MUX 4:1) &#8212; zawiera oba</text>
<text x="765" y="555" style="font-size:10px; fill:#334155;">komutatory w jednej obudowie 16-DIP!</text>
<text x="755" y="575" style="font-size:10px; fill:#334155;">&#8226; <tspan font-weight="bold">1x inwerter NOT</tspan> (7404) &#8212; do zanegowania A2 dla ~E1</text>
<text x="755" y="595" style="font-size:10px; fill:#334155;">&#8226; <tspan font-weight="bold">1x bramka OR</tspan> (7432) &#8212; do zsumowania Y0 + Y1</text>
<text x="765" y="612" style="font-size:9.5px; fill:#166534;">(lub 1x NOR + 1x NOT z zestawu laboratoryjnego)</text>

</svg>'''
    return svg

with open('lab11/schematy/mux4_to_mux8_polaczenie.svg', 'w', encoding='utf-8') as f:
    f.write(build_mux4_to_mux8_svg())

print("Wrote lab11/schematy/mux4_to_mux8_polaczenie.svg")

res = subprocess.run(['rsvg-convert', '-o', 'test_mux4_to_mux8.png', 'lab11/schematy/mux4_to_mux8_polaczenie.svg'], capture_output=True, text=True)
if res.returncode == 0:
    print("OK: lab11/schematy/mux4_to_mux8_polaczenie.svg -> test_mux4_to_mux8.png")
else:
    print(f"Error: {res.stderr}")
