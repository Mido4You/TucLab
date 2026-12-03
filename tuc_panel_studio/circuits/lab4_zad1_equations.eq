# Automatyczna kompilacja równań Huffmana dla Zadania 1 (Wieża ciśnień)
TITLE: Lab 4 Zadanie 1 — Skompilowane automatycznie z równań Huffmana
INPUTS: x1=Z1, x2=Z2
OUTPUTS: P1, P2
INIT_SWITCHES: x1=0, x2=0
INIT_STATE: y1=0, y2=0

Y1 = !x2*y2 + y1*x2 + y1*y2
Y2 = !y1*x1 + y2*!x1 + !y1*y2
P1 = !y1 * !y2
P2 = y1 * y2

TEST: x1=0, x2=0 -> P1=1, P2=0 | Start pusty: P1 napełnia
TEST: x1=0, x2=1 -> P1=1, P2=0 | Woda > x2: P1 nadal napełnia
TEST: x1=1, x2=1 -> P1=0, P2=0 | Pełny (x1=1): stop P1
TEST: x1=0, x2=1 -> P1=0, P2=0 | Opadanie wody
TEST: x1=0, x2=0 -> P1=0, P2=1 | Pusty (x2=0): start P2
TEST: x1=0, x2=1 -> P1=0, P2=1 | Woda > x2: P2 nadal napełnia
TEST: x1=1, x2=1 -> P1=0, P2=0 | Pełny (x1=1): stop P2
TEST: x1=0, x2=1 -> P1=0, P2=0 | Opadanie wody
TEST: x1=0, x2=0 -> P1=1, P2=0 | Powrót do P1
