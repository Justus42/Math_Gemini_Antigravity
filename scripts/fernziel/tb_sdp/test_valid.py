#!/usr/bin/env python3
"""Gueltigkeit der Relaxation: echte Covering Arrays (gierig ausgeduennter Vollraum)
liefern y-Werte, die alle Bedingungen erfuellen muessen (min. Eigenwert, min. Schnitt >= 0),
und Zielfunktionen = |C|, |C|^2, |C|^3. Negativkontrolle: Menge mit Luecke verletzt einen
Flaechenschnitt oder die Flaechen-PSD-Bedingung."""
import itertools
import random
import sys
from collections import defaultdict

import numpy as np

sys.path.insert(0, __import__('os').path.dirname(__file__))
from tb_sdp_core import (Ctx, all_keys, key_of_words, moment_blocks, mprime_blocks,
                         mdprime_blocks, build_face_matrix, sa_triple_cuts,
                         face_product_cuts, sphere_hull_cuts, obj_linear, obj_square, obj_cube)
from test_blocks import ev


def covers(C, n, q):
    Cs = set(C)
    for i, j in itertools.combinations(range(n), 2):
        rest = [k for k in range(n) if k not in (i, j)]
        seen = set(tuple(w[k] for k in rest) for w in Cs)
        if len(seen) < q ** (n - 2):
            return False
    return True


def greedy_ca(n, q, seed):
    W = list(itertools.product(range(q), repeat=n))
    rnd = random.Random(seed)
    C = list(W); rnd.shuffle(C)
    i = 0
    while i < len(C):
        D = C[:i] + C[i + 1:]
        if covers(D, n, q):
            C = D
        else:
            i += 1
    return C


def true_y(C, n, q):
    W = list(itertools.product(range(q), repeat=n))
    zero = tuple([0] * n)
    tot = defaultdict(int)
    for b in W:
        for c in W:
            tot[key_of_words([zero, b, c])] += 1
    hit = defaultdict(int)
    for a in C:
        for b in C:
            for c in C:
                hit[key_of_words([a, b, c])] += 1
    Y = {k: hit[k] / (tot[k] * q ** n) for k in tot}
    Y[()] = 1.0
    return Y


def check(C, n, q, label):
    ctx = Ctx(n, q)
    Y = true_y(C, n, q)
    for k in all_keys(n, q):
        Y.setdefault(k, 0.0)
    worst = {}
    for name, fn in (('moment', moment_blocks), ('mprime', mprime_blocks),
                     ('mdprime', mdprime_blocks), ('face', build_face_matrix)):
        mn = np.inf
        for b in fn(ctx):
            M = np.array([[ev(x, Y) for x in row] for row in b['M']])
            if b['border'] is not None:
                corner, vec = b['border']
                v = np.array([ev(x, Y) for x in vec])
                M = np.block([[np.array([[ev(corner, Y)]]), v[None, :]], [v[:, None], M]])
            mn = min(mn, np.linalg.eigvalsh(M).min())
        worst[name] = mn
    worst['sa3'] = min(ev(c, Y) for c in sa_triple_cuts(n, q))
    worst['face1'] = min(ev(c, Y) for c in face_product_cuts(n, q, 1))
    worst['face2'] = min(ev(c, Y) for c in face_product_cuts(n, q, 2))
    worst['hull1'] = min(ev(c, Y) for c in sphere_hull_cuts(n, q, 1))
    worst['hull2'] = min(ev(c, Y) for c in sphere_hull_cuts(n, q, 2))
    o = (ev(obj_linear(ctx), Y), ev(obj_square(ctx), Y) ** 0.5, ev(obj_cube(ctx), Y) ** (1 / 3))
    print(f"{label}: |C|={len(C)} obj={o[0]:.6f},{o[1]:.6f},{o[2]:.6f} "
          + " ".join(f"{k}={v:.2e}" for k, v in worst.items()))
    return worst, o


def main():
    ok = True
    for q, n in ((2, 4), (2, 5), (3, 4), (3, 5), (4, 4)):
        C = greedy_ca(n, q, seed=7)
        assert covers(C, n, q)
        w, o = check(C, n, q, f"q={q} n={n} CA")
        ok &= all(v > -1e-9 for v in w.values())
        ok &= all(abs(x - len(C)) < 1e-6 for x in o)
        # Negativkontrolle 1 (muss verletzen): q^(n-2) - 1 Zeilen
        D = C[:q ** (n - 2) - 1]
        w2, _ = check(D, n, q, f"q={q} n={n} NEG-klein")
        neg = min(w2.values())
        print(f"   Negativkontrolle 1 verletzt: {neg < -1e-9}")
        ok &= neg < -1e-9
        # Negativkontrolle 2 (nur Bericht): zufaellige nicht ueberdeckende Menge gleicher Groesse
        W = list(itertools.product(range(q), repeat=n))
        rnd = random.Random(3)
        while True:
            D = rnd.sample(W, len(C))
            if not covers(D, n, q):
                break
        w3, _ = check(D, n, q, f"q={q} n={n} NEG-zufall")
        print(f"   Negativkontrolle 2 (zufaellig, |C| gleich) verletzt: {min(w3.values()) < -1e-9}")
    print("ALLES GUELTIG" if ok else "FEHLER")
    assert ok


if __name__ == '__main__':
    main()
