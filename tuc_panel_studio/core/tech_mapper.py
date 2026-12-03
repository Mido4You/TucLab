"""Synteza technologiczna drzewa AST na bramki dostępne na panelach 36W (NAND / NOR / AND / OR / NOT)."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List, Tuple

from .dsl_parser import ExprNode, NaryOpNode, NotNode, ParsedProgram, VarNode


@dataclass
class SignalRef:
    """Abstrakcyjne odwołanie do wyjścia bramki lub zadajnika przed alokacją na panele."""

    kind: str  # "primary", "gate", "feedback"
    source: str  # np. "Z1.Z", "Z1.Z_bar", albo id bramki np. "G_1", lub nazwa sygnału "Y1"
    label: str


@dataclass
class MappedGate:
    id: str
    kind: str  # NAND2, NAND3, NOR2, NOR3, AND2, AND3, OR2, OR3, XOR2, NOT
    inputs: List[str]  # lista id sygnałów lub nazw bramki źródłowej / "Z1.Z"
    layer: int
    label: str = ""
    is_output_of: str = ""


@dataclass
class MappedDesign:
    program: ParsedProgram
    gates: Dict[str, MappedGate]
    signal_drivers: Dict[str, str]  # nazwa zmiennej (np. "Y1", "y1", "P1") -> endpoint lub gate_id
    primary_inputs: Dict[str, str]  # "x1" -> "Z1"
    inv_cache: Dict[str, str] = field(default_factory=dict)


def _is_not_var(node: ExprNode) -> Tuple[bool, str]:
    if isinstance(node, NotNode) and isinstance(node.child, VarNode):
        return True, node.child.name
    return False, ""


class TechMapper:
    """Kompiluje ParsedProgram do grafu bramek zgodnych z Panelami 35 + 36W."""

    def __init__(
        self,
        target: str = "nand",
        allow_3_input: bool = True,
        allow_nor: bool = True,
    ) -> None:
        if target not in ("nand", "gates"):
            raise ValueError(f"Nieznany cel syntezy '{target}'. Dozwolone: 'nand', 'gates'.")
        self.target = target
        self.allow_3_input = allow_3_input
        self.allow_nor = allow_nor
        self._counter = 0

    def _new_id(self, prefix: str = "G") -> str:
        self._counter += 1
        return f"{prefix}{self._counter}"

    def map_program(self, prog: ParsedProgram) -> MappedDesign:
        self._counter = 0
        gates: Dict[str, MappedGate] = {}
        signal_drivers: Dict[str, str] = {}
        inv_cache: Dict[str, str] = {}

        # Zmapuj wejścia pierwotne na wyjścia Z / Z_bar Panelu 35
        primary_map: Dict[str, str] = {}
        for var, sw in prog.inputs.items():
            primary_map[var] = f"{sw}.Z"
            primary_map[f"!{var}"] = f"{sw}.Z_bar"

        def add_gate(kind: str, inputs: List[str], layer: int, label: str = "") -> str:
            gid = self._new_id("G")
            gates[gid] = MappedGate(id=gid, kind=kind, inputs=list(inputs), layer=layer, label=label or gid)
            return gid

        def get_not(sig: str, layer_hint: int, label_hint: str = "") -> str:
            # Jeśli to zanegowane wejście pierwotne, użyj wprost Z_bar
            for var, ep in primary_map.items():
                if not var.startswith("!") and sig == ep:
                    return primary_map[f"!{var}"]
            if sig in inv_cache:
                return inv_cache[sig]
            clean_lbl = sig.split(":", 1)[1] if sig.startswith("__FB__:") else sig
            gid = add_gate("NOT", [sig], layer_hint, label=label_hint or f"!{clean_lbl}")
            out_ep = f"{gid}.Y"
            inv_cache[sig] = out_ep
            return out_ep

        def resolve_var(name: str) -> str:
            if name in primary_map:
                return primary_map[name]
            if name in prog.feedback_aliases:
                return f"__FB__:{prog.feedback_aliases[name]}"
            if name in prog.equations:
                return f"__FB__:{name}"
            raise ValueError(f"Niezadeklarowana zmienna '{name}' w równaniach.")

        def compile_node(node: ExprNode, layer_hint: int, lhs_name: str = "") -> Tuple[str, int]:
            """Zwraca (endpoint_wyjścia, rzeczywista_warstwa)."""
            if isinstance(node, VarNode):
                sig = resolve_var(node.name)
                return sig, 0

            if isinstance(node, NotNode):
                is_nv, vname = _is_not_var(node)
                if is_nv and vname in primary_map:
                    return primary_map[f"!{vname}"], 0
                if isinstance(node.child, NaryOpNode) and node.child.op == "AND" and len(node.child.children) in (2, 3):
                    # Bezpośrednio bramka NAND
                    ins: List[str] = []
                    max_l = 0
                    for ch in node.child.children:
                        s, cl = compile_node(ch, layer_hint)
                        ins.append(s)
                        max_l = max(max_l, cl)
                    if len(ins) == 2 or self.allow_3_input:
                        gid = add_gate(f"NAND{len(ins)}", ins, max_l + 1, label=lhs_name)
                        return f"{gid}.Y", max_l + 1
                sub_sig, sub_l = compile_node(node.child, layer_hint)
                gid = get_not(sub_sig, max(1, sub_l + 1), label_hint=lhs_name)
                return gid, max(1, sub_l + 1)

            if isinstance(node, NaryOpNode):
                if node.op == "AND":
                    # Wzorzec NOR2(!a * !b) gdy dozwolony NOR (np. P1 = !y1 * !y2)
                    if self.allow_nor and len(node.children) in (2, 3):
                        notted = [_is_not_var(ch) for ch in node.children]
                        if all(ok for ok, _ in notted):
                            raw_ins = [resolve_var(vn) for _, vn in notted]
                            # Unikaj zużycia NOR jeśli wszystkie zmienne to proste wejścia Z1/Z2 (chyba że wyjście)
                            if (len(raw_ins) == 2 or self.allow_3_input) and (
                                any(r.startswith("__FB__") for r in raw_ins) or lhs_name in prog.outputs
                            ):
                                gid = add_gate(f"NOR{len(raw_ins)}", raw_ins, 3 if lhs_name in prog.outputs else 1, label=lhs_name)
                                return f"{gid}.Y", (3 if lhs_name in prog.outputs else 1)

                    ins = []
                    max_l = 0
                    for ch in node.children:
                        s, cl = compile_node(ch, layer_hint)
                        ins.append(s)
                        max_l = max(max_l, cl)
                    return _emit_nary_and(ins, max_l + 1, lhs_name)

                if node.op == "OR":
                    if self.target == "nand":
                        # 2-poziomowa postać NAND-NAND z De Morgana: OR(t1..tk) = NAND(NOT(t1)..NOT(tk))
                        inv_terms: List[str] = []
                        max_l = 0
                        for ch in node.children:
                            if isinstance(ch, NaryOpNode) and ch.op == "AND" and len(ch.children) >= 2:
                                t_ins = []
                                t_l = 0
                                for sub in ch.children:
                                    s, cl = compile_node(sub, layer_hint)
                                    t_ins.append(s)
                                    t_l = max(t_l, cl)
                                inv_ep, il = _emit_nary_nand(t_ins, t_l + 1, "")
                                inv_terms.append(inv_ep)
                                max_l = max(max_l, il)
                            else:
                                s, cl = compile_node(ch, layer_hint)
                                inv_ep = get_not(s, max(1, cl + 1))
                                inv_terms.append(inv_ep)
                                max_l = max(max_l, cl + 1)
                        return _emit_nary_nand(inv_terms, max_l + 1, lhs_name)
                    else:
                        ins = []
                        max_l = 0
                        for ch in node.children:
                            s, cl = compile_node(ch, layer_hint)
                            ins.append(s)
                            max_l = max(max_l, cl)
                        return _emit_nary_or(ins, max_l + 1, lhs_name)

                if node.op == "XOR":
                    cur, cur_l = compile_node(node.children[0], layer_hint)
                    for ch in node.children[1:]:
                        nxt, nl = compile_node(ch, layer_hint)
                        cur_l = max(cur_l, nl) + 1
                        gid = add_gate("XOR2", [cur, nxt], cur_l, label=lhs_name)
                        cur = f"{gid}.Y"
                    return cur, cur_l

            raise ValueError(f"Nieobsługiwany węzeł AST: {node}")

        def _emit_nary_nand(ins: List[str], layer: int, label: str) -> Tuple[str, int]:
            if len(ins) <= 3 and (len(ins) == 2 or self.allow_3_input):
                gid = add_gate(f"NAND{len(ins)}", ins, layer, label=label)
                return f"{gid}.Y", layer
            # Rozbij na kaskadę bramek NAND2 (NAND2(a,b) -> NOT -> NAND2(..., c))
            cur = ins[0]
            cur_l = layer
            for idx, nxt in enumerate(ins[1:], start=1):
                is_last = idx == len(ins) - 1
                if self.allow_3_input and len(ins) - idx == 2:
                    # 3-wejściowa na końcu
                    gid = add_gate("NAND3", [cur, nxt, ins[idx + 1]], cur_l, label=label)
                    return f"{gid}.Y", cur_l
                gid = add_gate("NAND2", [cur, nxt], cur_l, label=label if is_last else "")
                if is_last:
                    return f"{gid}.Y", cur_l
                not_gid = get_not(f"{gid}.Y", cur_l + 1)
                cur = not_gid
                cur_l += 2
            return cur, cur_l

        def _emit_nary_and(ins: List[str], layer: int, label: str) -> Tuple[str, int]:
            if self.target == "gates":
                cur = ins[0]
                cur_l = layer
                if len(ins) == 2 or (len(ins) == 3 and self.allow_3_input):
                    gid = add_gate(f"AND{len(ins)}", ins, cur_l, label=label)
                    return f"{gid}.Y", cur_l
                for idx, nxt in enumerate(ins[1:], start=1):
                    gid = add_gate("AND2", [cur, nxt], cur_l, label=label if idx == len(ins) - 1 else "")
                    cur = f"{gid}.Y"
                    cur_l += 1
                return cur, cur_l - 1
            # W bazie NAND: AND = NAND + NOT
            nand_ep, nl = _emit_nary_nand(ins, layer, "")
            out_ep = get_not(nand_ep, nl + 1, label_hint=label)
            return out_ep, nl + 1

        def _emit_nary_or(ins: List[str], layer: int, label: str) -> Tuple[str, int]:
            if len(ins) == 2 or (len(ins) == 3 and self.allow_3_input):
                gid = add_gate(f"OR{len(ins)}", ins, layer, label=label)
                return f"{gid}.Y", layer
            cur = ins[0]
            cur_l = layer
            for idx, nxt in enumerate(ins[1:], start=1):
                gid = add_gate("OR2", [cur, nxt], cur_l, label=label if idx == len(ins) - 1 else "")
                cur = f"{gid}.Y"
                cur_l += 1
            return cur, cur_l - 1

        # Kompiluj najpierw zmienne stanu/równania nienależące do czystych wyjść końcowych,
        # żeby wyjścia mogły korzystać z cache'u negacji (np. !y1).
        ordered_lhs = sorted(
            prog.equations.keys(),
            key=lambda k: (1 if (k in prog.outputs and not k.startswith("Y")) else 0, k),
        )

        for lhs in ordered_lhs:
            is_out_only = lhs in prog.outputs and not lhs.startswith("Y")
            ep, _ = compile_node(prog.equations[lhs], layer_hint=3 if is_out_only else 1, lhs_name=lhs)
            signal_drivers[lhs] = ep
            if ep.endswith(".Y") and ep[:-2] in gates:
                gates[ep[:-2]].is_output_of = lhs

        # Rozwiąż placeholdery __FB__:Y1 i zaktualizuj inv_cache
        resolved_fb = {f"__FB__:{k}": signal_drivers[k] for k in prog.equations if k in signal_drivers}

        # Jeśli jakaś bramka NOT była utworzona przed rozwiązaniem __FB__:Y1, podmień jej wejście
        for g in gates.values():
            new_ins = [resolved_fb.get(inp, inp) for inp in g.inputs]
            g.inputs = new_ins

        for fb_lower, fb_upper in prog.feedback_aliases.items():
            if fb_upper in signal_drivers:
                signal_drivers[fb_lower] = signal_drivers[fb_upper]

        return MappedDesign(
            program=prog,
            gates=gates,
            signal_drivers=signal_drivers,
            primary_inputs=dict(prog.inputs),
            inv_cache=inv_cache,
        )
