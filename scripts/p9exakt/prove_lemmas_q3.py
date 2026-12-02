#!/usr/bin/env python3
"""DRAT-zertifizierte Hilfslemmata fuer q = 3, M_3(full-bg3).

Erzeugt und prueft mit CaDiCaL + drat-trim zwei elementare Einzelklassen-Untergrenzen,
die fuer JEDE gueltige full-bg3-Liste R_3 ueber F_3 gelten:
  Lemma A (Einzelklasse): Fuer jedes u in {a, b, c} und s in F_3 gilt n_u(s) >= 12.
    (Begruendung: Die Teilmenge R_{u,s} = {r in R_3 : r_u = s} muss fuer sich Typ 1 fuer u=s,
     Typ 2 fuer beide Paare {u, u'} und Typ 3 fuer alle 9 Paare der beiden anderen Spalten
     erfuellen. Die Formel fuer |R_{u,s}| <= 11 ist UNSAT mit DRAT-Zertifikat.)
  Lemma B (Nicht-horizontale Klasse): Enthaelt der Traeger A_{u,s} subset F_3^3 keine volle
    horizontale Ebene H_z = {c2 = z}, so gilt |A_{u,s}| >= 15 (also auch n_u(s) >= 15).
    (Begruendung: A_{u,s} trifft alle 81 Geraden der Richtungen (v, w, 1) und enthaelt kein H_z.
     Die Formel fuer |A_{u,s}| <= 14 ist UNSAT mit DRAT-Zertifikat.)
  Positivkontrollen: Lemma A bei 12 ist SAT; Lemma B bei 15 ist SAT.
"""
from __future__ import annotations

import argparse
import os
import subprocess
import sys
import tempfile
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m3_sat import CNFBuilder  # noqa: E402


def run_cadical_drat(cnf: CNFBuilder, cadical: str, drat_trim: str, label: str, expect_unsat: bool) -> bool:
    with tempfile.TemporaryDirectory() as td:
        cnf_p = os.path.join(td, "f.cnf")
        drat_p = os.path.join(td, "f.drat")
        cnf.write_dimacs(cnf_p)
        t0 = time.time()
        cmd = [cadical, "-q", cnf_p]
        if expect_unsat:
            cmd.append(drat_p)
        r = subprocess.run(cmd, capture_output=True, text=True)
        dt = time.time() - t0
        if expect_unsat:
            if r.returncode != 20:
                print(f"FAIL {label}: expected UNSAT (20), got rc={r.returncode}")
                return False
            dt_res = subprocess.run([drat_trim, cnf_p, drat_p], capture_output=True, text=True)
            verified = "s VERIFIED" in dt_res.stdout
            print(f"PASS {label}: UNSAT in {dt:.3f}s, vars={cnf.nvars}, cl={len(cnf.clauses)}, drat_trim={'VERIFIED' if verified else 'FAIL'}")
            return verified
        else:
            ok = r.returncode == 10
            print(f"{'PASS' if ok else 'FAIL'} {label}: {'SAT' if ok else f'rc={r.returncode}'} in {dt:.3f}s")
            return ok


def build_lemma_a(cap: int) -> CNFBuilder:
    pts = [(x, y, z) for x in range(3) for y in range(3) for z in range(3)]
    c = CNFBuilder()
    x = {(p, b, cc): c.new_var() for p in pts for b in range(3) for cc in range(3)}
    # Typ 1
    for v in range(3):
        for w in range(3):
            for p0 in range(3):
                for p1 in range(3):
                    line = [((p0 + v * z) % 3, (p1 + w * z) % 3, z) for z in range(3)]
                    c.add([x[p, b, cc] for p in line for b in range(3) for cc in range(3)])
    # Typ 2 fuer beide Paare {a, b} und {a, c}
    for al in range(3):
        for be in range(3):
            for h in range(3):
                plane = [p for p in pts if (p[0] + al * p[1] + be * p[2]) % 3 == h]
                for b in range(3):
                    c.add([x[p, b, cc] for p in plane for cc in range(3)])
                for cc in range(3):
                    c.add([x[p, b, cc] for p in plane for b in range(3)])
    # Typ 3 fuer alle 9 (b, c)
    for b in range(3):
        for cc in range(3):
            c.add([x[p, b, cc] for p in pts])
    c.add_at_most(list(x.values()), cap)
    return c


def build_lemma_b(cap: int) -> CNFBuilder:
    pts = [(x, y, z) for x in range(3) for y in range(3) for z in range(3)]
    c = CNFBuilder()
    y = {p: c.new_var() for p in pts}
    for v in range(3):
        for w in range(3):
            for p0 in range(3):
                for p1 in range(3):
                    c.add([y[((p0 + v * z) % 3, (p1 + w * z) % 3, z)] for z in range(3)])
    for z in range(3):
        c.add([-y[(xx, yy, z)] for xx in range(3) for yy in range(3)])
    c.add_at_most(list(y.values()), cap)
    return c


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--cadical", default="/tmp/cadical/build/cadical")
    ap.add_argument("--drat-trim", default="/tmp/drat-trim/drat-trim")
    args = ap.parse_args()

    ok = True
    ok &= run_cadical_drat(build_lemma_a(11), args.cadical, args.drat_trim, "Lemma A: single class <= 11", True)
    ok &= run_cadical_drat(build_lemma_a(12), args.cadical, args.drat_trim, "Lemma A POS: single class <= 12", False)
    ok &= run_cadical_drat(build_lemma_b(14), args.cadical, args.drat_trim, "Lemma B: non-horiz blocking <= 14", True)
    ok &= run_cadical_drat(build_lemma_b(15), args.cadical, args.drat_trim, "Lemma B POS: non-horiz blocking <= 15", False)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
