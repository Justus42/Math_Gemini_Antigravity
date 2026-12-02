#!/usr/bin/env python3
"""Exakter CP-SAT-Test im 3D-Modell M_3(R_3), k = q + 3, Modus full-bg3 (OR-Tools).

Vorlage: scripts/p8lin/m2_exakt.py (2D-Modell M(R)).
Bedingungen von M_3(R_3) im Modus full-bg3 (identisch zu scripts/phase9_m3_lift.py):
  Variablen: x(c0, c1, c2, a, b, c) in {0, 1} fuer alle q^6 Tupel in F_q^6.
  Typ 0: jedes (c0, c1, c2) in F_q^3 kommt >= 1 mal vor (q^3 Klauseln).
  Typ 1: fuer u in {a, b, c}, s in F_q, (v, w) in D_1 = F_q^2, (p0, p1) in F_q^2:
         mindestens ein Vertreter mit u = s und (c0 - v*c2, c1 - w*c2) = (p0, p1) (3*q^5 Klauseln).
  Typ 2: fuer {u1, u2} in {{a,b}, {a,c}, {b,c}}, (s1, s2) in F_q^2, (al, be) in N_2 = F_q^2, h in F_q:
         mindestens ein Vertreter mit (u1, u2) = (s1, s2) und c0 + al*c1 + be*c2 = h (3*q^5 Klauseln).
  Typ 3: jedes (a, b, c) in F_q^3 kommt >= 1 mal vor (q^3 Klauseln).

Optionale, fuer JEDE gueltige full-bg3-Liste bewiesene Zusatzbedingungen (standardmaessig aus):
  --support:      Fuehrt Punkt-Traegervariablen y1[u, s, p] fuer Typ 1 ein (Klausellaenge q statt q^3).
  --layer-bound:  3D-Schichtlemma (Codex §1, §5): Jede Einzelklasse A_{u,s} enthaelt eine volle
                  horizontale z-Ebene H_h = {c2 = h} oder hat |A_{u,s}| >= ceil(q^3 / (q - 1)) = q^2 + q + 2.
                  Implementiert mit Punkt-Traegervariablen y1 und Ebenenvariablen (analog --bruen).
  --plane-lb L:   Ebenenschnitt-Untergrenze: jede der q^3 Ebenen E_{al,be,h} = {c0 + al*c1 + be*c2 = h}
                  enthaelt mindestens L Vertreter (z. B. L = m_2(q): 12 bei q=3, 22 bei q=4;
                  oder L = m_{2,3}(3) = 13 bei q=3).
  --cnf-cardinality: Zusaetzliche boolesche Totalizer-Kodierung fuer le:M (wie in m2_exakt.py).

Symmetriebrechung (abschaltbar mit SYM=0; nur fuer full-bg3):
  - Spaltenpermutation S_3: n_a(0) >= n_b(0) >= n_c(0)
  - Symbolumbenennung S_q^3: n_u(0) >= n_u(1) >= ... >= n_u(q-1) fuer u in {a, b, c}
  - Translation in F_q^3 (auf einen Typ-3-Zeugen fuer (0,0,0)): x(0,0,0,0,0,0) = 1
  - Diagonale Skalierung diag(lam0, lam1, lam2) in B_3(F_q):
    X(1) >= X(j), Y(1) >= Y(j), Z(1) >= Z(j) fuer j = 2..q-1.

Aufruf:
  python3 scripts/p9exakt/m3_exakt.py Q MODUS ZEIT [HINWEIS] [--support] [--layer-bound] [--plane-lb L]
  MODUS = min | le:M | check:DATEI | drycheck:DATEI
    - min:             Minimiere |R_3| mit CP-SAT.
    - le:M:            Machbarkeit |R_3| <= M mit CP-SAT.
    - check:DATEI:     Positivkontrolle in CP-SAT: fixiert x auf DATEI und loest das CP-SAT-Modell.
    - drycheck:DATEI:  Reine Python-Pruefung derselben Klausel-/Schnittdefinitionen (ohne OR-Tools).
"""
from __future__ import annotations

import argparse
import itertools
import math
import os
import sys
import time
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from phase9_m3_lift import FieldOps, check_m3, directions_and_normals, read_reps  # noqa: E402


def iter_all_tuples(q: int) -> list[tuple[int, int, int, int, int, int]]:
    return list(itertools.product(range(q), repeat=6))


def build_covering_specs(
    ops: FieldOps, mode: str = "full-bg3", t: int | None = None
) -> dict[str, list]:
    """Erzeugt die exakten Abdeckungsbedingungen Typ 0-3 identisch zu phase9_m3_lift.check_m3.

    Rueckgabe:
      typ0: Liste von (c0, c1, c2)
      typ1: Liste von (u_idx, s, line_pts) mit u_idx in (3, 4, 5), line_pts = Liste von q Punkten
      typ2: Liste von (u1_idx, u2_idx, s1, s2, plane_pts) mit plane_pts = Liste von q^2 Punkten
      typ3: Liste von (a, b, c)
    """
    q = ops.q
    add, sub, mul = ops.add, ops.sub, ops.mul
    d1, n2 = directions_and_normals(ops, mode, t)
    pts3 = [(c0, c1, c2) for c0 in range(q) for c1 in range(q) for c2 in range(q)]

    typ0 = list(pts3)

    # Typ 1: (c0 - v*c2, c1 - w*c2) = (p0, p1)
    # Gruppiere Punkte nach (v, w) -> {(p0, p1): [pts]} exakt wie in check_m3.
    typ1 = []
    for v, w in d1:
        lines: dict[tuple[int, int], list[tuple[int, int, int]]] = {}
        for c0, c1, c2 in pts3:
            key = (sub[c0][mul[v][c2]], sub[c1][mul[w][c2]])
            lines.setdefault(key, []).append((c0, c1, c2))
        assert len(lines) == q * q
        for key in sorted(lines):
            line_pts = lines[key]
            assert len(line_pts) == q
            for u_idx in (3, 4, 5):
                for s in range(q):
                    typ1.append((u_idx, s, line_pts))

    # Typ 2: c0 + al*c1 + be*c2 = h
    typ2 = []
    for al, be in n2:
        planes: dict[int, list[tuple[int, int, int]]] = {}
        for c0, c1, c2 in pts3:
            h = add[add[c0][mul[al][c1]]][mul[be][c2]]
            planes.setdefault(h, []).append((c0, c1, c2))
        assert len(planes) == q
        for h in sorted(planes):
            plane_pts = planes[h]
            assert len(plane_pts) == q * q
            for u1_idx, u2_idx in ((3, 4), (3, 5), (4, 5)):
                for s1 in range(q):
                    for s2 in range(q):
                        typ2.append((u1_idx, u2_idx, s1, s2, plane_pts))

    typ3 = [(a, b, c) for a in range(q) for b in range(q) for c in range(q)]

    return {
        "typ0": typ0,
        "typ1": typ1,
        "typ2": typ2,
        "typ3": typ3,
        "num_d1": len(d1),
        "num_n2": len(n2),
    }


def canonicalize_reps_for_sym(
    reps: list[tuple[int, int, int, int, int, int]], ops: FieldOps
) -> list[tuple[int, int, int, int, int, int]]:
    """Ueberfuehrt jede gueltige full-bg3-Liste durch erlaubte Symmetrien in SYM=1-Normalform."""
    q = ops.q
    sub, mul = ops.sub, ops.mul
    inv = {}
    for x in range(1, q):
        for y in range(1, q):
            if mul[x][y] == 1:
                inv[x] = y
                break

    # 1. Spaltenreihenfolge nach max_s n_u(s) absteigend
    col_counts = []
    for idx in (3, 4, 5):
        cnt = [0] * q
        for r in reps:
            cnt[r[idx]] += 1
        col_counts.append((max(cnt), idx))
    col_counts.sort(key=lambda z: (-z[0], z[1]))
    perm_cols = [idx for _, idx in col_counts]
    cur = [(r[0], r[1], r[2], r[perm_cols[0]], r[perm_cols[1]], r[perm_cols[2]]) for r in reps]

    # 2. Symbolumbenennung je Spalte nach Klassenanzahl absteigend
    maps = []
    for pos in (3, 4, 5):
        cnt = [0] * q
        for r in cur:
            cnt[r[pos]] += 1
        order = sorted(range(q), key=lambda s: (-cnt[s], s))
        mp = {old: new for new, old in enumerate(order)}
        maps.append(mp)
    cur = [(r[0], r[1], r[2], maps[0][r[3]], maps[1][r[4]], maps[2][r[5]]) for r in cur]

    # 3. Translation: waehle einen Zeugen mit (a, b, c) = (0, 0, 0) und verschiebe nach (0, 0, 0)
    zero_witnesses = [r for r in cur if r[3] == 0 and r[4] == 0 and r[5] == 0]
    if not zero_witnesses:
        raise ValueError("Liste verletzt Typ 3 fuer (0,0,0)")
    t0, t1, t2 = zero_witnesses[0][:3]
    cur = [(sub[r[0]][t0], sub[r[1]][t1], sub[r[2]][t2], r[3], r[4], r[5]) for r in cur]

    # 4. Diagonale Skalierung auf c0, c1, c2 unabhaengig: argmax_{j != 0} auf 1 abbilden
    lams = []
    for coord in (0, 1, 2):
        cnt = [0] * q
        for r in cur:
            cnt[r[coord]] += 1
        best_j = max(range(1, q), key=lambda j: (cnt[j], -j))
        lams.append(inv[best_j])
    cur = [
        (mul[lams[0]][r[0]], mul[lams[1]][r[1]], mul[lams[2]][r[2]], r[3], r[4], r[5])
        for r in cur
    ]
    return sorted(cur)


def drycheck_reps(
    reps: list[tuple[int, int, int, int, int, int]],
    ops: FieldOps,
    mode: str,
    t: int | None,
    layer_bound: bool,
    plane_lb: int | None,
    symmetry: bool,
) -> int:
    """Prueft eine Liste direkt gegen alle Klauseln und Zusatzbedingungen (ohne OR-Tools)."""
    q = ops.q
    add, mul = ops.add, ops.mul
    specs = build_covering_specs(ops, mode=mode, t=t)
    rep_set = set(reps)

    miss0 = sum(
        1
        for c0, c1, c2 in specs["typ0"]
        if not any((c0, c1, c2, a, b, c) in rep_set for a in range(q) for b in range(q) for c in range(q))
    )
    miss1 = 0
    for u_idx, s, line_pts in specs["typ1"]:
        hit = False
        for c0, c1, c2 in line_pts:
            for s2 in range(q):
                for s3 in range(q):
                    if u_idx == 3:
                        tup = (c0, c1, c2, s, s2, s3)
                    elif u_idx == 4:
                        tup = (c0, c1, c2, s2, s, s3)
                    else:
                        tup = (c0, c1, c2, s2, s3, s)
                    if tup in rep_set:
                        hit = True
                        break
                if hit:
                    break
            if hit:
                break
        if not hit:
            miss1 += 1

    miss2 = 0
    for u1_idx, u2_idx, s1, s2, plane_pts in specs["typ2"]:
        hit = False
        for c0, c1, c2 in plane_pts:
            for s3 in range(q):
                if (u1_idx, u2_idx) == (3, 4):
                    tup = (c0, c1, c2, s1, s2, s3)
                elif (u1_idx, u2_idx) == (3, 5):
                    tup = (c0, c1, c2, s1, s3, s2)
                else:
                    tup = (c0, c1, c2, s3, s1, s2)
                if tup in rep_set:
                    hit = True
                    break
            if hit:
                break
        if not hit:
            miss2 += 1

    miss3 = sum(
        1
        for a, b, c in specs["typ3"]
        if not any((c0, c1, c2, a, b, c) in rep_set for c0 in range(q) for c1 in range(q) for c2 in range(q))
    )

    ref = check_m3(reps, ops, mode=mode, t=t)
    clause_mismatch = (
        miss0 != ref["miss0"]
        or miss1 != ref["miss1"]
        or miss2 != ref["miss2"]
        or miss3 != ref["miss3"]
    )

    extra_fail = 0
    if layer_bound:
        delta = math.ceil(q ** 3 / (q - 1)) - q * q  # = q + 2 fuer q >= 3
        for u_idx in (3, 4, 5):
            full_cnt = 0
            for s in range(q):
                supp = {(r[0], r[1], r[2]) for r in reps if r[u_idx] == s}
                has_full = any(
                    all((c0, c1, h) in supp for c0 in range(q) for c1 in range(q))
                    for h in range(q)
                )
                if has_full:
                    full_cnt += 1
                if len(supp) < q * q + delta * (0 if has_full else 1):
                    extra_fail += 1
            if len(reps) < q * (q * q + delta) - delta * full_cnt:
                extra_fail += 1

    if plane_lb is not None:
        for al in range(q):
            for be in range(q):
                cnt = [0] * q
                for c0, c1, c2, *_ in reps:
                    h = add[add[c0][mul[al][c1]]][mul[be][c2]]
                    cnt[h] += 1
                for h in range(q):
                    if cnt[h] < plane_lb:
                        extra_fail += 1

    sym_fail = 0
    if symmetry:
        n_col = [[sum(1 for r in reps if r[u_idx] == s) for s in range(q)] for u_idx in (3, 4, 5)]
        for c_arr in n_col:
            for s in range(q - 1):
                if c_arr[s] < c_arr[s + 1]:
                    sym_fail += 1
        if not (n_col[0][0] >= n_col[1][0] >= n_col[2][0]):
            sym_fail += 1
        if (0, 0, 0, 0, 0, 0) not in rep_set:
            sym_fail += 1
        for coord in (0, 1, 2):
            cnt = [sum(1 for r in reps if r[coord] == val) for val in range(q)]
            for j in range(2, q):
                if cnt[1] < cnt[j]:
                    sym_fail += 1

    print(
        f"drycheck q={q} mode={mode} m={len(reps)} | "
        f"clauses=(Typ0:{len(specs['typ0'])}, Typ1:{len(specs['typ1'])}, "
        f"Typ2:{len(specs['typ2'])}, Typ3:{len(specs['typ3'])}) | "
        f"miss=({miss0},{miss1},{miss2},{miss3}) ref_match={not clause_mismatch} | "
        f"extra_fail={extra_fail} sym_fail={sym_fail}"
    )
    return 0 if (miss0 + miss1 + miss2 + miss3 == 0 and not clause_mismatch and extra_fail == 0 and sym_fail == 0) else 1


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("q", type=int, help="Primzahlpotenz q >= 3")
    ap.add_argument("modus", help="min | le:M | check:DATEI | drycheck:DATEI")
    ap.add_argument("zeit", type=float, help="Zeitlimit in Sekunden")
    ap.add_argument("hint", nargs="?", help="optionale Startliste (6 Ganzzahlen je Zeile)")
    ap.add_argument("--mode", choices=["full-bg3", "tspec"], default="full-bg3")
    ap.add_argument("--t", type=int, default=None, help="Staerke t (nur fuer --mode tspec)")
    ap.add_argument("--support", action="store_true", help="Punkt-Traegervariablen y1 fuer Typ 1 nutzen")
    ap.add_argument("--layer-bound", action="store_true", help="3D-Schichtlemma (analog --bruen) aktivieren")
    ap.add_argument("--plane-lb", type=int, default=None, help="Ebenenschnitt-Untergrenze L je Ebene E_{al,be,h}")
    ap.add_argument("--cnf-cardinality", action="store_true", help="Totalizer-Kodierung fuer le:M aktivieren")
    ap.add_argument("--canon-hint", action="store_true", help="Hinweis/Pruefliste vorab in SYM=1-Normalform bringen")
    args = ap.parse_args()

    q = args.q
    if q < 3:
        ap.error("q muss >= 3 sein")
    symmetry = os.environ.get("SYM", "1") == "1"
    if args.mode != "full-bg3" and symmetry:
        ap.error("SYM=1 (diagonale Skalierung) ist nur fuer --mode full-bg3 bewiesen; nutze SYM=0 fuer tspec")
    if args.mode != "full-bg3" and (args.layer_bound or args.plane_lb is not None):
        ap.error("--layer-bound und --plane-lb setzen --mode full-bg3 voraus")

    ops = FieldOps(q)

    cap: int | None = None
    check_file: str | None = None
    drycheck_file: str | None = None
    if args.modus == "min":
        pass
    elif args.modus.startswith("le:") and args.modus[3:].isdecimal():
        cap = int(args.modus[3:])
    elif args.modus.startswith("check:"):
        check_file = args.modus[6:]
    elif args.modus.startswith("drycheck:"):
        drycheck_file = args.modus[9:]
    else:
        ap.error("MODUS muss min, le:M, check:DATEI oder drycheck:DATEI sein")

    if drycheck_file is not None:
        reps = read_reps(drycheck_file, q)
        if args.canon_hint:
            reps = canonicalize_reps_for_sym(reps, ops)
        rc = drycheck_reps(
            reps,
            ops,
            mode=args.mode,
            t=args.t,
            layer_bound=args.layer_bound,
            plane_lb=args.plane_lb,
            symmetry=symmetry,
        )
        sys.exit(rc)

    try:
        from ortools.sat.python import cp_model
    except ImportError as exc:
        sys.exit(f"FEHLER: OR-Tools (ortools.sat.python.cp_model) nicht verfuegbar: {exc}")

    t_build0 = time.time()
    m = cp_model.CpModel()
    all_tups = iter_all_tuples(q)
    x = {tup: m.NewBoolVar(f"x_{tup[0]}_{tup[1]}_{tup[2]}_{tup[3]}_{tup[4]}_{tup[5]}") for tup in all_tups}
    tot = sum(x.values())

    pts3 = [(c0, c1, c2) for c0 in range(q) for c1 in range(q) for c2 in range(q)]

    def class_vars(p: tuple[int, int, int], u_idx: int, s: int):
        c0, c1, c2 = p
        if u_idx == 3:
            return [x[c0, c1, c2, s, b, c] for b in range(q) for c in range(q)]
        if u_idx == 4:
            return [x[c0, c1, c2, a, s, c] for a in range(q) for c in range(q)]
        return [x[c0, c1, c2, a, b, s] for a in range(q) for b in range(q)]

    def pair_vars(p: tuple[int, int, int], u1_idx: int, u2_idx: int, s1: int, s2: int):
        c0, c1, c2 = p
        if (u1_idx, u2_idx) == (3, 4):
            return [x[c0, c1, c2, s1, s2, c] for c in range(q)]
        if (u1_idx, u2_idx) == (3, 5):
            return [x[c0, c1, c2, s1, b, s2] for b in range(q)]
        return [x[c0, c1, c2, a, s1, s2] for a in range(q)]

    def add_at_most(rows, limit: int) -> None:
        m.Add(sum(rows) <= limit)
        if not args.cnf_cardinality or limit >= len(rows):
            return

        def totalize(inputs):
            if len(inputs) == 1:
                return inputs
            mid = len(inputs) // 2
            left = totalize(inputs[:mid])
            right = totalize(inputs[mid:])
            output = [m.NewBoolVar("") for _ in range(min(limit + 1, len(left) + len(right)))]
            for i in range(len(left) + 1):
                for j in range(max(0, 1 - i), min(len(right), len(output) - i) + 1):
                    clause = [output[i + j - 1]]
                    if i:
                        clause.append(~left[i - 1])
                    if j:
                        clause.append(~right[j - 1])
                    m.AddBoolOr(clause)
            return output

        m.AddBoolOr([~totalize(rows)[limit]])

    use_support = args.support or args.layer_bound
    y1 = {}
    if use_support:
        for u_idx in (3, 4, 5):
            for s in range(q):
                for p in pts3:
                    v = m.NewBoolVar(f"y1_{u_idx}_{s}_{p[0]}_{p[1]}_{p[2]}")
                    m.AddMaxEquality(v, class_vars(p, u_idx, s))
                    y1[u_idx, s, p] = v

    if args.layer_bound:
        delta = math.ceil(q ** 3 / (q - 1)) - q * q  # q + 2 fuer q >= 3
        for u_idx in (3, 4, 5):
            full_classes = []
            for s in range(q):
                full_planes = []
                for h in range(q):
                    fp = m.NewBoolVar(f"hplane_{u_idx}_{s}_{h}")
                    m.AddMinEquality(fp, [y1[u_idx, s, (c0, c1, h)] for c0 in range(q) for c1 in range(q)])
                    full_planes.append(fp)
                has_full = m.NewBoolVar(f"hasfull_{u_idx}_{s}")
                m.AddMaxEquality(has_full, full_planes)
                m.Add(sum(y1[u_idx, s, p] for p in pts3) >= q * q + delta * (1 - has_full))
                full_classes.append(has_full)
            m.Add(tot >= q * (q * q + delta) - delta * sum(full_classes))
            if cap is not None:
                m.Add(sum(full_classes) >= q - (cap - q ** 3) // delta)

    specs = build_covering_specs(ops, mode=args.mode, t=args.t)

    # Typ 0
    for c0, c1, c2 in specs["typ0"]:
        m.AddBoolOr([x[c0, c1, c2, a, b, c] for a in range(q) for b in range(q) for c in range(q)])

    # Typ 1
    for u_idx, s, line_pts in specs["typ1"]:
        if use_support:
            m.AddBoolOr([y1[u_idx, s, p] for p in line_pts])
        else:
            m.AddBoolOr([v for p in line_pts for v in class_vars(p, u_idx, s)])

    # Typ 2
    for u1_idx, u2_idx, s1, s2, plane_pts in specs["typ2"]:
        m.AddBoolOr([v for p in plane_pts for v in pair_vars(p, u1_idx, u2_idx, s1, s2)])

    # Typ 3
    for a, b, c in specs["typ3"]:
        m.AddBoolOr([x[c0, c1, c2, a, b, c] for c0, c1, c2 in pts3])

    # Optionale Ebenenschnitt-Untergrenzen: |R_3 cap E_{al,be,h}| >= plane_lb
    if args.plane_lb is not None:
        add, mul = ops.add, ops.mul
        for al in range(q):
            for be in range(q):
                by_h: list[list] = [[] for _ in range(q)]
                for tup, var in x.items():
                    h = add[add[tup[0]][mul[al][tup[1]]]][mul[be][tup[2]]]
                    by_h[h].append(var)
                for h in range(q):
                    m.Add(sum(by_h[h]) >= args.plane_lb)
        m.Add(tot >= q * args.plane_lb)

    # Symmetriebrechung
    if symmetry:
        n_col = []
        for u_idx in (3, 4, 5):
            counts = [sum(v for p in pts3 for v in class_vars(p, u_idx, s)) for s in range(q)]
            for s in range(q - 1):
                m.Add(counts[s] >= counts[s + 1])
            n_col.append(counts)
        m.Add(n_col[0][0] >= n_col[1][0])
        m.Add(n_col[1][0] >= n_col[2][0])
        m.Add(x[0, 0, 0, 0, 0, 0] == 1)
        for coord in (0, 1, 2):
            c_sums = [sum(var for tup, var in x.items() if tup[coord] == val) for val in range(q)]
            for j in range(2, q):
                m.Add(c_sums[1] >= c_sums[j])

    if check_file is not None:
        reps = read_reps(check_file, q)
        if args.canon_hint:
            reps = canonicalize_reps_for_sym(reps, ops)
        rep_set = set(reps)
        for tup, var in x.items():
            m.Add(var == int(tup in rep_set))
    elif cap is None:
        m.Minimize(tot)
    else:
        add_at_most(list(x.values()), cap)

    if args.hint:
        reps_h = read_reps(args.hint, q)
        if args.canon_hint:
            reps_h = canonicalize_reps_for_sym(reps_h, ops)
        hset = set(reps_h)
        for tup, var in x.items():
            m.AddHint(var, int(tup in hset))

    build_s = time.time() - t_build0

    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = args.zeit
    solver.parameters.num_workers = int(os.environ.get("WORKERS", "2"))
    solver.parameters.log_search_progress = os.environ.get("LOG", "0") == "1"
    if "SEED" in os.environ:
        solver.parameters.random_seed = int(os.environ["SEED"])
    if "LINEARIZATION" in os.environ:
        solver.parameters.linearization_level = int(os.environ["LINEARIZATION"])

    t0 = time.time()
    st = solver.Solve(m)
    solve_s = time.time() - t0
    obj = solver.ObjectiveValue() if (st in (cp_model.OPTIMAL, cp_model.FEASIBLE) and cap is None and check_file is None) else None
    bound = solver.BestObjectiveBound() if (cap is None and check_file is None) else None

    print(
        f"q={q} mode={args.mode} modus={args.modus} sym={int(symmetry)} "
        f"supp={int(use_support)} layer={int(args.layer_bound)} plane_lb={args.plane_lb} "
        f"status={solver.StatusName(st)} build={build_s:.2f}s zeit={solve_s:.2f}s "
        f"obj={obj} schranke={bound} branches={solver.NumBranches()} konflikte={solver.NumConflicts()}"
    )

    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        sol = sorted(tup for tup, var in x.items() if solver.Value(var))
        chk = check_m3(sol, ops, mode=args.mode, t=args.t)
        print(f"sol_len={len(sol)} check_m3_total={chk['total']}")
        out = os.environ.get("OUT")
        if out:
            p = Path(out)
            p.parent.mkdir(parents=True, exist_ok=True)
            with open(p, "w", encoding="utf-8") as fh:
                for r in sol:
                    fh.write(" ".join(str(z) for z in r) + "\n")
            print(f"wrote {out}")


if __name__ == "__main__":
    main()
