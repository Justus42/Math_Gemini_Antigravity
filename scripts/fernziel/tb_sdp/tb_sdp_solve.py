#!/usr/bin/env python3
"""TB-SDP: LP- und SDP-Schranken fuer CAN(t, t+2, q).

  python3 tb_sdp_solve.py --t 4 --q 4 --level sdp --obj cube
  --level lp   : S1, Paarvariablen (Bose-Mesner von S_q wr S_n): Delsarte (Krawtchouk,
                 Rand 2x2), Sherali-Adams Paar, Flaechenschnitte x_a g, (1-x_a) g.
  --level sdp  : S2, Tripelvariablen: Momentmatrix, M', R(1-y1,M''), Flaechen-Lokalisierung
                 N^F (mit Rand), Sherali-Adams Tripel, Flaechenschnitte Stufe 2.
  --obj lin|sq|cube : |C| = q^n y1, |C|^2, |C|^3 (Schranke = Wurzel).
  --fixN N     : statt Minimierung Zulaessigkeit mit |C| = N, |C|^2 = N^2, |C|^3 = N^3.
"""
import argparse
import json
import sys
import time
from math import comb

import numpy as np
import scipy.sparse as sp
import cvxpy as cp

sys.path.insert(0, __import__('os').path.dirname(__file__))
from tb_sdp_core import (Ctx, all_keys, moment_blocks, mprime_blocks, mdprime_blocks,
                         build_face_matrix, reduce_blocks, n_u_aut0, n_u_face, sa_triple_cuts, face_product_cuts, sphere_hull_cuts,
                         obj_linear, obj_square, obj_cube)


def kraw(n, q, d, l):
    return sum((-1) ** j * (q - 1) ** (d - j) * comb(l, j) * comb(n - l, d - j) for j in range(d + 1))


def key_size(k):
    return {'1': 1, '2': 2, '3': 3}[k[0]]


class Model:
    def __init__(self, keys, rho):
        self.keys = keys
        self.idx = {k: i for i, k in enumerate(keys)}
        # Skalierung: y_T = rho^{|T|} z_T, z = O(1)
        self.sc = np.array([rho ** key_size(k) for k in keys])
        self.z = cp.Variable(len(keys))
        self.y = cp.multiply(self.sc, self.z)
        self.cons = []
        self.psd = []      # (A, const, s) fuer Nachpruefung
        self.lins = []     # (R, c)

    def lin(self, d):
        row = np.zeros(len(self.keys)); c = 0.0
        for k, v in d.items():
            if k == ():
                c += v
            else:
                row[self.idx[k]] += v
        return row, c

    def expr(self, d):
        row, c = self.lin(d)
        return row @ self.y + c

    def psd_blocks(self, blocks, tag):
        for b in blocks:
            M = b['M']; s = len(M)
            lins = [[M[i][j] for j in range(s)] for i in range(s)]
            if b['border'] is not None:
                corner, vec = b['border']
                lins = [[corner] + list(vec)] + [[vec[i]] + lins[i] for i in range(s)]
                s += 1
            rows = []; cols = []; vals = []; const = np.zeros(s * s)
            for i in range(s):
                for j in range(s):
                    for k, v in lins[i][j].items():
                        if abs(v) < 1e-13:
                            continue
                        if k == ():
                            const[i * s + j] += v
                        else:
                            rows.append(i * s + j); cols.append(self.idx[k]); vals.append(v)
            A = sp.csr_matrix((vals, (rows, cols)), shape=(s * s, len(self.keys)))
            if s == 1:
                self.cons.append(A @ self.y + const >= 0)
                continue
            X = cp.reshape(A @ self.y + const, (s, s), order='C')
            self.cons.append((X + X.T) / 2 >> 0)
            self.psd.append((A, const, s, tag))

    def nonneg(self, cuts):
        if not cuts:
            return
        R = np.zeros((len(cuts), len(self.keys))); c = np.zeros(len(cuts))
        for i, d in enumerate(cuts):
            R[i], c[i] = self.lin(d)
        self.cons.append(R @ self.y + c >= 0)
        self.lins.append((R, c))

    def residuals(self, yv):
        """Kleinster Eigenwert je Matrixfamilie (relativ zur Blocknorm) und kleinster Schnitt."""
        out = {}
        for A, const, s, tag in self.psd:
            X = (A @ yv + const).reshape(s, s); X = (X + X.T) / 2
            ev = np.linalg.eigvalsh(X)
            r = ev.min() / max(1.0, np.abs(ev).max())
            out[tag] = min(out.get(tag, np.inf), r)
        out['lin'] = min((R @ yv + c).min() for R, c in self.lins) if self.lins else 0.0
        return {k: float(v) for k, v in out.items()}


HULL = True
FACE_PSD = True


def build(t, q, level):
    n = t + 2
    ctx = Ctx(n, q)
    if level == 'lp':
        keys = all_keys(n, q, maxsize=2)
        m = Model(keys, float(q) ** -2)
        # Delsarte: Eigenwerte der G-invarianten Matrix y({a,b}); l = 0 mit Rand.
        for l in range(n + 1):
            lam = {('1',): 1.0}
            for d in range(1, n + 1):
                lam[('2', d)] = float(kraw(n, q, d, l))
            if l == 0:
                # [[1, y1 * q^{n/2}], [y1 * q^{n/2}, lam0]] >= 0
                Y = cp.Variable((2, 2), symmetric=True)
                m.cons += [Y[0, 0] == 1, Y[0, 1] == m.y[m.idx[('1',)]] * q ** (n / 2),
                           Y[1, 1] == m.expr(lam), Y >> 0]
            else:
                m.cons.append(m.expr(lam) >= 0)
        m.nonneg(sa_triple_cuts(n, q, maxsize=2))
        m.nonneg(face_product_cuts(n, q, level=1))
        if HULL:
            m.nonneg(sphere_hull_cuts(n, q, level=1))
    else:
        keys = all_keys(n, q, maxsize=3)
        m = Model(keys, float(q) ** -2)
        ra, rf = n_u_aut0(n), n_u_face(n)
        m.psd_blocks(reduce_blocks(moment_blocks(ctx), ra), 'moment')
        m.psd_blocks(reduce_blocks(mprime_blocks(ctx), ra), 'mprime')
        m.psd_blocks(reduce_blocks(mdprime_blocks(ctx), ra), 'mdprime')
        if FACE_PSD:
            m.psd_blocks(reduce_blocks(build_face_matrix(ctx), rf), 'face')
        m.nonneg(sa_triple_cuts(n, q, maxsize=3))
        m.nonneg(face_product_cuts(n, q, level=2))
        if HULL:
            m.nonneg(sphere_hull_cuts(n, q, level=1))
            m.nonneg(sphere_hull_cuts(n, q, level=2))
    return ctx, m


def solve(t, q, level, obj, fixN=None, solver='CLARABEL', verbose=False):
    t0 = time.time()
    ctx, m = build(t, q, level)
    tb = time.time() - t0
    n = t + 2
    objs = {'lin': obj_linear(ctx), 'sq': obj_square(ctx), 'cube': obj_cube(ctx)}
    if level == 'lp':
        del objs['cube']
    if fixN is not None:
        cons = list(m.cons)
        N = fixN
        cons.append(m.expr(objs['lin']) == N)
        if level == 'sdp':
            cons.append(m.expr(objs['sq']) / N ** 2 == 1)
            cons.append(m.expr(objs['cube']) / N ** 3 == 1)
        else:
            cons.append(m.expr(objs['sq']) / N ** 2 == 1)
        prob = cp.Problem(cp.Minimize(0), cons)
    else:
        e = m.expr(objs[obj])
        scale = {'lin': 1.0, 'sq': 1.0 / q ** t, 'cube': 1.0 / q ** (2 * t)}[obj]
        prob = cp.Problem(cp.Minimize(e * scale), m.cons)
    t1 = time.time()
    prob.solve(solver=solver, verbose=verbose)
    ts = time.time() - t1
    res = dict(t=t, q=q, n=n, level=level, obj=obj, hull=HULL, face_psd=FACE_PSD, fixN=fixN, status=prob.status,
               nvars=len(m.keys), build_s=round(tb, 2), solve_s=round(ts, 2))
    if prob.status in ('optimal', 'optimal_inaccurate'):
        yv = m.sc * m.z.value
        res['residuals'] = m.residuals(yv)
        res['at_point'] = {k: float(m.lin(objs[k])[0] @ yv + m.lin(objs[k])[1]) for k in objs}
    if prob.status in ('optimal', 'optimal_inaccurate') and fixN is None:
        val = prob.value / scale
        p = {'lin': 1, 'sq': 2, 'cube': 3}[obj]
        res['value'] = val
        res['bound'] = val ** (1.0 / p)
        res['at_opt'] = {k: float(m.expr(objs[k]).value) for k in objs
                         if all(kk == () or kk in m.idx for kk in objs[k])}
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--t', type=int, required=True)
    ap.add_argument('--q', type=int, required=True)
    ap.add_argument('--level', choices=['lp', 'sdp'], default='sdp')
    ap.add_argument('--obj', choices=['lin', 'sq', 'cube'], default='lin')
    ap.add_argument('--fixN', type=int)
    ap.add_argument('--solver', default='CLARABEL')
    ap.add_argument('--verbose', action='store_true')
    ap.add_argument('--no-face-psd', action='store_true', help='ohne Flaechen-Lokalisierung N^F')
    ap.add_argument('--no-hull', action='store_true', help='ohne Kugel-Huellschnitte h_d')
    a = ap.parse_args()
    global HULL, FACE_PSD
    HULL = not a.no_hull
    FACE_PSD = not a.no_face_psd
    r = solve(a.t, a.q, a.level, a.obj, a.fixN, a.solver, a.verbose)
    print(json.dumps(r))


if __name__ == '__main__':
    main()
