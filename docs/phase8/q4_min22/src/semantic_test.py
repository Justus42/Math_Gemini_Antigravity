#!/usr/bin/env python3
"""Compares the case CNFs of cases.py with a direct evaluation written separately.
For random lists R (variants of the project's Phase 6A list with 22 representatives, moved by the symmetries of
the case split into case a1_b01), random bounds m in {22, 23, 24} and random cases: CNF + units for R is
satisfiable  <=>  R is valid, |R| <= m, at most 5 representatives each with a=0, a=1, b=0, b=1, and the four
'full horizontal' conditions hold. Usage: semantic_test.py cadical n_samples"""
import sys, os, random, subprocess, tempfile, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cases import case
CAD, NS = sys.argv[1], int(sys.argv[2]); q = 4
LOG = {1: 0, 2: 1, 3: 2}; EXP = [1, 2, 3]
def mul(x, y): return 0 if x == 0 or y == 0 else EXP[(LOG[x] + LOG[y]) % 3]
def valid(Rs):
    rows = [[c ^ mul(al, d) for al in range(4)] + [a, b] for (c, d, a, b) in Rs]
    return all(len({(r[i], r[j]) for r in rows}) == 16 for i in range(6) for j in range(i + 1, 6))
def direct(Rs, X, E, F, m):
    Rs = set(Rs)
    if not valid(Rs) or len(Rs) > m: return False
    if any(sum(1 for r in Rs if r[2] == s) > 5 for s in (0, 1)): return False
    if any(sum(1 for r in Rs if r[3] == t) > 5 for t in (0, 1)): return False
    fa = lambda s, d: all(any((c, d, s, b) in Rs for b in range(4)) for c in range(4))
    fb = lambda t, d: all(any((c, d, a, t) in Rs for a in range(4)) for c in range(4))
    return fa(0, 0) and fa(1, X) and fb(0, E) and fb(1, F)
def sat(top, cl, Rs):
    pos = {1 + ((c * q + d) * q + a) * q + b for (c, d, a, b) in Rs}
    units = [[v] if v in pos else [-v] for v in range(1, 257)]
    with tempfile.NamedTemporaryFile("w", suffix=".cnf", delete=False) as f:
        f.write(f"p cnf {top} {len(cl) + 256}\n" + "".join(" ".join(map(str, c)) + " 0\n" for c in cl + units)); name = f.name
    rc = subprocess.run([CAD, "-q", name], capture_output=True).returncode; os.unlink(name)
    assert rc in (10, 20); return rc == 10
# Phase 6A list (scripts/phase7_lift.py, known_reps): (c,d,d,min(c,d)) for all c,d and (c,d,c,d) for c<d
base = [(c, d, d, min(c, d)) for c in range(4) for d in range(4)] + [(c, d, c, d) for d in range(4) for c in range(d)]
sa = {3: 0, 2: 1, 1: 2, 0: 3}; sb = {3: 0, 2: 1, 1: 2, 0: 3}
L0 = [(c, d ^ 3, sa[a], sb[b]) for (c, d, a, b) in base]
assert valid(L0) and direct(L0, 1, 0, 1, 22), "normalised Phase 6A list must lie in case a1_b01"
random.seed(7); cache = {}; mism = 0; true_cases = 0
allreps = list(itertools.product(range(4), repeat=4))
for it in range(NS):
    Rs = set(L0); kind = random.randrange(5)
    if kind == 1: Rs.discard(random.choice(sorted(Rs)))
    if kind in (2, 3): Rs |= set(random.sample(allreps, random.randrange(1, 3)))
    if kind == 3: Rs |= {r for r in random.sample(allreps, 6) if r[2] > 1 and r[3] > 1}
    if kind == 4: Rs = {(c, d ^ 1, a, b) for (c, d, a, b) in Rs}
    m = random.choice((22, 23, 24)); X, E, F = (1, 0, 1) if random.random() < 0.7 else (random.randrange(2), random.randrange(4), random.randrange(4))
    key = (X, E, F, m)
    if key not in cache: cache[key] = case(X, E, F, m)
    want = direct(Rs, X, E, F, m); got = sat(*cache[key], Rs)
    true_cases += want; mism += (want != got)
print(f"samples {NS}, true cases {true_cases}, mismatches {mism}")
sys.exit(0 if mism == 0 and true_cases > 0 else 1)
