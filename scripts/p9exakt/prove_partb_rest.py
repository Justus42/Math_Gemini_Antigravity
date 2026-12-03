#!/usr/bin/env python3
"""DRAT-Loeser fuer die 10 nicht-aequivalenten Rest-Teilfaelle (Bahnen 1401 & 1403) mit Stab_0 (324x).

Nutzt die in scripts/p9exakt/verify_partb_sym.py maschinell geprueften schicht-erhaltenden
Stabilisator-Untergruppen Stab_0(1401) und Stab_0(1403) (je Ordnung 324) auf Spalte u = 5:
  - Bahn 1401 (4 Restfaelle: sub=27, 29, 30, 34):
      u = 5 ist stets Typ S (2, 2); A_{5,2} cap H_0 != empty, H_0 not subset A_{5,2}, A_{5,2} cap H_1 != empty.
      Klauseln (324x):
        1. y1[5, 2, (0,0,0)] = 1 (9x)
        2. [-y1[5, 2, (0,1,0)], y1[5, 2, (x,y,0)]] fuer y in {1,2}, x in F_3 (6x)
        3. [-y1[5, 2, (2,0,0)], y1[5, 2, (1,0,0)]] (2x)
        4. [y1[5, 2, (0,0,1)], y1[5, 2, (0,1,1)], y1[5, 2, (0,2,1)]] (3x)
  - Bahn 1403 (6 Restfaelle: sub=17, 20, 22, 26, 28, 31):
      u = 5 ist stets Typ D (1, 2); auf H_0 gilt m(x,y,0) = 1 => eindeutiges c(p) in {0, 1, 2}.
      Klauseln (324x):
        1. c(0,0,0) >= c(p) fuer alle p in H_0 (9x)
        2. c(0,1,0) <= c(p) fuer alle p in H_0 mit y in {1, 2} (6x)
        3. c(1,0,0) >= c(2,0,0) (2x)
        4. y1[5, 2, (0,0,2)] >= y1[5, 2, (1,0,2)] >= y1[5, 2, (2,0,2)] via U_02 (3x)
  - S3_lex bleibt nur aktiv, wenn pt[0] == pt[1] != pt[2] (Spalte u = 5 unberuehrt); sonst deaktiviert.
"""
from __future__ import annotations

import argparse
import csv
import itertools
import os
import sys
import time
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phase9_m3_lift import FieldOps, check_m3  # noqa: E402
from m3_exakt import build_covering_specs  # noqa: E402
from m3_sat import CNFBuilder  # noqa: E402
from prove_m40_q3 import PIDX, PTS3  # noqa: E402
from prove_cubes_q3_m42 import (  # noqa: E402
    build_base_cube_cnf,
    class_vars_at,
    cube_triples,
    format_triple,
    load_cubes,
    load_verified_steps_from_csv,
    run_dimacs_with_drat,
)


def verify_stab_clauses_exhaustively() -> None:
    """Erschoepfender Nachweis, dass jedes Muster auf H_0/H_1/H_2 ein Bild unter Stab_0 hat."""
    # 1. Stab_0(1401) auf H_0 (108 Elemente) + U_02 auf H_1 (3 Elemente):
    h0_pts = [(x, y) for x in range(3) for y in range(3)]
    h0_group = []
    for l0 in (1, 2):
        for l1 in (1, 2):
            for u01 in range(3):
                for t0 in range(3):
                    for t1 in range(3):
                        h0_group.append(
                            lambda p, l0=l0, l1=l1, u01=u01, t0=t0, t1=t1: (
                                (l0 * p[0] + u01 * p[1] + t0) % 3,
                                (l1 * p[1] + t1) % 3,
                            )
                        )
    assert len(h0_group) == 108

    # Alle 2^9 - 2 = 510 echten nichtleeren Teilmengen A0 subset H_0
    for mask in range(1, (1 << 9) - 1):
        A0 = {h0_pts[i] for i in range(9) if (mask >> i) & 1}
        ok = False
        for g in h0_group:
            img = {g(p) for p in A0}
            c1 = (0, 0) in img
            c2 = ((0, 1) not in img) or all((x, y) in img for y in (1, 2) for x in range(3))
            c3 = ((2, 0) not in img) or ((1, 0) in img)
            if c1 and c2 and c3:
                ok = True
                break
        assert ok, f"1401 H0 soundness failed on {A0}"

    # Alle 2^9 - 1 = 511 nichtleeren Teilmengen A1 subset H_1 unter U_02: x -> x + u02
    for mask in range(1, 1 << 9):
        A1 = {h0_pts[i] for i in range(9) if (mask >> i) & 1}
        ok = any(any(((x + u02) % 3, y) in A1 for x, y in [(0, 0), (0, 1), (0, 2)]) for u02 in range(3))
        assert ok, f"1401 H1 soundness failed on {A1}"

    # 2. Stab_0(1403) auf H_0 (alle 3^9 = 19683 Faerbungen f: H_0 -> {0,1,2}) + U_02 auf (*,0,2) (alle 2^3 = 8 Bitstrings)
    h0_perms = [[h0_pts.index(g(p)) for p in h0_pts] for g in h0_group]
    # Note: image coloring c'(g(p)) = c(p), so c'[j] = c[inv_p[j]]
    inv_perms = []
    for perm in h0_perms:
        inv = [0] * 9
        for i, j in enumerate(perm):
            inv[j] = i
        inv_perms.append(inv)
    idx_00 = h0_pts.index((0, 0))
    idx_01 = h0_pts.index((0, 1))
    idx_10 = h0_pts.index((1, 0))
    idx_20 = h0_pts.index((2, 0))
    y12_idxs = [h0_pts.index((x, y)) for y in (1, 2) for x in range(3)]
    for col in itertools.product((0, 1, 2), repeat=9):
        ok = False
        for inv in inv_perms:
            c00 = col[inv[idx_00]]
            if c00 < max(col):
                continue
            c01 = col[inv[idx_01]]
            if any(col[inv[j]] < c01 for j in y12_idxs):
                continue
            if col[inv[idx_10]] < col[inv[idx_20]]:
                continue
            ok = True
            break
        assert ok, f"1403 H0 soundness failed on {col}"

    for bits in itertools.product((0, 1), repeat=3):
        # U_02 auf z=2 verschiebt x -> x + 2*u02 (alle 3 zyklischen Shifts)
        ok = any(bits[(-2 * u02) % 3] >= bits[(1 - 2 * u02) % 3] >= bits[(2 - 2 * u02) % 3] for u02 in range(3))
        assert ok, f"1403 H2 soundness failed on {bits}"

    print("EXHAUSTIVE SOUNDNESS CHECK PASS: 1401 (510 H0 + 511 H1) & 1403 (19683 H0 + 8 H2)", flush=True)


def build_split_with_stab324(
    base_nvars: int,
    cube_idx: int,
    cube: tuple[int, ...],
    x: dict,
    y1: dict,
    pt: tuple[tuple[int, int], ...],
) -> tuple[int, list[list[int]]]:
    """Baut Split-Klauseln + Stab_0(324x) auf Spalte u = 5 (ohne Konflikt mit S3_lex)."""
    ec = CNFBuilder()
    ec.nvars = base_nvars

    for ci, u_idx in enumerate((3, 4, 5)):
        ct = pt[ci]
        if ct[0] >= 0 and ct[0] != ct[1]:
            for s, z in enumerate(ct):
                for c0 in range(3):
                    for c1 in range(3):
                        ec.add([y1[u_idx, s, (c0, c1, z)]])
        elif ct[0] >= 0 and ct[0] == ct[1]:
            z = ct[0]
            for s in (0, 1):
                for c0 in range(3):
                    for c1 in range(3):
                        ec.add([y1[u_idx, s, (c0, c1, z)]])
            for p in PTS3:
                v2 = y1[u_idx, 2, p]
                for xv in class_vars_at(x, p, u_idx, 2):
                    ec.add([-xv, v2])
            v1_0 = y1[u_idx, 1, (0, 0, 0)]
            for xv in class_vars_at(x, (0, 0, 0), u_idx, 1):
                ec.add([-xv, v1_0])
            for h in range(3):
                ec.add([-y1[u_idx, 2, (c0, c1, h)] for c0 in range(3) for c1 in range(3)])
            ec.add_at_least([y1[u_idx, 2, p] for p in PTS3], 15)
            ec.add_at_most([y1[u_idx, 2, p] for p in PTS3], 18)
            for s in (0, 1):
                out_vars = [xv for p in PTS3 if p[2] != z for xv in class_vars_at(x, p, u_idx, s)]
                ec.add_at_most(out_vars, 6)
            ec.add([-y1[u_idx, 1, (0, 0, 0)], y1[u_idx, 0, (0, 0, 0)]])
        else:
            raise ValueError("H1 not expected in Part-B rest")

    # S3_lex NUR auf (3, 4), wenn pt[0] == pt[1] != pt[2] (Spalte u = 5 bleibt vollstaendig unberuehrt!)
    if pt[0] == pt[1] and pt[1] != pt[2] and pt[0][0] >= 0:
        if pt[0][0] != pt[0][1]:
            for u_idx in (3, 4):
                for p in PTS3:
                    v2 = y1[u_idx, 2, p]
                    for xv in class_vars_at(x, p, u_idx, 2):
                        ec.add([-xv, v2])
        prev_eq = None
        for a_lit, b_lit in zip([y1[3, 2, p] for p in PTS3], [y1[4, 2, p] for p in PTS3]):
            if prev_eq is None:
                ec.add([-b_lit, a_lit])
                eq = ec.new_var()
                ec.add([-eq, -a_lit, b_lit])
                ec.add([-eq, a_lit, -b_lit])
                ec.add([eq, a_lit, b_lit])
                ec.add([eq, -a_lit, -b_lit])
            else:
                ec.add([-prev_eq, -b_lit, a_lit])
                eq = ec.new_var()
                ec.add([-eq, prev_eq])
                ec.add([-eq, -a_lit, b_lit])
                ec.add([-eq, a_lit, -b_lit])
                ec.add([eq, -prev_eq, a_lit, b_lit])
                ec.add([eq, -prev_eq, -a_lit, -b_lit])
            prev_eq = eq

    # Stab_0(324x) auf Spalte u = 5
    if cube_idx == 1401:
        assert pt[2] == (2, 2)
        # y1[5, 2, p] hat bereits volle Aequivalenz (Typ S)
        # 1. Unit-Klausel (9x)
        ec.add([y1[5, 2, (0, 0, 0)]])
        # 2. (0,1,0) Fehlpunkt sofern nicht alle 6 Punkte mit y in {1,2} in A_{5,2} (6x)
        for yy in (1, 2):
            for xx in range(3):
                if (xx, yy) != (0, 1):
                    ec.add([-y1[5, 2, (0, 1, 0)], y1[5, 2, (xx, yy, 0)]])
        # 3. lambda_0 (2x)
        ec.add([-y1[5, 2, (2, 0, 0)], y1[5, 2, (1, 0, 0)]])
        # 4. u_02 auf H_1 (3x)
        ec.add([y1[5, 2, (0, 0, 1)], y1[5, 2, (0, 1, 1)], y1[5, 2, (0, 2, 1)]])
    elif cube_idx == 1403:
        assert pt[2] == (1, 2)
        # Volle Aequivalenz x => y1 fuer u = 5, s in {0,1,2} auf H_0 und s = 2 auf (*, 0, 2)
        for xx in range(3):
            for yy in range(3):
                for s in (0, 1, 2):
                    yv = y1[5, s, (xx, yy, 0)]
                    for xv in class_vars_at(x, (xx, yy, 0), 5, s):
                        ec.add([-xv, yv])
            yv2 = y1[5, 2, (xx, 0, 2)]
            for xv in class_vars_at(x, (xx, 0, 2), 5, 2):
                ec.add([-xv, yv2])
        # 1. c(0,0,0) >= c(p) fuer alle p in H_0 (9x)
        for xx in range(3):
            for yy in range(3):
                if (xx, yy) == (0, 0):
                    continue
                p = (xx, yy, 0)
                ec.add([-y1[5, 2, p], y1[5, 2, (0, 0, 0)]])
                ec.add([-y1[5, 1, p], -y1[5, 0, (0, 0, 0)]])
        # 2. c(0,1,0) <= c(p) fuer alle p in H_0 mit y in {1, 2} (6x)
        for yy in (1, 2):
            for xx in range(3):
                if (xx, yy) == (0, 1):
                    continue
                p = (xx, yy, 0)
                ec.add([-y1[5, 0, p], y1[5, 0, (0, 1, 0)]])
                ec.add([-y1[5, 1, p], -y1[5, 2, (0, 1, 0)]])
        # 3. c(1,0,0) >= c(2,0,0) (2x)
        ec.add([-y1[5, 2, (2, 0, 0)], y1[5, 2, (1, 0, 0)]])
        ec.add([-y1[5, 1, (2, 0, 0)], -y1[5, 0, (1, 0, 0)]])
        # 4. u_02 auf (*, 0, 2) fuer s = 2 (3x)
        ec.add([-y1[5, 2, (1, 0, 2)], y1[5, 2, (0, 0, 2)]])
        ec.add([-y1[5, 2, (2, 0, 2)], y1[5, 2, (1, 0, 2)]])
    else:
        raise ValueError(f"Unsupported cube_idx {cube_idx}")

    return ec.nvars, ec.clauses


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--cubes-file", default="/tmp/cubes_42_cpp.txt")
    ap.add_argument("--csv", default="data/phase9_m3/q3_m42_drat.csv")
    ap.add_argument("--sub-timeout", type=float, default=1200.0)
    ap.add_argument("--wall-budget", type=float, default=6900.0)
    ap.add_argument("--cadical", default="/tmp/cadical/build/cadical")
    ap.add_argument("--drat-trim", default="/tmp/drat-trim/drat-trim")
    ap.add_argument("--out", default="/tmp/R3_q3_fullbg3_m42_sat_rest.txt")
    args = ap.parse_args()

    verify_stab_clauses_exhaustively()

    cubes = load_cubes(args.cubes_file)
    csv_path = Path(args.csv)
    _, steps_before = load_verified_steps_from_csv(csv_path)

    # Die genau 10 nicht-aequivalenten Rest-Teilfaelle (die 4 aequivalenten werden gemaess Auflage 1 nicht neu gerechnet)
    targets = [
        (1401, [27, 29, 30, 34]),
        (1403, [17, 20, 22, 26, 28, 31]),
    ]
    ops = FieldOps(3)
    specs = build_covering_specs(ops, mode="full-bg3")

    t0 = time.time()
    n_ok = 0
    n_unk = 0
    n_sat = 0

    with open(csv_path, "a", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        for cidx, step_list in targets:
            c = cubes[cidx]
            triples = cube_triples(c)
            tot = len(triples)
            already = steps_before.get(cidx, set())
            base_nvars, base_lines, x, y1 = build_base_cube_cnf(c, specs)
            for si in step_list:
                if (si, tot) in already:
                    print(f"SKIP cube {cidx} sub={si}/{tot} (already verified)", flush=True)
                    continue
                if time.time() - t0 >= args.wall_budget:
                    print(f"WALL BUDGET REACHED at {time.time() - t0:.1f}s, stopping before cube {cidx} sub={si}", flush=True)
                    break
                pt = triples[si]
                label = format_triple(pt) + "+Stab324"
                nv, extra = build_split_with_stab324(base_nvars, cidx, c, x, y1, pt)
                res = run_dimacs_with_drat(nv, base_lines, extra, x, args.cadical, args.sub_timeout, args.drat_trim)
                dt = res["solve_sec"] + res["drat_sec"]
                if res["status"] == "UNSAT":
                    n_ok += 1
                    row = [
                        cidx, "UNSAT_SPLIT", si, tot, label,
                        res["cadical_rc"], res["drat_trim_rc"], res["drat_trim_line"],
                        res["drat_sha256"], res["drat_bytes"],
                        f"{res['solve_sec']:.3f}", f"{res['drat_sec']:.3f}",
                    ]
                    w.writerow(row)
                    fh.flush()
                    print(
                        f"  [el={time.time()-t0:7.1f}s] UNSAT cube {cidx} sub={si:2d}/{tot} ({label}): "
                        f"solve={res['solve_sec']:.2f}s drat={res['drat_sec']:.2f}s ({res['drat_bytes']/1e6:.1f} MB) {res['drat_trim_line']}",
                        flush=True,
                    )
                elif res["status"] == "SAT":
                    n_sat += 1
                    sol = res["sol"]
                    chk = check_m3(sol, ops, mode="full-bg3")["total"]
                    row = [cidx, "SAT", si, tot, label, 10, -1, f"SAT chk={chk}", "", 0, f"{res['solve_sec']:.3f}", "0.000"]
                    w.writerow(row)
                    fh.flush()
                    Path(args.out).write_text("\n".join(" ".join(str(z) for z in r) for r in sol) + "\n")
                    print(f"  *** FOUND SAT cube {cidx} sub={si} ({label}): len={len(sol)} chk={chk}", flush=True)
                    return
                else:
                    n_unk += 1
                    row = [
                        cidx, "UNKNOWN", si, tot, label,
                        res["cadical_rc"], res["drat_trim_rc"], res["drat_trim_line"],
                        res["drat_sha256"], res["drat_bytes"],
                        f"{res['solve_sec']:.3f}", f"{res['drat_sec']:.3f}",
                    ]
                    w.writerow(row)
                    fh.flush()
                    print(f"  [el={time.time()-t0:7.1f}s] UNKNOWN cube {cidx} sub={si:2d}/{tot} ({label}): {dt:.2f}s {res['drat_trim_line']}", flush=True)

    print(f"SUMMARY PART-B-REST: OK={n_ok} UNKNOWN={n_unk} SAT={n_sat} wall={time.time()-t0:.2f}s", flush=True)


if __name__ == "__main__":
    main()
