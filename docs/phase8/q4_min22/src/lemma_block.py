#!/usr/bin/env python3
"""Exhaustive check in AG(2,4): point sets meeting every line c + al*d = u (al, u in GF(4); the 16 'non-horizontal'
lines, i.e. the evaluation columns of M(R)). Prints, by size, how many such sets exist and how many of them
contain no full horizontal line d = const."""
import itertools, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from field import tables
q = 4; add, mul = tables(q)
pts = [(c, d) for c in range(q) for d in range(q)]
lines = [frozenset(p for p in pts if add[p[0]][mul[al][p[1]]] == u) for al in range(q) for u in range(q)]
assert len(set(lines)) == 16 and all(len(l) == 4 for l in lines)
hor = [frozenset(p for p in pts if p[1] == d) for d in range(q)]
for size in range(1, 8):
    tot = nofull = 0
    for S in itertools.combinations(pts, size):
        S = frozenset(S)
        if all(S & l for l in lines):
            tot += 1
            if not any(h <= S for h in hor): nofull += 1
    print(f"size {size}: blocking sets {tot}, of these without a full horizontal {nofull}")
