#!/usr/bin/env python3
"""Stage 1 of Ansatz A (R1-BAUPLAN): choose column q+2 over the RS-OA.

For every old column pair (i, j) and value class (a, b) the q rows of the class
should carry distinct new values; missing(i, j) = sum over classes of
(q - #distinct). An extra row covers at most one missing triple per pair, so
E >= max_{ij} missing(i, j). Objective: W * max + sum (W = 100000).

usage: col_opt.py Q IN OUT SEED SECONDS [mode] [obj]   mode: free | g (f = g(beta, gamma)); obj: max | sq (sum of squares) | neq (missing on classes a != b first)
"""
import random
import sys
import time
from itertools import combinations


def main():
    q, fin, fout, seed, secs = int(sys.argv[1]), sys.argv[2], sys.argv[3], int(sys.argv[4]), float(sys.argv[5])
    mode = sys.argv[6] if len(sys.argv) > 6 else "free"
    global OBJ
    OBJ = sys.argv[7] if len(sys.argv) > 7 else "max"
    rnd = random.Random(seed)
    rows = [list(map(int, l.split()))[: q + 1] for l in open(fin) if l.strip()]
    N = len(rows)
    pairs = list(combinations(range(q + 1), 2))
    P = len(pairs)
    cls = [[pi * q * q + r[i] * q + r[j] for pi, (i, j) in enumerate(pairs)] for r in rows]
    # groups: index of variable per row
    if mode == "g":
        var = [(r // q) % q * q + r % q for r in range(N)]  # (beta, gamma) ; row index = al*q^2+be*q+ga
        nv = q * q
    else:
        var = list(range(N))
        nv = N
    members = [[] for _ in range(nv)]
    for r in range(N):
        members[var[r]].append(r)
    f = [rnd.randrange(q) for _ in range(nv)]
    cc = [[0] * q for _ in range(P * q * q)]
    miss = [0] * P
    for r in range(N):
        for c in cls[r]:
            cc[c][f[var[r]]] += 1
    for c in range(P * q * q):
        miss[c // (q * q)] += sum(1 for x in cc[c] if x == 0)
    W = 100000

    eqcls = [((c % (q * q)) // q) == (c % q) for c in range(P * q * q)]
    missneq = [0]
    for c in range(P * q * q):
        if not eqcls[c]:
            missneq[0] += sum(1 for x in cc[c] if x == 0)

    def obj():
        if OBJ == "neq":
            return 1000 * missneq[0] + sum(miss)
        return W * max(miss) + sum(miss) if OBJ == "max" else sum(x * x for x in miss)

    cur = obj()
    best, bestf = cur, f[:]
    T = {"max": 50.0, "sq": 2000.0, "neq": 3000.0}[OBJ]
    t0 = time.time()
    it = 0
    while time.time() - t0 < secs:
        it += 1
        v = rnd.randrange(nv)
        old, new = f[v], rnd.randrange(q)
        if new == old:
            continue
        ch = []
        for r in members[v]:
            for c in cls[r]:
                p = c // (q * q)
                x = cc[c]
                x[old] -= 1
                if x[old] == 0:
                    miss[p] += 1
                    if not eqcls[c]:
                        missneq[0] += 1
                if x[new] == 0:
                    miss[p] -= 1
                    if not eqcls[c]:
                        missneq[0] -= 1
                x[new] += 1
                ch.append(c)
        nw = obj()
        d = nw - cur
        if d <= 0 or rnd.random() < pow(2.718281828, -d / T):
            f[v] = new
            cur = nw
            if cur < best:
                best, bestf = cur, f[:]
        else:
            for c in reversed(ch):
                p = c // (q * q)
                x = cc[c]
                x[new] -= 1
                if x[new] == 0:
                    miss[p] += 1
                    if not eqcls[c]:
                        missneq[0] += 1
                if x[old] == 0:
                    miss[p] -= 1
                    if not eqcls[c]:
                        missneq[0] -= 1
                x[old] += 1
        T = max(0.3, T * 0.99995)
    with open(fout, "w") as fo:
        for r in range(N):
            fo.write(" ".join(map(str, rows[r] + [bestf[var[r]]])) + "\n")
    print(f"best obj={best} iters={it} (neq: 1000*missing_on_a!=b + missing_total)")


if __name__ == "__main__":
    main()
