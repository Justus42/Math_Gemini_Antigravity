#!/usr/bin/env python3
"""DRAT-zertifizierter Wuerfel-Loeser fuer q = 3, full-bg3, M = 42 (inkl. h_u = 1).

Vollstaendige Zerlegung fuer |R_3| = 42 ueber einem kanonischen Multiplizitaetswuerfel m:
  1. Direktversuch (ohne 2-Ebenen-Zerlegung, nur S_3^3-Symmetriebrechung x[0,0,0,0,0,0] = 1).
     Wird dieser direkt DRAT-verifiziert UNSAT, sind alle Spaltentypen gleichzeitig widerlegt.
  2. Andernfalls vollstaendige kanonische Spaltentyp-Zerlegung fuer alle 3 Spalten u in {a, b, c}
     (gueltig fuer M = 42 nach DRAT-verifizierten Lemmata A: n_u(s) >= 12 und B: non-horiz >= 15
     sowie dem algebraischen 3D-Schichtlemma):
       - h_u = 0 ist unmoeglich (3 * 15 = 45 > 42).
       - Typ D (z0, z1) mit 0 <= z0 < z1 <= 2: zwei Symbole enthalten volle Schichten H_{z0}, H_{z1}.
       - Typ S (z, z) (nur wenn m(x,y,z) >= 2 fuer alle (x,y) auf H_z): h_u = 2, beide horizontalen
         Symbole 0, 1 liegen auf H_z, s = 2 ist strikt nicht-horizontal (|A_{u,2}| >= 15),
         0 <-> 1 Symmetrie an (0,0,0).
       - Typ H1 (-1, z) (h_u = 1, nur zulaessig fuer Schichten z mit 15 <= S_z <= 24,
         S_h <= 15 fuer h != z und Exzess-Schranke <= 3):
         s = 0 enthaelt H_z mit n_u(0) = 12; s = 1, 2 sind strikt nicht-horizontal mit
         n_u(s) = |A_{u,s}| = 15 (also hoechstens 1 Vertreter je Punkt p), 3 <= |A_{u,s} cap H_h| <= 6
         fuer alle h in {0, 1, 2}, und 1 <-> 2 Symmetrie an (0,0,0).
  3. Jeder DRAT-Nachweis wird mit drat-trim geprueft; Exit-Codes, drat-trim-Zeile und SHA-256
     des Beweises werden vor dem Loeschen der temporaeren Beweisdatei in eine CSV geschrieben.
  4. Unterstuetzt --wall-budget (sauberer Abbruch bei Zeitlimit) und --resume (Fortsetzung ab CSV).
"""
from __future__ import annotations

import argparse
import concurrent.futures
import csv
import hashlib
import os
import random
import subprocess
import sys
import tempfile
import time
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phase9_m3_lift import FieldOps, check_m3  # noqa: E402
from m3_exakt import build_covering_specs, iter_all_tuples  # noqa: E402
from m3_sat import CNFBuilder  # noqa: E402
from prove_m40_q3 import PIDX, PTS3  # noqa: E402

CSV_HEADER = [
    "cube_idx",
    "cube_mode",
    "step_idx",
    "total_steps",
    "case_label",
    "cadical_rc",
    "drat_trim_rc",
    "drat_trim_line",
    "drat_sha256",
    "drat_bytes",
    "solve_sec",
    "drat_sec",
]


def class_vars_at(
    x: dict[tuple[int, int, int, int, int, int], int],
    p: tuple[int, int, int],
    u_idx: int,
    s: int,
) -> list[int]:
    c0, c1, c2 = p
    if u_idx == 3:
        return [x[c0, c1, c2, s, b, cc] for b in range(3) for cc in range(3)]
    if u_idx == 4:
        return [x[c0, c1, c2, a, s, cc] for a in range(3) for cc in range(3)]
    return [x[c0, c1, c2, a, b, s] for a in range(3) for b in range(3)]


def pair_vars_at(
    x: dict[tuple[int, int, int, int, int, int], int],
    p: tuple[int, int, int],
    u1: int,
    u2: int,
    s1: int,
    s2: int,
) -> list[int]:
    c0, c1, c2 = p
    if (u1, u2) == (3, 4):
        return [x[c0, c1, c2, s1, s2, cc] for cc in range(3)]
    if (u1, u2) == (3, 5):
        return [x[c0, c1, c2, s1, b, s2] for b in range(3)]
    return [x[c0, c1, c2, a, s1, s2] for a in range(3)]


def h1_admissible_layers(cube: tuple[int, ...]) -> list[int]:
    """Bestimmt alle Schichten z in {0,1,2}, fuer die Typ H1 (-1, z) bei M=42 zulaessig ist."""
    assert sum(cube) == 42
    layer_sums = [
        sum(cube[PIDX[(c0, c1, z)]] for c0 in range(3) for c1 in range(3))
        for z in range(3)
    ]
    res: list[int] = []
    for z in range(3):
        if layer_sums[z] < 15 or layer_sums[z] > 24:
            continue
        if any(layer_sums[h] > 15 for h in range(3) if h != z):
            continue
        exc = 0
        for c0 in range(3):
            for c1 in range(3):
                for h in range(3):
                    m = cube[PIDX[(c0, c1, h)]]
                    exc += max(0, m - 3) if h == z else max(0, m - 2)
        if exc > 3:
            continue
        res.append(z)
    return res


def cube_triples(cube: tuple[int, ...], include_h1: bool = True) -> list[tuple[tuple[int, int], ...]]:
    """Vollstaendige Liste kanonischer Spaltentyp-Tripel (bis auf S_3-Spaltenpermutation)."""
    can_double = [
        all(cube[PIDX[(c0, c1, z)]] >= 2 for c0 in range(3) for c1 in range(3))
        for z in range(3)
    ]
    types: list[tuple[int, int]] = [(0, 1), (0, 2), (1, 2)]
    for z in range(3):
        if can_double[z]:
            types.append((z, z))
    if include_h1:
        for z in h1_admissible_layers(cube):
            types.append((-1, z))
    return sorted({tuple(sorted([a, b, c])) for a in types for b in types for c in types})


def format_type(ct: tuple[int, int]) -> str:
    if ct[0] == -1:
        return f"H{ct[1]}"
    return f"{ct[0]}{ct[1]}"


def format_triple(pt: tuple[tuple[int, int], ...]) -> str:
    return "_".join(format_type(ct) for ct in pt)


def build_base_cube_cnf(cube: tuple[int, ...], specs: dict):
    c = CNFBuilder()
    x = {tup: c.new_var() for tup in iter_all_tuples(3)}

    y1 = {}
    for u_idx in (3, 4, 5):
        for s in range(3):
            for p in PTS3:
                v = c.new_var()
                # Basis enthaelt immer y1 => OR(class_vars); Rueckrichtung wird pro Teilfall ergaenzt
                c.add([-v] + class_vars_at(x, p, u_idx, s))
                y1[u_idx, s, p] = v

    y2 = {}
    for u1, u2 in ((3, 4), (3, 5), (4, 5)):
        for s1 in range(3):
            for s2 in range(3):
                for p in PTS3:
                    v = c.new_var()
                    c.add([-v] + pair_vars_at(x, p, u1, u2, s1, s2))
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
        c.add_at_most(
            [x[p[0], p[1], p[2], a, b, cc] for a in range(3) for b in range(3) for cc in range(3)],
            cube[i],
        )

    base_lines = [" ".join(str(v) for v in cl) + " 0\n" for cl in c.clauses]
    return c.nvars, base_lines, x, y1


def build_split_extra(
    base_nvars: int,
    cube: tuple[int, ...],
    x: dict,
    y1: dict,
    pt: tuple[tuple[int, int], ...],
) -> tuple[int, list[list[int]]]:
    ec = CNFBuilder()
    ec.nvars = base_nvars

    for ci, u_idx in enumerate((3, 4, 5)):
        ct = pt[ci]
        if ct[0] >= 0 and ct[0] != ct[1]:
            # Typ D: zwei volle horizontale Schichten auf verschiedenen Hoehen z0 < z1
            for s, z in enumerate(ct):
                for c0 in range(3):
                    for c1 in range(3):
                        ec.add([y1[u_idx, s, (c0, c1, z)]])
        elif ct[0] >= 0 and ct[0] == ct[1]:
            # Typ S: zwei volle horizontale Schichten auf derselben Hoehe z; s=2 strikt nicht-horizontal
            z = ct[0]
            for s in (0, 1):
                for c0 in range(3):
                    for c1 in range(3):
                        ec.add([y1[u_idx, s, (c0, c1, z)]])
            # Rueckrichtung x => y1 fuer s=2 (alle Punkte) und s=1 an (0,0,0)
            for p in PTS3:
                v2 = y1[u_idx, 2, p]
                for xv in class_vars_at(x, p, u_idx, 2):
                    ec.add([-xv, v2])
            v1_0 = y1[u_idx, 1, (0, 0, 0)]
            for xv in class_vars_at(x, (0, 0, 0), u_idx, 1):
                ec.add([-xv, v1_0])
            # s=2 enthaelt kein volles H_h
            for h in range(3):
                ec.add([-y1[u_idx, 2, (c0, c1, h)] for c0 in range(3) for c1 in range(3)])
            # Lemma B: |A_{u,2}| >= 15; Lemma A+B fuer M=42: n_u(0), n_u(1) <= 15 (<= 6 ausserhalb H_z), |A_{u,2}| <= 18
            ec.add_at_least([y1[u_idx, 2, p] for p in PTS3], 15)
            ec.add_at_most([y1[u_idx, 2, p] for p in PTS3], 18)
            for s in (0, 1):
                out_vars = [xv for p in PTS3 if p[2] != z for xv in class_vars_at(x, p, u_idx, s)]
                ec.add_at_most(out_vars, 6)
            # 0 <-> 1 Symmetrie
            ec.add([-y1[u_idx, 1, (0, 0, 0)], y1[u_idx, 0, (0, 0, 0)]])
        else:
            # Typ H1 (-1, z): h_u = 1 => n_u = (12, 15, 15)
            assert ct[0] == -1
            z = ct[1]
            # s=0 enthaelt H_z
            for c0 in range(3):
                for c1 in range(3):
                    ec.add([y1[u_idx, 0, (c0, c1, z)]])
            # Rueckrichtung x => y1 fuer s in {1, 2} an allen Punkten
            for s in (1, 2):
                for p in PTS3:
                    vs = y1[u_idx, s, p]
                    pvars = class_vars_at(x, p, u_idx, s)
                    for xv in pvars:
                        ec.add([-xv, vs])
                    # n_u(s) = |A_{u,s}| = 15 => hoechstens 1 Vertreter je Punkt p
                    if cube[PIDX[p]] >= 2:
                        for i in range(len(pvars)):
                            for j in range(i + 1, len(pvars)):
                                ec.add([-pvars[i], -pvars[j]])
                # Kein volles H_h
                for h in range(3):
                    ec.add([-y1[u_idx, s, (c0, c1, h)] for c0 in range(3) for c1 in range(3)])
                    # Algebraisches 3D-Schichtlemma fuer |A_{u,s}| = 15: 3 <= |A cap H_h| <= 6
                    hvars = [y1[u_idx, s, (c0, c1, h)] for c0 in range(3) for c1 in range(3)]
                    ec.add_at_most(hvars, 6)
                    ec.add_at_least(hvars, 3)
                # Global |A_{u,s}| == 15
                all_y = [y1[u_idx, s, p] for p in PTS3]
                ec.add_at_least(all_y, 15)
                ec.add_at_most(all_y, 15)
            # 1 <-> 2 Symmetrie
            ec.add([-y1[u_idx, 2, (0, 0, 0)], y1[u_idx, 1, (0, 0, 0)]])

    # S_3-Spaltensymmetrie fuer benachbarte Spalten gleichen kanonischen Typs (Typ D oder Typ S):
    # V_u = (y1[u, 2, p])_{p in PTS3} ist unter 0<->1 (Typ S) invariant -> o. B. d. A. V_{u_i} >=_lex V_{u_{i+1}}.
    def _add_lex_ge(u_vec: list[int], v_vec: list[int]) -> None:
        prev_eq = None
        for a_lit, b_lit in zip(u_vec, v_vec):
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

    need_s2_rev: set[int] = set()
    for ci in (0, 1):
        if pt[ci] == pt[ci + 1] and pt[ci][0] >= 0:
            if pt[ci][0] != pt[ci][1]:
                need_s2_rev.add(3 + ci)
                need_s2_rev.add(4 + ci)
    for u_idx in sorted(need_s2_rev):
        for p in PTS3:
            v2 = y1[u_idx, 2, p]
            for xv in class_vars_at(x, p, u_idx, 2):
                ec.add([-xv, v2])
    for ci in (0, 1):
        if pt[ci] == pt[ci + 1] and pt[ci][0] >= 0:
            u_a, u_b = 3 + ci, 4 + ci
            _add_lex_ge([y1[u_a, 2, p] for p in PTS3], [y1[u_b, 2, p] for p in PTS3])

    return ec.nvars, ec.clauses


def extract_drat_line(stdout: str) -> str:
    for ln in stdout.splitlines():
        s = ln.strip()
        if s.startswith("s "):
            return s
    lines = [ln.strip() for ln in stdout.splitlines() if ln.strip()]
    return lines[-1] if lines else ""


def sha256_file(path: str) -> tuple[str, int]:
    h = hashlib.sha256()
    size = 0
    with open(path, "rb") as fh:
        while True:
            chunk = fh.read(65536)
            if not chunk:
                break
            h.update(chunk)
            size += len(chunk)
    return h.hexdigest(), size


def run_dimacs_with_drat(
    nvars: int,
    base_lines: list[str],
    extra_clauses: list[list[int]],
    x_map: dict,
    cadical: str,
    timeout_s: float,
    drat_trim: str | None,
) -> dict:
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
            proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout_s + 20)
            solve_s = time.time() - t0
        except subprocess.TimeoutExpired:
            return {
                "status": "UNKNOWN",
                "cadical_rc": -1,
                "drat_trim_rc": -1,
                "drat_trim_line": "timeout",
                "drat_sha256": "",
                "drat_bytes": 0,
                "solve_sec": time.time() - t0,
                "drat_sec": 0.0,
                "sol": None,
            }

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
            return {
                "status": "SAT",
                "cadical_rc": rc,
                "drat_trim_rc": -1,
                "drat_trim_line": "SAT",
                "drat_sha256": "",
                "drat_bytes": 0,
                "solve_sec": solve_s,
                "drat_sec": 0.0,
                "sol": sol,
            }
        if rc == 20:
            if drat_p and drat_trim:
                proof_sha, proof_bytes = sha256_file(drat_p)
                td0 = time.time()
                dtr = subprocess.run([drat_trim, cnf_p, drat_p], capture_output=True, text=True)
                drat_s = time.time() - td0
                line = extract_drat_line(dtr.stdout)
                verified = (dtr.returncode == 0) and ("s VERIFIED" in dtr.stdout)
                return {
                    "status": "UNSAT" if verified else "DRAT_FAIL",
                    "cadical_rc": rc,
                    "drat_trim_rc": dtr.returncode,
                    "drat_trim_line": line,
                    "drat_sha256": proof_sha,
                    "drat_bytes": proof_bytes,
                    "solve_sec": solve_s,
                    "drat_sec": drat_s,
                    "sol": None,
                }
            return {
                "status": "UNSAT",
                "cadical_rc": rc,
                "drat_trim_rc": -1,
                "drat_trim_line": "NO_DRAT",
                "drat_sha256": "",
                "drat_bytes": 0,
                "solve_sec": solve_s,
                "drat_sec": 0.0,
                "sol": None,
            }
        return {
            "status": "UNKNOWN",
            "cadical_rc": rc,
            "drat_trim_rc": -1,
            "drat_trim_line": f"cadical_rc={rc}",
            "drat_sha256": "",
            "drat_bytes": 0,
            "solve_sec": solve_s,
            "drat_sec": 0.0,
            "sol": None,
        }


def solve_one_cube_m42(job):
    idx, cube, direct_timeout, sub_timeout, cadical, drat_trim, include_h1 = job
    ops = FieldOps(3)
    specs = build_covering_specs(ops, mode="full-bg3")
    t0 = time.time()

    base_nvars, base_lines, x, y1 = build_base_cube_cnf(cube, specs)

    # 1. Direktversuch (S_3^3 an (0,0,0))
    if direct_timeout > 0:
        res = run_dimacs_with_drat(
            base_nvars, base_lines, [[x[0, 0, 0, 0, 0, 0]]], x, cadical, direct_timeout, drat_trim
        )
        if res["status"] == "UNSAT":
            row = [
                idx,
                "UNSAT_DIRECT",
                0,
                1,
                "direct",
                res["cadical_rc"],
                res["drat_trim_rc"],
                res["drat_trim_line"],
                res["drat_sha256"],
                res["drat_bytes"],
                f"{res['solve_sec']:.3f}",
                f"{res['drat_sec']:.3f}",
            ]
            return (idx, "UNSAT_DIRECT", time.time() - t0, 1, 1, None, [row], f"dt={res['solve_sec']:.2f}s+{res['drat_sec']:.2f}s")
        if res["status"] == "SAT":
            sol = res["sol"]
            chk = check_m3(sol, ops, mode="full-bg3")["total"]
            row = [idx, "SAT", 0, 1, "direct", 10, -1, f"SAT chk={chk}", "", 0, f"{res['solve_sec']:.3f}", "0.000"]
            return (idx, "SAT", time.time() - t0, 1, 0, sol, [row], f"len={len(sol)} chk={chk}")

    # 2. Vollstaendige Zerlegung (Typ D + Typ S + Typ H1)
    triples = cube_triples(cube, include_h1=include_h1)
    rows = []
    ok_sub = 0
    fails = []
    max_sub = 0.0
    h1_sub_time = 0.0
    ds_sub_time = 0.0

    for si, pt in enumerate(triples):
        nv, extra = build_split_extra(base_nvars, cube, x, y1, pt)
        res = run_dimacs_with_drat(nv, base_lines, extra, x, cadical, sub_timeout, drat_trim)
        dt_step = res["solve_sec"] + res["drat_sec"]
        max_sub = max(max_sub, dt_step)
        is_h1 = any(ct[0] == -1 for ct in pt)
        if is_h1:
            h1_sub_time += dt_step
        else:
            ds_sub_time += dt_step

        label = format_triple(pt)
        if res["status"] == "UNSAT":
            ok_sub += 1
            rows.append([
                idx,
                "UNSAT_SPLIT",
                si,
                len(triples),
                label,
                res["cadical_rc"],
                res["drat_trim_rc"],
                res["drat_trim_line"],
                res["drat_sha256"],
                res["drat_bytes"],
                f"{res['solve_sec']:.3f}",
                f"{res['drat_sec']:.3f}",
            ])
        elif res["status"] == "SAT":
            sol = res["sol"]
            chk = check_m3(sol, ops, mode="full-bg3")["total"]
            rows.append([idx, "SAT", si, len(triples), label, 10, -1, f"SAT chk={chk}", "", 0, f"{res['solve_sec']:.3f}", "0.000"])
            return (idx, "SAT", time.time() - t0, len(triples), ok_sub, sol, rows, f"sub={label} len={len(sol)} chk={chk}")
        else:
            fails.append((label, res["status"], round(dt_step, 2), res["drat_trim_line"]))
            rows.append([
                idx,
                "UNKNOWN",
                si,
                len(triples),
                label,
                res["cadical_rc"],
                res["drat_trim_rc"],
                res["drat_trim_line"],
                res["drat_sha256"],
                res["drat_bytes"],
                f"{res['solve_sec']:.3f}",
                f"{res['drat_sec']:.3f}",
            ])

    tot_dt = time.time() - t0
    if ok_sub == len(triples):
        return (
            idx,
            "UNSAT_SPLIT",
            tot_dt,
            len(triples),
            ok_sub,
            None,
            rows,
            f"max_sub={max_sub:.2f}s ds={ds_sub_time:.2f}s h1={h1_sub_time:.2f}s",
        )
    return (idx, "UNKNOWN", tot_dt, len(triples), ok_sub, None, rows, f"fails={fails}")


_WORKER_CACHE: dict[int, tuple[int, list[str], dict, dict]] = {}
_WORKER_SPECS: tuple[FieldOps, dict] | None = None


def solve_one_subcase_m42(job):
    """Loest genau einen Split-Teilfall (mit worker-lokalem Basis-CNF-Cache)."""
    global _WORKER_SPECS
    idx, cube, si, tot, pt, sub_timeout, cadical, drat_trim = job
    if _WORKER_SPECS is None:
        ops = FieldOps(3)
        _WORKER_SPECS = (ops, build_covering_specs(ops, mode="full-bg3"))
    ops, specs = _WORKER_SPECS

    if idx not in _WORKER_CACHE:
        if len(_WORKER_CACHE) >= 2:
            _WORKER_CACHE.clear()
        _WORKER_CACHE[idx] = build_base_cube_cnf(cube, specs)
    base_nvars, base_lines, x, y1 = _WORKER_CACHE[idx]

    nv, extra = build_split_extra(base_nvars, cube, x, y1, pt)
    res = run_dimacs_with_drat(nv, base_lines, extra, x, cadical, sub_timeout, drat_trim)
    label = format_triple(pt)
    if res["status"] == "UNSAT":
        row = [
            idx,
            "UNSAT_SPLIT",
            si,
            tot,
            label,
            res["cadical_rc"],
            res["drat_trim_rc"],
            res["drat_trim_line"],
            res["drat_sha256"],
            res["drat_bytes"],
            f"{res['solve_sec']:.3f}",
            f"{res['drat_sec']:.3f}",
        ]
        return (idx, si, tot, label, "UNSAT_SPLIT", res["solve_sec"] + res["drat_sec"], None, row)
    if res["status"] == "SAT":
        sol = res["sol"]
        chk = check_m3(sol, ops, mode="full-bg3")["total"]
        row = [idx, "SAT", si, tot, label, 10, -1, f"SAT chk={chk}", "", 0, f"{res['solve_sec']:.3f}", "0.000"]
        return (idx, si, tot, label, "SAT", res["solve_sec"], sol, row)
    row = [
        idx,
        "UNKNOWN",
        si,
        tot,
        label,
        res["cadical_rc"],
        res["drat_trim_rc"],
        res["drat_trim_line"],
        res["drat_sha256"],
        res["drat_bytes"],
        f"{res['solve_sec']:.3f}",
        f"{res['drat_sec']:.3f}",
    ]
    return (idx, si, tot, label, "UNKNOWN", res["solve_sec"] + res["drat_sec"], None, row)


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


def load_verified_steps_from_csv(csv_path: Path) -> tuple[set[int], dict[int, set[tuple[int, int]]]]:
    if not csv_path.exists():
        return set(), {}
    by_cube: dict[int, list[dict]] = defaultdict(list)
    with open(csv_path, "r", encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        for row in reader:
            try:
                cidx = int(row["cube_idx"])
            except (KeyError, ValueError):
                continue
            by_cube[cidx].append(row)
    done: set[int] = set()
    steps_by_cube: dict[int, set[tuple[int, int]]] = defaultdict(set)
    for cidx, rlist in by_cube.items():
        if any(
            r["cube_mode"] == "UNSAT_DIRECT"
            and int(r["cadical_rc"]) == 20
            and int(r["drat_trim_rc"]) == 0
            and "s VERIFIED" in r["drat_trim_line"]
            for r in rlist
        ):
            done.add(cidx)
            continue
        split_rows = [
            r
            for r in rlist
            if r["cube_mode"] == "UNSAT_SPLIT"
            and int(r["cadical_rc"]) == 20
            and int(r["drat_trim_rc"]) == 0
            and "s VERIFIED" in r["drat_trim_line"]
        ]
        for r in split_rows:
            steps_by_cube[cidx].add((int(r["step_idx"]), int(r["total_steps"])))
        if split_rows:
            tot = int(split_rows[0]["total_steps"])
            steps_ok = {int(r["step_idx"]) for r in split_rows if int(r["total_steps"]) == tot}
            if len(steps_ok) == tot and steps_ok == set(range(tot)):
                done.add(cidx)
    return done, steps_by_cube


def load_completed_from_csv(csv_path: Path) -> set[int]:
    done, _ = load_verified_steps_from_csv(csv_path)
    return done


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cubes-file", required=True, help="Datei mit 27-Tupel-Multiplizitaetswuerfeln (M=42)")
    ap.add_argument("--csv", default=None, help="Ausgabe-CSV fuer DRAT-Nachweise")
    ap.add_argument("--resume", action="store_true", help="Bereits vollstaendig in --csv belegte Bahnen ueberspringen")
    ap.add_argument("--subcase-mode", action="store_true", help="Parallelisiere und streame auf Teilfall-Ebene (fuer schwere Bahnen)")
    ap.add_argument("--direct-timeout", type=float, default=1.5)
    ap.add_argument("--sub-timeout", type=float, default=60.0)
    ap.add_argument("--wall-budget", type=float, default=14400.0, help="Wall-Clock-Limit in Sekunden (Standard 4h)")
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--no-drat", action="store_true")
    ap.add_argument("--no-h1", action="store_true", help="Nur Vergleichstest ohne H1-Zweig (nicht fuer Beweis!)")
    ap.add_argument("--start", type=int, default=0)
    ap.add_argument("--end", type=int, default=None)
    ap.add_argument("--sample", type=int, default=None, help="Zufaellige Stichprobe von N Bahnen")
    ap.add_argument("--sample-seed", type=int, default=42)
    ap.add_argument("--cadical", default="/tmp/cadical/build/cadical")
    ap.add_argument("--drat-trim", default="/tmp/drat-trim/drat-trim")
    ap.add_argument("--out", default=None, help="Ausgabedatei falls SAT gefunden")
    args = ap.parse_args()

    cubes = load_cubes(args.cubes_file)
    assert all(sum(c) == 42 for c in cubes), "Nur M=42-Wuerfel unterstuetzt"
    end = args.end if args.end is not None else len(cubes)
    if args.sample is not None:
        rng = random.Random(args.sample_seed)
        sel_indices = sorted(rng.sample(range(len(cubes)), args.sample))
    else:
        sel_indices = list(range(args.start, min(end, len(cubes))))

    csv_path = Path(args.csv) if args.csv else None
    completed_before: set[int] = set()
    steps_before: dict[int, set[tuple[int, int]]] = {}
    if args.resume and csv_path is not None:
        completed_before, steps_before = load_verified_steps_from_csv(csv_path)
        sel_indices = [i for i in sel_indices if i not in completed_before]

    drat_trim = None if args.no_drat else args.drat_trim
    include_h1 = not args.no_h1

    csv_fh = None
    csv_writer = None
    if csv_path is not None:
        csv_path.parent.mkdir(parents=True, exist_ok=True)
        write_header = (not csv_path.exists()) or (csv_path.stat().st_size == 0)
        csv_fh = open(csv_path, "a", encoding="utf-8", newline="")
        csv_writer = csv.writer(csv_fh, lineterminator="\n")
        if write_header:
            csv_writer.writerow(CSV_HEADER)
            csv_fh.flush()

    t0 = time.time()
    sat_sol = None
    stopped_budget = False

    if args.subcase_mode:
        # Subcase-Streaming-Modus: baut alle offenen (cube_idx, step_idx) Jobs und streamt jede Zeile sofort
        sub_jobs = []
        tot_by_cube: dict[int, int] = {}
        ok_by_cube: dict[int, set[int]] = defaultdict(set)
        for i in sel_indices:
            triples = cube_triples(cubes[i], include_h1=include_h1)
            tot = len(triples)
            tot_by_cube[i] = tot
            already = steps_before.get(i, set())
            for si, pt in enumerate(triples):
                if (si, tot) in already:
                    ok_by_cube[i].add(si)
                else:
                    sub_jobs.append((i, cubes[i], si, tot, pt, args.sub_timeout, args.cadical, drat_trim))

        print(
            f"START M=42 SUBCASE-MODE: {len(sub_jobs)} open subcases across {len(sel_indices)} cubes "
            f"(skipped_cubes={len(completed_before)}), workers={args.workers}, sub_t={args.sub_timeout}s, "
            f"wall_budget={args.wall_budget:.0f}s",
            flush=True,
        )
        ok_steps = 0
        unk_steps = 0
        cubes_finished = 0
        processed_steps = 0

        with concurrent.futures.ProcessPoolExecutor(max_workers=args.workers) as ex:
            in_flight: dict[concurrent.futures.Future, tuple[int, int]] = {}
            it = iter(sub_jobs)

            def submit_sub() -> bool:
                if time.time() - t0 >= args.wall_budget:
                    return False
                try:
                    job = next(it)
                except StopIteration:
                    return False
                fut = ex.submit(solve_one_subcase_m42, job)
                in_flight[fut] = (job[0], job[2])
                return True

            for _ in range(args.workers):
                if not submit_sub():
                    break

            while in_flight:
                done_futs, _ = concurrent.futures.wait(
                    in_flight.keys(), return_when=concurrent.futures.FIRST_COMPLETED
                )
                for fut in done_futs:
                    in_flight.pop(fut)
                    idx, si, tot, label, status, dt, sol, row = fut.result()
                    processed_steps += 1
                    if csv_writer is not None:
                        csv_writer.writerow(row)
                        csv_fh.flush()

                    if status == "UNSAT_SPLIT":
                        ok_steps += 1
                        ok_by_cube[idx].add(si)
                        if len(ok_by_cube[idx]) == tot:
                            cubes_finished += 1
                            el = time.time() - t0
                            print(
                                f"  [el={el:7.1f}s] CUBE {idx:4d} DONE ({tot}/{tot}) | cubes_finished={cubes_finished}/{len(sel_indices)} steps={processed_steps}/{len(sub_jobs)}",
                                flush=True,
                            )
                    elif status == "SAT":
                        sat_sol = sol
                        print(f"  *** FOUND SAT cube {idx} sub={label}: len={len(sol)}", flush=True)
                    else:
                        unk_steps += 1
                        el = time.time() - t0
                        print(f"  [el={el:7.1f}s] UNKNOWN cube {idx:4d} sub={si}/{tot} ({label}) {dt:.2f}s {row[7]}", flush=True)

                    if dt > 25.0 and status == "UNSAT_SPLIT":
                        el = time.time() - t0
                        print(f"  [el={el:7.1f}s] slow UNSAT cube {idx:4d} sub={si}/{tot} ({label}) {dt:.2f}s", flush=True)

                    if sat_sol is not None:
                        break
                    if time.time() - t0 >= args.wall_budget:
                        stopped_budget = True
                    else:
                        submit_sub()

                if sat_sol is not None:
                    for f in list(in_flight.keys()):
                        f.cancel()
                    break

        if csv_fh is not None:
            csv_fh.close()
        wall = time.time() - t0
        print(
            f"SUMMARY M=42 SUBCASE-MODE: steps={processed_steps}/{len(sub_jobs)} OK={ok_steps} UNKNOWN={unk_steps} "
            f"SAT={int(sat_sol is not None)} cubes_finished={cubes_finished}/{len(sel_indices)} "
            f"stopped_budget={stopped_budget} wall={wall:.2f}s",
            flush=True,
        )
    else:
        print(
            f"START M=42: {len(sel_indices)} cubes (skipped={len(completed_before)}, total={len(cubes)}), "
            f"workers={args.workers}, direct_t={args.direct_timeout}s, sub_t={args.sub_timeout}s, "
            f"wall_budget={args.wall_budget:.0f}s, drat={not args.no_drat}, h1={include_h1}",
            flush=True,
        )

        unsat_direct = 0
        unsat_split = 0
        unknown_cnt = 0
        cube_times: list[float] = []
        processed = 0

        with concurrent.futures.ProcessPoolExecutor(max_workers=args.workers) as ex:
            in_flight2: dict[concurrent.futures.Future, int] = {}
            it2 = iter(sel_indices)

            def submit_next() -> bool:
                if time.time() - t0 >= args.wall_budget:
                    return False
                try:
                    i = next(it2)
                except StopIteration:
                    return False
                job = (i, cubes[i], args.direct_timeout, args.sub_timeout, args.cadical, drat_trim, include_h1)
                fut = ex.submit(solve_one_cube_m42, job)
                in_flight2[fut] = i
                return True

            for _ in range(args.workers):
                if not submit_next():
                    break

            while in_flight2:
                done_futs, _ = concurrent.futures.wait(
                    in_flight2.keys(), return_when=concurrent.futures.FIRST_COMPLETED
                )
                for fut in done_futs:
                    in_flight2.pop(fut)
                    idx, status, dt, nsub, oksub, sol, rows, msg = fut.result()
                    processed += 1
                    cube_times.append(dt)
                    if csv_writer is not None:
                        for r in rows:
                            csv_writer.writerow(r)
                        csv_fh.flush()

                    if status == "UNSAT_DIRECT":
                        unsat_direct += 1
                    elif status == "UNSAT_SPLIT":
                        unsat_split += 1
                    elif status == "SAT":
                        sat_sol = sol
                        print(f"  *** FOUND SAT cube {idx}: {msg}", flush=True)
                    else:
                        unknown_cnt += 1

                    if (
                        args.sample is not None
                        or processed <= 10
                        or processed % 20 == 0
                        or status in ("SAT", "UNKNOWN")
                        or dt > 30.0
                    ):
                        el = time.time() - t0
                        print(
                            f"  [{processed:4d}/{len(sel_indices)} el={el:7.1f}s] cube {idx:4d}: "
                            f"{status:12s} {dt:6.2f}s ({oksub:2d}/{nsub:2d}) {msg}",
                            flush=True,
                        )

                    if sat_sol is not None:
                        break
                    if time.time() - t0 >= args.wall_budget:
                        stopped_budget = True
                    else:
                        submit_next()

                if sat_sol is not None:
                    for f in list(in_flight2.keys()):
                        f.cancel()
                    break

        if csv_fh is not None:
            csv_fh.close()

        wall = time.time() - t0
        avg_cube = sum(cube_times) / len(cube_times) if cube_times else 0.0
        max_cube = max(cube_times) if cube_times else 0.0
        print(
            f"SUMMARY M=42: processed={processed}/{len(sel_indices)} "
            f"UNSAT_DIRECT={unsat_direct} UNSAT_SPLIT={unsat_split} UNKNOWN={unknown_cnt} "
            f"SAT={int(sat_sol is not None)} stopped_budget={stopped_budget} "
            f"wall={wall:.2f}s avg_cube={avg_cube:.2f}s max_cube={max_cube:.2f}s",
            flush=True,
        )

    if sat_sol is not None and args.out:
        p = Path(args.out)
        p.parent.mkdir(parents=True, exist_ok=True)
        with open(p, "w", encoding="utf-8") as fh:
            for r in sat_sol:
                fh.write(" ".join(str(z) for z in r) + "\n")
        print(f"wrote {args.out}", flush=True)


if __name__ == "__main__":
    main()
