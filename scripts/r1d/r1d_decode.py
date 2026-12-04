#!/usr/bin/env python3
"""Liest CaDiCaL-Ausgabe (v-Zeilen), schreibt F (ein Wort je Zeile, Ziffern durch Leerzeichen) .
Aufruf: r1d_decode.py q k solver.out F.txt"""
import sys
from itertools import product
q, k, src, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]
words = [w for w in product(range(q), repeat=k) if len(set(w)) > 1]
true = set()
for line in open(src):
    if line.startswith('v '):
        true.update(int(x) for x in line.split()[1:] if int(x) > 0)
F = [words[i - 1] for i in sorted(true) if i <= len(words)]
with open(out, 'w') as f:
    for w in F:
        f.write(' '.join(map(str, w)) + '\n')
print(len(F))
