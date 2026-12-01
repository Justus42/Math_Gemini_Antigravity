#!/usr/bin/env python3
"""Vertreterlisten fuer M(R), k = q + 2, q = s^2, als F_s-lineare Menge mit F_q^x-Skalierung.

U = {(x0 + x1*w, y, y + x0*w, y + x1*w) : x0, x1, y in K = F_s}, w in F_q ausserhalb K.
R = F_q^x * U vereinigt mit dem Nullvektor. |R| = q^2 + q*s - s.
Herkunft: Codex (3D-Fassung, docs/extern/M3_UNTERGRENZE_codex.md), Uebertragung auf 2D
von Gemini (01.12.2026), nachgebaut und mit phase7_lift.py --check-m geprueft von Fable.

Aufruf: python3 scripts/pruefer/lineare_listen_2d.py AUSGABEORDNER
Pruefen: python3 scripts/phase7_lift.py --q Q --reps DATEI --check-m   (uncovered pairs = 0)
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from gen_general_tqv import GeneralGF

def build(q, s):
    f = GeneralGF(q); mul, add = f.mul, f.add
    def pw(x, n):
        r = 1
        for _ in range(n): r = mul[r][x]
        return r
    K = [x for x in range(q) if pw(x, s) == x]
    assert len(K) == s
    w = next(x for x in range(q) if x not in K)
    el = lambda a, b: add[a][mul[b][w]]
    U = [(el(x0, x1), y, el(y, x0), el(y, x1)) for x0 in K for x1 in K for y in K]
    R = {tuple(mul[l][c] for c in u) for u in U for l in range(1, q)} | {(0, 0, 0, 0)}
    assert len(R) == q * q + q * s - s
    return sorted(R)

if __name__ == "__main__":
    out = sys.argv[1]
    for q, s in ((4, 2), (9, 3), (16, 4), (25, 5)):
        R = build(q, s)
        with open(os.path.join(out, f"R_q{q}_lin_m{len(R)}.txt"), "w") as fh:
            fh.write("\n".join(" ".join(map(str, r)) for r in R) + "\n")
        print(q, len(R))
