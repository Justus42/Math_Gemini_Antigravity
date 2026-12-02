#!/usr/bin/env python3
"""DRAT-verifizierte 2D-3-Spalten-Klassifikation fuer q = 3 (Groessen 12 und 13).

Prueft fuer q = 3, 2D-Modell M(R) mit allen drei Zusatzspalten (a, b, c) gleichzeitig:
  1. Groesse 12 (7 Multiplizitaetsbahnen mod AG(2,3)-Symmetriegruppe der Ordnung 108):
     Alle 7/7 Bahnen sind UNSAT mit drat-trim-Zertifikat => m_{2,3}(3) >= 13.
     (Unabhaengige Gegenprobe zur erschoepfenden Python-Aufzaehlung in check_m23_q3.py.)
  2. Groesse 13 (14 Multiplizitaetsbahnen):
     Genau 5 Bahnen sind UNSAT mit drat-trim-Zertifikat, genau 9 Bahnen sind SAT (= SAT_13).
"""
from __future__ import annotations

import argparse
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m3_sat import CNFBuilder, solve_cnf  # noqa: E402

PTS2 = [(y, z) for y in range(3) for z in range(3)]
LINES2 = [[(y, z) for y, z in PTS2 if (y + al * z) % 3 == h] for al in range(3) for h in range(3)]
SYMS2 = [
    [((a * y + b * z + c) % 3) * 3 + ((d * z + e) % 3) for y, z in PTS2]
    for a in (1, 2)
    for b in range(3)
    for c in range(3)
    for d in (1, 2)
    for e in range(3)
]


def gen_mults(n_pts: int, total: int):
    if n_pts == 1:
        yield (total,)
        return
    for v in range(1, total - n_pts + 2):
        for rest in gen_mults(n_pts - 1, total - v):
            yield (v,) + rest


def get_orbits(total: int) -> list[tuple[int, ...]]:
    seen = set()
    res = []
    for mult in gen_mults(9, total):
        canon = min(tuple(mult[p] for p in perm) for perm in SYMS2)
        if canon not in seen:
            seen.add(canon)
            res.append(canon)
    return sorted(res)


def check_orbit_2d(w: tuple[int, ...], cadical: str, drat_trim: str) -> tuple[str, float, str]:
    c = CNFBuilder()
    x = {(p, a, b, cc): c.new_var() for p in PTS2 for a in range(3) for b in range(3) for cc in range(3)}
    for p in PTS2:
        c.add([x[p, a, b, cc] for a in range(3) for b in range(3) for cc in range(3)])
    for line in LINES2:
        for s in range(3):
            c.add([x[p, s, b, cc] for p in line for b in range(3) for cc in range(3)])
            c.add([x[p, a, s, cc] for p in line for a in range(3) for cc in range(3)])
            c.add([x[p, a, b, s] for p in line for a in range(3) for b in range(3)])
    for s1 in range(3):
        for s2 in range(3):
            c.add([x[p, s1, s2, cc] for p in PTS2 for cc in range(3)])
            c.add([x[p, s1, b, s2] for p in PTS2 for b in range(3)])
            c.add([x[p, a, s1, s2] for p in PTS2 for a in range(3)])
    for i2, p in enumerate(PTS2):
        c.add_at_most([x[p, a, b, cc] for a in range(3) for b in range(3) for cc in range(3)], w[i2])
    # Unabhaengige Symbolumbenennung S_3^3 an Punkt (0, 0) (hat Multiplizitaet >= 1 nach Typ 0)
    c.add([x[PTS2[0], 0, 0, 0]])

    st, dt, _sol, info = solve_cnf(
        c, x, cadical, 30.0, drat_path="/tmp/prove_2d_q3.drat", drat_trim=drat_trim
    )
    if os.path.exists("/tmp/prove_2d_q3.drat"):
        os.unlink("/tmp/prove_2d_q3.drat")
    return st, dt, info


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--cadical", default="/tmp/cadical/build/cadical")
    ap.add_argument("--drat-trim", default="/tmp/drat-trim/drat-trim")
    args = ap.parse_args()

    t0 = time.time()
    for total in (12, 13):
        orbs = get_orbits(total)
        sat_cnt = 0
        unsat_cnt = 0
        print(f"=== 2D 3-Spalten Groesse {total}: {len(orbs)} Bahnen ===", flush=True)
        for idx, w in enumerate(orbs):
            st, dt, info = check_orbit_2d(w, args.cadical, args.drat_trim)
            if st == "SAT":
                sat_cnt += 1
            elif st == "UNSAT" and info == "DRAT_VERIFIED":
                unsat_cnt += 1
            else:
                sys.exit(f"UNEXPECTED {total} case {idx}: {st} {info}")
            print(f"  case {idx:2d} w={w} | {st:5s} {dt:6.3f}s {info if st == 'UNSAT' else ''}", flush=True)
        print(f"SUMMARY size={total}: SAT={sat_cnt}, DRAT_VERIFIED_UNSAT={unsat_cnt}/{len(orbs)}", flush=True)
    print(f"TOTAL wall={time.time() - t0:.2f}s")


if __name__ == "__main__":
    main()
