#!/usr/bin/env python3
"""Tests the cardinality encoding of enc.py with CaDiCaL:
(1) exhaustive, n = 8, k = 1..8 (k = 0 is outside the encoder): the clauses plus units fixing x are satisfiable iff sum(x) <= k;
(2) n = 256, k = 21: 60 random x with exactly 21 ones are satisfiable, 60 with exactly 22 ones are not."""
import sys, itertools, random, subprocess, tempfile, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from enc import atmost
CAD = sys.argv[1]
def sat(cl, top):
    with tempfile.NamedTemporaryFile("w", suffix=".cnf", delete=False) as f:
        f.write(f"p cnf {top} {len(cl)}\n" + "".join(" ".join(map(str, c)) + " 0\n" for c in cl)); name = f.name
    rc = subprocess.run([CAD, "-q", name], capture_output=True).returncode; os.unlink(name)
    assert rc in (10, 20); return rc == 10
bad = 0; n = 8
for k in range(1, n + 1):
    card, top = atmost(list(range(1, n + 1)), k, n)
    for bits in itertools.product((0, 1), repeat=n):
        units = [[i + 1] if b else [-(i + 1)] for i, b in enumerate(bits)]
        if sat(card + units, max(top, n)) != (sum(bits) <= k): bad += 1
print("exhaustive n=8: mismatches", bad)
random.seed(1); n, k = 256, 21; card, top = atmost(list(range(1, n + 1)), k, n); bad2 = 0
for w, want in ((21, True), (22, False)):
    for _ in range(60):
        ones = set(random.sample(range(1, n + 1), w))
        units = [[i] if i in ones else [-i] for i in range(1, n + 1)]
        if sat(card + units, top) != want: bad2 += 1
print("random n=256 k=21: mismatches", bad2)
sys.exit(0 if bad == 0 and bad2 == 0 else 1)
