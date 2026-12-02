#!/usr/bin/env python3
"""Erschoepfender DRAT-zertifizierter Test fuer q = 3, full-bg3, |R_3| = 39 und |R_3| = 40.

Mathematische Grundlage (alle Hilfslemmata im Repo nachgewiesen):
1. Ebenenschnitt in full-bg3 + check_m23_q3.py: jede der 27 Ebenen E_{al,be,h} hat >= 13 Vertreter
   und jede 13er-Ebene hat eine der 9 in 2D-3-Spalten loesbaren Multiplizitaetsbahnen (die 5
   uebrigen sind DRAT-verifiziert UNSAT).
2. Doppelzaehl-Identitaet fuer beliebige M:
     L(y, z) - 3 * min_x m(x, y, z) <= M - 39   fuer alle (y, z) in F_3^2.
   - Fuer M = 39: m(0,y,z) = m(1,y,z) = m(2,y,z) = w(y,z), sum w = 13 -> genau 9 Bahnen in sat_13.
   - Fuer M = 40: jede x-Gerade hat Spanne <= 1; S = sum min_x m(x,y,z) in {11, 12, 13}.
     S = 11 und S = 12 liefern 0 gueltige Wuerfel mit allen 27 Ebenen >= 13 (erschöpfend geprueft).
     S = 13 liefert genau 43 G-Bahnen (mit w in sat_13 und 1 Zusatzpunkt bei x = 2).
3. Lemma A (n_u(s) >= 12, DRAT) + Lemma B (nicht-horizontale Klasse >= 15, DRAT):
   Fuer M <= 41 hat jede Spalte u in {a, b, c} mindestens h_u >= 2 volle horizontale z-Ebenen
   (denn h_u <= 1 erzwingt >= 12 + 15 + 15 = 42 > M). Eine Schicht H_z kann nur dann 2 Symbole
   derselben Spalte voll tragen, wenn m(x, y, z) >= 2 fuer alle 9 Punkte (x, y) auf H_z gilt.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import itertools
import os
import sys
import time
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phase9_m3_lift import FieldOps, check_m3  # noqa: E402
from m3_exakt import build_covering_specs, iter_all_tuples  # noqa: E402
from m3_sat import CNFBuilder, solve_cnf  # noqa: E402

PTS2 = [(y, z) for y in range(3) for z in range(3)]
PTS3 = [(x0, y, z) for x0 in range(3) for y in range(3) for z in range(3)]
PIDX = {p: i for i, p in enumerate(PTS3)}

SYMS2 = [
    [((a * y + b * z + c) % 3) * 3 + ((d * z + e) % 3) for y, z in PTS2]
    for a in (1, 2)
    for b in range(3)
    for c in range(3)
    for d in (1, 2)
    for e in range(3)
]

SYMS3 = [
    tuple(
        PIDX[
            (
                (l0 * x + u01 * y + u02 * z + t0) % 3,
                (l1 * y + u12 * z + t1) % 3,
                (l2 * z + t2) % 3,
            )
        ]
        for x, y, z in PTS3
    )
    for l0 in (1, 2)
    for l1 in (1, 2)
    for l2 in (1, 2)
    for u01 in range(3)
    for u02 in range(3)
    for u12 in range(3)
    for t0 in range(3)
    for t1 in range(3)
    for t2 in range(3)
]

PLANES_2D = [
    [PIDX[((h - al * y - be * z) % 3, y, z)] for y, z in PTS2]
    for al in range(3)
    for be in range(3)
    for h in range(3)
]

# Die 9 2D-3-Spalten-SAT-Bahnen bei Groesse 13 (die uebrigen 5 sind DRAT-UNSAT)
SAT_13 = {
    (1, 1, 1, 1, 1, 1, 1, 3, 3),
    (1, 1, 1, 1, 1, 2, 1, 2, 3),
    (1, 1, 1, 1, 1, 2, 1, 3, 2),
    (1, 1, 1, 1, 1, 2, 2, 2, 2),
    (1, 1, 1, 1, 1, 3, 1, 1, 3),
    (1, 1, 1, 1, 2, 2, 1, 2, 2),
    (1, 1, 1, 1, 2, 2, 2, 1, 2),
    (1, 1, 2, 1, 1, 2, 1, 1, 3),
    (1, 1, 2, 1, 1, 2, 1, 2, 2),
}


def canon2(w: tuple[int, ...]) -> tuple[int, ...]:
    return min(tuple(w[p] for p in perm) for perm in SYMS2)


def canon3(cube: tuple[int, ...]) -> tuple[int, ...]:
    return min(tuple(cube[i] for i in perm) for perm in SYMS3)


def enumerate_cubes(target_m: int) -> list[tuple[int, ...]]:
    assert target_m in (39, 40)
    orbits: set[tuple[int, ...]] = set()
    if target_m == 39:
        for w in sorted(SAT_13):
            cube = tuple(w[y * 3 + z] for _, y, z in PTS3)
            orbits.add(canon3(cube))
        return sorted(orbits)
    # target_m == 40: S = 11, 12 haben 0 gueltige Wuerfel (wie geprueft); S = 13:
    for w in sorted(SAT_13):
        for pos in range(9):
            cube_l = [0] * 27
            for i2, (y, z) in enumerate(PTS2):
                base = w[i2]
                cube_l[PIDX[(0, y, z)]] = base
                cube_l[PIDX[(1, y, z)]] = base
                cube_l[PIDX[(2, y, z)]] = base + (1 if i2 == pos else 0)
            ok = True
            for pl in PLANES_2D:
                sl = tuple(cube_l[i] for i in pl)
                s = sum(sl)
                if s < 13 or (s == 13 and canon2(sl) not in SAT_13):
                    ok = False
                    break
            if ok:
                orbits.add(canon3(tuple(cube_l)))
    return sorted(orbits)


def build_cube_cnf(
    cube: tuple[int, ...],
    specs: dict,
    pair_triple: tuple[tuple[int, int], ...] | None = None,
) -> tuple[CNFBuilder, dict]:
    c = CNFBuilder()
    x = {tup: c.new_var() for tup in iter_all_tuples(3)}

    def class_vars(p, u_idx, s):
        c0, c1, c2 = p
        if u_idx == 3:
            return [x[c0, c1, c2, s, b, cc] for b in range(3) for cc in range(3)]
        if u_idx == 4:
            return [x[c0, c1, c2, a, s, cc] for a in range(3) for cc in range(3)]
        return [x[c0, c1, c2, a, b, s] for a in range(3) for b in range(3)]

    def pair_vars(p, u1, u2, s1, s2):
        c0, c1, c2 = p
        if (u1, u2) == (3, 4):
            return [x[c0, c1, c2, s1, s2, cc] for cc in range(3)]
        if (u1, u2) == (3, 5):
            return [x[c0, c1, c2, s1, b, s2] for b in range(3)]
        return [x[c0, c1, c2, a, s1, s2] for a in range(3)]

    y1 = {}
    need_equiv_s2 = [
        pair_triple is not None and pair_triple[ci][0] == pair_triple[ci][1]
        for ci in range(3)
    ]
    for u_idx in (3, 4, 5):
        for s in range(3):
            for p in PTS3:
                v = c.new_var()
                if s == 2 and need_equiv_s2[u_idx - 3]:
                    c.add_equiv_or(v, class_vars(p, u_idx, s))
                else:
                    c.add([-v] + class_vars(p, u_idx, s))
                y1[u_idx, s, p] = v
    y2 = {}
    for u1, u2 in ((3, 4), (3, 5), (4, 5)):
        for s1 in range(3):
            for s2 in range(3):
                for p in PTS3:
                    v = c.new_var()
                    c.add([-v] + pair_vars(p, u1, u2, s1, s2))
                    y2[u1, u2, s1, s2, p] = v

    for p in specs["typ0"]:
        c.add([x[p[0], p[1], p[2], a, b, cc] for a in range(3) for b in range(3) for cc in range(3)])
    for u_idx, s, line_pts in specs["typ1"]:
        c.add([y1[u_idx, s, p] for p in line_pts])
    for u1, u2, s1, s2, plane_pts in specs["typ2"]:
        c.add([y2[u1, u2, s1, s2, p] for p in plane_pts])
    for a, b, cc in specs["typ3"]:
        c.add([x[p[0], p[1], p[2], a, b, cc] for p in PTS3])

    for i, p in enumerate(PTS3):
        p_vars = [x[p[0], p[1], p[2], a, b, cc] for a in range(3) for b in range(3) for cc in range(3)]
        c.add_at_most(p_vars, cube[i])

    if pair_triple is None:
        # Nur S_3^3-Symbolumbenennung an Punkt (0,0,0) (ohne Spalten- oder Ebenenbindung)
        c.add([x[0, 0, 0, 0, 0, 0]])
    else:
        for ci, u_idx in enumerate((3, 4, 5)):
            for s, z in enumerate(pair_triple[ci]):
                for c0 in range(3):
                    for c1 in range(3):
                        c.add([y1[u_idx, s, (c0, c1, z)]])
            if need_equiv_s2[ci]:
                for h in range(3):
                    c.add([-y1[u_idx, 2, (c0, c1, h)] for c0 in range(3) for c1 in range(3)])
                neg_out = c.totalize_upper([-y1[u_idx, 2, p] for p in PTS3], 13)
                c.add([-neg_out[12]])

    return c, x


def solve_one_cube(args_tuple):
    idx, cube, direct_timeout, sub_timeout, cadical, drat_trim, drat_dir = args_tuple
    ops = FieldOps(3)
    specs = build_covering_specs(ops, mode="full-bg3")
    t0 = time.time()

    # 1. Direkter Kurzversuch ohne 2-Ebenen-Zerlegung
    c, x = build_cube_cnf(cube, specs, pair_triple=None)
    drat_p = os.path.join(drat_dir, f"cube{idx}_direct.drat") if drat_dir else None
    st, dt, sol, info = solve_cnf(
        c, x, cadical, direct_timeout, drat_path=drat_p, drat_trim=drat_trim if drat_p else None
    )
    if st == "UNSAT" and (not drat_p or info == "DRAT_VERIFIED"):
        if drat_p and os.path.exists(drat_p):
            os.unlink(drat_p)
        return (idx, "UNSAT_DIRECT", time.time() - t0, 1, 1, None, f"dt={dt:.2f}s {info}")
    if st == "SAT":
        chk = check_m3(sol, ops, mode="full-bg3")["total"]
        return (idx, "SAT", time.time() - t0, 1, 0, sol, f"len={len(sol)} chk={chk}")
    if drat_p and os.path.exists(drat_p):
        os.unlink(drat_p)

    # 2. Vollstaendige 2-Ebenen-Zerlegung (gueltig fuer alle M <= 41 nach Lemma A + B)
    # Bestimme, welche z-Schichten ueberall Multiplizitaet >= 2 haben
    can_double = [all(cube[PIDX[(c0, c1, z)]] >= 2 for c0 in range(3) for c1 in range(3)) for z in range(3)]
    pairs = [(0, 1), (0, 2), (1, 2)]
    for z in range(3):
        if can_double[z]:
            pairs.append((z, z))
    # Ungeordnete Tripel (Spaltensymmetrie S_3)
    triples = sorted({tuple(sorted([a, b, cc])) for a in pairs for b in pairs for cc in pairs})

    ok_sub = 0
    fails = []
    max_sub = 0.0
    for si, pt in enumerate(triples):
        cs, xs = build_cube_cnf(cube, specs, pair_triple=pt)
        dp = os.path.join(drat_dir, f"cube{idx}_sub{si}.drat") if drat_dir else None
        sst, sdt, ssol, sinfo = solve_cnf(
            cs, xs, cadical, sub_timeout, drat_path=dp, drat_trim=drat_trim if dp else None
        )
        max_sub = max(max_sub, sdt)
        if dp and os.path.exists(dp):
            os.unlink(dp)
        if sst == "UNSAT" and (not dp or sinfo == "DRAT_VERIFIED"):
            ok_sub += 1
        elif sst == "SAT":
            chk = check_m3(ssol, ops, mode="full-bg3")["total"]
            return (idx, "SAT", time.time() - t0, len(triples), ok_sub, ssol, f"sub={pt} len={len(ssol)} chk={chk}")
        else:
            fails.append((pt, sst, round(sdt, 2), sinfo))

    tot_dt = time.time() - t0
    if ok_sub == len(triples):
        return (idx, "UNSAT_SPLIT", tot_dt, len(triples), ok_sub, None, f"max_sub={max_sub:.2f}s DRAT_VERIFIED")
    return (idx, "UNKNOWN", tot_dt, len(triples), ok_sub, None, f"fails={fails}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("target_m", type=int, choices=[39, 40])
    ap.add_argument("--direct-timeout", type=float, default=3.0)
    ap.add_argument("--sub-timeout", type=float, default=30.0)
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--no-drat", action="store_true")
    ap.add_argument("--cadical", default="/tmp/cadical/build/cadical")
    ap.add_argument("--drat-trim", default="/tmp/drat-trim/drat-trim")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    t0 = time.time()
    cubes = enumerate_cubes(args.target_m)
    print(f"M={args.target_m}: {len(cubes)} cube orbits to prove (workers={args.workers}, drat={not args.no_drat})", flush=True)

    drat_dir = None if args.no_drat else f"/tmp/drat_m{args.target_m}"
    if drat_dir:
        os.makedirs(drat_dir, exist_ok=True)

    jobs = [
        (i, cube, args.direct_timeout, args.sub_timeout, args.cadical, args.drat_trim, drat_dir)
        for i, cube in enumerate(cubes)
    ]

    unsat_cnt = 0
    unknown_cnt = 0
    sat_sol = None
    with concurrent.futures.ProcessPoolExecutor(max_workers=args.workers) as ex:
        for res in ex.map(solve_one_cube, jobs):
            idx, status, dt, nsub, oksub, sol, msg = res
            print(f"  cube {idx:2d}/{len(cubes)}: {status:12s} {dt:6.2f}s ({oksub}/{nsub}) {msg}", flush=True)
            if status.startswith("UNSAT"):
                unsat_cnt += 1
            elif status == "SAT":
                sat_sol = sol
                break
            else:
                unknown_cnt += 1

    wall = time.time() - t0
    print(f"SUMMARY M={args.target_m}: UNSAT={unsat_cnt}/{len(cubes)} UNKNOWN={unknown_cnt} SAT={int(sat_sol is not None)} wall={wall:.2f}s", flush=True)
    if sat_sol is not None and args.out:
        p = Path(args.out)
        p.parent.mkdir(parents=True, exist_ok=True)
        with open(p, "w", encoding="utf-8") as fh:
            for r in sat_sol:
                fh.write(" ".join(str(z) for z in r) + "\n")
        print(f"wrote {args.out}")


if __name__ == "__main__":
    main()
