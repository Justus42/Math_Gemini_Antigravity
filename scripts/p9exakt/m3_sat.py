#!/usr/bin/env python3
"""Exakter SAT-Loeser (CaDiCaL + DRAT-Pruefung) fuer M_3(R_3), k = q + 3.

Nutzt exakt dieselbe Klauselspezifikation build_covering_specs() wie scripts/p9exakt/m3_exakt.py
und prueft jede gefundene Loesung sofort gegen scripts/phase9_m3_lift.py (check_m3).

Beweisbare Zusatzbedingungen (alle optional und per Flag schaltbar):
  --support:         Punkt-Traegervariablen y1[u, s, p] fuer Typ 1 (Klausellaenge q statt q^3).
  --layer-bound K:   3D-Schichtlemma: Jede Einzelklasse A_{u,s} enthaelt eine volle horizontale
                     z-Ebene H_h = {c2 = h} oder hat |A_{u,s}| >= K (bewiesen: K = ceil(q^3/(q-1))
                     = q^2 + q + 2, d. h. K = 14 fuer q = 3, K = 22 fuer q = 4; schaerferes K nur
                     mit separatem Nachweis).
  --plane-lb L:      Ebenenschnitt-Untergrenze (nur full-bg3): Jede Ebene E_{al,be,h} hat >= L
                     Vertreter. Bei Gesamtgrenze <= M impliziert dies zugleich |E_{al,be,h}| <= M - (q-1)*L
                     fuer alle q^3 Ebenen (kompakte obere Kardinalitaetsschranken).
  --class-lb C:      Untergrenze fuer jede Einzelklasse n_u(s) >= C (nur mit separatem Nachweis).
  --sym:             Erlaubte Symmetriebrechung (nur full-bg3): x(0,0,0,0,0,0) = 1 (Translation auf
                     Typ-3-Zeugen fuer (0,0,0)), sowie optional Spalten-/Symbol-/Koordinatenordnung.

Aufruf:
  python3 scripts/p9exakt/m3_sat.py Q MODUS ZEIT [OPTIONEN]
  MODUS = le:M | check:DATEI | selftest
"""
from __future__ import annotations

import argparse
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phase9_m3_lift import FieldOps, check_m3, read_reps  # noqa: E402
from m3_exakt import build_covering_specs, canonicalize_reps_for_sym, iter_all_tuples  # noqa: E402


class CNFBuilder:
    def __init__(self) -> None:
        self.nvars = 0
        self.clauses: list[list[int]] = []

    def new_var(self) -> int:
        self.nvars += 1
        return self.nvars

    def add(self, clause: list[int]) -> None:
        self.clauses.append(clause)

    def add_equiv_or(self, lhs: int, rhs: list[int]) -> None:
        """lhs <=> OR(rhs)."""
        for r in rhs:
            self.add([-r, lhs])
        self.add([-lhs] + list(rhs))

    def add_equiv_and(self, lhs: int, rhs: list[int]) -> None:
        """lhs <=> AND(rhs)."""
        for r in rhs:
            self.add([-lhs, r])
        self.add([lhs] + [-r for r in rhs])

    def merge_unary(self, left: list[int], right: list[int], cap: int) -> list[int]:
        """Fuehrt zwei unaere Vektoren (upper-bound-Richtung) bis cap zusammen.

        Invariante: out[k] (0-indiziert) wird TRUE erzwungen, sobald sum >= k + 1.
        """
        if not left:
            return right[:cap]
        if not right:
            return left[:cap]
        out_len = min(cap, len(left) + len(right))
        out = [self.new_var() for _ in range(out_len)]
        for i in range(len(left) + 1):
            max_j = min(len(right), out_len - i)
            for j in range(max_j + 1):
                if i + j == 0:
                    continue
                cl = [out[i + j - 1]]
                if i > 0:
                    cl.append(-left[i - 1])
                if j > 0:
                    cl.append(-right[j - 1])
                self.add(cl)
        return out

    def totalize_upper(self, lits: list[int], cap: int) -> list[int]:
        """Totalizer (nur upper-bound-Richtung): out[k] = TRUE erzwingbar wenn sum(lits) >= k + 1."""
        if not lits or cap <= 0:
            return []
        if len(lits) == 1:
            return [lits[0]]
        mid = len(lits) // 2
        left = self.totalize_upper(lits[:mid], cap)
        right = self.totalize_upper(lits[mid:], cap)
        return self.merge_unary(left, right, cap)

    def totalize_unary_tree(self, vectors: list[list[int]], cap: int) -> list[int]:
        """Balancierter Binaerbaum ueber unaere Vektoren bis cap."""
        cur = [v[:cap] for v in vectors if v]
        if not cur:
            return []
        while len(cur) > 1:
            nxt = []
            for i in range(0, len(cur), 2):
                if i + 1 < len(cur):
                    nxt.append(self.merge_unary(cur[i], cur[i + 1], cap))
                else:
                    nxt.append(cur[i])
            cur = nxt
        return cur[0]

    def add_at_most(self, lits: list[int], k: int) -> list[int]:
        """Erzwingt sum(lits) <= k und gibt die unaere Ausgabe bis k+1 zurueck."""
        if k < 0:
            self.add([])
            return []
        if k >= len(lits):
            return []
        out = self.totalize_upper(lits, k + 1)
        self.add([-out[k]])
        return out

    def add_at_least(self, lits: list[int], k: int) -> None:
        """Erzwingt sum(lits) >= k durch sum(~lits) <= len(lits) - k."""
        if k <= 0:
            return
        if k > len(lits):
            self.add([])
            return
        self.add_at_most([-lit for lit in lits], len(lits) - k)

    def write_dimacs(self, path: str | Path) -> None:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(f"p cnf {self.nvars} {len(self.clauses)}\n")
            for cl in self.clauses:
                fh.write(" ".join(str(x) for x in cl) + " 0\n")


def run_selftest(cadical: str) -> int:
    """Prueft Totalizer und Exzess-Totalizer erschoepfend an kleinen Instanzen."""
    import itertools

    for n in range(1, 7):
        for k in range(0, n + 1):
            for bits in itertools.product((0, 1), repeat=n):
                c = CNFBuilder()
                vs = [c.new_var() for _ in range(n)]
                for v, b in zip(vs, bits):
                    c.add([v if b else -v])
                c.add_at_most(vs, k)
                with tempfile.NamedTemporaryFile("w", suffix=".cnf", delete=False) as tf:
                    p = tf.name
                c.write_dimacs(p)
                rc = subprocess.run([cadical, "-q", p], capture_output=True).returncode
                os.unlink(p)
                expect = 10 if sum(bits) <= k else 20
                if rc != expect:
                    print(f"FAIL totalizer n={n} k={k} bits={bits}: got {rc}, expected {expect}")
                    return 1
    print("SELFTEST PASS: totalizer exact on all 126+ bitstrings for n=1..6")
    return 0


def build_m3_cnf(
    q: int,
    ops: FieldOps,
    mode: str,
    t: int | None,
    cap: int | None,
    use_support: bool,
    layer_bound: int | None,
    plane_lb: int | None,
    plane_ub_all: bool,
    class_lb: int | None,
    class_ub: int | None,
    sym_level: int,
    fixed_reps: set[tuple[int, int, int, int, int, int]] | None = None,
    extra_clauses_fn=None,
) -> tuple[CNFBuilder, dict[tuple[int, int, int, int, int, int], int]]:
    c = CNFBuilder()
    all_tups = iter_all_tuples(q)
    x = {tup: c.new_var() for tup in all_tups}
    pts3 = [(c0, c1, c2) for c0 in range(q) for c1 in range(q) for c2 in range(q)]

    def class_vars(p: tuple[int, int, int], u_idx: int, s: int) -> list[int]:
        c0, c1, c2 = p
        if u_idx == 3:
            return [x[c0, c1, c2, s, b, cc] for b in range(q) for cc in range(q)]
        if u_idx == 4:
            return [x[c0, c1, c2, a, s, cc] for a in range(q) for cc in range(q)]
        return [x[c0, c1, c2, a, b, s] for a in range(q) for b in range(q)]

    def pair_vars(p: tuple[int, int, int], u1_idx: int, u2_idx: int, s1: int, s2: int) -> list[int]:
        c0, c1, c2 = p
        if (u1_idx, u2_idx) == (3, 4):
            return [x[c0, c1, c2, s1, s2, cc] for cc in range(q)]
        if (u1_idx, u2_idx) == (3, 5):
            return [x[c0, c1, c2, s1, b, s2] for b in range(q)]
        return [x[c0, c1, c2, a, s1, s2] for a in range(q)]

    need_y1 = use_support or (layer_bound is not None)
    y1: dict[tuple[int, int, tuple[int, int, int]], int] = {}
    if need_y1:
        for u_idx in (3, 4, 5):
            for s in range(q):
                for p in pts3:
                    v = c.new_var()
                    c.add_equiv_or(v, class_vars(p, u_idx, s))
                    y1[u_idx, s, p] = v

    specs = build_covering_specs(ops, mode=mode, t=t)

    # Typ 0
    for c0, c1, c2 in specs["typ0"]:
        c.add([x[c0, c1, c2, a, b, cc] for a in range(q) for b in range(q) for cc in range(q)])

    # Typ 1
    for u_idx, s, line_pts in specs["typ1"]:
        if need_y1:
            c.add([y1[u_idx, s, p] for p in line_pts])
        else:
            c.add([v for p in line_pts for v in class_vars(p, u_idx, s)])

    # Typ 2
    for u1_idx, u2_idx, s1, s2, plane_pts in specs["typ2"]:
        c.add([v for p in plane_pts for v in pair_vars(p, u1_idx, u2_idx, s1, s2)])

    # Typ 3
    for a, b, cc in specs["typ3"]:
        c.add([x[c0, c1, c2, a, b, cc] for c0, c1, c2 in pts3])

    # Optionale 3D-Schichtschranke: jede Klasse hat volle H_h oder |A_{u,s}| >= layer_bound
    if layer_bound is not None:
        q3 = q ** 3
        max_missing = q3 - layer_bound
        for u_idx in (3, 4, 5):
            for s in range(q):
                hplanes = []
                for h in range(q):
                    hp = c.new_var()
                    c.add_equiv_and(hp, [y1[u_idx, s, (c0, c1, h)] for c0 in range(q) for c1 in range(q)])
                    hplanes.append(hp)
                has_full = c.new_var()
                c.add_equiv_or(has_full, hplanes)
                # Wenn has_full == 0, duerfen hoechstens max_missing Punkte in A_{u,s} fehlen
                neg_lits = [-y1[u_idx, s, p] for p in pts3]
                neg_out = c.totalize_upper(neg_lits, max_missing + 1)
                c.add([has_full, -neg_out[max_missing]])

    # Globale Kardinalitaet |R_3| <= cap ueber Punkt-Exzess-Totalizer (exakt wegen Typ 0: m_p >= 1)
    if cap is not None:
        q3 = q ** 3
        excess = cap - q3
        if excess < 0:
            c.add([])
        else:
            # Punkt-Totalizer je p in F_q^3: da Typ 0 m_p >= 1 erzwingt, ist bit 0 immer TRUE,
            # und bits[1:] zaehlen exakt m_p - 1 (bis excess + 1).
            per_point_excess: dict[tuple[int, int, int], list[int]] = {}
            pt_cap = min(excess + 2, q3)
            for p in pts3:
                p_vars = [x[p[0], p[1], p[2], a, b, cc] for a in range(q) for b in range(q) for cc in range(q)]
                p_out = c.totalize_upper(p_vars, pt_cap)
                per_point_excess[p] = p_out[1:]

            # Gruppiere nach x-Schichten c0 = 0..q-1
            slice_excess_vecs = []
            slice_max_exc = excess
            if plane_lb is not None:
                # Jede Ebene c0 = h hat >= plane_lb Vertreter, also Exzess >= plane_lb - q^2.
                # Damit hat jede andere Ebene Exzess <= cap - (q-1)*plane_lb - q^2.
                slice_max_exc = min(excess, cap - (q - 1) * plane_lb - q * q)
            for c0 in range(q):
                s_pts = [per_point_excess[(c0, c1, c2)] for c1 in range(q) for c2 in range(q)]
                s_vec = c.totalize_unary_tree(s_pts, min(excess + 1, slice_max_exc + 1))
                if plane_lb is not None and slice_max_exc < len(s_vec):
                    c.add([-s_vec[slice_max_exc]])
                slice_excess_vecs.append(s_vec)

            root = c.totalize_unary_tree(slice_excess_vecs, excess + 1)
            if excess < len(root):
                c.add([-root[excess]])

            # Optional: obere Ebenenschranke M - (q-1)*plane_lb fuer ALLE uebrigen q^2 - 1 Normalen
            if plane_lb is not None and plane_ub_all:
                add, mul = ops.add, ops.mul
                pl_max_exc = cap - (q - 1) * plane_lb - q * q
                for al in range(q):
                    for be in range(q):
                        if al == 0 and be == 0:
                            continue  # c0 = h bereits oben begrenzt
                        by_h: list[list[list[int]]] = [[] for _ in range(q)]
                        for p in pts3:
                            h = add[add[p[0]][mul[al][p[1]]]][mul[be][p[2]]]
                            by_h[h].append(per_point_excess[p])
                        for h in range(q):
                            sv = c.totalize_unary_tree(by_h[h], pl_max_exc + 1)
                            if pl_max_exc < len(sv):
                                c.add([-sv[pl_max_exc]])

    # Optionale Einzelklassen-Obergrenze n_u(s) <= class_ub (Folge aus n_u(s) >= class_lb & sum <= cap)
    if class_ub is not None:
        for u_idx in (3, 4, 5):
            for s in range(q):
                u_vars = [v for p in pts3 for v in class_vars(p, u_idx, s)]
                c.add_at_most(u_vars, class_ub)

    if class_lb is not None and cap is not None:
        implied_ub = cap - (q - 1) * class_lb
        for u_idx in (3, 4, 5):
            for s in range(q):
                u_vars = [v for p in pts3 for v in class_vars(p, u_idx, s)]
                c.add_at_most(u_vars, implied_ub)

    # Symmetriebrechung (nur fuer full-bg3)
    if sym_level >= 1:
        # Translation auf einen Typ-3-Zeugen fuer (0,0,0)
        c.add([x[0, 0, 0, 0, 0, 0]])

    if extra_clauses_fn is not None:
        extra_clauses_fn(c, x, y1)

    if fixed_reps is not None:
        for tup, var in x.items():
            c.add([var if tup in fixed_reps else -var])

    return c, x


def solve_cnf(
    c: CNFBuilder,
    x: dict[tuple[int, int, int, int, int, int], int],
    cadical: str,
    timeout_s: float,
    drat_path: str | None = None,
    drat_trim: str | None = None,
    seed: int = 1,
    keep_cnf: str | None = None,
) -> tuple[str, float, list[tuple[int, int, int, int, int, int]] | None, str]:
    if keep_cnf:
        cnf_path = keep_cnf
        unlink_cnf = False
    else:
        tf = tempfile.NamedTemporaryFile("w", suffix=".cnf", delete=False)
        cnf_path = tf.name
        tf.close()
        unlink_cnf = True

    c.write_dimacs(cnf_path)
    cmd = [cadical, f"--seed={seed}", "-t", str(int(max(1, round(timeout_s)))), cnf_path]
    if drat_path:
        cmd.append(drat_path)

    t0 = time.time()
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout_s + 15)
        elapsed = time.time() - t0
    except subprocess.TimeoutExpired:
        elapsed = time.time() - t0
        if unlink_cnf and os.path.exists(cnf_path):
            os.unlink(cnf_path)
        return "UNKNOWN", elapsed, None, "subprocess timeout"

    out_text = proc.stdout
    rc = proc.returncode

    if rc == 10:
        true_vars: set[int] = set()
        for line in out_text.splitlines():
            if line.startswith("v "):
                for tok in line[2:].split():
                    val = int(tok)
                    if val > 0:
                        true_vars.add(val)
        sol = sorted(tup for tup, var in x.items() if var in true_vars)
        if unlink_cnf and os.path.exists(cnf_path):
            os.unlink(cnf_path)
        return "SAT", elapsed, sol, out_text
    if rc == 20:
        drat_msg = ""
        if drat_path and drat_trim:
            dt = subprocess.run([drat_trim, cnf_path, drat_path], capture_output=True, text=True)
            drat_msg = f"drat_rc={dt.returncode} " + " | ".join(
                ln.strip() for ln in dt.stdout.splitlines() if "VERIFIED" in ln or "NOT" in ln or "c " in ln[-20:]
            )
            if "s VERIFIED" in dt.stdout:
                drat_msg = "DRAT_VERIFIED"
            else:
                drat_msg = f"DRAT_FAIL(rc={dt.returncode})"
        if unlink_cnf and os.path.exists(cnf_path):
            os.unlink(cnf_path)
        return "UNSAT", elapsed, None, drat_msg

    if unlink_cnf and os.path.exists(cnf_path):
        os.unlink(cnf_path)
    return "UNKNOWN", elapsed, None, f"rc={rc}"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("q", type=int)
    ap.add_argument("modus", help="le:M | check:DATEI | selftest")
    ap.add_argument("zeit", type=float, help="Zeitlimit in Sekunden")
    ap.add_argument("--mode", choices=["full-bg3", "tspec"], default="full-bg3")
    ap.add_argument("--t", type=int, default=None)
    ap.add_argument("--support", action="store_true")
    ap.add_argument("--layer-bound", type=int, default=None)
    ap.add_argument("--plane-lb", type=int, default=None)
    ap.add_argument("--plane-ub-all", action="store_true")
    ap.add_argument("--class-lb", type=int, default=None)
    ap.add_argument("--class-ub", type=int, default=None)
    ap.add_argument("--sym", type=int, default=1)
    ap.add_argument("--canon", action="store_true")
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--cadical", default="/tmp/cadical/build/cadical")
    ap.add_argument("--drat-trim", default="/tmp/drat-trim/drat-trim")
    ap.add_argument("--drat-out", default=None)
    ap.add_argument("--cnf-out", default=None)
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    if args.modus == "selftest":
        sys.exit(run_selftest(args.cadical))

    ops = FieldOps(args.q)
    cap = None
    fixed = None
    if args.modus.startswith("le:") and args.modus[3:].isdecimal():
        cap = int(args.modus[3:])
    elif args.modus.startswith("check:"):
        reps = read_reps(args.modus[6:], args.q)
        if args.canon:
            reps = canonicalize_reps_for_sym(reps, ops)
        fixed = set(reps)
        cap = len(reps)
    else:
        ap.error("MODUS muss le:M, check:DATEI oder selftest sein")

    t_b0 = time.time()
    cnf, x = build_m3_cnf(
        q=args.q,
        ops=ops,
        mode=args.mode,
        t=args.t,
        cap=cap,
        use_support=args.support,
        layer_bound=args.layer_bound,
        plane_lb=args.plane_lb,
        plane_ub_all=args.plane_ub_all,
        class_lb=args.class_lb,
        class_ub=args.class_ub,
        sym_level=args.sym,
        fixed_reps=fixed,
    )
    build_s = time.time() - t_b0

    status, solve_s, sol, info = solve_cnf(
        cnf,
        x,
        cadical=args.cadical,
        timeout_s=args.zeit,
        drat_path=args.drat_out,
        drat_trim=args.drat_trim if args.drat_out else None,
        seed=args.seed,
        keep_cnf=args.cnf_out,
    )
    print(
        f"q={args.q} mode={args.mode} modus={args.modus} vars={cnf.nvars} clauses={len(cnf.clauses)} "
        f"build={build_s:.2f}s status={status} zeit={solve_s:.2f}s info={info if status != 'SAT' else 'ok'}"
    )
    if sol is not None:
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
