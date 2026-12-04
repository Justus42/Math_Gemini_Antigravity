#!/usr/bin/env python3
"""R1-D: SAT-Kodierung "genau eins je nicht konstantem Tripelobjekt".
Variable i+1 <-> i-tes nicht konstante Wort in {0..q-1}^k (lexikografisch, product()).
Objekt (J,u): J Spaltentripel (aufsteigend), u nicht konstantes Symboltripel.
ALO: eine Klausel mit allen q^(k-3) Woertern des Objekts; AMO: sequentieller Zaehler (Sinz).
Optional --fix WORT[,WORT...]: Einheitsklauseln (Fall einer Fallunterscheidung).
Aufruf: r1d_sat_encode.py q k out.cnf [--fix 0010000,...]
"""
import sys
from itertools import product, combinations

def main():
    q, k, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    fix = []
    if '--fix' in sys.argv:
        fix = [w for w in sys.argv[sys.argv.index('--fix') + 1].split(',') if w]
    words = [w for w in product(range(q), repeat=k) if len(set(w)) > 1]
    idx = {w: i + 1 for i, w in enumerate(words)}
    nv = len(words)
    clauses = []
    for J in combinations(range(k), 3):
        rest = [c for c in range(k) if c not in J]
        for u in product(range(q), repeat=3):
            if len(set(u)) == 1:
                continue
            lits = []
            for r in product(range(q), repeat=k - 3):
                w = [0] * k
                for c, s in zip(J, u):
                    w[c] = s
                for c, s in zip(rest, r):
                    w[c] = s
                lits.append(idx[tuple(w)])
            clauses.append(' '.join(map(str, lits)) + ' 0')
            n = len(lits)
            s0 = nv  # Hilfsvariablen s_1..s_{n-1} = s0+1..s0+n-1
            nv += n - 1
            clauses.append(f'-{lits[0]} {s0+1} 0')
            for i in range(1, n - 1):
                x, si, sp = lits[i], s0 + i + 1, s0 + i
                clauses.append(f'-{x} {si} 0')
                clauses.append(f'-{sp} {si} 0')
                clauses.append(f'-{x} -{sp} 0')
            clauses.append(f'-{lits[-1]} -{s0+n-1} 0')
    for w in fix:
        clauses.append(f'{idx[tuple(int(ch) for ch in w)]} 0')
    with open(out, 'w') as f:
        f.write(f'p cnf {nv} {len(clauses)}\n')
        f.write('\n'.join(clauses))
        f.write('\n')
    print(f'q={q} k={k} words={len(words)} vars={nv} clauses={len(clauses)} fix={fix}', file=sys.stderr)

if __name__ == '__main__':
    main()
