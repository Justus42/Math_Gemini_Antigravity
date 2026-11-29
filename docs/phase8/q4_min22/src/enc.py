#!/usr/bin/env python3
"""CNF: is there a list R of at most m representatives (c,d,a,b) in GF(q)^4 such that M(R) is a CA(.;2,q+2,q)?
M(R) as in scripts/phase7_lift.py of the project: row of (c,d,a,b) = (c + al*d for al = 0..q-1), a, b.
Variable x(c,d,a,b) = 1 + ((c*q + d)*q + a)*q + b. Coverage clauses come straight from the definition:
for every pair of columns i<j and every pair of symbols (s,s2) one clause over all representatives whose row
shows (s,s2) in columns (i,j). Cardinality: Sinz sequential counter for sum(x) <= m.
Usage: enc.py q m [--fix0] > file.cnf     (--fix0 adds the unit clause x(0,0,0,0))"""
import sys, itertools
from field import tables

def var(q, c, d, a, b): return 1 + ((c * q + d) * q + a) * q + b

def coverage(q):
    add, mul = tables(q)
    reps = list(itertools.product(range(q), repeat=4))
    rows = {r: [add[r[0]][mul[al][r[1]]] for al in range(q)] + [r[2], r[3]] for r in reps}
    cl = []
    for i, j in itertools.combinations(range(q + 2), 2):
        for s in range(q):
            for s2 in range(q):
                cl.append([var(q, *r) for r in reps if rows[r][i] == s and rows[r][j] == s2])
    return cl

def atmost(xs, k, top):
    """Sinz 2005 LT_{n,k}; returns (clauses, new top variable)."""
    n = len(xs); cl = []
    if k >= n: return cl, top
    s = [[top + 1 + i * k + j for j in range(k)] for i in range(n - 1)]; top += (n - 1) * k
    cl.append([-xs[0], s[0][0]])
    for j in range(1, k): cl.append([-s[0][j]])
    for i in range(1, n - 1):
        cl.append([-xs[i], s[i][0]]); cl.append([-s[i - 1][0], s[i][0]])
        for j in range(1, k):
            cl.append([-xs[i], -s[i - 1][j - 1], s[i][j]]); cl.append([-s[i - 1][j], s[i][j]])
        cl.append([-xs[i], -s[i - 1][k - 1]])
    cl.append([-xs[n - 1], -s[n - 2][k - 1]])
    return cl, top

def main():
    q, m = int(sys.argv[1]), int(sys.argv[2])
    cl = coverage(q)
    if any(len(c) == 0 for c in cl): raise SystemExit("empty coverage clause")
    card, top = atmost(list(range(1, q ** 4 + 1)), m, q ** 4)
    cl += card
    if "--fix0" in sys.argv: cl.append([var(q, 0, 0, 0, 0)])
    out = [f"p cnf {top} {len(cl)}"] + [" ".join(map(str, c)) + " 0" for c in cl]
    sys.stdout.write("\n".join(out) + "\n")

if __name__ == "__main__": main()
