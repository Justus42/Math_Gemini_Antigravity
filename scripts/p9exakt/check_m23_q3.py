#!/usr/bin/env python3
"""Erschoepfende Pruefung: m_2(3) = 12 (2 Zusatzspalten) vs. m_{2,3}(3) >= 13 (3 Zusatzspalten).

In jeder Ebene E_{al,be,h} = {c0 + al*c1 + be*c2 = h} einer gueltigen M_3(full-bg3)-Liste fuer q = 3
erfuellt die Projektion auf (c1, c2, a, b, c) die 2D-Bedingungen von M(R) gleichzeitig fuer alle
drei Zusatzspalten a, b, c (Typ 0: alle 9 Punkte; Typ 1: jede Symbolklasse in a, b, c trifft alle
9 nichtwaagerechten Geraden; Typ 2: jedes der drei Spaltenpaare {a,b}, {a,c}, {b,c} trifft alle
9 Symbolpaare).

Dieses Skript prueft erschoepfend alle 7 Bahnen von Punkt-Multiplizitaetsvektoren mit Summe 12
(alle >= 1) unter der vollen Symmetriegruppe von AG(2, 3) (Ordnung 108, erhält nichtwaagerechte
Geraden). Positivkontrolle: 2 Zusatzspalten haben 36 gueltige Paare bei Groesse 12 (m_2(3) = 12).
Ergebnis fuer 3 Zusatzspalten: 0 Loesungen bei Groesse 12 => m_{2,3}(3) >= 13, also m_3(3) >= 39.
"""
from __future__ import annotations

import itertools
from collections import defaultdict


def main() -> None:
    pts = [(x, y) for x in range(3) for y in range(3)]
    lines = [
        [i for i, (x, y) in enumerate(pts) if (x + al * y) % 3 == h]
        for al in range(3)
        for h in range(3)
    ]

    def is_blocking(mask: int) -> bool:
        return all(any((mask >> i) & 1 for i in line) for line in lines)

    # Jede Klasse hat Traegergroesse >= 3 (eine Richtung), also bei Summe <= 12 hoechstens 12 - 3 - 3 = 6.
    all_b = [m for m in range(1, 512) if 3 <= m.bit_count() <= 6 and is_blocking(m)]
    col_triples = []
    for i, m0 in enumerate(all_b):
        b0 = m0.bit_count()
        for j in range(i, len(all_b)):
            m1 = all_b[j]
            b1 = m1.bit_count()
            if b0 + b1 + 3 > 12:
                continue
            for k in range(j, len(all_b)):
                m2 = all_b[k]
                if b0 + b1 + m2.bit_count() > 12:
                    continue
                if (m0 | m1 | m2) != 511:
                    continue
                col_triples.append((m0, m1, m2))

    by_minmult: dict[tuple[int, ...], list[tuple[int, int, int]]] = defaultdict(list)
    for m0, m1, m2 in col_triples:
        mm = tuple(((m0 >> p) & 1) + ((m1 >> p) & 1) + ((m2 >> p) & 1) for p in range(9))
        by_minmult[mm].append((m0, m1, m2))

    def gen_mults(n_pts: int, total: int):
        if n_pts == 1:
            yield (total,)
            return
        for v in range(1, total - n_pts + 2):
            for rest in gen_mults(n_pts - 1, total - v):
                yield (v,) + rest

    # Affine Symmetrien (x', y') = (a*x + b*y + c, d*y + e) mit a, d in {1, 2}: Ordnung 108.
    syms = []
    for a in (1, 2):
        for b in range(3):
            for c in range(3):
                for d in (1, 2):
                    for e in range(3):
                        syms.append([((a * x + b * y + c) % 3) * 3 + ((d * y + e) % 3) for x, y in pts])
    assert len(syms) == 108

    seen_orbits = set()
    rep_mults = []
    for mult in gen_mults(9, 12):
        canon = min(tuple(mult[p] for p in perm) for perm in syms)
        if canon not in seen_orbits:
            seen_orbits.add(canon)
            rep_mults.append(canon)

    def expand_col(mult: tuple[int, ...], m0: int, m1: int, m2: int):
        # Jedes Symbol an Punkt p mit Multiplizitaet >= 1 liegt im Traeger; Mehrfachvorkommen
        # desselben Symbols am selben Punkt waehlen wir aus req (andere Symbole waeren schon ein
        # groesserer Traeger in col_triples).
        choices_per_p = []
        for p in range(9):
            req = [s for s, mask in enumerate((m0, m1, m2)) if (mask >> p) & 1]
            extra = mult[p] - len(req)
            if extra == 0:
                choices_per_p.append([tuple(req)])
            else:
                choices_per_p.append(
                    [tuple(sorted(req + list(add))) for add in itertools.combinations_with_replacement(req, extra)]
                )
        return list(itertools.product(*choices_per_p))

    def pair_possible(col_a, col_b) -> bool:
        forced = 0
        multi_p = []
        for p in range(9):
            if len(col_a[p]) == 1:
                forced |= 1 << (col_a[p][0] * 3 + col_b[p][0])
            else:
                pmasks = set()
                for perm in set(itertools.permutations(col_b[p])):
                    mm = 0
                    for u, v in zip(col_a[p], perm):
                        mm |= 1 << (u * 3 + v)
                    pmasks.add(mm)
                multi_p.append(list(pmasks))

        def dfs(idx: int, mask: int) -> bool:
            if mask == 511:
                return True
            if idx == len(multi_p):
                return False
            return any(dfs(idx + 1, mask | pm) for pm in multi_p[idx])

        return dfs(0, forced)

    def triple_possible(col_a, col_b, col_c) -> bool:
        f_ab = f_ac = f_bc = 0
        multi_p = []
        for p in range(9):
            if len(col_a[p]) == 1:
                a, b, c = col_a[p][0], col_b[p][0], col_c[p][0]
                f_ab |= 1 << (a * 3 + b)
                f_ac |= 1 << (a * 3 + c)
                f_bc |= 1 << (b * 3 + c)
            else:
                pb_list = list(set(itertools.permutations(col_b[p])))
                pc_list = list(set(itertools.permutations(col_c[p])))
                opts = set()
                for pb in pb_list:
                    mab = 0
                    for u, v in zip(col_a[p], pb):
                        mab |= 1 << (u * 3 + v)
                    for pc in pc_list:
                        mac = mbc = 0
                        for u, v, w in zip(col_a[p], pb, pc):
                            mac |= 1 << (u * 3 + w)
                            mbc |= 1 << (v * 3 + w)
                        opts.add((mab, mac, mbc))
                multi_p.append(list(opts))

        def dfs(idx: int, mab: int, mac: int, mbc: int) -> bool:
            if mab == 511 and mac == 511 and mbc == 511:
                return True
            if idx == len(multi_p):
                return False
            return any(dfs(idx + 1, mab | oab, mac | oac, mbc | obc) for oab, oac, obc in multi_p[idx])

        return dfs(0, f_ab, f_ac, f_bc)

    total_2col = 0
    total_3col = 0
    print(f"Blocking sets (size 3..6): {len(all_b)}, column triples (sum<=12): {len(col_triples)}, mult orbits: {len(rep_mults)}")
    for mult in rep_mults:
        fits = []
        for mm, lst in by_minmult.items():
            if all(mm[p] <= mult[p] for p in range(9)):
                for m0, m1, m2 in lst:
                    fits.extend(expand_col(mult, m0, m1, m2))
        n = len(fits)
        adj = [set() for _ in range(n)]
        pairs_here = 0
        for i in range(n):
            for j in range(i, n):
                if pair_possible(fits[i], fits[j]):
                    adj[i].add(j)
                    adj[j].add(i)
                    pairs_here += 1
        total_2col += pairs_here
        tri_here = 0
        for i in range(n):
            for j in adj[i]:
                if j < i:
                    continue
                for k in adj[i] & adj[j]:
                    if k < j:
                        continue
                    if triple_possible(fits[i], fits[j], fits[k]):
                        tri_here += 1
        total_3col += tri_here
        print(f"  mult={mult}: expanded_cols={n}, 2col_pairs={pairs_here}, 3col_solutions={tri_here}")

    print(f"SUMMARY size=12: 2col_pairs={total_2col} (Positivkontrolle >0), 3col_solutions={total_3col}")


if __name__ == "__main__":
    main()
