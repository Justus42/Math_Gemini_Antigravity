#!/usr/bin/env python3
"""P8-PILOT: verify_independent.py in Teilen (Shards), ohne den Verifier zu aendern.

Importiert verifiers/verify_independent.py unveraendert, prueft das Array mit dessen
parse_and_validate_array und laesst dessen verify_coverage nur ueber die Spaltenmengen
mit Index i = s (mod S) in der Reihenfolge von itertools.combinations(range(k), t) laufen.
Dazu werden im Modul nur `itertools.combinations` (Teilfolge) und `math.comb` (Zahl der
Mengen im Shard, fuer die interne Zaehlprobe) ersetzt. Die Shards s = 0..S-1 zerlegen die
Menge aller C(k, t) Spaltenmengen; jeder Shard gibt Anzahl und SHA-256 seiner Indexliste aus.

Aufruf (Repo-Wurzel):
  python3 scripts/p8pilot/vi_shard.py FILE t v N k s S
Exit 0 = alle Mengen des Shards gedeckt, 1 = Luecken, 2 = Formatfehler.
"""
import hashlib
import importlib.util
import itertools as _it
import math as _math
import os
import pathlib
import sys
import time
import types

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
spec = importlib.util.spec_from_file_location("vi", os.path.join(REPO, "verifiers", "verify_independent.py"))
vi = importlib.util.module_from_spec(spec)
spec.loader.exec_module(vi)

f, t, v, n, k, s, S = sys.argv[1], *map(int, sys.argv[2:8])
start = time.perf_counter()
try:
    rows, n_read, k_read = vi.parse_and_validate_array(path=pathlib.Path(f), t=t, v=v, expected_n=n, expected_k=k)
except ValueError as exc:
    print(f"FAILED (VALIDATION): {exc}", file=sys.stderr)
    sys.exit(2)

idx = [i for i in range(_math.comb(k, t)) if i % S == s]
h = hashlib.sha256(",".join(map(str, idx)).encode()).hexdigest()


def comb_shard(iterable, r):
    for i, c in enumerate(_it.combinations(iterable, r)):
        if i % S == s:
            yield c


vi.itertools = types.SimpleNamespace(combinations=comb_shard, product=_it.product)
vi.math = types.SimpleNamespace(comb=lambda a, b: len(idx))
checked, incomplete, missing, ex = vi.verify_coverage(rows=rows, t=t, k=k_read, v=v, max_examples=3)
el = time.perf_counter() - start
print(f"shard {s}/{S}: N={n_read} k={k_read} t={t} v={v} sets={checked} (expected {len(idx)}) "
      f"index_sha256={h} incomplete={incomplete} missing={missing} examples={ex} [elapsed {el:.1f}s]")
sys.exit(0 if missing == 0 and checked == len(idx) else 1)
