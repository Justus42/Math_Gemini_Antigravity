#!/usr/bin/env python3
"""Fallunterscheidung fuer q=5, k=7 ueber das Objekt O0 = (Spalten {0,1,2}, Symbole (0,0,1)).
Genau ein Wort w = (0,0,1,x3,x4,x5,x6) aus F deckt O0. Der Stabilisator von O0 in
S_7 (Spalten) x S_5 (gemeinsame Symbolumbenennung) enthaelt S_4 auf den Spalten 3..6 und
S_3 auf den Symbolen {2,3,4} (beides laesst O0 fest; Symbole 0,1 bleiben fest).
Bildet g eine Loesung F auf gF ab, ist gF Loesung und g(w) deckt O0. Also genuegt je Bahn
von (x3..x6) unter S_4 x S_3 ein Vertreter (kanonisch = lexikografisch kleinstes Bild).
Ausgabe: ein Wort je Zeile (7 Ziffern)."""
from itertools import product, permutations
reps = set()
for x in product(range(5), repeat=4):
    best = None
    for sp in permutations([2, 3, 4]):
        m = {0: 0, 1: 1, 2: sp[0], 3: sp[1], 4: sp[2]}
        img = tuple(sorted(m[s] for s in x))
        if best is None or img < best:
            best = img
    reps.add(best)
for r in sorted(reps):
    print('001' + ''.join(map(str, r)))
