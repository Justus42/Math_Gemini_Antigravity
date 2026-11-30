#!/usr/bin/env python3
"""M3-TSPEC Stufe 1: Einzelbedingungen je Typ 0-3 in den Modi tspec --t T und full-bg3.

Nur Zaehlung, keine Suche. Nutzt directions_and_normals() und check_m3() aus
scripts/phase9_m3_lift.py unveraendert.

Einheiten je Typ:
  Typ 0: Punkte (c0,c1,c2) in F_q^3          -> q^3 (modusunabhaengig)
  Typ 1: Richtungen |D1| (je 3*q Mengen der Groesse q^2)
  Typ 2: Normalen |N2| (je 3*q^2 Mengen der Groesse q)
  Typ 3: Punkte (a,b,c) in F_q^3             -> q^3 (modusunabhaengig)
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from phase9_m3_lift import FieldOps, check_m3, directions_and_normals, read_reps  # noqa: E402

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "phase9_m3")


def row(q, ops, mode, t):
    d1, n2 = directions_and_normals(ops, mode, t)
    return {
        "typ0": q**3, "d1": len(d1), "n2": len(n2), "typ3": q**3,
        "sets1": 3 * q * len(d1), "sets2": 3 * q * q * len(n2),
        "cells1": 3 * q * len(d1) * q * q, "cells2": 3 * q * q * len(n2) * q,
        "D1": set(d1), "N2": set(n2),
    }


def controls():
    ok = True
    ops7 = FieldOps(7)
    r7 = read_reps(os.path.join(DATA, "R3_q7_fullbg3_opt_paws_m607.txt"), 7)
    res = check_m3(r7, ops7, "full-bg3")
    print(f"POS R3_q7_fullbg3_opt_paws_m607 full-bg3: total={res['total']}")
    ok &= res["total"] == 0
    for t in (4, 5, 6):
        res = check_m3(r7, ops7, "tspec", t)
        print(f"POS R3_q7_fullbg3_opt_paws_m607 tspec t={t}: total={res['total']}")
        ok &= res["total"] == 0
    ops4 = FieldOps(4)
    r4 = read_reps(os.path.join(DATA, "R3_q4_t4_tspec_m105.txt"), 4)
    res_t = check_m3(r4, ops4, "tspec", 4)
    res_f = check_m3(r4, ops4, "full-bg3")
    print(f"NEG R3_q4_t4_tspec_m105 tspec t=4: total={res_t['total']} | full-bg3: total={res_f['total']} "
          f"(Typ0..3 = {res_f['miss0']},{res_f['miss1']},{res_f['miss2']},{res_f['miss3']})")
    ok &= res_t["total"] == 0 and res_f["total"] != 0
    return ok


PRED = {(7, 4): 28, (7, 5): 28, (7, 6): 21, (11, 4): 110, (11, 5): 110, (11, 6): 121,
        (13, 4): 169, (13, 5): 169, (13, 6): 169}


def main():
    if not controls():
        print("KONTROLLEN FAIL -> Stopp")
        sys.exit(2)
    print("KONTROLLEN PASS")
    print("| q | T | Typ0 tspec/full | Typ1 |D1| tspec/full | Vorhersage Typ1 | Typ2 |N2| tspec/full | Typ3 tspec/full | Mengen Typ1 t/f | Mengen Typ2 t/f |")
    for q in (7, 11, 13):
        ops = FieldOps(q)
        full = row(q, ops, "full-bg3", None)
        for t in (4, 5, 6):
            ts = row(q, ops, "tspec", t)
            assert ts["D1"] <= full["D1"] and ts["N2"] <= full["N2"]
            p = PRED[(q, t)]
            flag = "passt" if p == ts["d1"] else f"ABWEICHUNG ({ts['d1'] - p:+d})"
            print(f"| {q} | {t} | {ts['typ0']}/{full['typ0']} | {ts['d1']}/{full['d1']} | {p} {flag} | "
                  f"{ts['n2']}/{full['n2']} | {ts['typ3']}/{full['typ3']} | {ts['sets1']}/{full['sets1']} | "
                  f"{ts['sets2']}/{full['sets2']} |")


if __name__ == "__main__":
    main()
