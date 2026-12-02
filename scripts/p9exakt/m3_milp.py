#!/usr/bin/env python3
"""Exakter MILP-Loeser (HiGHS) fuer M_3(R_3), k = q + 3 (full-bg3 und tspec).

Teilt exakt dieselbe Klauselspezifikation build_covering_specs() mit scripts/p9exakt/m3_exakt.py
und prueft jede gefundene Loesung sofort gegen scripts/phase9_m3_lift.py (check_m3).

Vorteil gegenueber reinem SAT bei linearen Schnitten:
  - Alle q^3 Ebenenschnitt-Ungleichungen (|R_3 cap E_{al,be,h}| >= plane_lb),
  - alle Einzelklassen-Untergrenzen (n_u(s) >= class_lb),
  - alle 3D-Schichtlemma-Ungleichungen (|A_{u,s}| >= q^2 + delta*(1 - hasfull_{u,s})),
  - sowie Symmetriebrechung (Klassen- und Koordinatenordnung)
  sind direkt als kompakte lineare Zeilen ohne Totalizer-Overhead darstellbar.

Aufruf:
  python3 scripts/p9exakt/m3_milp.py Q MODUS ZEIT [OPTIONEN]
  MODUS = min | le:M | check:DATEI | lp
"""
from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phase9_m3_lift import FieldOps, check_m3, read_reps  # noqa: E402
from m3_exakt import build_covering_specs, canonicalize_reps_for_sym, iter_all_tuples  # noqa: E402


def write_lp_model(
    lp_path: str | Path,
    q: int,
    ops: FieldOps,
    mode: str,
    t: int | None,
    cap: int | None,
    use_support: bool,
    layer_bound: int | None,
    plane_lb: int | None,
    class_lb: int | None,
    sym: bool,
    fixed_reps: set[tuple[int, int, int, int, int, int]] | None = None,
    relax_lp: bool = False,
) -> tuple[dict[tuple[int, int, int, int, int, int], str], int, int]:
    """Schreibt das exakte MILP im CPLEX-.lp-Format und liefert (x_names, n_vars, n_rows)."""
    all_tups = iter_all_tuples(q)
    pts3 = [(c0, c1, c2) for c0 in range(q) for c1 in range(q) for c2 in range(q)]

    x_name = {tup: f"x_{tup[0]}_{tup[1]}_{tup[2]}_{tup[3]}_{tup[4]}_{tup[5]}" for tup in all_tups}

    def class_names(p: tuple[int, int, int], u_idx: int, s: int) -> list[str]:
        c0, c1, c2 = p
        if u_idx == 3:
            return [x_name[c0, c1, c2, s, b, c] for b in range(q) for c in range(q)]
        if u_idx == 4:
            return [x_name[c0, c1, c2, a, s, c] for a in range(q) for c in range(q)]
        return [x_name[c0, c1, c2, a, b, s] for a in range(q) for b in range(q)]

    def pair_names(p: tuple[int, int, int], u1: int, u2: int, s1: int, s2: int) -> list[str]:
        c0, c1, c2 = p
        if (u1, u2) == (3, 4):
            return [x_name[c0, c1, c2, s1, s2, c] for c in range(q)]
        if (u1, u2) == (3, 5):
            return [x_name[c0, c1, c2, s1, b, s2] for b in range(q)]
        return [x_name[c0, c1, c2, a, s1, s2] for a in range(q)]

    need_y1 = use_support or (layer_bound is not None)
    all_bins: list[str] = list(x_name.values())
    rows: list[str] = []

    y1: dict[tuple[int, int, tuple[int, int, int]], str] = {}
    if need_y1:
        for u_idx in (3, 4, 5):
            for s in range(q):
                for p in pts3:
                    yn = f"y1_{u_idx}_{s}_{p[0]}_{p[1]}_{p[2]}"
                    y1[u_idx, s, p] = yn
                    all_bins.append(yn)
                    cn = class_names(p, u_idx, s)
                    # y1 <= sum(x)  (fuer positive Schranken: Typ 1, |A_{u,s}| >= ...)
                    rows.append(f" {yn} - " + " - ".join(cn) + " <= 0")
                    if layer_bound is not None:
                        # y1 >= x_i fuer alle i (fuer hplane <= y1 und hasfull)
                        for v in cn:
                            rows.append(f" {yn} - {v} >= 0")

    specs = build_covering_specs(ops, mode=mode, t=t)

    # Typ 0
    for c0, c1, c2 in specs["typ0"]:
        vs = [x_name[c0, c1, c2, a, b, c] for a in range(q) for b in range(q) for c in range(q)]
        rows.append(" " + " + ".join(vs) + " >= 1")

    # Typ 1
    for u_idx, s, line_pts in specs["typ1"]:
        if need_y1:
            vs = [y1[u_idx, s, p] for p in line_pts]
        else:
            vs = [v for p in line_pts for v in class_names(p, u_idx, s)]
        rows.append(" " + " + ".join(vs) + " >= 1")

    # Typ 2
    for u1, u2, s1, s2, plane_pts in specs["typ2"]:
        vs = [v for p in plane_pts for v in pair_names(p, u1, u2, s1, s2)]
        rows.append(" " + " + ".join(vs) + " >= 1")

    # Typ 3
    for a, b, c in specs["typ3"]:
        vs = [x_name[c0, c1, c2, a, b, c] for c0, c1, c2 in pts3]
        rows.append(" " + " + ".join(vs) + " >= 1")

    # 3D-Schichtlemma: |A_{u,s}| >= q^2 + delta * (1 - hasfull)
    if layer_bound is not None:
        q2 = q * q
        delta = layer_bound - q2
        assert delta >= 0
        for u_idx in (3, 4, 5):
            full_vars = []
            for s in range(q):
                hvars = []
                for h in range(q):
                    hn = f"hp_{u_idx}_{s}_{h}"
                    all_bins.append(hn)
                    hvars.append(hn)
                    # hp <= y1[u,s,(c0,c1,h)] fuer alle c0, c1
                    for c0 in range(q):
                        for c1 in range(q):
                            rows.append(f" {hn} - {y1[u_idx, s, (c0, c1, h)]} <= 0")
                fn = f"hf_{u_idx}_{s}"
                all_bins.append(fn)
                full_vars.append(fn)
                # fn <= sum(hp_h)
                rows.append(f" {fn} - " + " - ".join(hvars) + " <= 0")
                # sum_p y1 + delta * fn >= layer_bound
                ys = [y1[u_idx, s, p] for p in pts3]
                rows.append(" " + " + ".join(ys) + f" + {delta} {fn} >= {layer_bound}")

    # Ebenenschnitt-Untergrenzen
    if plane_lb is not None:
        add, mul = ops.add, ops.mul
        for al in range(q):
            for be in range(q):
                by_h: list[list[str]] = [[] for _ in range(q)]
                for tup, vn in x_name.items():
                    h = add[add[tup[0]][mul[al][tup[1]]]][mul[be][tup[2]]]
                    by_h[h].append(vn)
                for h in range(q):
                    rows.append(" " + " + ".join(by_h[h]) + f" >= {plane_lb}")

    # Einzelklassen-Untergrenzen
    if class_lb is not None:
        for u_idx in (3, 4, 5):
            for s in range(q):
                vs = [v for p in pts3 for v in class_names(p, u_idx, s)]
                rows.append(" " + " + ".join(vs) + f" >= {class_lb}")

    # Symmetriebrechung (nur full-bg3)
    if sym:
        col_sums: list[list[list[str]]] = []
        for u_idx in (3, 4, 5):
            cs = [[v for p in pts3 for v in class_names(p, u_idx, s)] for s in range(q)]
            for s in range(q - 1):
                rows.append(" " + " + ".join(cs[s]) + " - " + " - ".join(cs[s + 1]) + " >= 0")
            col_sums.append(cs)
        rows.append(" " + " + ".join(col_sums[0][0]) + " - " + " - ".join(col_sums[1][0]) + " >= 0")
        rows.append(" " + " + ".join(col_sums[1][0]) + " - " + " - ".join(col_sums[2][0]) + " >= 0")
        rows.append(f" {x_name[0, 0, 0, 0, 0, 0]} = 1")
        for coord in (0, 1, 2):
            by_v = [[vn for tup, vn in x_name.items() if tup[coord] == val] for val in range(q)]
            for j in range(2, q):
                rows.append(" " + " + ".join(by_v[1]) + " - " + " - ".join(by_v[j]) + " >= 0")

    if cap is not None:
        rows.append(" " + " + ".join(x_name.values()) + f" <= {cap}")

    with open(lp_path, "w", encoding="utf-8") as fh:
        fh.write("Minimize\n obj: " + " + ".join(x_name.values()) + "\n")
        fh.write("Subject To\n")
        for idx, row in enumerate(rows):
            fh.write(f" c{idx}:{row}\n")
        fh.write("Bounds\n")
        if fixed_reps is not None:
            for tup, vn in x_name.items():
                val = 1 if tup in fixed_reps else 0
                fh.write(f" {val} <= {vn} <= {val}\n")
        elif relax_lp:
            for vn in all_bins:
                fh.write(f" 0 <= {vn} <= 1\n")
        if not relax_lp:
            fh.write("Binary\n")
            for i in range(0, len(all_bins), 20):
                fh.write(" " + " ".join(all_bins[i : i + 20]) + "\n")
        fh.write("End\n")

    return x_name, len(all_bins), len(rows)


def parse_highs_solution(sol_path: str | Path, x_name: dict) -> list[tuple[int, int, int, int, int, int]]:
    vals: dict[str, float] = {}
    in_cols = False
    with open(sol_path, "r", encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if s.startswith("# Columns"):
                in_cols = True
                continue
            if s.startswith("# Rows"):
                break
            if in_cols and s:
                parts = s.split()
                if len(parts) >= 2 and parts[0].startswith("x_"):
                    vals[parts[0]] = float(parts[1])
    return sorted(tup for tup, vn in x_name.items() if vals.get(vn, 0.0) > 0.5)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("q", type=int)
    ap.add_argument("modus", help="min | le:M | check:DATEI | lp")
    ap.add_argument("zeit", type=float)
    ap.add_argument("--mode", choices=["full-bg3", "tspec"], default="full-bg3")
    ap.add_argument("--t", type=int, default=None)
    ap.add_argument("--support", action="store_true")
    ap.add_argument("--layer-bound", type=int, default=None)
    ap.add_argument("--plane-lb", type=int, default=None)
    ap.add_argument("--class-lb", type=int, default=None)
    ap.add_argument("--sym", type=int, default=1)
    ap.add_argument("--canon", action="store_true")
    ap.add_argument("--threads", type=int, default=2)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--highs", default="/tmp/highs/build/bin/highs")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    ops = FieldOps(args.q)
    cap = None
    fixed = None
    relax_lp = False
    if args.modus == "min":
        pass
    elif args.modus == "lp":
        relax_lp = True
    elif args.modus.startswith("le:") and args.modus[3:].isdecimal():
        cap = int(args.modus[3:])
    elif args.modus.startswith("check:"):
        reps = read_reps(args.modus[6:], args.q)
        if args.canon:
            reps = canonicalize_reps_for_sym(reps, ops)
        fixed = set(reps)
    else:
        ap.error("MODUS muss min, le:M, check:DATEI oder lp sein")

    with tempfile.TemporaryDirectory() as td:
        lp_path = Path(td) / "model.lp"
        sol_path = Path(td) / "model.sol"
        t_b0 = time.time()
        x_name, nvars, nrows = write_lp_model(
            lp_path,
            q=args.q,
            ops=ops,
            mode=args.mode,
            t=args.t,
            cap=cap,
            use_support=args.support,
            layer_bound=args.layer_bound,
            plane_lb=args.plane_lb,
            class_lb=args.class_lb,
            sym=bool(args.sym),
            fixed_reps=fixed,
            relax_lp=relax_lp,
        )
        build_s = time.time() - t_b0

        cmd = [
            args.highs,
            str(lp_path),
            f"--time_limit={args.zeit}",
            f"--threads={args.threads}",
            f"--random_seed={args.seed}",
            f"--solution_file={sol_path}",
        ]
        t0 = time.time()
        proc = subprocess.run(cmd, capture_output=True, text=True)
        solve_s = time.time() - t0
        out = proc.stdout

        status = "UNKNOWN"
        obj = None
        bound = None
        for ln in out.splitlines():
            m_st = re.search(r"Model status\s*:\s*(.+)", ln)
            if m_st:
                status = m_st.group(1).strip()
            m_mip_st = re.match(r"^\s*Status\s{2,}(.+)$", ln)
            if m_mip_st:
                status = m_mip_st.group(1).strip()
            m_obj = re.search(r"Objective value\s*:\s*([0-9eE.+\-]+)", ln)
            if m_obj:
                obj = float(m_obj.group(1))
            m_pb = re.match(r"^\s*Primal bound\s+([0-9eE.+\-]+)", ln)
            if m_pb:
                obj = float(m_pb.group(1))
            m_db = re.match(r"^\s*Dual bound\s+([0-9eE.+\-]+)", ln)
            if m_db:
                bound = float(m_db.group(1))
            m_bd = re.search(r"Best bound\s*:\s*([0-9eE.+\-]+)", ln)
            if m_bd:
                bound = float(m_bd.group(1))

        print(
            f"q={args.q} mode={args.mode} modus={args.modus} vars={nvars} rows={nrows} "
            f"build={build_s:.2f}s zeit={solve_s:.2f}s status={status} obj={obj} bound={bound}"
        )
        for ln in out.splitlines()[-18:]:
            if ln.strip():
                print("  |", ln)

        if not relax_lp and sol_path.exists() and obj is not None:
            sol = parse_highs_solution(sol_path, x_name)
            if sol:
                chk = check_m3(sol, ops, mode=args.mode, t=args.t)
                print(f"sol_len={len(sol)} check_m3_total={chk['total']}")
                if chk["total"] != 0:
                    sys.exit(2)
                if args.out:
                    p = Path(args.out)
                    p.parent.mkdir(parents=True, exist_ok=True)
                    with open(p, "w", encoding="utf-8") as fh:
                        for r in sol:
                            fh.write(" ".join(str(z) for z in r) + "\n")
                    print(f"wrote {args.out}")


if __name__ == "__main__":
    main()
