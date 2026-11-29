#!/usr/bin/env python3
"""Test of the symmetries used in the case split: valid lists stay valid, invalid lists stay invalid, under
a-symbol permutations, b-symbol permutations and d -> kappa*d + rho (kappa != 0). 2000 random trials on the
project's Phase 6A list (22 representatives) and on that list with one representative removed."""
import random, itertools
LOG = {1: 0, 2: 1, 3: 2}; EXP = [1, 2, 3]
def mul(x, y): return 0 if x == 0 or y == 0 else EXP[(LOG[x] + LOG[y]) % 3]
def valid(Rs):
    rows = [[c ^ mul(al, d) for al in range(4)] + [a, b] for (c, d, a, b) in Rs]
    return all(len({(r[i], r[j]) for r in rows}) == 16 for i in range(6) for j in range(i + 1, 6))
base = [(c, d, d, min(c, d)) for c in range(4) for d in range(4)] + [(c, d, c, d) for d in range(4) for c in range(d)]
random.seed(3); bad = 0; perms = list(itertools.permutations(range(4)))
for it in range(2000):
    L = list(base)
    if it % 2: L.pop(random.randrange(len(L)))
    sa, sb = random.choice(perms), random.choice(perms); k, r = random.choice((1, 2, 3)), random.randrange(4)
    T = [(c, mul(k, d) ^ r, sa[a], sb[b]) for (c, d, a, b) in L]
    bad += (valid(T) != valid(L)) or len(set(T)) != len(L)
print("trials 2000, mismatches", bad, "| base valid:", valid(base))
