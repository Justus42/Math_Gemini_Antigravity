#!/usr/bin/env python3
"""Schneller, DRAT-verifizierter Wuerfel-Loeser fuer q = 3, full-bg3, M = 39, 40, 41.

Liest eine Liste kanonischer Multiplizitaetswuerfel (27 Ganzzahlen je Zeile, Summe M <= 41)
oder erzeugt sie fuer M = 39, 40 direkt. Fuer jeden Wuerfel:
  1. Direktversuch (ohne 2-Ebenen-Zerlegung, nur S_3^3-Symmetriebrechung x[0,0,0,0,0,0] = 1).
  2. Falls Direktversuch nach --direct-timeout noch UNKNOWN:
     Vollstaendige 2-Ebenen-Zerlegung (gueltig fuer alle M <= 41 nach DRAT-verifizierten
     Lemmata A (n_u(s) >= 12) und B (nicht-horizontale Klasse >= 15)).
     Bei kanonischer Paarwahl wird (z, z) nur gewaehlt, wenn Spalte u keine zwei horizontalen
     Symbole auf verschiedenen Schichten hat => s=2 ist strikt nicht-horizontal (kein volles
     H_0, H_1, H_2 und |A_{u,2}| >= 15) und Symbole 0, 1 sind tauschbar (y1[u,1,(0,0,0)] => y1[u,0,(0,0,0)]).
  3. Die Basis-CNF (Typ 0-3 + Punkt-Kardinalitaeten + s=2-Schicht-Totalizer) wird pro Wuerfel
     nur EINMAL gebaut und fuer alle 10..20 Teilfaelle wiederverwendet.
  4. Jeder UNSAT-Status wird optional mit drat-trim geprueft; jeder SAT-Treffer sofort mit
     phase9_m3_lift.check_m3(..., mode='full-bg3') geprueft.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phase9_m3_lift import FieldOps, check_m3  # noqa: E402
from m3_exakt import build_covering_specs, iter_all_tuples  # noqa: E402
from m3_sat import CNFBuilder  # noqa: E402
from prove_m40_q3 import PIDX, PTS3, enumerate_cubes  # noqa: E402


def run_dimacs(
    nvars: int,
    base_lines: list[str],
    extra_clauses: list[list[int]],
    x_map: dict[tuple[int, int, int, int, int, int], int],
    cadical: str,
    timeout_s: float,
    drat_trim: str | None = None,
) -> tuple[str, float, list[tuple[int, int, int, int, int, int]] | None, str]:
    with tempfile.TemporaryDirectory() as td:
        cnf_p = os.path.join(td, "f.cnf")
        drat_p = os.path.join(td, "f.drat") if drat_trim else None
        tot_cl = len(base_lines) + len(extra_clauses)
        with open(cnf_p, "w", encoding="utf-8") as fh:
            fh.write(f"p cnf {nvars} {tot_cl}\n")
            fh.writelines(base_lines)
            for cl in extra_clauses:
                fh.write(" ".join(str(v) for v in cl) + " 0\n")

        cmd = [cadical, "--seed=1", "-t", str(int(max(1, round(timeout_s)))), cnf_p]
        if drat_p:
            cmd.append(drat_p)
        t0 = time.time()
        try:
            proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout_s + 15)
            dt = time.time() - t0
        except subprocess.TimeoutExpired:
            return "UNKNOWN", time.time() - t0, None, "timeout"

        rc = proc.returncode
        if rc == 10:
            tv = {
                int(tok)
                for ln in proc.stdout.splitlines()
                if ln.startswith("v ")
                for tok in ln[2:].split()
                if int(tok) > 0
            }
            sol = sorted(tup for tup, var in x_map.items() if var in tv)
            return "SAT", dt, sol, "sat"
        if rc == 20:
            if drat_p and drat_trim:
                dtr = subprocess.run([drat_trim, cnf_p, drat_p], capture_output=True, text=True)
                if "s VERIFIED" in dtr.stdout:
                    return "UNSAT", dt, None, "DRAT_VERIFIED"
                return "UNSAT", dt, None, f"DRAT_FAIL(rc={dtr.returncode})"
            return "UNSAT", dt, None, "UNSAT"
        return "UNKNOWN", dt, None, f"rc={rc}"


def build_base_cube_cnf(cube: tuple[int, ...], specs: dict, with_s2_layer: bool):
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
                if with_s2_layer and (s == 2 or (p == (0, 0, 0) and s in (0, 1))):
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
        c.add_at_most([x[p[0], p[1], p[2], a, b, cc] for a in range(3) for b in range(3) for cc in range(3)], cube[i])

    # Optionale Totalizer fuer |A_{u,2}| >= 15 (max_missing = 12) je Spalte u
    s2_miss12 = {}
    if with_s2_layer:
        for u_idx in (3, 4, 5):
            neg_out = c.totalize_upper([-y1[u_idx, 2, p] for p in PTS3], 13)
            s2_miss12[u_idx] = neg_out[12]

    base_lines = [" ".join(str(v) for v in cl) + " 0\n" for cl in c.clauses]
    return c.nvars, base_lines, x, y1, s2_miss12


def solve_one_cube_fast(job):
    idx, cube, direct_timeout, sub_timeout, cadical, drat_trim = job
    ops = FieldOps(3)
    specs = build_covering_specs(ops, mode="full-bg3")
    t0 = time.time()

    can_double = [all(cube[PIDX[(c0, c1, z)]] >= 2 for c0 in range(3) for c1 in range(3)) for z in range(3)]
    has_double = any(can_double)

    # Baue Basis-CNF EINMAL fuer diesen Wuerfel
    nvars, base_lines, x, y1, s2_miss12 = build_base_cube_cnf(cube, specs, with_s2_layer=has_double)

    # 1. Direktversuch (nur x[0,0,0,0,0,0] = 1 via S_3^3)
    if direct_timeout > 0:
        st, dt, sol, info = run_dimacs(
            nvars, base_lines, [[x[0, 0, 0, 0, 0, 0]]], x, cadical, direct_timeout, drat_trim
        )
        if st == "UNSAT" and (not drat_trim or info == "DRAT_VERIFIED"):
            return (idx, "UNSAT_DIRECT", time.time() - t0, 1, 1, None, f"dt={dt:.2f}s {info}")
        if st == "SAT":
            chk = check_m3(sol, ops, mode="full-bg3")["total"]
            return (idx, "SAT", time.time() - t0, 1, 0, sol, f"len={len(sol)} chk={chk}")

    # 2. 2-Ebenen-Zerlegung
    pairs = [(0, 1), (0, 2), (1, 2)]
    for z in range(3):
        if can_double[z]:
            pairs.append((z, z))
    triples = sorted({tuple(sorted([a, b, cc])) for a in pairs for b in pairs for cc in pairs})

    ok_sub = 0
    fails = []
    max_sub = 0.0
    for pt in triples:
        extra: list[list[int]] = []
        for ci, u_idx in enumerate((3, 4, 5)):
            for s, z in enumerate(pt[ci]):
                for c0 in range(3):
                    for c1 in range(3):
                        extra.append([y1[u_idx, s, (c0, c1, z)]])
            if pt[ci][0] == pt[ci][1]:
                # Kanonische Paarwahl: s=2 ist strikt nicht-horizontal + |A_{u,2}| >= 15 + 0<->1 Symmetrie
                for h in range(3):
                    extra.append([-y1[u_idx, 2, (c0, c1, h)] for c0 in range(3) for c1 in range(3)])
                extra.append([-s2_miss12[u_idx]])
                extra.append([-y1[u_idx, 1, (0, 0, 0)], y1[u_idx, 0, (0, 0, 0)]])

        sst, sdt, ssol, sinfo = run_dimacs(nvars, base_lines, extra, x, cadical, sub_timeout, drat_trim)
        max_sub = max(max_sub, sdt)
        if sst == "UNSAT" and (not drat_trim or sinfo == "DRAT_VERIFIED"):
            ok_sub += 1
        elif sst == "SAT":
            chk = check_m3(ssol, ops, mode="full-bg3")["total"]
            return (idx, "SAT", time.time() - t0, len(triples), ok_sub, ssol, f"sub={pt} len={len(ssol)} chk={chk}")
        else:
            fails.append((pt, sst, round(sdt, 2), sinfo))

    tot_dt = time.time() - t0
    if ok_sub == len(triples):
        return (idx, "UNSAT_SPLIT", tot_dt, len(triples), ok_sub, None, f"max_sub={max_sub:.2f}s {'DRAT_VERIFIED' if drat_trim else 'UNSAT'}")
    return (idx, "UNKNOWN", tot_dt, len(triples), ok_sub, None, f"fails={fails}")


def load_cubes(path: str) -> list[tuple[int, ...]]:
    cubes = []
    with open(path, "r", encoding="utf-8") as fh:
        for ln in fh:
            s = ln.strip()
            if not s:
                continue
            vals = tuple(int(z) for z in s.split())
            assert len(vals) == 27
            cubes.append(vals)
    return cubes


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--cubes-file", default=None, help="Datei mit 27-Tupel-Multiplizitaetswuerfeln")
    ap.add_argument("--target-m", type=int, choices=[39, 40], default=None)
    ap.add_argument("--direct-timeout", type=float, default=1.5)
    ap.add_argument("--sub-timeout", type=float, default=20.0)
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--no-drat", action="store_true")
    ap.add_argument("--start", type=int, default=0)
    ap.add_argument("--end", type=int, default=None)
    ap.add_argument("--cadical", default="/tmp/cadical/build/cadical")
    ap.add_argument("--drat-trim", default="/tmp/drat-trim/drat-trim")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    if args.cubes_file:
        cubes = load_cubes(args.cubes_file)
        label = f"file={args.cubes_file} (M={sum(cubes[0])})"
    elif args.target_m is not None:
        cubes = enumerate_cubes(args.target_m)
        label = f"M={args.target_m}"
    else:
        ap.error("entweder --cubes-file oder --target-m angeben")

    end = args.end if args.end is not None else len(cubes)
    sel_indices = list(range(args.start, min(end, len(cubes))))
    drat_trim = None if args.no_drat else args.drat_trim

    t0 = time.time()
    print(f"START {label}: {len(sel_indices)} cubes [{args.start}..{end}), workers={args.workers}, drat={not args.no_drat}", flush=True)
    jobs = [
        (i, cubes[i], args.direct_timeout, args.sub_timeout, args.cadical, drat_trim)
        for i in sel_indices
    ]

    unsat_cnt = 0
    unknown_cnt = 0
    sat_sol = None
    with concurrent.futures.ProcessPoolExecutor(max_workers=args.workers) as ex:
        for res in ex.map(solve_one_cube_fast, jobs):
            idx, status, dt, nsub, oksub, sol, msg = res
            if status.startswith("UNSAT"):
                unsat_cnt += 1
            elif status == "SAT":
                sat_sol = sol
                print(f"  *** FOUND SAT cube {idx}: {msg}", flush=True)
                break
            else:
                unknown_cnt += 1
            if (idx - args.start) % 10 == 0 or not status.startswith("UNSAT") or dt > 10.0:
                print(f"  cube {idx:3d}/{len(cubes)}: {status:12s} {dt:6.2f}s ({oksub}/{nsub}) {msg}", flush=True)

    wall = time.time() - t0
    print(f"SUMMARY {label}: UNSAT={unsat_cnt}/{len(sel_indices)} UNKNOWN={unknown_cnt} SAT={int(sat_sol is not None)} wall={wall:.2f}s", flush=True)
    if sat_sol is not None and args.out:
        p = Path(args.out)
        p.parent.mkdir(parents=True, exist_ok=True)
        with open(p, "w", encoding="utf-8") as fh:
            for r in sat_sol:
                fh.write(" ".join(str(z) for z in r) + "\n")
        print(f"wrote {args.out}")


if __name__ == "__main__":
    main()
