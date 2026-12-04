#!/usr/bin/env python3
"""R1-D: SAT-Kodierung ueber Projektionen ("hierarchisch").
z(K,v) fuer Spaltenmengen K mit 4 <= |K| <= k und nicht konstantes v in {0..q-1}^K:
  z(K,v) wahr <=> ein Wort aus F hat v auf K.  Variablen 1..NW sind die Woerter (|K| = k),
  in derselben Reihenfolge wie r1d_sat_encode.py (product(), nicht konstant).
(A) fuer jedes nicht konstante Tripelobjekt (J,u) und jede Spalte c ausserhalb J:
    genau ein s mit z(J+c,(u,s)).
(B) fuer jedes z(K,v), 4 <= |K| < k, und jede Spalte c ausserhalb K:
    z(K,v) <-> OR_s z(K+c,(v,s)), dazu hoechstens eines der s.
Gleichwertigkeit mit "jedes Objekt genau einmal": siehe docs/fernziel/R1_D_Q5_EXAKT.md, Abschnitt 3.
Aufruf: r1d_sat_encode_hier.py q k out.cnf [--fix w1,w2]"""
import sys
from itertools import product, combinations

def main():
    q, k, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    fix = []
    if '--fix' in sys.argv:
        fix = [w for w in sys.argv[sys.argv.index('--fix') + 1].split(',') if w]
    var = {}
    nv = 0
    full = tuple(range(k))
    for w in product(range(q), repeat=k):
        if len(set(w)) > 1:
            nv += 1; var[(full, w)] = nv
    NW = nv
    for m in range(4, k):
        for K in combinations(range(k), m):
            for v in product(range(q), repeat=m):
                if len(set(v)) > 1:
                    nv += 1; var[(K, v)] = nv
    cl = []
    def ext(K, v, c, s):
        K2 = tuple(sorted(K + (c,)))
        d = dict(zip(K, v)); d[c] = s
        return var[(K2, tuple(d[x] for x in K2))]
    def amo(lits):
        for i in range(len(lits)):
            for j in range(i + 1, len(lits)):
                cl.append(f'-{lits[i]} -{lits[j]} 0')
    # (A)
    for J in combinations(range(k), 3):
        for u in product(range(q), repeat=3):
            if len(set(u)) == 1: continue
            for c in range(k):
                if c in J: continue
                lits = [ext(J, u, c, s) for s in range(q)]
                cl.append(' '.join(map(str, lits)) + ' 0'); amo(lits)
    # (B)
    for m in range(4, k):
        for K in combinations(range(k), m):
            for v in product(range(q), repeat=m):
                if len(set(v)) == 1: continue
                z = var[(K, v)]
                for c in range(k):
                    if c in K: continue
                    lits = [ext(K, v, c, s) for s in range(q)]
                    cl.append(f'-{z} ' + ' '.join(map(str, lits)) + ' 0')
                    for l in lits: cl.append(f'-{l} {z} 0')
                    amo(lits)
    for w in fix:
        cl.append(f'{var[(full, tuple(int(ch) for ch in w))]} 0')
    with open(out, 'w') as f:
        f.write(f'p cnf {nv} {len(cl)}\n'); f.write('\n'.join(cl)); f.write('\n')
    print(f'q={q} k={k} words={NW} vars={nv} clauses={len(cl)} fix={fix}', file=sys.stderr)

if __name__ == '__main__':
    main()
