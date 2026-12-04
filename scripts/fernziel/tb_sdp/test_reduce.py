#!/usr/bin/env python3
"""Pruefung der S_m-Reduktion gegen volle Matrizen (Eigenwerte mit Vielfachheit)."""
import sys
import numpy as np
sys.path.insert(0, __import__('os').path.dirname(__file__))
from tb_sdp_core import (Ctx, all_keys, moment_blocks, mprime_blocks, mdprime_blocks,
                         build_face_matrix, reduce_blocks, n_u_aut0, n_u_face)
from test_blocks import full, block_eigs

rng = np.random.default_rng(5)
worst = 0
for q, n in ((2, 4), (2, 5), (3, 4), (4, 4), (3, 5), (5, 3)):
    ctx = Ctx(n, q); keys = all_keys(n, q); Y = {k: rng.normal() for k in keys}; Y[()] = 1.0
    for kind, fn, nu in (('moment', moment_blocks, n_u_aut0(n)), ('mprime', mprime_blocks, n_u_aut0(n)),
                         ('mdprime', mdprime_blocks, n_u_aut0(n)), ('face', build_face_matrix, n_u_face(n))):
        A = np.sort(np.linalg.eigvalsh(full(n, q, kind, Y)))
        B = block_eigs(reduce_blocks(fn(ctx), nu), Y)
        e = np.max(np.abs(A - B)) if len(A) == len(B) else float('inf')
        worst = max(worst, e)
        print(q, n, kind, len(A), len(B), f"{e:.2e}")
print("SCHLECHTESTE ABWEICHUNG", worst)
assert worst < 1e-8
