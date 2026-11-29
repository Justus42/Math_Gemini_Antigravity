#!/usr/bin/env python3
"""Vergleich zweizeiliger CPHF(2; k, q, 6): projektive Invarianten je Zeile (nur Standardbibliothek).

  python3 scripts/pruefer/cphf_hyperebenen_invariante.py FAMILIE1 q1 [FAMILIE2 q2 ...]

Benutzt in docs/phase9/CPHF_T6_EINREICHUNG.md §4 (Vergleich mit Bais Familien aus
chrispbsmolen/ca-tools, submissions/bai-xundi-2026-11-cphf/).
Liest ca-tools-Familiendateien (q prim, Vektoren in Basis q, hoechste Stelle zuerst).
Invarianten je Zeile: (1) max. Punktzahl in einer Hyperebene von PG(5,q),
(2) Zahl der Hyperebenen mit dieser Punktzahl, (3) Zahl abhaengiger 6-Mengen.
Diese Groessen sind unter einem Basiswechsel je Zeile, Skalierung einzelner Vektoren und
Spaltenpermutation invariant; Streichen von Spalten kann sie nur verkleinern."""
import itertools, sys

def read(path, q):
    rows = []
    for ln in open(path):
        if ln.startswith("#") or not ln.strip():
            continue
        row = []
        for x in map(int, ln.split()):
            v = []
            for _ in range(6):
                v.append(x % q); x //= q
            row.append(v[::-1])
        rows.append(row)
    return rows

def rank(vs, q):
    m = [list(v) for v in vs]; r = 0
    for c in range(6):
        p = next((i for i in range(r, len(m)) if m[i][c]), None)
        if p is None: continue
        m[r], m[p] = m[p], m[r]
        iv = pow(m[r][c], q - 2, q); m[r] = [x * iv % q for x in m[r]]
        for i in range(len(m)):
            if i != r and m[i][c]:
                f = m[i][c]; m[i] = [(x - f * y) % q for x, y in zip(m[i], m[r])]
        r += 1
    return r

def normal(vs, q):
    """Normalenvektor der Hyperebene durch 5 unabhaengige Vektoren (Kern der 5x6-Matrix)."""
    m = [list(v) for v in vs]; piv = []; r = 0
    for c in range(6):
        p = next((i for i in range(r, 5) if m[i][c]), None)
        if p is None: continue
        m[r], m[p] = m[p], m[r]
        iv = pow(m[r][c], q - 2, q); m[r] = [x * iv % q for x in m[r]]
        for i in range(5):
            if i != r and m[i][c]:
                f = m[i][c]; m[i] = [(x - f * y) % q for x, y in zip(m[i], m[r])]
        piv.append(c); r += 1
    free = [c for c in range(6) if c not in piv][0]
    n = [0] * 6; n[free] = 1
    for i, c in enumerate(piv):
        n[c] = (-m[i][free]) % q
    s = next(x for x in n if x); iv = pow(s, q - 2, q)
    return tuple(x * iv % q for x in n)

def invariants(row, q):
    k = len(row); hyp = {}
    for S in itertools.combinations(range(k), 5):
        vs = [row[i] for i in S]
        if rank(vs, q) < 5: continue
        h = normal(vs, q)
        if h not in hyp:
            hyp[h] = sum(1 for v in row if sum(a * b for a, b in zip(h, v)) % q == 0)
    mx = max(hyp.values())
    dep = sum(1 for T in itertools.combinations(range(k), 6) if rank([row[i] for i in T], q) < 6)
    return mx, sum(1 for c in hyp.values() if c == mx), dep

for path, q in zip(sys.argv[1::2], map(int, sys.argv[2::2])):
    rows = read(path, q)
    print(path.split("/")[-1], "k =", len(rows[0]))
    for i, row in enumerate(rows):
        print("  Zeile", i + 1, "max Punkte je Hyperebene, Anzahl solcher, abhaengige 6-Mengen:", invariants(row, q))
