#!/usr/bin/env python3
"""Second, separately written check of the lemma: in AG(2,4) every point set of size <= 5 that meets the graph of
every affine map d -> u + al*d (16 maps) contains a full horizontal {(c,d): c in GF(4)}. Bitmask version.
GF(4) multiplication here via discrete logs (generator 2), not via the table of field.py."""
import itertools
LOG = {1: 0, 2: 1, 3: 2}; EXP = [1, 2, 3]
def mul(x, y): return 0 if x == 0 or y == 0 else EXP[(LOG[x] + LOG[y]) % 3]
bit = lambda c, d: 1 << (4 * d + c)
graphs = [sum(bit(u ^ mul(al, d), d) for d in range(4)) for al in range(4) for u in range(4)]
hor = [sum(bit(c, d) for c in range(4)) for d in range(4)]
assert len(set(graphs)) == 16
bad = 0; cnt = {}
for size in range(0, 6):
    for S in itertools.combinations(range(16), size):
        mask = sum(1 << i for i in S)
        if all(mask & g for g in graphs):
            cnt[size] = cnt.get(size, 0) + 1
            if not any(mask & h == h for h in hor): bad += 1
print("blocking sets by size:", cnt, "| without a full horizontal:", bad)
raise SystemExit(0 if bad == 0 else 1)
