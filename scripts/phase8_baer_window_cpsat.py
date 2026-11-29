#!/usr/bin/env python3
"""Gegenprobe Ganz-Baer-Muster (|R| = q^2 + q*n exakt) fuer kleine q mit CP-SAT (ortools).

Stufe 1 (notwendig): Je Seite q Traeger (Vielfachheiten erlaubt) aus den tangentialen
Baer-Unterebenen an der Fahne (P_inf, l_inf), gleiche Punktvielfachheit beider Seiten
(mu_A = mu_B >= 1 an jedem affinen Punkt), jeder a-Traeger trifft jeden b-Traeger affin.
Symmetriebrechung: B0 ist a-Traeger (Fahnenstabilisator transitiv).
Stufe 2: fuer jede gefundene Familie die Zuordnung (perfekte Paarung je Punkt, alle q^2 Paare).
Aufruf: python3 scripts/phase8_baer_window_cpsat.py Q [ZEITLIMIT_S] [MAX_FAMILIEN]\n        python3 scripts/phase8_baer_window_cpsat.py --ergaenzung Q V2LISTE ZEITLIMIT_S
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phase8_baer_window_lib import Field, baer_B0, tangent_orbit, check_MR  # noqa: E402
from ortools.sat.python import cp_model  # noqa: E402


def stage2(K, famA, famB, tlimit):
    """famA, famB: Listen von Traegern (frozensets), je Symbol einer. Sucht Vertreter R."""
    q = K.q
    m = cp_model.CpModel()
    pts = sorted({P for S in famA for P in S})
    z = {}
    for P in pts:
        As = [i for i, S in enumerate(famA) if P in S]
        Bs = [j for j, T in enumerate(famB) if P in T]
        for i in As:
            for j in Bs:
                z[P, i, j] = m.NewBoolVar('')
        for i in As:
            m.AddExactlyOne(z[P, i, j] for j in Bs)
        for j in Bs:
            m.AddExactlyOne(z[P, i, j] for i in As)
    for i in range(q):
        for j in range(q):
            lits = [z[P, i, j] for P in famA[i] & famB[j]]
            if not lits:
                return 'disjunkt'
            m.AddBoolOr(lits)
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = tlimit
    s.parameters.num_workers = 2
    st = s.Solve(m)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        R = [(P[0], P[1], i, j) for (P, i, j), var in z.items() if s.Value(var)]
        return ('loesung', len(R), check_MR(K, R, q))
    return s.StatusName(st)


def main():
    q = int(sys.argv[1])
    tl = float(sys.argv[2]) if len(sys.argv) > 2 else 120
    maxfam = int(sys.argv[3]) if len(sys.argv) > 3 else 5
    K = Field(q)
    B0 = baer_B0(K)
    O = sorted(tangent_orbit(K, B0), key=lambda B: sorted(B))
    N = len(O)
    i0 = O.index(B0)
    pts = [(c, d) for c in range(q) for d in range(q)]
    m = cp_model.CpModel()
    x = [m.NewIntVar(0, q, f'x{i}') for i in range(N)]
    y = [m.NewIntVar(0, q, f'y{i}') for i in range(N)]
    ux = [m.NewBoolVar('') for _ in range(N)]
    uy = [m.NewBoolVar('') for _ in range(N)]
    for i in range(N):
        m.Add(x[i] >= 1).OnlyEnforceIf(ux[i])
        m.Add(x[i] == 0).OnlyEnforceIf(ux[i].Not())
        m.Add(y[i] >= 1).OnlyEnforceIf(uy[i])
        m.Add(y[i] == 0).OnlyEnforceIf(uy[i].Not())
    m.Add(sum(x) == q)
    m.Add(sum(y) == q)
    m.Add(x[i0] >= 1)
    inc = {P: [i for i in range(N) if P in O[i]] for P in pts}
    for P in pts:
        m.Add(sum(x[i] for i in inc[P]) == sum(y[i] for i in inc[P]))
        m.Add(sum(x[i] for i in inc[P]) >= 1)
    # redundante Kreis-Ebene (Waagerechten-Mengen), staerkt die Propagation
    from phase8_baer_window_lib import horizontals
    circ = sorted({horizontals(S) for S in O}, key=sorted)
    cidx = {Cc: k for k, Cc in enumerate(circ)}
    X = [m.NewIntVar(0, q, '') for _ in circ]
    Y = [m.NewIntVar(0, q, '') for _ in circ]
    UX = [m.NewBoolVar('') for _ in circ]
    UY = [m.NewBoolVar('') for _ in circ]
    for k, Cc in enumerate(circ):
        mem = [i for i in range(N) if horizontals(O[i]) == Cc]
        m.Add(X[k] == sum(x[i] for i in mem))
        m.Add(Y[k] == sum(y[i] for i in mem))
        m.Add(X[k] >= 1).OnlyEnforceIf(UX[k])
        m.Add(X[k] == 0).OnlyEnforceIf(UX[k].Not())
        m.Add(Y[k] >= 1).OnlyEnforceIf(UY[k])
        m.Add(Y[k] == 0).OnlyEnforceIf(UY[k].Not())
    for d in range(q):
        m.Add(sum(X[k] for k, Cc in enumerate(circ) if d in Cc) == sum(Y[k] for k, Cc in enumerate(circ) if d in Cc))
        m.Add(sum(X[k] for k, Cc in enumerate(circ) if d in Cc) >= K.n)
    for k1, C1 in enumerate(circ):
        for k2, C2 in enumerate(circ):
            if not (C1 & C2):
                m.AddBoolOr([UX[k1].Not(), UY[k2].Not()])
    ndis = 0
    for i in range(N):
        for j in range(N):
            if not (O[i] & O[j]):
                m.AddBoolOr([ux[i].Not(), uy[j].Not()])
                ndis += 1
    print(f'q = {q}: {N} tangentiale Baer-Unterebenen, {ndis} affin disjunkte geordnete Paare', flush=True)
    fams = 0
    while fams < maxfam:
        s = cp_model.CpSolver()
        s.parameters.max_time_in_seconds = tl
        s.parameters.num_workers = 2
        st = s.Solve(m)
        print('Stufe 1:', s.StatusName(st), f'{s.WallTime():.1f} s', flush=True)
        if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            break
        xs = [s.Value(v) for v in x]
        ys = [s.Value(v) for v in y]
        famA = [O[i] for i in range(N) for _ in range(xs[i])]
        famB = [O[i] for i in range(N) for _ in range(ys[i])]
        mu = {}
        for S in famA:
            for P in S:
                mu[P] = mu.get(P, 0) + 1
        print('  Familie', fams, 'Vielfachheiten a:', sorted(v for v in xs if v), 'b:', sorted(v for v in ys if v),
              'mu-Verteilung:', {k: list(mu.values()).count(k) for k in sorted(set(mu.values()))}, flush=True)
        print('  Stufe 2:', stage2(K, famA, famB, tl), flush=True)
        # diese Familie (als Traegermenge beider Seiten) ausschliessen
        m.AddBoolOr([ux[i].Not() for i in range(N) if xs[i]] + [uy[i].Not() for i in range(N) if ys[i]])
        fams += 1




def completion(q, v2file, tl, mit_schnitt=True):
    """Ergaenzungsprobe: die q - n Baer-Traeger je Seite aus Baer-v1/v2 bleiben fest; gesucht sind
    je Seite n weitere tangentiale Baer-Traeger (Vielfachheit erlaubt), sodass |R| = q^2 + q*n."""
    from phase8_baer_window_lib import read_list, classify
    K = Field(q)
    n = K.n
    ia, ib = classify(K, read_list(v2file))
    A0 = [frozenset(x['pts']) for x in ia.values() if x['cls'] == 'baer']
    B0s = [frozenset(x['pts']) for x in ib.values() if x['cls'] == 'baer']
    O = sorted(tangent_orbit(K, baer_B0(K)), key=lambda B: sorted(B))
    ca = [S for S in O if not mit_schnitt or all(S & T for T in B0s)]
    cb = [T for T in O if not mit_schnitt or all(S & T for S in A0)]
    print(f'q = {q}: Kandidaten a {len(ca)} / b {len(cb)} von {len(O)}', flush=True)
    m = cp_model.CpModel()
    x = [m.NewIntVar(0, n, '') for _ in ca]
    y = [m.NewIntVar(0, n, '') for _ in cb]
    ux = [m.NewBoolVar('') for _ in ca]
    uy = [m.NewBoolVar('') for _ in cb]
    for v, u in list(zip(x, ux)) + list(zip(y, uy)):
        m.Add(v >= 1).OnlyEnforceIf(u)
        m.Add(v == 0).OnlyEnforceIf(u.Not())
    m.Add(sum(x) == n)
    m.Add(sum(y) == n)
    for c in range(q):
        for d in range(q):
            P = (c, d)
            muA0 = sum(P in S for S in A0)
            muB0 = sum(P in T for T in B0s)
            ea = sum(x[i] for i, S in enumerate(ca) if P in S)
            eb = sum(y[j] for j, T in enumerate(cb) if P in T)
            m.Add(muA0 + ea == muB0 + eb)
            m.Add(muA0 + ea >= 1)
    for i, S in enumerate(ca):
        for j, T in enumerate(cb):
            if mit_schnitt and not (S & T):
                m.AddBoolOr([ux[i].Not(), uy[j].Not()])
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = tl
    s.parameters.num_workers = 2
    st = s.Solve(m)
    print('Stufe 1 (Ergaenzung):', s.StatusName(st), f'{s.WallTime():.1f} s', flush=True)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        famA = A0 + [ca[i] for i in range(len(ca)) for _ in range(s.Value(x[i]))]
        famB = B0s + [cb[j] for j in range(len(cb)) for _ in range(s.Value(y[j]))]
        print('  Stufe 2:', stage2(K, famA, famB, tl), flush=True)
    return s.StatusName(st)


def circle_problem(q, tl, extra_a=0):
    """Notwendige Kreisbedingung fuer das exakte Ganz-Baer-Muster: je Seite q Kreise (ohne oo,
    Vielfachheit erlaubt), gleiche Punktgrade x_d >= n beider Seiten, kreuzweise schneidend.
    extra_a: Gradsumme wird nicht verlangt gleich, nur deg >= n (Variante ohne mu-Gleichheit) wenn -1."""
    from phase8_baer_window_lib import circles_avoiding_inf
    K = Field(q)
    n = K.n
    C = circles_avoiding_inf(K)
    N = len(C)
    m = cp_model.CpModel()
    x = [m.NewIntVar(0, q, '') for _ in C]
    y = [m.NewIntVar(0, q, '') for _ in C]
    ux = [m.NewBoolVar('') for _ in C]
    uy = [m.NewBoolVar('') for _ in C]
    for v, u in list(zip(x, ux)) + list(zip(y, uy)):
        m.Add(v >= 1).OnlyEnforceIf(u)
        m.Add(v == 0).OnlyEnforceIf(u.Not())
    m.Add(sum(x) == q)
    m.Add(sum(y) == q)
    for d in range(q):
        da = sum(x[i] for i in range(N) if d in C[i])
        db = sum(y[i] for i in range(N) if d in C[i])
        m.Add(da >= n)
        m.Add(db >= n)
        if extra_a != -1:
            m.Add(da == db)
    for i in range(N):
        for j in range(N):
            if not (C[i] & C[j]):
                m.AddBoolOr([ux[i].Not(), uy[j].Not()])
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = tl
    s.parameters.num_workers = 2
    st = s.Solve(m)
    res = s.StatusName(st)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        res += f" a={sorted(s.Value(v) for v in x if s.Value(v))} b={sorted(s.Value(v) for v in y if s.Value(v))}"
    print(f'Kreisproblem q = {q} ({N} Kreise, mu-Gleichheit {extra_a != -1}): {res}, {s.WallTime():.1f} s', flush=True)
    return res


if __name__ == '__main__':
    if sys.argv[1] == '--kreise':
        # python3 scripts/phase8_baer_window_cpsat.py --kreise Q ZEITLIMIT_S [--ohne-mu]
        circle_problem(int(sys.argv[2]), float(sys.argv[3]), -1 if '--ohne-mu' in sys.argv else 0)
    elif sys.argv[1] == '--ergaenzung':
        # python3 scripts/phase8_baer_window_cpsat.py --ergaenzung Q V2LISTE ZEITLIMIT_S
        completion(int(sys.argv[2]), sys.argv[3], float(sys.argv[4]), '--ohne-schnitt' not in sys.argv)
    else:
        main()
