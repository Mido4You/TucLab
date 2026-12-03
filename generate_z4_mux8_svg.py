import subprocess

def build_z4_mux8_svg():
    w = 1060
    h = 700
    
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="{h}" style="background:#ffffff; font-family: 'Segoe UI', -apple-system, Arial, sans-serif;">
<defs>
  <style>
    .title {{ font-size: 17px; font-weight: bold; fill: #1d3557; }}
    .subtitle {{ font-size: 12px; fill: #457b9d; }}
    .box-title {{ font-size: 13px; font-weight: bold; }}
    .pin-name {{ font-size: 11px; font-weight: 600; fill: #2b2d42; }}
    .pin-tag {{ font-size: 10px; font-weight: bold; fill: #4a5568; }}
    .wire {{ stroke: #2b2d42; stroke-width: 2; fill: none; stroke-linecap: round; stroke-linejoin: round; }}
    .wire-thin {{ stroke: #4a5568; stroke-width: 1.5; fill: none; }}
    .wire-z4 {{ stroke: #9b5de5; stroke-width: 2; fill: none; stroke-linecap: round; stroke-linejoin: round; }}
    .rail-vcc {{ stroke: #e63946; stroke-width: 2.5; fill: none; }}
    .rail-gnd {{ stroke: #1d3557; stroke-width: 2.5; fill: none; }}
    .rail-x1 {{ stroke: #3a86ff; stroke-width: 2; fill: none; }}
    .rail-x1n {{ stroke: #8338ec; stroke-width: 2; fill: none; }}
    .rail-addr {{ stroke: #028090; stroke-width: 2; fill: none; }}
    .rail-data {{ stroke: #2a9d8f; stroke-width: 2; fill: none; }}
    .rail-datan {{ stroke: #e76f51; stroke-width: 2; fill: none; }}
    .bus {{ stroke: #8d99ae; stroke-width: 1.5; stroke-dasharray: 4,4; fill: none; }}
    .dot {{ fill: #2b2d42; }}
    .dot-vcc {{ fill: #e63946; }}
    .dot-gnd {{ fill: #1d3557; }}
    .dot-z4 {{ fill: #9b5de5; }}
    .out-label {{ font-size: 15px; font-weight: bold; fill: #9b5de5; }}
    .tag {{ font-size: 11px; font-weight: bold; fill: white; }}
  </style>
</defs>

<!-- Header -->
<text x="25" y="32" class="title">Zadanie 2 (Nowy podpunkt): Realizacja funkcji Z4 = &#931;m(2, 6, 7, 13) na dwóch MUX 4:1 (74153)</text>
<text x="25" y="52" class="subtitle">Kaskadowe z&#322;o&#380;enie komutatora 8:1 z dw&#243;ch MUX 4:1 | Adresy: S2=x1, S1=x2, S0=x3 | Dekompozycja Shannona wzgl&#281;dem x4</text>

<!-- Vertical Rails -->
<!-- x1 at x=50 -->
<!-- ~x1 at x=85 -->
<!-- x2 at x=125 -->
<!-- x3 at x=165 -->
<!-- x4 at x=205 -->
<!-- ~x4 at x=245 -->
<!-- VCC at x=285 -->
<!-- GND at x=325 -->

<line x1="50" y1="85" x2="50" y2="640" class="rail-x1"/>
<rect x="35" y="70" width="30" height="18" rx="3" fill="#3a86ff"/>
<text x="50" y="83" class="tag" text-anchor="middle">x1</text>

<line x1="85" y1="85" x2="85" y2="640" class="rail-x1n"/>
<rect x="68" y="70" width="34" height="18" rx="3" fill="#8338ec"/>
<text x="85" y="83" class="tag" text-anchor="middle">&#126;x1</text>

<line x1="125" y1="85" x2="125" y2="640" class="rail-addr"/>
<rect x="110" y="70" width="30" height="18" rx="3" fill="#028090"/>
<text x="125" y="83" class="tag" text-anchor="middle">x2</text>

<line x1="165" y1="85" x2="165" y2="640" class="rail-addr"/>
<rect x="150" y="70" width="30" height="18" rx="3" fill="#028090"/>
<text x="165" y="83" class="tag" text-anchor="middle">x3</text>

<line x1="205" y1="85" x2="205" y2="640" class="rail-data"/>
<rect x="190" y="70" width="30" height="18" rx="3" fill="#2a9d8f"/>
<text x="205" y="83" class="tag" text-anchor="middle">x4</text>

<line x1="245" y1="85" x2="245" y2="640" class="rail-datan"/>
<rect x="228" y="70" width="34" height="18" rx="3" fill="#e76f51"/>
<text x="245" y="83" class="tag" text-anchor="middle">&#126;x4</text>

<line x1="285" y1="85" x2="285" y2="640" class="rail-vcc"/>
<rect x="265" y="70" width="40" height="18" rx="3" fill="#e63946"/>
<text x="285" y="83" class="tag" text-anchor="middle">1 (Vcc)</text>

<line x1="325" y1="85" x2="325" y2="640" class="rail-gnd"/>
<rect x="305" y="70" width="40" height="18" rx="3" fill="#1d3557"/>
<text x="325" y="83" class="tag" text-anchor="middle">0 (GND)</text>


<!-- MUX 0 Box (x1=0, addresses 0..3) -->
<!-- x=400, y=105, w=170, h=245 -->
<rect x="400" y="105" width="170" height="245" rx="8" fill="#f8fafc" stroke="#1d3557" stroke-width="2"/>
<text x="485" y="130" text-anchor="middle" style="font-size:14px; font-weight:bold; fill:#1d3557;">MUX 0 (4:1)</text>
<text x="485" y="146" text-anchor="middle" style="font-size:10px; fill:#64748b;">(Sekcja A scalaka 74153, x1=0)</text>

<!-- Pins for MUX 0 -->
<text x="410" y="174" class="pin-name">D0</text>
<text x="410" y="200" class="pin-name">D1</text>
<text x="410" y="226" class="pin-name">D2</text>
<text x="410" y="252" class="pin-name">D3</text>
<text x="410" y="282" class="pin-name" style="fill:#028090;">S1 (A1)</text>
<text x="410" y="306" class="pin-name" style="fill:#028090;">S0 (A0)</text>

<circle cx="400" cy="330" r="4" fill="none" stroke="#2b2d42" stroke-width="1.8"/>
<text x="415" y="334" class="pin-name" style="fill:#3a86ff;">&#126;E (strob)</text>

<text x="555" y="224" class="pin-name" text-anchor="end">Y0</text>


<!-- MUX 1 Box (x1=1, addresses 4..7) -->
<!-- x=400, y=385, w=170, h=245 -->
<rect x="400" y="385" width="170" height="245" rx="8" fill="#f8fafc" stroke="#1d3557" stroke-width="2"/>
<text x="485" y="410" text-anchor="middle" style="font-size:14px; font-weight:bold; fill:#1d3557;">MUX 1 (4:1)</text>
<text x="485" y="426" text-anchor="middle" style="font-size:10px; fill:#64748b;">(Sekcja B scalaka 74153, x1=1)</text>

<!-- Pins for MUX 1 -->
<text x="410" y="454" class="pin-name">D0</text>
<text x="410" y="480" class="pin-name">D1</text>
<text x="410" y="506" class="pin-name">D2</text>
<text x="410" y="532" class="pin-name">D3</text>
<text x="410" y="562" class="pin-name" style="fill:#028090;">S1 (A1)</text>
<text x="410" y="586" class="pin-name" style="fill:#028090;">S0 (A0)</text>

<circle cx="400" cy="610" r="4" fill="none" stroke="#2b2d42" stroke-width="1.8"/>
<text x="415" y="614" class="pin-name" style="fill:#8338ec;">&#126;E (strob)</text>

<text x="555" y="504" class="pin-name" text-anchor="end">Y1</text>


<!-- CONNECTIONS TO MUX 0 -->
<!-- D0 = 0 (GND at x=325, y=170) -->
<line x1="325" y1="170" x2="400" y2="170" class="wire"/>
<circle cx="325" cy="170" r="3" class="dot-gnd"/>

<!-- D1 = ~x4 (coral at x=245, y=196) -->
<line x1="245" y1="196" x2="400" y2="196" class="wire"/>
<circle cx="245" cy="196" r="3" style="fill:#e76f51;"/>

<!-- D2 = 0 (GND at x=325, y=222) -->
<line x1="325" y1="222" x2="400" y2="222" class="wire"/>
<circle cx="325" cy="222" r="3" class="dot-gnd"/>

<!-- D3 = 1 (VCC at x=285, y=248) -->
<line x1="285" y1="248" x2="400" y2="248" class="wire"/>
<circle cx="285" cy="248" r="3" class="dot-vcc"/>

<!-- S1 = x2 (teal at x=125, y=278) -->
<line x1="125" y1="278" x2="400" y2="278" class="wire"/>
<circle cx="125" cy="278" r="3" style="fill:#028090;"/>

<!-- S0 = x3 (teal at x=165, y=302) -->
<line x1="165" y1="302" x2="400" y2="302" class="wire"/>
<circle cx="165" cy="302" r="3" style="fill:#028090;"/>

<!-- ~E0 = x1 (blue at x=50, y=330) -->
<line x1="50" y1="330" x2="396" y2="330" class="wire"/>
<circle cx="50" cy="330" r="3" style="fill:#3a86ff;"/>


<!-- CONNECTIONS TO MUX 1 -->
<!-- D0 = 0 (GND at x=325, y=450) -->
<line x1="325" y1="450" x2="400" y2="450" class="wire"/>
<circle cx="325" cy="450" r="3" class="dot-gnd"/>

<!-- D1 = 0 (GND at x=325, y=476) -->
<line x1="325" y1="476" x2="400" y2="476" class="wire"/>
<circle cx="325" cy="476" r="3" class="dot-gnd"/>

<!-- D2 = x4 (teal at x=205, y=502) -->
<line x1="205" y1="502" x2="400" y2="502" class="wire"/>
<circle cx="205" cy="502" r="3" style="fill:#2a9d8f;"/>

<!-- D3 = 0 (GND at x=325, y=528) -->
<line x1="325" y1="528" x2="400" y2="528" class="wire"/>
<circle cx="325" cy="528" r="3" class="dot-gnd"/>

<!-- S1 = x2 (teal at x=125, y=558) -->
<line x1="125" y1="558" x2="400" y2="558" class="wire"/>
<circle cx="125" cy="558" r="3" style="fill:#028090;"/>

<!-- S0 = x3 (teal at x=165, y=582) -->
<line x1="165" y1="582" x2="400" y2="582" class="wire"/>
<circle cx="165" cy="582" r="3" style="fill:#028090;"/>

<!-- ~E1 = ~x1 (purple at x=85, y=610) -->
<line x1="85" y1="610" x2="396" y2="610" class="wire"/>
<circle cx="85" cy="610" r="3" style="fill:#8338ec;"/>


<!-- OUTPUT COMBINER (OR GATE) -->
<!-- Y0 from (570, 220) to (630, 220) -> (630, 350) -> OR pin 1 (660, 350) -->
<polyline points="570,220 630,220 630,350 660,350" class="wire-z4"/>
<text x="585" y="213" style="font-size:11px; fill:#9b5de5; font-weight:bold;">Y0</text>

<!-- Y1 from (570, 500) to (630, 500) -> (630, 380) -> OR pin 2 (660, 380) -->
<polyline points="570,500 630,500 630,380 660,380" class="wire-z4"/>
<text x="585" y="493" style="font-size:11px; fill:#9b5de5; font-weight:bold;">Y1</text>

<!-- OR gate symbol at (660, 340) -->
<path d="M 660,340 Q 675,365 660,390 Q 695,390 715,365 Q 695,340 660,340 Z" fill="#f5f3ff" stroke="#9b5de5" stroke-width="2.2"/>
<text x="682" y="369" text-anchor="middle" style="font-size:11px; font-weight:bold; fill:#9b5de5;">OR</text>

<!-- Output wire to Z4 -->
<line x1="715" y1="365" x2="775" y2="365" class="wire-z4" style="stroke-width:2.5;"/>
<circle cx="775" cy="365" r="4" class="dot-z4"/>
<text x="785" y="370" class="out-label">Z4</text>

<!-- Equivalent gate box -->
<rect x="625" y="435" width="165" height="75" rx="6" fill="#fefce8" stroke="#fef08a" stroke-width="1.5"/>
<text x="635" y="453" style="font-size:10px; font-weight:bold; fill:#854d0e;">Realizacja sumatora Y0+Y1:</text>
<text x="635" y="469" style="font-size:9.5px; fill:#713f12;">&#8226; 1x NOR + 1x NOT (z zestawu)</text>
<text x="635" y="484" style="font-size:9.5px; fill:#713f12;">&#8226; lub 3x bramka NAND-2 (7400)</text>
<text x="635" y="499" style="font-size:9.5px; fill:#15803d; font-weight:600;">Z4 = ~( ~Y0 &#183; ~Y1 ) = Y0 + Y1</text>


<!-- RIGHT SIDE PANEL: Shannon Decomposition and Truth Table -->
<rect x="805" y="105" width="235" height="525" rx="8" fill="#f1f5f9" stroke="#cbd5e1" stroke-width="1.5"/>
<text x="820" y="130" class="box-title" style="fill:#1d3557;">Tabela pobudze&#324; MUX 8:1</text>
<text x="820" y="147" style="font-size:10px; fill:#64748b;">Adresy: S2=x1, S1=x2, S0=x3 | Dane: D(x4)</text>

<!-- Table -->
<g style="font-size:10px;">
  <!-- Header -->
  <rect x="815" y="160" width="215" height="22" fill="#e2e8f0"/>
  <text x="825" y="175" style="font-weight:bold; fill:#1e293b;">i</text>
  <text x="840" y="175" style="font-weight:bold; fill:#1e293b;">x1 x2 x3</text>
  <text x="895" y="175" style="font-weight:bold; fill:#1e293b;">mintermy</text>
  <text x="955" y="175" style="font-weight:bold; fill:#1e293b;">Di(x4)</text>
  <text x="995" y="175" style="font-weight:bold; fill:#1e293b;">MUX</text>

  <!-- Row 0 -->
  <text x="825" y="197" fill="#334155;">0</text><text x="845" y="197" fill="#334155;">0 0 0</text><text x="895" y="197" fill="#64748b;">m0, m1</text><text x="960" y="197" font-weight="bold" fill="#1d3557;">0</text><text x="995" y="197" fill="#64748b;">MUX0</text>
  <!-- Row 1 -->
  <rect x="815" y="205" width="215" height="18" fill="#fee2e2" opacity="0.6"/>
  <text x="825" y="218" fill="#334155;">1</text><text x="845" y="218" fill="#334155;">0 0 1</text><text x="895" y="218" font-weight="bold" fill="#e11d48;">m2(1), m3</text><text x="958" y="218" font-weight="bold" fill="#e11d48;">&#126;x4</text><text x="995" y="218" fill="#64748b;">MUX0</text>
  <!-- Row 2 -->
  <text x="825" y="239" fill="#334155;">2</text><text x="845" y="239" fill="#334155;">0 1 0</text><text x="895" y="239" fill="#64748b;">m4, m5</text><text x="960" y="239" font-weight="bold" fill="#1d3557;">0</text><text x="995" y="239" fill="#64748b;">MUX0</text>
  <!-- Row 3 -->
  <rect x="815" y="247" width="215" height="18" fill="#dcfce7" opacity="0.6"/>
  <text x="825" y="260" fill="#334155;">3</text><text x="845" y="260" fill="#334155;">0 1 1</text><text x="895" y="260" font-weight="bold" fill="#16a34a;">m6(1), m7(1)</text><text x="960" y="260" font-weight="bold" fill="#16a34a;">1</text><text x="995" y="260" fill="#64748b;">MUX0</text>

  <!-- Divider -->
  <line x1="815" y1="272" x2="1030" y2="272" stroke="#cbd5e1" stroke-width="1.5" stroke-dasharray="3,3"/>

  <!-- Row 4 -->
  <text x="825" y="290" fill="#334155;">4</text><text x="845" y="290" fill="#334155;">1 0 0</text><text x="895" y="290" fill="#64748b;">m8, m9</text><text x="960" y="290" font-weight="bold" fill="#1d3557;">0</text><text x="995" y="290" fill="#64748b;">MUX1</text>
  <!-- Row 5 -->
  <text x="825" y="311" fill="#334155;">5</text><text x="845" y="311" fill="#334155;">1 0 1</text><text x="895" y="311" fill="#64748b;">m10, m11</text><text x="960" y="311" font-weight="bold" fill="#1d3557;">0</text><text x="995" y="311" fill="#64748b;">MUX1</text>
  <!-- Row 6 -->
  <rect x="815" y="319" width="215" height="18" fill="#ccfbf1" opacity="0.6"/>
  <text x="825" y="332" fill="#334155;">6</text><text x="845" y="332" fill="#334155;">1 1 0</text><text x="895" y="332" font-weight="bold" fill="#0d9488;">m12, m13(1)</text><text x="960" y="332" font-weight="bold" fill="#0d9488;">x4</text><text x="995" y="332" fill="#64748b;">MUX1</text>
  <!-- Row 7 -->
  <text x="825" y="353" fill="#334155;">7</text><text x="845" y="353" fill="#334155;">1 1 1</text><text x="895" y="353" fill="#64748b;">m14, m15</text><text x="960" y="353" font-weight="bold" fill="#1d3557;">0</text><text x="995" y="353" fill="#64748b;">MUX1</text>
</g>

<!-- Explanatory text box -->
<line x1="815" y1="370" x2="1030" y2="370" stroke="#cbd5e1" stroke-width="1"/>
<text x="820" y="390" style="font-size:11px; font-weight:bold; fill:#1e293b;">Zasada dzia&#322;ania uk&#322;adu:</text>
<text x="820" y="410" style="font-size:9.5px; fill:#475569;">1. <tspan font-weight="bold">Scalak 74153</tspan> zawiera dok&#322;adnie dwa</text>
<text x="832" y="423" style="font-size:9.5px; fill:#475569;">komutatory 4:1 w jednej obudowie.</text>

<text x="820" y="443" style="font-size:9.5px; fill:#475569;">2. Wej&#347;cie <tspan font-weight="bold">x1</tspan> decyduje o wyborze kostki:</text>
<text x="832" y="456" style="font-size:9.5px; fill:#475569;">&#8226; gdy x1=0: ~E0=0 (MUX0 aktywny),</text>
<text x="832" y="469" style="font-size:9.5px; fill:#475569;">  ~E1=1 (MUX1 wy&#322;&#261;czony, Y1=0).</text>
<text x="832" y="482" style="font-size:9.5px; fill:#475569;">&#8226; gdy x1=1: ~E0=1 (Y0=0),</text>
<text x="832" y="495" style="font-size:9.5px; fill:#475569;">  ~E1=0 (MUX1 aktywny).</text>

<text x="820" y="515" style="font-size:9.5px; fill:#475569;">3. Linie adresowe <tspan font-weight="bold">x2, x3</tspan> s&#261; wsp&#243;lne</text>
<text x="832" y="528" style="font-size:9.5px; fill:#475569;">i pod&#322;&#261;czone r&#243;wnolegle do obu MUX.</text>

<text x="820" y="548" style="font-size:9.5px; fill:#475569;">4. Sygna&#322;y <tspan font-weight="bold">x4</tspan> oraz <tspan font-weight="bold">&#126;x4</tspan> podawane s&#261;</text>
<text x="832" y="561" style="font-size:9.5px; fill:#475569;">bezpo&#347;rednio z zadajnika wej&#347;ciowego.</text>

<text x="820" y="585" style="font-size:10px; font-weight:bold; fill:#15803d;">Bilans sprz&#281;towy:</text>
<text x="820" y="600" style="font-size:9.5px; fill:#166534;">&#8226; 1x scalak 74153 (podw&#243;jny MUX 4:1)</text>
<text x="820" y="615" style="font-size:9.5px; fill:#166534;">&#8226; 1x bramka OR (lub 1x NOR + 1x NOT)</text>

</svg>'''
    return svg

with open('lab11/schematy/zad2_z4_mux8.svg', 'w', encoding='utf-8') as f:
    f.write(build_z4_mux8_svg())

print("Wrote lab11/schematy/zad2_z4_mux8.svg")

res = subprocess.run(['rsvg-convert', '-o', 'test_z4_mux8.png', 'lab11/schematy/zad2_z4_mux8.svg'], capture_output=True, text=True)
if res.returncode == 0:
    print("OK: lab11/schematy/zad2_z4_mux8.svg -> test_z4_mux8.png")
else:
    print(f"Error: {res.stderr}")
