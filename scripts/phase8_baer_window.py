#!/usr/bin/env python3
"""Theorie-Paket 2 (Fenster [1, 7/4] in M(R), q = n^2, v = q): reine Standardbibliothek.

Gibt alle Zahlen aus docs/phase8/BAER_WINDOW_ANALYSE.md §2-§5 aus (ausser den CP-SAT-Laeufen,
siehe scripts/phase8_baer_window_cpsat.py). Aufruf aus dem Wurzelverzeichnis:
    python3 scripts/phase8_baer_window.py            (ca. 1 min)
"""
import collections
import itertools
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phase8_baer_window_lib import (Field, read_list, classify, c2_audit, baer_B0, tangent_orbit,  # noqa: E402
                                    is_tangent_baer, horizontals, circles_avoiding_inf, fp_basis,
                                    span_graph, cover_and_diff, solve_matching, build_invariant_list,
                                    check_MR)

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
V2 = {4: 'R_q4_v4_r1_m22.txt', 9: 'R_q9_v9_r1_m111.txt', 16: 'R_q16_v16_r2_m336.txt',
      25: 'R_q25_v25_r2_m795.txt', 49: 'R_q49_v49_r3_m2905.txt'}
V3 = {9: 'R_q9_v9_baer3_m108.txt', 16: 'R_q16_v16_baer3_m334.txt', 25: 'R_q25_v25_baer3_m791.txt'}
HYB = {16: 'R_q16_v16_trace_m332.txt'}


def section(t):
    print('\n## ' + t, flush=True)


def zerlegung(K, R, label):
    q, n = K.q, K.n
    info = classify(K, R)
    Md = collections.Counter(d for c, d, a, b in R)
    heavy = {d: m for d, m in Md.items() if m != q}
    out = []
    for side in (0, 1):
        g = collections.defaultdict(lambda: [0, 0, []])
        for s, x in sorted(info[side].items()):
            onL0 = sum(1 for c, d, a, b in R if (a, b)[side] == s and d == 0)
            e = g[x['cls']]
            e[0] += 1
            e[1] += x['reps'] - q
            e[2].append((x['reps'], onL0, tuple(x['full'])))
        out.append({k: (v[0], v[1], sorted(v[2], reverse=True) if k != 'baer' else sorted(set(v[2])))
                    for k, v in g.items()})
    print(f'{label}: |R| = {len(R)}, E = {len(R) - q * q}, Zeilen M_d != q: {heavy}')
    for side in (0, 1):
        print(f'   {"ab"[side]}-Seite (Klasse: Anzahl, Ueberschuss, [(|R_s|, davon auf d=0, volle Waagerechte)]):',
              out[side])
    return info


def main():
    # ------------------------------------------------------------------ §2 Zerlegung 7/4
    section('§2 Zerlegung des Ueberschusses (Baer-v2, v = q, r = floor(n/2))')
    for q, f in V2.items():
        K = Field(q)
        n = K.n
        r = n // 2
        R = read_list(os.path.join(ROOT, 'data/phase8_baer_v2', f))
        zerlegung(K, R, f'v2 q={q}')
        E = len(R) - q * q
        terms = ((q - n) * n, (n - 1 - r) * q, n * r * r)
        print(f'   Formel (q-n)n + (n-1-r)q + n r^2 = {terms} -> {sum(terms)}  (E = {E}, gleich: {sum(terms) == E})')
    section('§2b Vergleich Baer-v3 und Spur-Baer-Hybrid (gleicher Rahmen?)')
    for q, f in V3.items():
        zerlegung(Field(q), read_list(os.path.join(ROOT, 'data/phase8_baer_v3', f)), f'v3 q={q}')
    for q, f in HYB.items():
        zerlegung(Field(q), read_list(os.path.join(ROOT, 'data/phase8_q16_hybrid', f)), f'Hybrid q={q}')

    # ------------------------------------------------------------------ §3 Schlupf-Audit C.2
    section('§3 Schlupf-Audit Satz C.2 an den Listen (Rolle X; 2E = c1X + c2X + s1 + s2 + s3)')
    for tag, d, files in (('v2', 'data/phase8_baer_v2', V2), ('v3', 'data/phase8_baer_v3', V3)):
        for q, f in files.items():
            K = Field(q)
            R = read_list(os.path.join(ROOT, d, f))
            a = c2_audit(K, R, classify(K, R))
            ok = 2 * a['E'] == a['c1X'] + a['c2X_used'] + a['s1'] + a['s2'] + a['s3']
            print(f'{tag} q={q}: E={a["E"]} kA={a["kA"]} hA={a["hA"]} DeltaA={a["DeltaA"]} c1X={a["c1X"]} '
                  f'c2X={a["c2X"]} eX={a["eX"]} | s1(Bruen a)={a["s1"]} s2(DeltaA-sum r_b)={a["s2"]} '
                  f's3={a["s3"]} [Lemma J auf H_B: {a["lemmaJ_slack_HB"]}, Bruen b ausserhalb H_B: '
                  f'{a["bruen_slack_nonHB"]}] | Bilanz {"ok" if ok else "FEHLER"} | E - eX = {a["E"] - a["eX"]}')

    # ------------------------------------------------------------------ §4 Schnittstruktur
    section('§4 Schnittstruktur tangentialer Baer-Unterebenen an der Fahne (P_inf, l_inf)')
    for q in (4, 9, 16, 25):
        K = Field(q)
        B0 = baer_B0(K)
        O = tangent_orbit(K, B0)
        dist = collections.Counter(len(B0 & B) for B in O)
        circ = circles_avoiding_inf(K)
        same = (set(horizontals(B) for B in O) == set(circ))
        dis = sum(v for k, v in dist.items() if k == 0)
        n = K.n
        print(f'q={q}: {len(O)} Unterebenen (B0 tangential: {is_tangent_baer(K, B0)}), affine |B0 n B|: '
              f'{dict(sorted(dist.items()))}, disjunkt {dis / len(O):.3f}; Kreise ohne oo: {len(circ)} '
              f'(= q(n-1): {len(circ) == q * (n - 1)}), Waagerechten-Mengen = Kreise: {same}; '
              f'Kreis-Disjunktanteil n(n-1)(n-2)/2/(n^3+n) = {n * (n - 1) * (n - 2) / 2 / (n ** 3 + n):.3f}')
    for q in (9, 16, 25):
        K = Field(q)
        R = read_list(os.path.join(ROOT, 'data/phase8_baer_v2', V2[q]))
        ia, ib = classify(K, R)
        A = [x['pts'] for x in ia.values() if x['cls'] == 'baer']
        B = [x['pts'] for x in ib.values() if x['cls'] == 'baer']
        print(f'v1/v2-Baer q={q}: a x b {dict(sorted(collections.Counter(len(s & t) for s in A for t in B).items()))}, '
              f'a x a {dict(sorted(collections.Counter(len(s & t) for s, t in itertools.combinations(A, 2)).items()))}, '
              f'Waagerechten der a-Baer-Traeger alle durch d=0: {all(0 in horizontals(s) for s in A)}')

    # ------------------------------------------------------------------ §5 Kreislemma am v1-Geruest
    section('§5 Kreislemma: kein Kreis ohne oo enthaelt drei Punkte einer Geraden durch oo')
    for q in (9, 16, 25, 49):
        K = Field(q)
        circ = circles_avoiding_inf(K)
        Fnz = set(K.Fn) - {0}
        worst = max(len(Cc & Fnz) for Cc in circ)
        # allgemein: |C n (x0 + F_n*u)| fuer alle affinen F_n-Geraden der d-Koordinate
        lines = set()
        for x0 in range(q):
            for u in range(1, q):
                lines.add(frozenset(K.A[x0][K.M[t][u]] for t in K.Fn))
        worst_all = max(len(Cc & L) for Cc in circ for L in lines)
        print(f'q={q}: max |Kreis n F_n^*| = {worst} (n-1 = {K.n - 1}); max |Kreis n affine F_n-Gerade| = {worst_all}')

    # ------------------------------------------------------------------ §6 invariante Ganz-Baer-Bauart
    section('§6 W-invariante Ganz-Baer-Bauart (Traeger B0 + W, B1 + W; W = {(phi(e), e)})')
    for q in (4, 9, 16):
        K = Field(q)
        B0 = baer_B0(K)
        O = sorted(tangent_orbit(K, B0), key=sorted)
        p, basis = fp_basis(K)
        st = collections.Counter()
        ex = None
        for ims in itertools.product(range(q), repeat=len(basis)):
            W = span_graph(K, ims)
            st['W'] += 1
            if not cover_and_diff(K, B0, W)[0]:
                continue
            st['Ueberdeckung'] += 1
            phi = {y: x for x, y in W}

            def prof(B):
                return tuple(sorted(collections.Counter(K.sub(c, phi[d]) for c, d in B).items()))
            p0 = prof(B0)
            for B1 in O:
                if prof(B1) != p0:
                    continue
                st['Profil gleich'] += 1
                if not cover_and_diff(K, B0, W, B1)[1]:
                    continue
                st['kreuzweise schneidend'] += 1
                s = solve_matching(K, B0, W, node_limit=100000, B1=B1)
                if s == 'limit':
                    st['Knotenlimit'] += 1
                elif s is None:
                    st['Zuordnung unmoeglich'] += 1
                else:
                    st['Loesung'] += 1
                    if ex is None:
                        R = build_invariant_list(K, B0, W, s)
                        ex = (len(R), check_MR(K, R, q))
        print(f'q={q}: {dict(st)}; Beispiel: {ex}')


if __name__ == '__main__':
    main()
