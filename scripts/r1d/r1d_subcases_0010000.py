#!/usr/bin/env python3
"""Unterteilung des Falls w = 0010000 (deckt O0 = ({0,1,2},(0,0,1))).
Zweites Objekt O1 = ({0,1,3},(0,0,1)); w hat dort (0,0,0), deckt O1 also nicht.
Genau ein Wort w' = (0,0,x2,1,x4,x5,x6) deckt O1. Gruppe, die O0, w und O1 festlaesst:
Tausch der Spalten 0<->1, S_3 auf den Spalten {4,5,6}, S_3 auf den Symbolen {2,3,4}
(w = 0010000 bleibt dabei Wort fuer Wort fest, O0 und O1 ebenso).
Je Bahn von (x2; x4,x5,x6) ein Vertreter (lexikografisch kleinstes Bild).
Ausgabe: Zeilen "0010000,<w'>"."""
from itertools import product, permutations
reps = set()
for x2, *t in product(range(5), repeat=4):
    best = None
    for sp in permutations([2, 3, 4]):
        m = {0: 0, 1: 1, 2: sp[0], 3: sp[1], 4: sp[2]}
        img = (m[x2],) + tuple(sorted(m[s] for s in t))
        if best is None or img < best: best = img
    reps.add(best)
for r in sorted(reps):
    print('0010000,00%d1%d%d%d' % r)
