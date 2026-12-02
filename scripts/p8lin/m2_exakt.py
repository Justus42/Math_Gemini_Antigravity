#!/usr/bin/env python3
"""Exakter Test im Modell M(R), k = q + 2, v = q (CP-SAT): kleinstes |R|.

R ⊆ F_q^2 x F_q x F_q (Punkt (c, d), Symbole a, b). Bedingungen von M(R) (Stärke 2):
  Typ 0: jeder Punkt (c, d) kommt vor;
  Typ 1: für a (und b), jedes Symbol s, jede Richtung alpha in F_q und jedes h:
         ein Vertreter mit a = s und c + alpha d = h;
  Typ 2: jedes Paar (a, b) kommt vor.
Symmetriebrechung (alle gültig, abschaltbar mit SYM=0): Klassengrößen von a und von b absteigend in s
(Symbolumbenennung); (0, 0, 0, 0) in R (Verschiebung der Punkte, ändert keine Symbole).
Keine Schranke aus Satz C.2 (informell) im Modell.

Aufruf: python3 m2_exakt.py Q MODUS ZEIT [HINWEIS]
  MODUS = min | le:M (Machbarkeit |R| <= M); ZEIT in s; HINWEIS = Liste (c d a b je Zeile).
"""
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from gen_general_tqv import GeneralGF  # noqa: E402
from ortools.sat.python import cp_model  # noqa: E402

q, modus, zeit = int(sys.argv[1]), sys.argv[2], float(sys.argv[3])
hint = sys.argv[4] if len(sys.argv) > 4 else None
F = GeneralGF(q)
P = [(c, d) for c in range(q) for d in range(q)]
m = cp_model.CpModel()
x = {(p, a, b): m.NewBoolVar(f"x{p}_{a}_{b}") for p in P for a in range(q) for b in range(q)}
for p in P:
    m.AddBoolOr([x[p, a, b] for a in range(q) for b in range(q)])
for al in range(q):
    lines = {}
    for (c, d) in P:
        lines.setdefault(F.add[c][F.mul[al][d]], []).append((c, d))
    for h, L in lines.items():
        for s in range(q):
            m.AddBoolOr([x[p, s, b] for p in L for b in range(q)])
            m.AddBoolOr([x[p, a, s] for p in L for a in range(q)])
for a in range(q):
    for b in range(q):
        m.AddBoolOr([x[p, a, b] for p in P])
na = [sum(x[p, s, b] for p in P for b in range(q)) for s in range(q)]
nb = [sum(x[p, a, s] for p in P for a in range(q)) for s in range(q)]
if os.environ.get("SYM", "1") == "1":  # SYM=0: ohne Symmetriebrechung (damit ein Hinweis voll gültig bleibt)
    for s in range(q - 1):
        m.Add(na[s] >= na[s + 1])
        m.Add(nb[s] >= nb[s + 1])
    m.Add(x[(0, 0), 0, 0] == 1)
tot = sum(x.values())
if modus == "min":
    m.Minimize(tot)
else:
    m.Add(tot <= int(modus.split(":")[1]))
if hint:
    H = {tuple(map(int, l.split())) for l in open(hint) if l.strip()}
    for (p, a, b), v in x.items():
        m.AddHint(v, int((p[0], p[1], a, b) in H))
S = cp_model.CpSolver()
S.parameters.max_time_in_seconds = zeit
S.parameters.num_workers = int(os.environ.get("WORKERS", "2"))
t0 = time.time()
st = S.Solve(m)
print(f"q={q} modus={modus} status={S.StatusName(st)} zeit={time.time()-t0:.1f}s "
      f"obj={S.ObjectiveValue() if st in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None} "
      f"schranke={S.BestObjectiveBound()} branches={S.NumBranches()} konflikte={S.NumConflicts()}")
if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    R = sorted((p[0], p[1], a, b) for (p, a, b), v in x.items() if S.Value(v))
    out = os.environ.get("OUT")
    if out:
        with open(out, "w") as f:
            f.writelines(f"{c} {d} {a} {b}\n" for c, d, a, b in R)
    print("R", len(R))
