"""Parser równań logicznych (.eq) do drzewa składniowego AST oraz specyfikacji testów."""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Dict, List, Tuple, Union


class DSLSyntaxError(ValueError):
    """Błąd składni w pliku równań logicznych."""


# ------------------------------------------------------------------
# Węzły AST
# ------------------------------------------------------------------

@dataclass(frozen=True)
class VarNode:
    name: str


@dataclass(frozen=True)
class NotNode:
    child: "ExprNode"


@dataclass(frozen=True)
class NaryOpNode:
    op: str  # "AND", "OR", "XOR"
    children: Tuple["ExprNode", ...]


ExprNode = Union[VarNode, NotNode, NaryOpNode]


@dataclass
class ParsedProgram:
    title: str
    inputs: Dict[str, str]  # np. {"x1": "Z1", "x2": "Z2"}
    outputs: List[str]      # np. ["P1", "P2"]
    equations: Dict[str, ExprNode]
    feedback_aliases: Dict[str, str]  # np. {"y1": "Y1", "y2": "Y2"}
    initial_switches: Dict[str, int] = field(default_factory=dict)
    initial_state: Dict[str, int] = field(default_factory=dict)
    test_sequence: List[Dict[str, object]] = field(default_factory=list)


# ------------------------------------------------------------------
# Tokenizer i parser rekurencyjny
# ------------------------------------------------------------------

_TOKEN_RE = re.compile(r"\s*(?:([A-Za-z_][A-Za-z0-9_]*)|([!~*&+|^()·]))")


def _tokenize(expr: str) -> List[str]:
    tokens: List[str] = []
    pos = 0
    while pos < len(expr):
        if expr[pos].isspace():
            pos += 1
            continue
        m = _TOKEN_RE.match(expr, pos)
        if not m:
            raise DSLSyntaxError(f"Nieoczekiwany znak '{expr[pos]}' w wyrażeniu: {expr}")
        tok = m.group(1) or m.group(2)
        if tok == "&":
            tok = "*"
        elif tok == "|":
            tok = "+"
        elif tok == "~":
            tok = "!"
        elif tok == "·":
            tok = "*"
        tokens.append(tok)
        pos = m.end()
    return tokens


class _ExprParser:
    def __init__(self, tokens: List[str], src: str) -> None:
        self.tokens = tokens
        self.pos = 0
        self.src = src

    def peek(self) -> str:
        return self.tokens[self.pos] if self.pos < len(self.tokens) else ""

    def consume(self) -> str:
        tok = self.peek()
        self.pos += 1
        return tok

    def parse(self) -> ExprNode:
        if not self.tokens:
            raise DSLSyntaxError(f"Puste wyrażenie po prawej stronie: {self.src}")
        node = self.parse_or()
        if self.pos < len(self.tokens):
            raise DSLSyntaxError(f"Nadmiarowy token '{self.peek()}' w wyrażeniu: {self.src}")
        return node

    def parse_or(self) -> ExprNode:
        items = [self.parse_xor()]
        while self.peek() == "+":
            self.consume()
            items.append(self.parse_xor())
        return items[0] if len(items) == 1 else self._flatten("OR", items)

    def parse_xor(self) -> ExprNode:
        items = [self.parse_and()]
        while self.peek() == "^":
            self.consume()
            items.append(self.parse_and())
        return items[0] if len(items) == 1 else NaryOpNode("XOR", tuple(items))

    def parse_and(self) -> ExprNode:
        items = [self.parse_unary()]
        while self.peek() == "*":
            self.consume()
            items.append(self.parse_unary())
        return items[0] if len(items) == 1 else self._flatten("AND", items)

    def parse_unary(self) -> ExprNode:
        if self.peek() == "!":
            self.consume()
            return NotNode(self.parse_unary())
        return self.parse_primary()

    def parse_primary(self) -> ExprNode:
        tok = self.peek()
        if not tok:
            raise DSLSyntaxError(f"Niespodziewany koniec wyrażenia: {self.src}")
        if tok == "(":
            self.consume()
            inner = self.parse_or()
            if self.consume() != ")":
                raise DSLSyntaxError(f"Brak zamykającego nawiasu ')' w wyrażeniu: {self.src}")
            return inner
        if re.match(r"^[A-Za-z_][A-Za-z0-9_]*$", tok):
            self.consume()
            return VarNode(tok)
        raise DSLSyntaxError(f"Nieoczekiwany token '{tok}' w wyrażeniu: {self.src}")

    @staticmethod
    def _flatten(op: str, items: List[ExprNode]) -> NaryOpNode:
        flat: List[ExprNode] = []
        for it in items:
            if isinstance(it, NaryOpNode) and it.op == op:
                flat.extend(it.children)
            else:
                flat.append(it)
        return NaryOpNode(op, tuple(flat))


def parse_expression(expr: str) -> ExprNode:
    """Parsuje pojedyncze równanie Boole'a do AST."""
    return _ExprParser(_tokenize(expr), expr).parse()


def _parse_kv_pairs(text: str) -> Dict[str, str]:
    pairs: Dict[str, str] = {}
    for item in text.split(","):
        item = item.strip()
        if not item:
            continue
        if "=" not in item:
            raise DSLSyntaxError(f"Oczekiwano pary klucz=wartość, otrzymano: '{item}'")
        k, v = item.split("=", 1)
        pairs[k.strip()] = v.strip()
    return pairs


def parse_eq_program(source: str) -> ParsedProgram:
    """Parsuje wieloliniowy plik DSL (.eq) opisujący układ asynchroniczny/kombinacyjny."""
    title = "Układ skompilowany z równań"
    inputs: Dict[str, str] = {}
    outputs: List[str] = []
    equations: Dict[str, ExprNode] = {}
    initial_switches: Dict[str, int] = {}
    initial_state: Dict[str, int] = {}
    test_sequence: List[Dict[str, object]] = []

    for lineno, raw in enumerate(source.splitlines(), start=1):
        line = raw.split("#", 1)[0].strip()
        if not line:
            continue
        upper = line.upper()

        if upper.startswith("TITLE:"):
            title = line.split(":", 1)[1].strip()
        elif upper.startswith("INPUTS:"):
            raw_in = line.split(":", 1)[1].strip()
            for idx, item in enumerate(raw_in.split(","), start=1):
                item = item.strip()
                if not item:
                    continue
                if "=" in item:
                    k, v = item.split("=", 1)
                    inputs[k.strip()] = v.strip()
                else:
                    inputs[item] = f"Z{idx}"
        elif upper.startswith("OUTPUTS:"):
            raw_out = line.split(":", 1)[1].strip()
            outputs.extend([o.strip() for o in raw_out.split(",") if o.strip()])
        elif upper.startswith("INIT_SWITCHES:"):
            for k, v in _parse_kv_pairs(line.split(":", 1)[1]).items():
                initial_switches[k] = int(v)
        elif upper.startswith("INIT_STATE:"):
            for k, v in _parse_kv_pairs(line.split(":", 1)[1]).items():
                initial_state[k] = int(v)
        elif upper.startswith("TEST:"):
            body = line.split(":", 1)[1].strip()
            label = ""
            if "|" in body:
                body, label = [x.strip() for x in body.split("|", 1)]
            if "->" not in body:
                raise DSLSyntaxError(f"Linia {lineno}: TEST musi zawierać '->' (np. x1=0, x2=0 -> P1=1)")
            in_part, out_part = [x.strip() for x in body.split("->", 1)]
            step: Dict[str, object] = {}
            for k, v in _parse_kv_pairs(in_part).items():
                step[k] = int(v)
            step["expect"] = {k: int(v) for k, v in _parse_kv_pairs(out_part).items()}
            if label:
                step["label"] = label
            test_sequence.append(step)
        elif "=" in line:
            lhs, rhs = line.split("=", 1)
            lhs = lhs.strip()
            if not re.match(r"^[A-Za-z_][A-Za-z0-9_]*$", lhs):
                raise DSLSyntaxError(f"Linia {lineno}: nieprawidłowa nazwa zmiennej '{lhs}'")
            equations[lhs] = parse_expression(rhs.strip())
        else:
            raise DSLSyntaxError(f"Linia {lineno}: nierozpoznana dyrektywa: {line}")

    if not equations:
        raise DSLSyntaxError("Program nie zawiera żadnych równań logicznych.")

    # Auto-wykrywanie sprzężeń zwrotnych y_k <-> Y_k (np. Y1 zasila y1)
    feedback_aliases: Dict[str, str] = {}
    for lhs in equations:
        if lhs.startswith("Y") and len(lhs) >= 2:
            lower = "y" + lhs[1:]
            if lower != lhs and lower not in equations:
                feedback_aliases[lower] = lhs

    return ParsedProgram(
        title=title,
        inputs=inputs,
        outputs=outputs or list(equations.keys()),
        equations=equations,
        feedback_aliases=feedback_aliases,
        initial_switches=initial_switches,
        initial_state=initial_state,
        test_sequence=test_sequence,
    )
