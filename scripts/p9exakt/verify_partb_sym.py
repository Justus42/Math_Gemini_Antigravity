#!/usr/bin/env python3
"""Maschinelle Pruefung der Teil-B-Symmetrien (Auflagen 1 & 2, M3-Q3-M42-REST).

Prueft ohne Symmetriebrechung auf Ebene der vollstaendigen Basisklausel-Menge:
  1. Auflage 1 (Schichtvertauschungen g_1401, g_1402):
     Fuer alle 4 Aequivalenzen
       - cube 1402: 02_12_12 -> 01_12_12 unter g_1402(x,y,z) = (x, y+z, 2z), Symboltausch (id, 0<->1, 0<->1)
       - cube 1401: 12_12_12 -> 02_02_02 unter g_1401(x,y,z) = (x, y, 2z+1), Symboltausch (id, id, id)
       - cube 1401: 12_12_22 -> 02_02_22 unter g_1401(x,y,z) = (x, y, 2z+1), Symboltausch (id, id, id)
       - cube 1401: 12_22_22 -> 02_22_22 unter g_1401(x,y,z) = (x, y, 2z+1), Symboltausch (id, id, id)
     wird geprueft, dass
       (a) g den Wuerfel m punktweise erhaelt,
       (b) die mit (g, pi) abgebildete Menge der Basisklauseln (Typ 0..3, y1/y2-Definitionen,
           Typ-D/Typ-S-Schichtklauseln, Typ-S-Non-Horiz-Klauseln) exakt gleich der Ziel-Basisklauselmenge ist,
       (c) die Menge der Kardinalitaetsbedingungen (27 Punkt-Schranken + Typ-S-Kardinalitaeten
           |A_{u,2}| in [15, 18], out_{u,s} <= 6) exakt gleich der Ziel-Kardinalitaetsmenge ist.
  2. Auflage 2 (Generatoren von Stab_0(1401) und Stab_0(1403)):
     Fuer jeden Generator (t0, t1, l1, u01, l0, u02) von Stab_0(1401) (Ordnung 324) und
     Stab_0(1403) (Ordnung 324) wird geprueft, dass er den Wuerfel punktweise sowie die
     Basisklauseln und Kardinalitaetsbedingungen fuer alle 10 Rest-Teilfaelle exakt invariant laesst.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phase9_m3_lift import FieldOps  # noqa: E402
from m3_exakt import build_covering_specs, iter_all_tuples  # noqa: E402
from prove_m40_q3 import PIDX, PTS3  # noqa: E402
from prove_cubes_q3_m42 import load_cubes  # noqa: E402


def apply_map_to_lit(lit: tuple, g_pt, sym_maps: tuple):
    """Bildet ein symbolisches Literal (sign, kind, payload) unter (g_pt, sym_maps) ab."""
    sign, kind, payload = lit
    if kind == "x":
        c0, c1, c2, a, b, cc = payload
        nc0, nc1, nc2 = g_pt((c0, c1, c2))
        return (sign, "x", (nc0, nc1, nc2, sym_maps[0][a], sym_maps[1][b], sym_maps[2][cc]))
    if kind == "y1":
        u_idx, s, p = payload
        return (sign, "y1", (u_idx, sym_maps[u_idx - 3][s], g_pt(p)))
    if kind == "y2":
        u1, u2, s1, s2, p = payload
        return (sign, "y2", (u1, u2, sym_maps[u1 - 3][s1], sym_maps[u2 - 3][s2], g_pt(p)))
    raise ValueError(f"unknown kind {kind}")


def build_symbolic_base(cube: tuple[int, ...], specs: dict, pt: tuple[tuple[int, int], ...]):
    """Erzeugt die vollstaendige Basisklausel- und Kardinalitaetsmenge OHNE Symmetriebrechung."""
    clauses: set[frozenset] = set()
    cards: set[tuple[str, frozenset, int]] = set()

    def class_lits(p, u_idx, s):
        c0, c1, c2 = p
        if u_idx == 3:
            return [(1, "x", (c0, c1, c2, s, b, cc)) for b in range(3) for cc in range(3)]
        if u_idx == 4:
            return [(1, "x", (c0, c1, c2, a, s, cc)) for a in range(3) for cc in range(3)]
        return [(1, "x", (c0, c1, c2, a, b, s)) for a in range(3) for b in range(3)]

    def pair_lits(p, u1, u2, s1, s2):
        c0, c1, c2 = p
        if (u1, u2) == (3, 4):
            return [(1, "x", (c0, c1, c2, s1, s2, cc)) for cc in range(3)]
        if (u1, u2) == (3, 5):
            return [(1, "x", (c0, c1, c2, s1, b, s2)) for b in range(3)]
        return [(1, "x", (c0, c1, c2, a, s1, s2)) for a in range(3)]

    # y1-Definitionen (Vorwaertsrichtung immer; Rueckrichtung fuer Typ S s=2)
    for u_idx in (3, 4, 5):
        ct = pt[u_idx - 3]
        for s in range(3):
            for p in PTS3:
                cl = [(-1, "y1", (u_idx, s, p))] + class_lits(p, u_idx, s)
                clauses.add(frozenset(cl))
                if ct[0] >= 0 and ct[0] == ct[1] and s == 2:
                    for xl in class_lits(p, u_idx, s):
                        clauses.add(frozenset([(-1, xl[1], xl[2]), (1, "y1", (u_idx, s, p))]))

    # y2-Definitionen
    for u1, u2 in ((3, 4), (3, 5), (4, 5)):
        for s1 in range(3):
            for s2 in range(3):
                for p in PTS3:
                    cl = [(-1, "y2", (u1, u2, s1, s2, p))] + pair_lits(p, u1, u2, s1, s2)
                    clauses.add(frozenset(cl))

    # Typ 0..3
    for p in specs["typ0"]:
        clauses.add(frozenset((1, "x", (p[0], p[1], p[2], a, b, cc)) for a in range(3) for b in range(3) for cc in range(3)))
    for u_idx, s, line_pts in specs["typ1"]:
        clauses.add(frozenset((1, "y1", (u_idx, s, p)) for p in line_pts))
    for u1, u2, s1, s2, plane_pts in specs["typ2"]:
        clauses.add(frozenset((1, "y2", (u1, u2, s1, s2, p)) for p in plane_pts))
    for a, b, cc in specs["typ3"]:
        clauses.add(frozenset((1, "x", (p[0], p[1], p[2], a, b, cc)) for p in PTS3))

    # 27 Punkt-Kardinalitaeten
    for i, p in enumerate(PTS3):
        lits = frozenset((1, "x", (p[0], p[1], p[2], a, b, cc)) for a in range(3) for b in range(3) for cc in range(3))
        cards.add(("at_most", lits, cube[i]))

    # Spaltentyp-Basisklauseln (OHNE 0<->1, OHNE S3_lex!)
    for ci, u_idx in enumerate((3, 4, 5)):
        ct = pt[ci]
        if ct[0] >= 0 and ct[0] != ct[1]:
            for s, z in enumerate(ct):
                for c0 in range(3):
                    for c1 in range(3):
                        clauses.add(frozenset([(1, "y1", (u_idx, s, (c0, c1, z)))]))
        elif ct[0] >= 0 and ct[0] == ct[1]:
            z = ct[0]
            for s in (0, 1):
                for c0 in range(3):
                    for c1 in range(3):
                        clauses.add(frozenset([(1, "y1", (u_idx, s, (c0, c1, z)))]))
            for h in range(3):
                clauses.add(frozenset((-1, "y1", (u_idx, 2, (c0, c1, h))) for c0 in range(3) for c1 in range(3)))
            cards.add(("at_least", frozenset((1, "y1", (u_idx, 2, p)) for p in PTS3), 15))
            cards.add(("at_most", frozenset((1, "y1", (u_idx, 2, p)) for p in PTS3), 18))
            for s in (0, 1):
                out_lits = frozenset(xl for p in PTS3 if p[2] != z for xl in class_lits(p, u_idx, s))
                cards.add(("at_most", out_lits, 6))
        else:
            raise ValueError("H1 not expected here")

    return clauses, cards


def map_symbolic(clauses: set[frozenset], cards: set[tuple], g_pt, sym_maps: tuple):
    m_cl = {frozenset(apply_map_to_lit(lit, g_pt, sym_maps) for lit in cl) for cl in clauses}
    m_cd = {(op, frozenset(apply_map_to_lit(lit, g_pt, sym_maps) for lit in lits), k) for op, lits, k in cards}
    return m_cl, m_cd


def main() -> None:
    cubes = load_cubes("/tmp/cubes_42_cpp.txt")
    ops = FieldOps(3)
    specs = build_covering_specs(ops, mode="full-bg3")

    id3 = (0, 1, 2)
    sw01 = (1, 0, 2)

    print("=== AUFLAGE 1: Schichtvertauschungen (exakte Basisklausel-Gleichheit) ===")
    g1402 = lambda p: (p[0], (p[1] + p[2]) % 3, (2 * p[2]) % 3)
    g1401 = lambda p: (p[0], p[1], (2 * p[2] + 1) % 3)

    equivs = [
        (1402, g1402, "g_1402(x,y,z)=(x,y+z,2z)", ((0, 2), (1, 2), (1, 2)), ((0, 1), (1, 2), (1, 2)), (id3, sw01, sw01)),
        (1401, g1401, "g_1401(x,y,z)=(x,y,2z+1)", ((1, 2), (1, 2), (1, 2)), ((0, 2), (0, 2), (0, 2)), (id3, id3, id3)),
        (1401, g1401, "g_1401(x,y,z)=(x,y,2z+1)", ((1, 2), (1, 2), (2, 2)), ((0, 2), (0, 2), (2, 2)), (id3, id3, id3)),
        (1401, g1401, "g_1401(x,y,z)=(x,y,2z+1)", ((1, 2), (2, 2), (2, 2)), ((0, 2), (2, 2), (2, 2)), (id3, id3, id3)),
    ]
    for cidx, g, gname, src_pt, dst_pt, smap in equivs:
        c = cubes[cidx]
        cube_ok = all(c[PIDX[g(p)]] == c[PIDX[p]] for p in PTS3)
        sc, sd = build_symbolic_base(c, specs, src_pt)
        tc, td = build_symbolic_base(c, specs, dst_pt)
        mc, md = map_symbolic(sc, sd, g, smap)
        cl_eq = (mc == tc)
        cd_eq = (md == td)
        print(f"  cube {cidx} {src_pt} -> {dst_pt} via {gname}, sym={smap}: cube_inv={cube_ok}, clauses_eq={cl_eq} ({len(sc)}), cards_eq={cd_eq} ({len(sd)})")
        assert cube_ok and cl_eq and cd_eq

    print("\n=== AUFLAGE 2: Generatoren von Stab_0(1401) und Stab_0(1403) (Invarianz) ===")
    gens_1401 = [
        ("T_x: (x+1, y, z)", lambda p: ((p[0] + 1) % 3, p[1], p[2])),
        ("T_y: (x, y+z+1, z)", lambda p: (p[0], (p[1] + p[2] + 1) % 3, p[2])),
        ("L_1: (x, 2y, z)", lambda p: (p[0], (2 * p[1]) % 3, p[2])),
        ("U_01: (x+y, y, z)", lambda p: ((p[0] + p[1]) % 3, p[1], p[2])),
        ("L_0: (2x, y, z)", lambda p: ((2 * p[0]) % 3, p[1], p[2])),
        ("U_02: (x+z, y, z)", lambda p: ((p[0] + p[2]) % 3, p[1], p[2])),
    ]
    pts_1401 = [((0, 2), (0, 2), (2, 2)), ((0, 2), (1, 2), (2, 2)), ((0, 2), (2, 2), (2, 2)), ((2, 2), (2, 2), (2, 2))]
    c1401 = cubes[1401]
    for gname, g in gens_1401:
        cube_ok = all(c1401[PIDX[g(p)]] == c1401[PIDX[p]] for p in PTS3)
        all_cl = True
        all_cd = True
        for pt in pts_1401:
            sc, sd = build_symbolic_base(c1401, specs, pt)
            mc, md = map_symbolic(sc, sd, g, (id3, id3, id3))
            all_cl &= (mc == sc)
            all_cd &= (md == sd)
        print(f"  cube 1401 gen {gname:22s}: cube_inv={cube_ok}, base_clauses_inv(4/4)={all_cl}, cards_inv(4/4)={all_cd}")
        assert cube_ok and all_cl and all_cd

    gens_1403 = [
        ("T_x: (x+1, y, z)", lambda p: ((p[0] + 1) % 3, p[1], p[2])),
        ("T_y: (x, y+z+2, z)", lambda p: (p[0], (p[1] + p[2] + 2) % 3, p[2])),
        ("L_1: (x, 2y, z)", lambda p: (p[0], (2 * p[1]) % 3, p[2])),
        ("U_01: (x+y, y, z)", lambda p: ((p[0] + p[1]) % 3, p[1], p[2])),
        ("L_0: (2x, y, z)", lambda p: ((2 * p[0]) % 3, p[1], p[2])),
        ("U_02: (x+z, y, z)", lambda p: ((p[0] + p[2]) % 3, p[1], p[2])),
    ]
    pts_1403 = [
        ((0, 1), (0, 1), (1, 2)),
        ((0, 1), (0, 2), (1, 2)),
        ((0, 1), (1, 2), (1, 2)),
        ((0, 2), (0, 2), (1, 2)),
        ((0, 2), (1, 2), (1, 2)),
        ((1, 2), (1, 2), (1, 2)),
    ]
    c1403 = cubes[1403]
    for gname, g in gens_1403:
        cube_ok = all(c1403[PIDX[g(p)]] == c1403[PIDX[p]] for p in PTS3)
        all_cl = True
        all_cd = True
        for pt in pts_1403:
            sc, sd = build_symbolic_base(c1403, specs, pt)
            mc, md = map_symbolic(sc, sd, g, (id3, id3, id3))
            all_cl &= (mc == sc)
            all_cd &= (md == sd)
        print(f"  cube 1403 gen {gname:22s}: cube_inv={cube_ok}, base_clauses_inv(6/6)={all_cl}, cards_inv(6/6)={all_cd}")
        assert cube_ok and all_cl and all_cd

    # Pruefe zusaetzlich Gruppenordnung aus den 6 Generatoren (muss je genau 324 sein)
    for name, gens in [("Stab_0(1401)", gens_1401), ("Stab_0(1403)", gens_1403)]:
        id_perm = tuple(range(27))
        g_perms = [tuple(PIDX[g(p)] for p in PTS3) for _, g in gens]
        seen = {id_perm}
        queue = [id_perm]
        while queue:
            cur = queue.pop()
            for gp in g_perms:
                nxt = tuple(gp[cur[i]] for i in range(27))
                if nxt not in seen:
                    seen.add(nxt)
                    queue.append(nxt)
        print(f"  Generated group order |{name}| = {len(seen)} (expected 324)")
        assert len(seen) == 324

    print("\nALL SYMMETRY CHECKS PASSED (100% EXACT).")


if __name__ == "__main__":
    main()
