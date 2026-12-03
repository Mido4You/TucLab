"""Eksport do jednego pliku interaktywnego HTML: żywa symulacja LED, tryb 'kabel po kablu' i testbench."""

from __future__ import annotations

import json
from html import escape
from typing import Dict, List

from ..core.board import Board
from ..core.schema import CircuitSpec, LogicVal, WireSegment
from .board_renderer import render_board_svg
from .svg_theme import describe_wire_color


def _build_runtime_payload(circuit: CircuitSpec, board: Board, wires: List[WireSegment]) -> Dict[str, object]:
    # Przygotuj zwięzły graf komponentów i sieci dla symulatora JS
    comps_payload = []
    for comp in board.components.values():
        in_pins = [p.full_id(comp.id) for p in comp.pins.values() if p.direction == "in"]
        comps_payload.append(
            {
                "id": comp.id,
                "kind": comp.kind,
                "slot": comp.slot,
                "inputs": in_pins,
                "defaults": {p.full_id(comp.id): p.default_val for p in comp.pins.values()},
                "constants": {
                    p.full_id(comp.id): p.constant_val
                    for p in comp.pins.values()
                    if p.constant_val is not None
                },
            }
        )

    drivers_of_sink: Dict[str, str] = {}
    for net in circuit.nets:
        drv_c, drv_p = board.resolve_endpoint(net.driver)
        drv_fid = drv_p.full_id(drv_c.id)
        for sref in net.sinks:
            s_c, s_p = board.resolve_endpoint(sref)
            drivers_of_sink[s_p.full_id(s_c.id)] = drv_fid

    init_state_resolved: Dict[str, int] = {}
    for ref, val in circuit.initial_state.items():
        c, p = board.resolve_endpoint(ref)
        init_state_resolved[p.full_id(c.id)] = int(val)

    outputs_resolved: Dict[str, str] = {}
    for name, ref in circuit.outputs.items():
        c, p = board.resolve_endpoint(ref)
        outputs_resolved[name] = p.full_id(c.id)

    wires_payload = [
        {
            "index": w.index,
            "net": w.net_name,
            "color": w.color,
            "colorName": describe_wire_color(w.color),
            "stage": w.stage,
            "fromPin": w.from_pin,
            "toPin": w.to_pin,
            "humanFrom": w.human_from,
            "humanTo": w.human_to,
        }
        for w in wires
    ]

    switches_map = {}
    for k, v in circuit.inputs.items():
        c = board.resolve_component(v)
        switches_map[k] = c.id

    init_sw: Dict[str, int] = {}
    for k, v in circuit.initial_switches.items():
        if k in switches_map:
            sw = switches_map[k]
        else:
            try:
                sw = board.resolve_component(k).id
            except Exception:
                sw = k
        if sw not in init_sw:
            init_sw[sw] = int(v)

    return {
        "title": circuit.title,
        "components": comps_payload,
        "netDrivers": drivers_of_sink,
        "inputsMap": switches_map,
        "outputsMap": outputs_resolved,
        "initialSwitches": init_sw,
        "initialState": init_state_resolved,
        "testSequence": circuit.test_sequence,
        "wires": wires_payload,
    }


def export_interactive_html(
    circuit: CircuitSpec,
    board: Board,
    wires: List[WireSegment],
    pin_values: Dict[str, LogicVal],
) -> str:
    """Generuje samowystarczalny interaktywny plik HTML do ćwiczeń laboratoryjnych."""
    svg_markup = render_board_svg(board, wires, pin_values)
    payload_json = json.dumps(_build_runtime_payload(circuit, board, wires), ensure_ascii=False)

    return f"""<!DOCTYPE html>
<html lang="pl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{escape(circuit.title)} — TUC Panel Studio</title>
<style>
  :root {{
    --bg: #0f172a;
    --panel: #1e293b;
    --border: #334155;
    --text: #e2e8f0;
    --muted: #94a3b8;
    --accent: #38bdf8;
  }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0;
    background: var(--bg);
    color: var(--text);
    font-family: "Segoe UI", -apple-system, Arial, sans-serif;
    line-height: 1.45;
  }}
  header {{
    padding: 16px 24px;
    background: #151b2b;
    border-bottom: 1px solid var(--border);
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
  }}
  header h1 {{ margin: 0; font-size: 1.25rem; color: #f8fafc; }}
  header .sub {{ color: var(--muted); font-size: 0.9rem; }}
  .wrap {{ max-width: 1400px; margin: 18px auto; padding: 0 18px; }}
  .toolbar {{
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 14px 16px;
    margin-bottom: 16px;
    display: flex;
    flex-wrap: wrap;
    gap: 12px;
    align-items: center;
    justify-content: space-between;
  }}
  .btn-group {{ display: flex; flex-wrap: wrap; gap: 8px; align-items: center; }}
  button {{
    background: #334155;
    color: #f8fafc;
    border: 1px solid #475569;
    border-radius: 6px;
    padding: 7px 13px;
    font-size: 0.88rem;
    font-weight: 600;
    cursor: pointer;
  }}
  button:hover {{ background: #475569; }}
  button.primary {{ background: #0284c7; border-color: #38bdf8; }}
  button.primary:hover {{ background: #0369a1; }}
  .board-frame {{
    background: #151016;
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 10px;
    overflow-x: auto;
    text-align: center;
  }}
  .board-frame svg {{ max-width: 100%; height: auto; }}
  .tuc-wire {{ transition: opacity 0.16s ease, filter 0.16s ease; cursor: pointer; }}
  .tuc-wire.dimmed {{ opacity: 0.11; }}
  .tuc-wire.highlighted {{ opacity: 1; filter: drop-shadow(0 0 5px #facc15); }}
  .grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(340px, 1fr));
    gap: 16px;
    margin-top: 16px;
  }}
  .card {{
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 16px;
  }}
  .card h2 {{ margin: 0 0 10px 0; font-size: 1.05rem; color: #38bdf8; }}
  .step-box {{
    background: #0f172a;
    border: 1px solid #334155;
    border-radius: 8px;
    padding: 12px;
    min-height: 74px;
    margin-top: 10px;
  }}
  .probe-row {{
    display: flex;
    gap: 10px;
    flex-wrap: wrap;
    margin-top: 8px;
  }}
  .probe-badge {{
    padding: 6px 12px;
    border-radius: 6px;
    font-weight: 700;
    font-size: 0.9rem;
    border: 1px solid #475569;
    background: #0f172a;
  }}
  .probe-1 {{ border-color: #ef4444; color: #fca5a5; }}
  .probe-0 {{ border-color: #22c55e; color: #86efac; }}
  .wire-list {{ max-height: 280px; overflow-y: auto; padding-left: 0; list-style: none; margin: 0; }}
  .wire-item {{
    padding: 7px 10px;
    border-bottom: 1px solid #293548;
    font-size: 0.85rem;
    cursor: pointer;
    display: flex;
    gap: 8px;
    align-items: baseline;
  }}
  .wire-item:hover, .wire-item.active {{ background: #0f172a; }}
  .swatch {{ display: inline-block; width: 11px; height: 11px; border-radius: 50%; flex-shrink: 0; border: 1px solid #000; }}
  table {{ width: 100%; border-collapse: collapse; font-size: 0.84rem; margin-top: 8px; }}
  th, td {{ border: 1px solid #334155; padding: 5px 8px; text-align: center; }}
  th {{ background: #0f172a; }}
  .ok {{ color: #4ade80; font-weight: 700; }}
  .fail {{ color: #f87171; font-weight: 700; }}
</style>
</head>
<body>
<header>
  <div>
    <h1>{escape(circuit.title)}</h1>
    <div class="sub">Klikaj zielone przyciski <strong>Z</strong> na Panelu 35, aby symulować układ na żywo, albo użyj trybu podłączania kabel po kablu.</div>
  </div>
  <div class="btn-group">
    <button id="btnReset" class="primary">Resetuj stan początkowy</button>
    <button id="btnRunTest">Uruchom test automatyczny</button>
  </div>
</header>

<div class="wrap">
  <div class="toolbar">
    <div class="btn-group">
      <strong>Tryb podłączania:</strong>
      <button id="btnAll">Pokaż wszystkie ({len(wires)})</button>
      <button id="btnPrev">← Poprzedni</button>
      <button id="btnNext">Następny →</button>
      <span id="stepCounter" style="color: var(--muted); font-size: 0.9rem;">Wszystkie kable</span>
    </div>
    <div class="probe-row" id="liveProbes"></div>
  </div>

  <div class="board-frame" id="boardFrame">
    {svg_markup}
  </div>

  <div class="step-box" id="activeWireInfo">
    <strong>Podgląd całego układu:</strong> Najedź na dowolny przewód lub kliknij przycisk „Następny →”, aby podświetlić pojedyncze połączenie krok po kroku.
  </div>

  <div class="grid">
    <div class="card">
      <h2>Lista połączeń ({len(wires)} przewodów)</h2>
      <ul class="wire-list" id="wireList"></ul>
    </div>
    <div class="card">
      <h2>Weryfikacja sekwencji testowej</h2>
      <div id="testResultBox">Kliknij <em>„Uruchom test automatyczny”</em>, aby sprawdzić pełny cykl pracy układu.</div>
    </div>
  </div>
</div>

<script>
const MODEL = {payload_json};

// Prosty symulator 3-stanowy identyczny z core/simulator.py
class JSLogicSim {{
  constructor(model) {{
    this.m = model;
    this.sw = {{}};
    this.dff = {{}};
    this.prevClk = {{}};
    this.gateMem = {{}};
    this.pins = {{}};
    this.reset();
  }}

  reset() {{
    this.sw = {{}};
    for (const c of this.m.components) {{
      if (c.kind === "SWITCH") this.sw[c.id] = 0;
    }}
    Object.entries(this.m.initialSwitches || {{}}).forEach(([k, v]) => {{ this.sw[k] = v ? 1 : 0; }});
    this.dff = {{}};
    this.jkMaster = {{}};
    this.prevClk = {{}};
    this.gateMem = {{}};
    const clamped = new Set();
    for (const c of this.m.components) {{
      if (c.kind === "DFF") {{
        this.dff[c.id] = [0, 1];
        this.prevClk[c.id] = 0;
      }} else if (c.kind === "JKMS") {{
        this.dff[c.id] = [0, 1];
        this.jkMaster[c.id] = 0;
        this.prevClk[c.id] = 0;
      }} else if (c.kind === "MUX16") {{
        this.gateMem[c.id + ".Y_bar"] = "X";
      }} else if (c.kind === "ADDER4") {{
        ["S0", "S1", "S2", "S3", "C4"].forEach(pn => {{ this.gateMem[c.id + "." + pn] = "X"; }});
      }} else if (c.kind === "COMP4") {{
        ["O_GT", "O_EQ", "O_LT"].forEach(pn => {{ this.gateMem[c.id + "." + pn] = "X"; }});
      }} else if (!["PWR", "SWITCH", "CLOCK"].includes(c.kind)) {{
        this.gateMem[c.id + ".Y"] = "X";
      }}
    }}
    for (const [pinId, val] of Object.entries(this.m.initialState || {{}})) {{
      const dot = pinId.lastIndexOf(".");
      const cid = pinId.slice(0, dot), pname = pinId.slice(dot + 1);
      const comp = this.m.components.find(c => c.id === cid);
      if (comp && (comp.kind === "DFF" || comp.kind === "JKMS")) {{
        const cur = this.dff[cid] || [0, 1];
        if (pname === "Q") {{
          cur[0] = val; cur[1] = val ? 0 : 1;
          if (comp.kind === "JKMS") this.jkMaster[cid] = val;
        }}
        else if (pname === "Q_bar") cur[1] = val;
        this.dff[cid] = cur;
      }} else {{
        this.gateMem[pinId] = val;
        clamped.add(pinId);
      }}
    }}
    if (clamped.size > 0) this.relax(clamped);
    this.step({{}});
  }}

  evalNot(v) {{ return v === 0 ? 1 : (v === 1 ? 0 : "X"); }}
  evalAnd(arr) {{
    if (arr.some(v => v === 0)) return 0;
    if (arr.some(v => v === "X")) return "X";
    return 1;
  }}
  evalOr(arr) {{
    if (arr.some(v => v === 1)) return 1;
    if (arr.some(v => v === "X")) return "X";
    return 0;
  }}
  evalGate(kind, ins) {{
    if (kind === "NOT") return this.evalNot(ins[0]);
    if (kind.startsWith("NAND")) return this.evalNot(this.evalAnd(ins));
    if (kind.startsWith("AND")) return this.evalAnd(ins);
    if (kind.startsWith("NOR")) return this.evalNot(this.evalOr(ins));
    if (kind.startsWith("OR")) return this.evalOr(ins);
    if (kind.startsWith("XOR")) return (ins[0] === "X" || ins[1] === "X") ? "X" : (ins[0] ^ ins[1]);
    return "X";
  }}
  evalJKMaster(j, k, sq) {{
    if (j === 0 && k === 0) return sq;
    if (j === 1 && k === 0) return 1;
    if (j === 0 && k === 1) return 0;
    if (j === 1 && k === 1) return this.evalNot(sq);
    return "X";
  }}
  evalMux16(p, cid) {{
    const e = p[cid + ".E_bar"];
    if (e === 1) return 1;
    if (e === "X") return "X";
    const a = p[cid + ".A"], b = p[cid + ".B"], c = p[cid + ".C"], d = p[cid + ".D"];
    if ([a, b, c, d].some(v => v === "X")) return "X";
    const idx = a + 2 * b + 4 * c + 8 * d;
    return this.evalNot(p[cid + ".I" + idx] ?? "X");
  }}
  evalAdder4(p, cid) {{
    let carry = p[cid + ".C0"] ?? "X";
    const res = {{}};
    for (let i = 0; i < 4; i++) {{
      const a = p[cid + ".A" + i] ?? "X";
      const b = p[cid + ".B" + i] ?? "X";
      if (a === "X" || b === "X" || carry === "X") {{
        res["S" + i] = "X";
        const known = [a, b, carry].filter(v => v !== "X");
        const ones = known.reduce((acc, v) => acc + (v ? 1 : 0), 0);
        const zeros = known.filter(v => v === 0).length;
        carry = ones >= 2 ? 1 : (zeros >= 2 ? 0 : "X");
      }} else {{
        const tot = a + b + carry;
        res["S" + i] = tot & 1;
        carry = (tot >> 1) & 1;
      }}
    }}
    res["C4"] = carry;
    return res;
  }}
  evalComp4(p, cid) {{
    for (let i = 3; i >= 0; i--) {{
      const a = p[cid + ".A" + i] ?? "X";
      const b = p[cid + ".B" + i] ?? "X";
      if (a === "X" || b === "X") return {{ O_GT: "X", O_EQ: "X", O_LT: "X" }};
      if (a > b) return {{ O_GT: 1, O_EQ: 0, O_LT: 0 }};
      if (a < b) return {{ O_GT: 0, O_EQ: 0, O_LT: 1 }};
    }}
    const igt = p[cid + ".I_GT"] ?? "X";
    const ieq = p[cid + ".I_EQ"] ?? "X";
    const ilt = p[cid + ".I_LT"] ?? "X";
    if (igt === "X" || ieq === "X" || ilt === "X") return {{ O_GT: "X", O_EQ: "X", O_LT: "X" }};
    if (ieq === 1) return {{ O_GT: 0, O_EQ: 1, O_LT: 0 }};
    if (igt === 1 && ilt === 0) return {{ O_GT: 1, O_EQ: 0, O_LT: 0 }};
    if (igt === 0 && ilt === 1) return {{ O_GT: 0, O_EQ: 0, O_LT: 1 }};
    if (igt === 0 && ilt === 0) return {{ O_GT: 1, O_EQ: 0, O_LT: 1 }};
    return {{ O_GT: 0, O_EQ: 0, O_LT: 0 }};
  }}

  seedPins() {{
    const p = {{}};
    for (const c of this.m.components) {{
      if (c.kind === "PWR") {{
        Object.entries(c.constants).forEach(([k, v]) => p[k] = v);
      }} else if (c.kind === "SWITCH") {{
        const v = this.sw[c.id] ? 1 : 0;
        p[c.id + ".Z"] = v;
        p[c.id + ".Z_bar"] = 1 - v;
      }} else if (c.kind === "CLOCK") {{
        p[c.id + ".Y"] = 0;
      }} else if (c.kind === "DFF" || c.kind === "JKMS") {{
        const [q, qb] = this.dff[c.id] || [0, 1];
        p[c.id + ".Q"] = q; p[c.id + ".Q_bar"] = qb;
        Object.entries(c.defaults).forEach(([k, v]) => {{ if (!(k in p)) p[k] = v; }});
      }} else if (c.kind === "MUX16") {{
        p[c.id + ".Y_bar"] = this.gateMem[c.id + ".Y_bar"] ?? "X";
        Object.entries(c.defaults).forEach(([k, v]) => {{ if (!(k in p)) p[k] = v; }});
      }} else if (c.kind === "ADDER4") {{
        ["S0", "S1", "S2", "S3", "C4"].forEach(pn => {{ p[c.id + "." + pn] = this.gateMem[c.id + "." + pn] ?? "X"; }});
        Object.entries(c.defaults).forEach(([k, v]) => {{ if (!(k in p)) p[k] = v; }});
      }} else if (c.kind === "COMP4") {{
        ["O_GT", "O_EQ", "O_LT"].forEach(pn => {{ p[c.id + "." + pn] = this.gateMem[c.id + "." + pn] ?? "X"; }});
        Object.entries(c.defaults).forEach(([k, v]) => {{ if (!(k in p)) p[k] = v; }});
      }} else {{
        p[c.id + ".Y"] = this.gateMem[c.id + ".Y"] ?? "X";
        Object.entries(c.defaults).forEach(([k, v]) => {{ if (!(k in p)) p[k] = v; }});
      }}
    }}
    return p;
  }}

  relax(clampedSet) {{
    const p = this.seedPins();
    const edgeDone = new Set();
    const stepJKM = {{ ...this.jkMaster }};
    const startSlaveQ = {{}};
    Object.entries(this.dff).forEach(([cid, vals]) => {{ startSlaveQ[cid] = vals[0]; }});

    for (let it = 0; it < 200; it++) {{
      let changed = false;
      for (const [sink, drv] of Object.entries(this.m.netDrivers)) {{
        const dv = p[drv] ?? "X";
        if (p[sink] !== dv) {{ p[sink] = dv; changed = true; }}
      }}
      for (const c of this.m.components) {{
        if (["PWR", "SWITCH", "CLOCK"].includes(c.kind)) continue;
        if (c.kind === "DFF") {{
          if (clampedSet) continue;
          const s = p[c.id + ".S_bar"], r = p[c.id + ".R_bar"];
          const d = p[c.id + ".D"], clk = p[c.id + ".C"];
          let nq = p[c.id + ".Q"], nqb = p[c.id + ".Q_bar"];
          if (s === 0 && r === 0) {{ nq = 1; nqb = 1; }}
          else if (s === 0) {{ nq = 1; nqb = 0; }}
          else if (r === 0) {{ nq = 0; nqb = 1; }}
          else if (!edgeDone.has(c.id) && this.prevClk[c.id] === 0 && clk === 1) {{
            nq = d; nqb = this.evalNot(d); edgeDone.add(c.id);
          }}
          if (nq !== p[c.id + ".Q"] || nqb !== p[c.id + ".Q_bar"]) {{
            p[c.id + ".Q"] = nq; p[c.id + ".Q_bar"] = nqb; changed = true;
          }}
        }} else if (c.kind === "JKMS") {{
          if (clampedSet) continue;
          const s = p[c.id + ".S_bar"], r = p[c.id + ".R_bar"];
          const j = p[c.id + ".J"], k = p[c.id + ".K"], clk = p[c.id + ".C"];
          let nq = p[c.id + ".Q"], nqb = p[c.id + ".Q_bar"];
          if (s === 0 && r === 0) {{ nq = 1; nqb = 1; stepJKM[c.id] = 1; }}
          else if (s === 0) {{ nq = 1; nqb = 0; stepJKM[c.id] = 1; }}
          else if (r === 0) {{ nq = 0; nqb = 1; stepJKM[c.id] = 0; }}
          else if (!edgeDone.has(c.id) && this.prevClk[c.id] === 1 && clk === 0) {{
            const mv = this.jkMaster[c.id] ?? 0;
            nq = mv; nqb = this.evalNot(mv); stepJKM[c.id] = mv; edgeDone.add(c.id);
          }} else if (!edgeDone.has(c.id) && clk === 1) {{
            stepJKM[c.id] = this.evalJKMaster(j, k, startSlaveQ[c.id] ?? nq);
          }}
          if (nq !== p[c.id + ".Q"] || nqb !== p[c.id + ".Q_bar"]) {{
            p[c.id + ".Q"] = nq; p[c.id + ".Q_bar"] = nqb; changed = true;
          }}
        }} else if (c.kind === "MUX16") {{
          const outId = c.id + ".Y_bar";
          if (clampedSet && clampedSet.has(outId)) continue;
          const ny = this.evalMux16(p, c.id);
          if (p[outId] !== ny) {{
            p[outId] = ny;
            if (clampedSet) this.gateMem[outId] = ny;
            changed = true;
          }}
        }} else if (c.kind === "ADDER4") {{
          const outs = this.evalAdder4(p, c.id);
          for (const [pn, nv] of Object.entries(outs)) {{
            const outId = c.id + "." + pn;
            if (clampedSet && clampedSet.has(outId)) continue;
            if (p[outId] !== nv) {{
              p[outId] = nv;
              if (clampedSet) this.gateMem[outId] = nv;
              changed = true;
            }}
          }}
        }} else if (c.kind === "COMP4") {{
          const outs = this.evalComp4(p, c.id);
          for (const [pn, nv] of Object.entries(outs)) {{
            const outId = c.id + "." + pn;
            if (clampedSet && clampedSet.has(outId)) continue;
            if (p[outId] !== nv) {{
              p[outId] = nv;
              if (clampedSet) this.gateMem[outId] = nv;
              changed = true;
            }}
          }}
        }} else {{
          const outId = c.id + ".Y";
          if (clampedSet && clampedSet.has(outId)) continue;
          const ny = this.evalGate(c.kind, c.inputs.map(ip => p[ip] ?? "X"));
          if (p[outId] !== ny) {{
            p[outId] = ny;
            if (clampedSet) this.gateMem[outId] = ny;
            changed = true;
          }}
        }}
      }}
      if (!changed) break;
    }}
    p.__stepJKM = stepJKM;
    return p;
  }}

  resolveSwitchKey(k) {{
    let swk = (this.m.inputsMap && this.m.inputsMap[k]) || k;
    if (!(swk in this.sw)) {{
      const hit = this.m.components.find(c => c.kind === "SWITCH" && c.id.endsWith("." + swk));
      if (hit) swk = hit.id;
    }}
    return swk;
  }}

  step(updates) {{
    Object.entries(updates || {{}}).forEach(([k, v]) => {{
      const swk = this.resolveSwitchKey(k);
      this.sw[swk] = v ? 1 : 0;
    }});
    const p = this.relax(null);
    const stepJKM = p.__stepJKM || {{}};
    delete p.__stepJKM;
    for (const c of this.m.components) {{
      if (c.kind === "DFF" || c.kind === "JKMS") {{
        this.dff[c.id] = [p[c.id + ".Q"], p[c.id + ".Q_bar"]];
        if (c.kind === "JKMS") this.jkMaster[c.id] = stepJKM[c.id] ?? p[c.id + ".Q"];
        this.prevClk[c.id] = p[c.id + ".C"];
      }} else if (c.kind === "MUX16") {{
        this.gateMem[c.id + ".Y_bar"] = p[c.id + ".Y_bar"];
      }} else if (c.kind === "ADDER4") {{
        ["S0", "S1", "S2", "S3", "C4"].forEach(pn => {{ this.gateMem[c.id + "." + pn] = p[c.id + "." + pn]; }});
      }} else if (c.kind === "COMP4") {{
        ["O_GT", "O_EQ", "O_LT"].forEach(pn => {{ this.gateMem[c.id + "." + pn] = p[c.id + "." + pn]; }});
      }} else if (!["PWR", "SWITCH", "CLOCK"].includes(c.kind)) {{
        this.gateMem[c.id + ".Y"] = p[c.id + ".Y"];
      }}
    }}
    this.pins = p;
    return p;
  }}
}}

const sim = new JSLogicSim(MODEL);

function refreshDOM() {{
  document.querySelectorAll(".tuc-led").forEach(el => {{
    const pid = el.getAttribute("data-pin");
    const v = sim.pins[pid];
    if (v === 1) {{ el.setAttribute("fill", "#ef4444"); el.setAttribute("stroke", "#991b1b"); }}
    else if (v === 0) {{ el.setAttribute("fill", "#22c55e"); el.setAttribute("stroke", "#166534"); }}
    else {{ el.setAttribute("fill", "#94a3b8"); el.setAttribute("stroke", "#475569"); }}
    const glow = el.previousElementSibling;
    if (glow) {{
      if (v === 1) {{ glow.setAttribute("fill", "url(#ledRedGlow)"); glow.setAttribute("opacity", "0.85"); }}
      else if (v === 0) {{ glow.setAttribute("fill", "url(#ledGreenGlow)"); glow.setAttribute("opacity", "0.85"); }}
      else {{ glow.setAttribute("opacity", "0"); }}
    }}
  }});

  document.querySelectorAll(".tuc-switch").forEach(g => {{
    const sw = g.getAttribute("data-switch");
    const rect = g.querySelector("rect");
    const on = sim.sw[sw] === 1;
    rect.setAttribute("fill", on ? "#228b4e" : "#165c33");
    rect.setAttribute("stroke", on ? "#facc15" : "#0f3d21");
  }});

  const probes = document.getElementById("liveProbes");
  probes.innerHTML = "";
  Object.entries(MODEL.inputsMap || {{}}).forEach(([alias, sw]) => {{
    const v = sim.sw[sw] ?? 0;
    const shortSw = sw.replace(/^35\\./, "");
    probes.innerHTML += `<span class="probe-badge probe-${{v}}">${{alias}} (${{shortSw}}) = ${{v}}</span>`;
  }});
  Object.entries(MODEL.outputsMap || {{}}).forEach(([name, pinId]) => {{
    const v = sim.pins[pinId] ?? "X";
    probes.innerHTML += `<span class="probe-badge probe-${{v}}">WYJŚCIE ${{name}} = ${{v}}</span>`;
  }});
}}

document.querySelectorAll(".tuc-switch").forEach(g => {{
  g.addEventListener("click", () => {{
    const sw = g.getAttribute("data-switch");
    sim.step({{ [sw]: sim.sw[sw] ? 0 : 1 }});
    refreshDOM();
  }});
}});

document.getElementById("btnReset").addEventListener("click", () => {{ sim.reset(); refreshDOM(); }});

let activeWireIdx = 0; // 0 = pokaż wszystkie
function setActiveWire(idx) {{
  activeWireIdx = Math.max(0, Math.min(MODEL.wires.length, idx));
  document.querySelectorAll(".tuc-wire").forEach(el => {{
    const wi = Number(el.getAttribute("data-wire-idx"));
    el.classList.toggle("dimmed", activeWireIdx > 0 && wi !== activeWireIdx);
    el.classList.toggle("highlighted", activeWireIdx > 0 && wi === activeWireIdx);
  }});
  document.querySelectorAll(".wire-item").forEach(el => {{
    el.classList.toggle("active", Number(el.dataset.idx) === activeWireIdx);
  }});
  const info = document.getElementById("activeWireInfo");
  const counter = document.getElementById("stepCounter");
  if (activeWireIdx === 0) {{
    counter.textContent = `Wszystkie kable (${{MODEL.wires.length}})`;
    info.innerHTML = `<strong>Podgląd całego układu:</strong> Najedź na dowolny przewód lub kliknij „Następny →”, aby podświetlać po jednym kablu.`;
  }} else {{
    const w = MODEL.wires[activeWireIdx - 1];
    counter.textContent = `Kabel ${{w.index}} / ${{MODEL.wires.length}}`;
    info.innerHTML = `<strong>Kabel #${{w.index}} [${{w.colorName}}]</strong> (sieć <code>${{w.net}}</code>):<br>Od: <strong>${{w.humanFrom}}</strong> &nbsp;→&nbsp; Do: <strong>${{w.humanTo}}</strong>`;
  }}
}}

const wireList = document.getElementById("wireList");
MODEL.wires.forEach(w => {{
  const li = document.createElement("li");
  li.className = "wire-item";
  li.dataset.idx = w.index;
  li.innerHTML = `<span class="swatch" style="background:${{w.color}}"></span><div><strong>#${{w.index}} [${{w.net}}]</strong>: ${{w.humanFrom}} → ${{w.humanTo}}</div>`;
  li.addEventListener("click", () => setActiveWire(activeWireIdx === w.index ? 0 : w.index));
  wireList.appendChild(li);
}});

document.querySelectorAll(".tuc-wire").forEach(el => {{
  el.addEventListener("click", () => {{
    const wi = Number(el.getAttribute("data-wire-idx"));
    setActiveWire(activeWireIdx === wi ? 0 : wi);
  }});
}});
document.getElementById("btnAll").addEventListener("click", () => setActiveWire(0));
document.getElementById("btnPrev").addEventListener("click", () => setActiveWire(activeWireIdx <= 1 ? MODEL.wires.length : activeWireIdx - 1));
document.getElementById("btnNext").addEventListener("click", () => setActiveWire(activeWireIdx >= MODEL.wires.length ? 1 : activeWireIdx + 1));

document.getElementById("btnRunTest").addEventListener("click", () => {{
  const seq = MODEL.testSequence || [];
  const box = document.getElementById("testResultBox");
  if (!seq.length) {{ box.textContent = "Ten układ nie ma zdefiniowanej sekwencji testowej."; return; }}
  const testSim = new JSLogicSim(MODEL);
  let rows = "", allOk = true;
  seq.forEach((st, i) => {{
    const exp = st.expect || {{}};
    const upd = {{}};
    Object.entries(st).forEach(([k, v]) => {{ if (!["expect", "label", "comment", "note"].includes(k)) upd[k] = v; }});
    const pins = testSim.step(upd);
    const actual = {{}};
    let ok = true;
    Object.entries(MODEL.outputsMap || {{}}).forEach(([oname, pid]) => {{ actual[oname] = pins[pid]; }});
    Object.entries(exp).forEach(([k, v]) => {{ if (actual[k] !== v) ok = false; }});
    if (!ok) allOk = false;
    rows += `<tr><td>${{i+1}}</td><td>${{st.label || "-"}}</td><td>${{JSON.stringify(upd)}}</td><td>${{JSON.stringify(exp)}}</td><td>${{JSON.stringify(actual)}}</td><td class="${{ok ? "ok" : "fail"}}">${{ok ? "OK" : "BŁĄD"}}</td></tr>`;
  }});
  box.innerHTML = `<div class="${{allOk ? "ok" : "fail"}}">Wynik końcowy: ${{allOk ? "PASS — wszystkie kroki zaliczone!" : "FAIL — wykryto rozbieżność"}}</div><table><tr><th>#</th><th>Faza</th><th>Wejścia</th><th>Oczekiwano</th><th>Wynik</th><th>Status</th></tr>${{rows}}</table>`;
  sim.reset();
  refreshDOM();
}});

refreshDOM();
</script>
</body>
</html>
"""
