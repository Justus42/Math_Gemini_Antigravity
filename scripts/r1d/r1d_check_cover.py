#!/usr/bin/env python3
"""Unabhaengige Pruefung einer Wortmenge F: jedes nicht konstante Tripelobjekt genau einmal,
alle Woerter nicht konstant und paarweise verschieden; gibt t(a) je Spaltentripel aus.
Aufruf: r1d_check_cover.py q k F.txt   (Exit 0 = gueltig)"""
import sys
from itertools import combinations
from collections import Counter
q, k, path = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
F = [tuple(map(int, l.split())) for l in open(path) if l.strip()]
ok = all(len(w) == k and len(set(w)) > 1 and all(0 <= x < q for x in w) for w in F) and len(set(F)) == len(F)
tvals = {}
for J in combinations(range(k), 3):
    c = Counter(tuple(w[j] for j in J) for w in F)
    for a in range(q):
        for b in range(q):
            for d in range(q):
                if not (a == b == d) and c[(a, b, d)] != 1:
                    ok = False
    tvals[J] = tuple(c[(a, a, a)] for a in range(q))
ts = set(tvals.values())
print(f'|F|={len(F)} exact_cover={ok} t(a)-Vektoren={sorted(ts)} unabhaengig_von_J={len(ts)==1}')
sys.exit(0 if ok else 1)
