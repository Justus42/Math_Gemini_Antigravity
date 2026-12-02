#!/usr/bin/env python3
"""Exakter Test im Modell M(R), k = q + 2, v = q (CP-SAT): kleinstes |R|.

R ⊆ F_q^2 x F_q x F_q (Punkt (c, d), Symbole a, b). Bedingungen von M(R) (Stärke 2):
  Typ 0: jeder Punkt (c, d) kommt vor;
  Typ 1: für a (und b), jedes Symbol s, jede Richtung alpha in F_q und jedes h:
         ein Vertreter mit a = s und c + alpha d = h;
  Typ 2: jedes Paar (a, b) kommt vor.
Symmetriebrechung (alle gültig, abschaltbar mit SYM=0): Klassengrößen von a und von b absteigend in s
(Symbolumbenennung); (0, 0, 0, 0) in R (Verschiebung der Punkte, ändert keine Symbole).
--bruen: bei q = s² hat jeder Symbolträger eine volle Waagerechte oder mindestens q + s Punkte.
Keine Schranke aus Satz C.2 (informell) im Modell.

Aufruf: python3 m2_exakt.py Q MODUS ZEIT [HINWEIS] [--bruen]
  MODUS = min | le:M (Machbarkeit |R| <= M); ZEIT in s; HINWEIS = Liste (c d a b je Zeile).
"""
import argparse
import math
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from gen_general_tqv import GeneralGF  # noqa: E402
from ortools.sat.python import cp_model  # noqa: E402

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("q", type=int)
parser.add_argument("modus", help="min oder le:M")
parser.add_argument("zeit", type=float, help="Zeitlimit pro Lauf in Sekunden")
parser.add_argument("hint", nargs="?")
parser.add_argument("--bruen", action="store_true", help="Bruen-Folgerung für Quadrate aktivieren")
parser.add_argument("--cnf-cardinality", action="store_true",
                    help="Obergrenzen zusätzlich mit einem booleschen Totalizer kodieren")
parser.add_argument("--q4-case", nargs=3, type=int, metavar=("X", "E", "F"),
                    help="einen der 32 Kontrollfälle aX_bEF für q=4 und le:21 prüfen")
args = parser.parse_args()
q, modus, zeit, hint = args.q, args.modus, args.zeit, args.hint
symmetry = os.environ.get("SYM", "1") == "1"
root = math.isqrt(q) if q >= 0 else 0
if args.bruen and (root < 2 or root * root != q):
    parser.error("--bruen erfordert eine quadratische Primzahlpotenz q >= 4")
cap = None
if modus != "min":
    if not modus.startswith("le:") or not modus[3:].isdecimal():
        parser.error("MODUS muss min oder le:M mit M >= 0 sein")
    cap = int(modus[3:])
if args.q4_case is not None:
    case_x, case_e, case_f = args.q4_case
    if (q, cap, args.bruen, symmetry) != (4, 21, True, False):
        parser.error("--q4-case erfordert 4 le:21 --bruen und SYM=0")
    if case_x not in (0, 1) or not (0 <= case_e < q and 0 <= case_f < q):
        parser.error("--q4-case erwartet X in {0, 1} sowie E, F in {0, 1, 2, 3}")

F = GeneralGF(q)
P = [(c, d) for c in range(q) for d in range(q)]
m = cp_model.CpModel()
x = {(p, a, b): m.NewBoolVar(f"x{p}_{a}_{b}") for p in P for a in range(q) for b in range(q)}
tot = sum(x.values())

def class_rows(p, symbol, side):
    if side == "a":
        return [x[p, symbol, b] for b in range(q)]
    return [x[p, a, symbol] for a in range(q)]


def add_at_most(rows, limit):
    m.Add(sum(rows) <= limit)
    if not args.cnf_cardinality or limit >= len(rows):
        return

    def totalize(inputs):
        if len(inputs) == 1:
            return inputs
        mid = len(inputs) // 2
        left = totalize(inputs[:mid])
        right = totalize(inputs[mid:])
        output = [m.NewBoolVar("") for _ in range(min(limit + 1, len(left) + len(right)))]
        for i in range(len(left) + 1):
            for j in range(max(0, 1 - i), min(len(right), len(output) - i) + 1):
                clause = [output[i + j - 1]]
                if i:
                    clause.append(~left[i - 1])
                if j:
                    clause.append(~right[j - 1])
                m.AddBoolOr(clause)
        return output

    m.AddBoolOr([~totalize(rows)[limit]])


support = {}
horizontal = {}
if args.bruen:
    for side in ("a", "b"):
        full_classes = []
        for symbol in range(q):
            for p in P:
                present = m.NewBoolVar(f"point_{side}_{symbol}_{p}")
                m.AddMaxEquality(present, class_rows(p, symbol, side))
                support[side, symbol, p] = present
            full_lines = []
            for d in range(q):
                full_line = m.NewBoolVar(f"line_{side}_{symbol}_{d}")
                m.AddMinEquality(full_line, [support[side, symbol, (c, d)] for c in range(q)])
                full_lines.append(full_line)
                horizontal[side, symbol, d] = full_line
            has_full = m.NewBoolVar(f"full_{side}_{symbol}")
            m.AddMaxEquality(has_full, full_lines)
            m.Add(sum(support[side, symbol, p] for p in P) >= q + root * (1 - has_full))
            full_classes.append(has_full)
        # Summing the class bounds gives a bound on the number of representatives.
        m.Add(tot >= q * (q + root) - root * sum(full_classes))
        if cap is not None:
            m.Add(sum(full_classes) >= q - (cap - q * q) // root)

for p in P:
    m.AddBoolOr([x[p, a, b] for a in range(q) for b in range(q)])
for al in range(q):
    lines = {}
    for (c, d) in P:
        lines.setdefault(F.add[c][F.mul[al][d]], []).append((c, d))
    for line in lines.values():
        for symbol in range(q):
            for side in ("a", "b"):
                if args.bruen:
                    m.AddBoolOr([support[side, symbol, p] for p in line])
                else:
                    m.AddBoolOr([row for p in line for row in class_rows(p, symbol, side)])
for a in range(q):
    for b in range(q):
        m.AddBoolOr([x[p, a, b] for p in P])
na = [sum(x[p, s, b] for p in P for b in range(q)) for s in range(q)]
nb = [sum(x[p, a, s] for p in P for a in range(q)) for s in range(q)]
if symmetry:  # SYM=0: ohne Symmetriebrechung (damit ein Hinweis voll gültig bleibt)
    for s in range(q - 1):
        m.Add(na[s] >= na[s + 1])
        m.Add(nb[s] >= nb[s + 1])
    m.Add(x[(0, 0), 0, 0] == 1)
if args.q4_case is not None:
    for symbol in (0, 1):
        for side in ("a", "b"):
            add_at_most([row for p in P for row in class_rows(p, symbol, side)], 5)
    m.Add(horizontal["a", 0, 0] == 1)
    m.Add(horizontal["a", 1, case_x] == 1)
    m.Add(horizontal["b", 0, case_e] == 1)
    m.Add(horizontal["b", 1, case_f] == 1)
if cap is None:
    m.Minimize(tot)
else:
    add_at_most(list(x.values()), cap)
if hint:
    H = {tuple(map(int, l.split())) for l in open(hint) if l.strip()}
    for (p, a, b), v in x.items():
        m.AddHint(v, int((p[0], p[1], a, b) in H))
S = cp_model.CpSolver()
S.parameters.max_time_in_seconds = zeit
S.parameters.num_workers = int(os.environ.get("WORKERS", "2"))
S.parameters.log_search_progress = os.environ.get("LOG", "0") == "1"
if "LINEARIZATION" in os.environ:
    S.parameters.linearization_level = int(os.environ["LINEARIZATION"])
t0 = time.time()
st = S.Solve(m)
print(f"q={q} modus={modus} bruen={int(args.bruen)} status={S.StatusName(st)} zeit={time.time()-t0:.1f}s "
      f"obj={S.ObjectiveValue() if st in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None} "
      f"schranke={S.BestObjectiveBound()} branches={S.NumBranches()} konflikte={S.NumConflicts()}")
if args.q4_case is not None:
    print(f"case=a{case_x}_b{case_e}{case_f}")
if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    R = sorted((p[0], p[1], a, b) for (p, a, b), v in x.items() if S.Value(v))
    out = os.environ.get("OUT")
    if out:
        with open(out, "w") as f:
            f.writelines(f"{c} {d} {a} {b}\n" for c, d, a, b in R)
    print("R", len(R))
