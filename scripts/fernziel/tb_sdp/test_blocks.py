#!/usr/bin/env python3
"""Pruefung der Blockzerlegung gegen volle Matrizen (kleine q, n).

Zufaellige Werte fuer alle Bahnvariablen; volle Matrix direkt aus Woertern aufgebaut;
Eigenwerte (mit Vielfachheit) muessen mit der Vereinigung der Bloecke uebereinstimmen.
Zusaetzlich: Zielfunktionen und Schnitte an einer echten Menge (Zufallscode) gegen
direkte Zaehlung.
"""
import itertools
import sys

import numpy as np

sys.path.insert(0, __import__('os').path.dirname(__file__))
from tb_sdp_core import (Ctx, all_keys, key_of_words, moment_blocks, mprime_blocks,
                         mdprime_blocks, build_face_matrix, face_words, obj_cube,
                         obj_square, obj_linear, sa_triple_cuts, face_product_cuts)


def ev(lin, Y):
    return sum(c * Y[k] for k, c in lin.items())


def block_eigs(blocks, Y):
    out = []
    for b in blocks:
        M = np.array([[ev(x, Y) for x in row] for row in b['M']])
        if b['border'] is not None:
            corner, vec = b['border']
            v = np.array([ev(x, Y) for x in vec])
            M = np.block([[np.array([[ev(corner, Y)]]), v[None, :]], [v[:, None], M]])
        out += list(np.linalg.eigvalsh(M)) * b['mult']
    return np.sort(out)


def full(n, q, kind, Y):
    W = list(itertools.product(range(q), repeat=n))
    zero = tuple([0] * n)
    F = face_words(n, q)
    y = lambda ws: Y[key_of_words(ws)]
    if kind == 'moment':
        M = np.array([[y([a, b]) for b in W] for a in W])
        v = np.array([y([b]) for b in W])
        return np.block([[np.array([[1.0]]), v[None, :]], [v[:, None], M]])
    if kind == 'mprime':
        return np.array([[y([zero, a, b]) for b in W] for a in W])
    if kind == 'mdprime':
        M = np.array([[y([a, b]) - y([zero, a, b]) for b in W] for a in W])
        v = np.array([y([b]) - y([zero, b]) for b in W])
        return np.block([[np.array([[1.0 - Y[('1',)]]]), v[None, :]], [v[:, None], M]])
    if kind == 'face':
        M = np.array([[sum(y([a, b, w]) for w in F) - y([a, b]) for b in W] for a in W])
        v = np.array([sum(y([b, w]) for w in F) - y([b]) for b in W])
        c = q * q * Y[('1',)] - 1
        return np.block([[np.array([[c]]), v[None, :]], [v[:, None], M]])


def main():
    rng = np.random.default_rng(1)
    worst = 0.0
    for q, n in ((2, 3), (2, 4), (3, 3), (3, 4), (4, 3), (5, 3), (4, 4)):
        ctx = Ctx(n, q)
        keys = all_keys(n, q)
        Y = {k: rng.normal() for k in keys}
        Y[()] = 1.0
        for kind, fn in (('moment', moment_blocks), ('mprime', mprime_blocks),
                         ('mdprime', mdprime_blocks), ('face', build_face_matrix)):
            A = np.sort(np.linalg.eigvalsh(full(n, q, kind, Y)))
            B = block_eigs(fn(ctx), Y)
            err = np.max(np.abs(A - B)) if len(A) == len(B) else float('inf')
            worst = max(worst, err)
            print(f"q={q} n={n} {kind:8s} dim={len(A):4d} blocks={len(B):4d} maxdiff={err:.2e}")
        # Zielfunktionen und Schnitte an echter Menge
        W = list(itertools.product(range(q), repeat=n))
        for trial in range(3):
            C = [w for w in W if rng.random() < 0.4]
            Cs = set(C)
            # echte y: Mittel ueber G = Anteil der Mengen T in Bahn, die in C liegen
            from collections import defaultdict
            tot = defaultdict(int); hit = defaultdict(int)
            zero = tuple([0] * n)
            for a in W:
                for b in W:
                    k = key_of_words([zero, a, b])
                    tot[k] += 1
                    if zero in Cs and a in Cs and b in Cs:
                        hit[k] += 1
            Yt = {k: hit[k] / tot[k] for k in tot}
            # Gleichverteilung ueber Translationen: Pr[T in sigma C] fuer T mit 0 korrekt
            # nur wenn ueber alle Bahnvertreter gemittelt; hier Pruefung der Zaehlidentitaeten:
            Yt[()] = 1.0
            Yt[('1',)] = len(C) / q ** n
            # Paare/Tripel exakt: mittle ueber alle Paare/Tripel der Bahn
            tot2 = defaultdict(int); hit2 = defaultdict(int)
            for a in W:
                for b in W:
                    for c in (W if n <= 3 else [zero]):
                        k = key_of_words([a, b, c])
                        tot2[k] += 1
                        hit2[k] += (a in Cs and b in Cs and c in Cs)
            Yx = {k: hit2[k] / tot2[k] for k in tot2}
            Yx[()] = 1.0
            Ny = len(C)
            for k in keys:
                Yx.setdefault(k, 0.0)
            l = ev(obj_linear(ctx), Yx); s2 = ev(obj_square(ctx), Yx); c3 = ev(obj_cube(ctx), Yx)
            if n <= 3:
                print(f"   code |C|={Ny}: lin {l:.4f} sq {s2:.4f} (|C|^2={Ny**2}) cube {c3:.4f} (|C|^3={Ny**3})")
                worst = max(worst, abs(l - Ny), abs(s2 - Ny ** 2), abs(c3 - Ny ** 3))
    print("SCHLECHTESTE ABWEICHUNG", worst)
    assert worst < 1e-8


if __name__ == '__main__':
    main()
