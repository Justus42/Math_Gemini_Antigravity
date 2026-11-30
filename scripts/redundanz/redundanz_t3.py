#!/usr/bin/env python3
"""Redundanzmessung fuer t = 3 Covering Arrays (Auftrag B, 30.11.2026).

Eigenes Programm, nur numpy. Liest kanonische Arrays (RULES.md §2), keine Suche.

  redundanz_t3.py measure --q Q --v V ARRAY...
      Je Array: Histogramm der Trefferzahl je (Spaltentripel, Tupel), Anteil der genau
      einmal getroffenen Tupel, Zahl der einzeln streichbaren Zeilen (Zeilen ohne ein
      genau einmal getroffenes Tupel), Zuordnung der streichbaren Zeilen zu Repraesentanten
      (Zeile i gehoert zu Repraesentant i // q, Zeilenordnung von scripts/phase7_lift.py).

Ausgabe: JSON auf stdout.
"""
import argparse
import itertools
import json
import sys

import numpy as np


def load(path):
    a = np.loadtxt(path, dtype=np.int64, ndmin=2)
    return a


def triple_codes(a, v):
    n, k = a.shape
    trip = list(itertools.combinations(range(k), 3))
    codes = np.empty((n, len(trip)), dtype=np.int64)
    for ti, (i, j, l) in enumerate(trip):
        codes[:, ti] = a[:, i] * v * v + a[:, j] * v + a[:, l]
    return trip, codes


def counts_of(codes, v):
    n, m = codes.shape
    return np.stack([np.bincount(codes[:, ti], minlength=v ** 3) for ti in range(m)])


def measure(path, q, v):
    a = load(path)
    n, k = a.shape
    trip, codes = triple_codes(a, v)
    cnt = counts_of(codes, v)
    hist = np.bincount(cnt.ravel())
    hit = cnt[np.arange(len(trip))[None, :], codes]  # n x m: Trefferzahl des eigenen Tupels
    uniq_per_row = (hit == 1).sum(axis=1)
    removable = np.flatnonzero(uniq_per_row == 0)
    reps = {}
    for r in removable.tolist():
        reps.setdefault(r // q, []).append(r)
    total = cnt.size
    return {
        "file": path.split("/")[-1], "N": n, "k": k, "v": v, "q": q,
        "triples": len(trip), "tuples": int(total),
        "uncovered": int(hist[0]) if len(hist) else 0,
        "hist": {int(i): int(c) for i, c in enumerate(hist) if c},
        "frac_once": float((cnt == 1).sum() / total),
        "mean_hits": float(cnt.mean()),
        "removable_rows": int(len(removable)),
        "removable_reps": len(reps),
        "removable_full_blocks": sum(1 for r, rows in reps.items() if len(rows) == q),
        "removable_by_rep": {int(r): [int(x % q) for x in rows] for r, rows in sorted(reps.items())},
        "unique_tuples_per_row": {"min": int(uniq_per_row.min()), "median": float(np.median(uniq_per_row)),
                                  "max": int(uniq_per_row.max())},
    }


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("measure")
    m.add_argument("--q", type=int, required=True)
    m.add_argument("--v", type=int, required=True)
    m.add_argument("arrays", nargs="+")
    args = ap.parse_args()
    out = [measure(p, args.q, args.v) for p in args.arrays]
    json.dump(out, sys.stdout, indent=1)
    print()


if __name__ == "__main__":
    main()
