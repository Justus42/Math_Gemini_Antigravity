#!/usr/bin/env python3
"""Independent checker: reads a list of representatives 'c d a b' and counts uncovered pairs of M(R).
Written without reference to the project script; exit 0 iff 0 uncovered pairs. Usage: check_list.py q file"""
import sys
from field import tables
q = int(sys.argv[1]); add, mul = tables(q)
R = [tuple(int(z) for z in l.split()) for l in open(sys.argv[2]) if l.strip() and not l.startswith("#")]
assert all(len(r) == 4 and all(0 <= z < q for z in r) for r in R)
rows = [[add[c][mul[al][d]] for al in range(q)] + [a, b] for (c, d, a, b) in R]
k = q + 2; miss = 0
for i in range(k):
    for j in range(i + 1, k):
        seen = set((r[i], r[j]) for r in rows)
        miss += q * q - len(seen)
print(f"q={q} m={len(R)} distinct={len(set(R))} uncovered={miss}")
sys.exit(0 if miss == 0 else 1)
