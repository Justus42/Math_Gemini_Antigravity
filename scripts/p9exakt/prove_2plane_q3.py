#!/usr/bin/env python3
"""10-Bahnen-2-Ebenen-Zerlegung fuer q = 3, full-bg3, |R_3| <= M (M = 40, 41, 42).

Fuer JEDE gueltige full-bg3-Liste mit |R_3| <= M <= 42 gilt (nach DRAT-verifiziertem Lemma A
n_u(s) >= 12 und Lemma B nicht-horizontale Klasse >= 15):
  - Keine Spalte hat h_u = 0 (3*15 = 45 > 42).
  - Fuer M <= 41 hat jede Spalte h_u >= 2 (12 + 15 + 15 = 42 > 41).
  - Keine z-Schicht traegt 3 Symbole derselben Spalte (27 + 9 + 9 = 45 > 42).
  - Hoechstens eine z-Schicht (o. B. d. A. z = 2) traegt 2 Symbole derselben Spalte (18 + 18 + 9 = 45 > 42).
  - Bis auf Spaltenpermutation S_3 und Schichtsymmetrie (S_2 auf {0,1}, bzw. S_3 auf {0,1,2} falls
    (2,2) nicht vorkommt) decken genau 10 Bahnen (P_a, P_b, P_c) alle Listen mit h_a, h_b, h_c >= 2 ab.

Zusaetzlich fuer M = 42 (Zweig II: mindestens eine Spalte, o. B. d. A. a, hat h_a = 1):
  - Dann gilt zwingend n_a = (12, 15, 15): a=0 hat volle Ebene H_{z_a} und n_a(0) <= 12,
    waehrend a=1 und a=2 nicht-horizontal sind (|A_{a,1}| >= 15, |A_{a,2}| >= 15).
"""
from __future__ import annotations

import argparse
import concurrent.futures
import os
import sys
import time
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phase9_m3_lift import FieldOps, check_m3  # noqa: E402
from m3_exakt import build_covering_specs, iter_all_tuples  # noqa: E402
from m3_sat import CNFBuilder, solve_cnf  # noqa: E402

PTS3 = [(c0, c1, c2) for c0 in range(3) for c1 in range(3) for c2 in range(3)]

# Die genau 10 Bahnen fuer h_a, h_b, h_c >= 2:
TEN_ORBITS: list[tuple[tuple[int, int], tuple[int, int], tuple[int, int]]] = [
    ((0, 1), (0, 1), (0, 1)),  # 0: kein (2,2)
    ((0, 1), (0, 1), (0, 2)),  # 1: kein (2,2)
    ((0, 1), (0, 2), (1, 2)),  # 2: kein (2,2)
    ((0, 1), (0, 1), (2, 2)),  # 3: ein (2,2)
    ((0, 1), (0, 2), (2, 2)),  # 4: ein (2,2)
    ((0, 2), (0, 2), (2, 2)),  # 5: ein (2,2)
    ((0, 2), (1, 2), (2, 2)),  # 6: ein (2,2)
    ((0, 1), (2, 2), (2, 2)),  # 7: zwei (2,2)
    ((0, 2), (2, 2), (2, 2)),  # 8: zwei (2,2)
    ((2, 2), (2, 2), (2, 2)),  # 9: drei (2,2)
]


def solve_orbit(args_tuple):
    idx, orbit, cap, timeout, cadical, drat_trim, drat_dir, use_layer3, use_xslice_ub = args_tuple
    ops = FieldOps(3)
    specs = build_covering_specs(ops, mode="full-bg3")
    t0 = time.time()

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
    for u_idx in (3, 4, 5):
        for s in range(3):
            for p in PTS3:
                v = c.new_var()
                if use_layer3 and s == 2:
                    c.add_equiv_or(v, class_vars(p, u_idx, s))
                elif orbit[u_idx - 3] == (2, 2) and p == (0, 0, 0) and s in (0, 1):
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

    # Typ 0-3
    for p in specs["typ0"]:
        c.add([x[p[0], p[1], p[2], a, b, cc] for a in range(3) for b in range(3) for cc in range(3)])
    for u_idx, s, line_pts in specs["typ1"]:
        c.add([y1[u_idx, s, p] for p in line_pts])
    for u1, u2, s1, s2, plane_pts in specs["typ2"]:
        c.add([y2[u1, u2, s1, s2, p] for p in plane_pts])
    for a, b, cc in specs["typ3"]:
        c.add([x[p[0], p[1], p[2], a, b, cc] for p in PTS3])

    # 2 volle horizontale Ebenen je Spalte fuer s=0, s=1
    min_mult_z = [1, 1, 1]
    for ci, u_idx in enumerate((3, 4, 5)):
        p_u = orbit[ci]
        for z in (0, 1, 2):
            cnt_z = p_u.count(z)
            if cnt_z > min_mult_z[z]:
                min_mult_z[z] = cnt_z
        for s, z in enumerate(p_u):
            for c0 in range(3):
                for c1 in range(3):
                    c.add([y1[u_idx, s, (c0, c1, z)]])

    # Kanonische Paarwahl: P_u = (2, 2) wird NUR gewaehlt, wenn Spalte u keine zwei
    # horizontalen Symbole auf verschiedenen Schichten hat => s=2 ist strikt nicht-horizontal
    # (keine volle Ebene H_0, H_1, H_2) und hat nach Lemma B zwingend |A_{u,2}| >= 15!
    if use_layer3:
        for ci, u_idx in enumerate((3, 4, 5)):
            neg_lits = [-y1[u_idx, 2, p] for p in PTS3]
            neg_out = c.totalize_upper(neg_lits, 27 - 15 + 1)  # max_missing = 12
            if orbit[ci] == (2, 2):
                for h in range(3):
                    c.add([-y1[u_idx, 2, (c0, c1, h)] for c0 in range(3) for c1 in range(3)])
                c.add([-neg_out[12]])
            else:
                hplanes = []
                for h in range(3):
                    hp = c.new_var()
                    c.add_equiv_and(hp, [y1[u_idx, 2, (c0, c1, h)] for c0 in range(3) for c1 in range(3)])
                    hplanes.append(hp)
                has_full = c.new_var()
                c.add_equiv_or(has_full, hplanes)
                c.add([has_full, -neg_out[12]])

    # Globale Kardinalitaet ueber z-Schicht-Exzess-Totalizer (Basis = 9 * sum(min_mult_z))
    base_min = 9 * sum(min_mult_z)
    rem = cap - base_min
    if rem < 0:
        return (idx, orbit, "UNSAT_ARITH", 0.0, 0, 0, None, "base > cap")

    per_pt_exc = {}
    for p in PTS3:
        mm = min_mult_z[p[2]]
        p_vars = [x[p[0], p[1], p[2], a, b, cc] for a in range(3) for b in range(3) for cc in range(3)]
        p_out = c.totalize_upper(p_vars, min(mm + rem + 1, 27))
        per_pt_exc[p] = p_out[mm:]

    # Gruppiere nach x-Schichten c0 = 0, 1, 2 -> optional Obergrenze je x-Schicht aus plane_lb = 13!
    # Jede x-Schicht hat Basissumme 3 * sum(min_mult_z) und Gesamtsumme <= cap - 26 (da die anderen 2 je >= 13).
    xslice_base = 3 * sum(min_mult_z)
    xslice_max_exc = min(rem, cap - 26 - xslice_base) if use_xslice_ub else rem
    slice_vecs = []
    for c0 in range(3):
        s_pts = [per_pt_exc[(c0, c1, c2)] for c1 in range(3) for c2 in range(3)]
        sv = c.totalize_unary_tree(s_pts, min(rem + 1, xslice_max_exc + 1))
        if use_xslice_ub and xslice_max_exc < len(sv):
            c.add([-sv[xslice_max_exc]])
        slice_vecs.append(sv)

    root = c.totalize_unary_tree(slice_vecs, rem + 1)
    if rem < len(root):
        c.add([-root[rem]])

    # Gueltige Symmetriebrechung (erhaelt alle drei z-Schichten und alle P_u):
    # 1. (c0, c1)-Translation bringt einen Typ-3-Zeugen fuer (2, 2, 2) auf c0=0, c1=0:
    c.add([x[0, 0, z, 2, 2, 2] for z in range(3)])
    # 2. Fuer jede Spalte mit P_u == (2, 2) sind Symbole 0 und 1 frei tauschbar (erhaelt s=2):
    #    o. B. d. A. y1[u, 1, (0,0,0)] => y1[u, 0, (0,0,0)].
    for ci, u_idx in enumerate((3, 4, 5)):
        if orbit[ci] == (2, 2):
            c.add([-y1[u_idx, 1, (0, 0, 0)], y1[u_idx, 0, (0, 0, 0)]])

    drat_p = os.path.join(drat_dir, f"orb{idx}_m{cap}.drat") if drat_dir else None
    st, dt, sol, info = solve_cnf(
        c, x, cadical, timeout, drat_path=drat_p, drat_trim=drat_trim if drat_p else None
    )
    if drat_p and os.path.exists(drat_p):
        os.unlink(drat_p)
    if sol is not None:
        chk = check_m3(sol, ops, mode="full-bg3")["total"]
        info = f"len={len(sol)} chk={chk}"
    return (idx, orbit, st, time.time() - t0, c.nvars, len(c.clauses), sol, info)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("cap", type=int)
    ap.add_argument("--timeout", type=float, default=60.0)
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--no-drat", action="store_true")
    ap.add_argument("--no-layer3", action="store_true")
    ap.add_argument("--no-xslice-ub", action="store_true")
    ap.add_argument("--orbits", nargs="*", type=int, default=None)
    ap.add_argument("--cadical", default="/tmp/cadical/build/cadical")
    ap.add_argument("--drat-trim", default="/tmp/drat-trim/drat-trim")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    drat_dir = None if args.no_drat else f"/tmp/drat_2p_m{args.cap}"
    if drat_dir:
        os.makedirs(drat_dir, exist_ok=True)

    sel = args.orbits if args.orbits is not None else list(range(len(TEN_ORBITS)))
    jobs = [
        (i, TEN_ORBITS[i], args.cap, args.timeout, args.cadical, args.drat_trim, drat_dir,
         not args.no_layer3, not args.no_xslice_ub)
        for i in sel
    ]
    t0 = time.time()
    unsat = 0
    sat_sol = None
    with concurrent.futures.ProcessPoolExecutor(max_workers=args.workers) as ex:
        for idx, orb, st, dt, nv, nc, sol, info in ex.map(solve_orbit, jobs):
            print(f"  orb {idx} {orb} | vars={nv:5d} cl={nc:5d} | {st:7s} {dt:6.2f}s {info}", flush=True)
            if st.startswith("UNSAT"):
                unsat += 1
            elif st == "SAT":
                sat_sol = sol
    print(f"SUMMARY cap={args.cap}: UNSAT={unsat}/{len(sel)} SAT={int(sat_sol is not None)} wall={time.time()-t0:.2f}s", flush=True)
    if sat_sol is not None and args.out:
        p = Path(args.out)
        p.parent.mkdir(parents=True, exist_ok=True)
        with open(p, "w", encoding="utf-8") as fh:
            for r in sat_sol:
                fh.write(" ".join(str(z) for z in r) + "\n")
        print(f"wrote {args.out}")


if __name__ == "__main__":
    main()
