#!/usr/bin/env python3
"""Case split for q = 4, m <= 21; justification in NOTIZ.md, Abschnitt 4.
Case aX_bEF adds to the base CNF (enc.py 4 21):
  at most 5 representatives with a = 0, at most 5 with a = 1, at most 5 with b = 0, at most 5 with b = 1;
  a-symbol 0 on every point of the horizontal d = 0, a-symbol 1 on every point of d = X (X in {0, 1});
  b-symbol 0 on every point of d = E, b-symbol 1 on every point of d = F (E, F in 0..3).
Usage: cases.py outdir [name]   (environment M=<bound> only for tests, default 21)"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from enc import coverage, atmost, var
q = 4
R = range(q)
COV = coverage(q)
def cls_a(s): return [var(q, c, d, s, b) for c in R for d in R for b in R]
def cls_b(t): return [var(q, c, d, a, t) for c in R for d in R for a in R]
def full_a(s, d): return [[var(q, c, d, s, b) for b in R] for c in R]
def full_b(t, d): return [[var(q, c, d, a, t) for a in R] for c in R]
def case(X, E, F, m=21):
    """returns (top, clauses) of the case for the bound m (m = 21 is the question; other m only for tests)."""
    base = list(COV); card, top = atmost(list(range(1, q ** 4 + 1)), m, q ** 4); base += card
    for xs in (cls_a(0), cls_a(1), cls_b(0), cls_b(1)):
        cl, top = atmost(xs, 5, top); base += cl
    return top, base + full_a(0, 0) + full_a(1, X) + full_b(0, E) + full_b(1, F)
if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    m = int(os.environ.get("M", "21"))
    for X in (0, 1):
        for E in R:
            for F in R:
                name = f"a{X}_b{E}{F}"
                if len(sys.argv) > 2 and sys.argv[2] != name: continue
                top, cl = case(X, E, F, m)
                with open(os.path.join(out, name + ".cnf"), "w") as f:
                    f.write(f"p cnf {top} {len(cl)}\n" + "".join(" ".join(map(str, c)) + " 0\n" for c in cl))
