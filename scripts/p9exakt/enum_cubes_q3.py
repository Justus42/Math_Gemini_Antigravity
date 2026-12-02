#!/usr/bin/env python3
"""Erschoepfende Aufzaehlung aller G-Bahnen gueltiger Multiplizitaetswuerfel fuer q = 3, M = 39..42.

Ein Wuerfel m: F_3^3 -> Z_{>=1} mit Summe M ist nur dann fuer M_3(full-bg3) moeglich, wenn:
  1. Jede der 27 Ebenen E_{al,be,h} = {c0 + al*c1 + be*c2 = h} Summe >= 13 hat (Ebenenschnitt + check_m23_q3.py),
     und bei Summe == 13 ihre 2D-Projektion in einer der 9 2D-3-Spalten-SAT-Bahnen SAT_13 liegt.
  2. Daraus folgt automatisch die Doppelzaehl-Identitaet fuer jede x-Gerade (y, z):
       L(y, z) - 3 * min_x m(x, y, z) <= M - 39.
  3. Bis auf die Symmetriegruppe G = F_3^3 rtimes B_3(F_3) (Ordnung 5832) werden alle Bahnen
     kanonisch gezaehlt.

Fuer M = 39, 40, 41 hat jede parallele Ebenenschar mindestens eine 13er-Ebene (da 3*14 = 42 > M),
daher o. B. d. A. c0 = 0 mit Summe 13 in SAT_13.
Fuer M = 42 gilt entweder (a) c0 = 0 hat Summe 13 in SAT_13, oder (b) alle 27 Ebenen haben
Summe genau 14 (denn sobald irgendeine der 27 Ebenen Summe 13 hat, bringt eine Scherung in
B_3(F_3) diese Normale auf (1, 0, 0) und eine Translation auf c0 = 0!).
WICHTIG: Im Fall (b) (alle 27 Ebenen haben Summe genau 14) erzwingt dieselbe Doppelzaehl-Identitaet
  9 * 14 = 9 * m(x, y, z) + 3 * (42 - L(y, z))  =>  m(x, y, z) = L(y, z) / 3,
also sind ALLE 9 x-Geraden konstant: m(0, y, z) = m(1, y, z) = m(2, y, z) mit sum w(y, z) = 14!!
"""
from __future__ import annotations

import argparse
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prove_m40_q3 import PIDX, PLANES_2D, PTS2, PTS3, SAT_13, SYMS2, SYMS3, canon2, canon3  # noqa: E402


def gen_mults_sum(n_pts: int, total: int):
    if n_pts == 1:
        yield (total,)
        return
    for v in range(1, total - n_pts + 2):
        for rest in gen_mults_sum(n_pts - 1, total - v):
            yield (v,) + rest


def get_2d_orbits(total: int) -> list[tuple[int, ...]]:
    seen = set()
    res = []
    for m in gen_mults_sum(9, total):
        c = canon2(m)
        if c not in seen:
            seen.add(c)
            res.append(c)
    return sorted(res)


def enumerate_all_cubes(target_m: int) -> list[tuple[int, ...]]:
    """Zaehlt alle G-Bahnen gueltiger Multiplizitaetswuerfel fuer target_m in {39, 40, 41, 42} auf."""
    assert target_m in (39, 40, 41, 42)
    max_spread = target_m - 39
    orbits: set[tuple[int, ...]] = set()

    # Teil A: Mindestens eine der 27 Ebenen hat Summe 13 -> o. B. d. A. c0 = 0 hat Summe 13 in SAT_13!
    # Da die 3 Ebenen c0 = 0, 1, 2 Summe target_m haben und alle >= 13 sind, gilt fuer (s1, s2):
    #   s1 + s2 = target_m - 13, 13 <= s1 <= s2 (o. B. d. A. durch x -> 2*x, das c0=0 fixiert und c0=1<->2 tauscht!).
    rem_pairs = []
    for s1 in range(13, (target_m - 13) // 2 + 1):
        s2 = target_m - 13 - s1
        if s2 >= s1:
            rem_pairs.append((s1, s2))

    # Vorberechne gueltige Paare (m1, m2) je Wert m0 mit m1, m2 >= 1 und spread(m0, m1, m2) <= max_spread
    valid_m12_by_m0: dict[int, list[tuple[int, int]]] = {}
    for m0 in range(1, 8):
        opts = []
        lo = max(1, m0 - max_spread)
        hi = m0 + max_spread
        for m1 in range(lo, hi + 1):
            for m2 in range(lo, hi + 1):
                mn = min(m0, m1, m2)
                if (m0 + m1 + m2) - 3 * mn <= max_spread:
                    opts.append((m1, m2))
        valid_m12_by_m0[m0] = opts

    for w0 in sorted(SAT_13):
        # Backtrack ueber i2 = 0..8, waehle (m1, m2) mit Zielsumme (s1, s2)
        # Vorberechne Rest-Min/Max fuer schnelles Beschneiden
        opts_per_i = [valid_m12_by_m0[w0[i]] for i in range(9)]
        min1 = [0] * 10
        max1 = [0] * 10
        min2 = [0] * 10
        max2 = [0] * 10
        for i in range(8, -1, -1):
            min1[i] = min1[i + 1] + min(a for a, _ in opts_per_i[i])
            max1[i] = max1[i + 1] + max(a for a, _ in opts_per_i[i])
            min2[i] = min2[i + 1] + min(b for _, b in opts_per_i[i])
            max2[i] = max2[i + 1] + max(b for _, b in opts_per_i[i])

        cube_l = [0] * 27
        for i2, (y, z) in enumerate(PTS2):
            cube_l[PIDX[(0, y, z)]] = w0[i2]

        for s1, s2 in rem_pairs:
            def dfs(i2: int, cur1: int, cur2: int) -> None:
                if cur1 + min1[i2] > s1 or cur1 + max1[i2] < s1:
                    return
                if cur2 + min2[i2] > s2 or cur2 + max2[i2] < s2:
                    return
                if i2 == 9:
                    # Pruefe alle 27 Ebenen >= 13 und bei == 13 in SAT_13
                    for pl in PLANES_2D:
                        sl = tuple(cube_l[idx] for idx in pl)
                        s = sum(sl)
                        if s < 13:
                            return
                        if s == 13 and canon2(sl) not in SAT_13:
                            return
                    orbits.add(canon3(tuple(cube_l)))
                    return
                y, z = PTS2[i2]
                idx1 = PIDX[(1, y, z)]
                idx2 = PIDX[(2, y, z)]
                for m1, m2 in opts_per_i[i2]:
                    cube_l[idx1] = m1
                    cube_l[idx2] = m2
                    dfs(i2 + 1, cur1 + m1, cur2 + m2)

            dfs(0, 0, 0)

    # Teil B (nur fuer M = 42): Alle 27 Ebenen haben Summe genau 14 => jede x-Gerade konstant!
    if target_m == 42:
        for w14 in get_2d_orbits(14):
            cube = tuple(w14[y * 3 + z] for _, y, z in PTS3)
            orbits.add(canon3(cube))

    return sorted(orbits)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("ms", nargs="+", type=int)
    args = ap.parse_args()
    for m in args.ms:
        t0 = time.time()
        orbs = enumerate_all_cubes(m)
        print(f"M={m}: {len(orbs)} G-orbits (enumerated in {time.time() - t0:.2f}s)", flush=True)


if __name__ == "__main__":
    main()
