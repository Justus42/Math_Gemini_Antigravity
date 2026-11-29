#!/usr/bin/env python3
"""Hilfsfunktionen fuer docs/phase8/BAER_WINDOW_ANALYSE.md (Theorie-Paket 2, Fenster [1, 7/4]).

std-only. Koerper: GeneralGF aus scripts/gen_general_tqv.py (gleiche Nummerierung wie die Listen).
Modell M(R), v = q: Vertreter (c, d, a, b); Waagerechte = {d = const}; nicht-waagerechte Geraden
c + alpha*d = u. P_inf ist der Fernpunkt der Waagerechten, l_inf die Ferngerade.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_general_tqv import GeneralGF  # noqa: E402


class Field:
    def __init__(self, q):
        G = GeneralGF(q)
        self.q = q
        self.A = G.add
        self.M = G.mul
        self.neg = [next(b for b in range(q) if self.A[a][b] == 0) for a in range(q)]
        self.inv = [0] + [next(b for b in range(q) if self.M[a][b] == 1) for a in range(1, q)]
        n = int(round(q ** 0.5))
        self.n = n if n * n == q else None
        if self.n:
            # Unterkoerper F_n = {x : x^n = x}
            def pw(x, e):
                r = 1
                for _ in range(e):
                    r = self.M[r][x]
                return r
            self.Fn = [x for x in range(q) if pw(x, self.n) == x]
            self.om = min(x for x in range(q) if x not in set(self.Fn))

    def sub(self, a, b):
        return self.A[a][self.neg[b]]

    def div(self, a, b):
        return self.M[a][self.inv[b]]


def read_list(path):
    R = []
    with open(path) as fh:
        for line in fh:
            if not line.strip() or line.lstrip().startswith('#'):
                continue
            c, d, a, b = map(int, line.split())
            R.append((c, d, a, b))
    return R


def hits_all_lines(K, pts):
    """True, wenn die Punktmenge jede nicht-waagerechte Gerade c + alpha*d = u trifft."""
    q = K.q
    for al in range(q):
        seen = {K.A[c][K.M[al][d]] for c, d in pts}
        if len(seen) < q:
            return False
    return True


def is_tangent_baer(K, pts):
    """Bruen-Gleichheit: |A| = q + n und A trifft jede nicht-waagerechte Gerade
    => A u {P_inf} ist Baer-Unterebene, l_inf Tangente in P_inf."""
    return len(pts) == K.q + K.n and hits_all_lines(K, pts)


def baer_B0(K):
    """Eine tangentiale Baer-Unterebene am Fahnenpaar (P_inf, l_inf), affiner Teil (q + n Punkte).
    Bild von PG(2, n) unter (x:y:z) -> (x : z : y - om*z); die Tangente y = om*z wird l_inf."""
    pts = set()
    Fn = K.Fn
    for x in Fn:
        for y in Fn:
            for z in Fn:
                den = K.sub(y, K.M[K.om][z])
                if den == 0:
                    continue
                pts.add((K.div(x, den), K.div(z, den)))
    return frozenset(pts)


def affine_flag_group_gens(K):
    """Erzeuger der Fahnenstabilisator-Gruppe (c, d) -> (al*c + be*d + ga, de*d + ep)."""
    q = K.q
    gens = []
    for x in range(2, q):  # Multiplikationen (Erzeuger der Einheitengruppe reichen; nimm alle kleinen)
        gens.append((x, 0, 0, 1, 0))
        gens.append((1, 0, 0, x, 0))
    gens += [(1, 1, 0, 1, 0), (1, 0, 1, 1, 0), (1, 0, 0, 1, 1)]
    return gens


def apply(K, g, pts):
    al, be, ga, de, ep = g
    A, M = K.A, K.M
    return frozenset((A[A[M[al][c]][M[be][d]]][ga], A[M[de][d]][ep]) for c, d in pts)


def tangent_orbit(K, B0, limit=None):
    """Bahn von B0 unter dem Fahnenstabilisator (alle tangentialen Baer-Unterebenen an der Fahne)."""
    gens = affine_flag_group_gens(K)
    seen = {B0}
    todo = [B0]
    while todo:
        B = todo.pop()
        for g in gens:
            C = apply(K, g, B)
            if C not in seen:
                seen.add(C)
                todo.append(C)
                if limit and len(seen) >= limit:
                    return seen
    return seen


# ---------------------------------------------------------------------------
# Invariante Ganz-Baer-Bauart: Traeger B0 + w (w in W) auf beiden Seiten, W = {(phi(e), e)}
# ---------------------------------------------------------------------------

def fp_basis(K):
    """Basis von F_q ueber F_p (Elemente 1, x, x^2, ... in GeneralGF-Nummerierung: p^i)."""
    from gen_general_tqv import factor_prime_power
    p, k = factor_prime_power(K.q)
    return p, [p ** i for i in range(k)]


def span_graph(K, images):
    """W = {(phi(e), e)} fuer F_p-lineares phi mit phi(basis_i) = images[i]."""
    p, basis = fp_basis(K)
    W = [(0, 0)]
    for b, im in zip(basis, images):
        new = []
        for (x, y) in W:
            cx, cy = x, y
            for _ in range(p - 1):
                cx, cy = K.A[cx][im], K.A[cy][b]
                new.append((cx, cy))
        W += new
    return W


def cover_and_diff(K, B0, W, B1=None):
    A = K.A
    cover = {(A[c][x], A[d][y]) for c, d in B0 for x, y in W}
    if len(cover) < K.q * K.q:
        return False, None
    Bs = set(B0 if B1 is None else B1)
    ok = all(any((K.sub(c, x), K.sub(d, y)) in Bs for c, d in B0) for x, y in W)
    return True, ok


def solve_matching(K, B0, W, node_limit=2_000_000, B1=None):
    """CSP: delta_P in W fuer P in B0 mit P - delta_P in B1 (Standard B1 = B0), Bild = W, an jedem
    Punkt Q ist u -> delta_{Q-u} + u injektiv (a-Symbol u, b-Symbol u + delta).
    Voraussetzung: B0 und B1 haben gleiches W-Nebenklassenprofil. Rueckgabe dict, None oder 'limit'."""
    A = K.A
    Bs = set(B0 if B1 is None else B1)
    Ba = set(B0)
    Wl = list(W)
    widx = {w: i for i, w in enumerate(Wl)}
    sub2 = lambda P, w: (K.sub(P[0], w[0]), K.sub(P[1], w[1]))
    add2 = lambda P, w: (A[P[0]][w[0]], A[P[1]][w[1]])
    Pl = sorted(B0)
    dom = {P: [widx[w] for w in Wl if sub2(P, w) in Bs] for P in Pl}
    # Constraints: je Punkt-Bahn ein Vertreter Q; Liste [(P, u)] mit P = Q - u in B0
    reps, seenQ = [], set()
    for P in Pl:
        for w in Wl:
            Q = add2(P, w)
            if Q in seenQ:
                continue
            orb = {add2(Q, x) for x in Wl}
            seenQ |= orb
            lst = [(sub2(Q, u), widx[u]) for u in Wl if sub2(Q, u) in Ba]
            if len(lst) > 1:
                reps.append(lst)
    # Addition in W als Index-Tabelle
    addw = [[widx[add2(Wl[i], Wl[j])] for j in range(len(Wl))] for i in range(len(Wl))]
    cons_of = {P: [] for P in Pl}
    for ci, lst in enumerate(reps):
        for P, u in lst:
            cons_of[P].append(ci)
    assign = {}
    order = sorted(Pl, key=lambda P: len(dom[P]))
    nodes = [0]
    qn = len(Pl)

    def consistent(P, val):
        for ci in cons_of[P]:
            vals = set()
            for P2, u in reps[ci]:
                x = val if P2 == P else assign.get(P2)
                if x is None:
                    continue
                y = addw[x][u]
                if y in vals:
                    return False
                vals.add(y)
        return True

    def rec(i, covered):
        nodes[0] += 1
        if nodes[0] > node_limit:
            raise TimeoutError
        missing = len(Wl) - len(covered)
        if missing > qn - i:
            return False
        if i == qn:
            return True
        P = order[i]
        # Werte, die noch fehlen, zuerst
        for val in sorted(dom[P], key=lambda x: x in covered):
            if consistent(P, val):
                assign[P] = val
                new = val not in covered
                if new:
                    covered.add(val)
                if rec(i + 1, covered):
                    return True
                if new:
                    covered.discard(val)
                del assign[P]
        return False

    try:
        ok = rec(0, set())
    except TimeoutError:
        return 'limit'
    return {P: Wl[v] for P, v in assign.items()} if ok else None


def build_invariant_list(K, B0, W, delta):
    """Vertreter (Q, a = u, b = u + delta_P) fuer Q = P + u; Symbole = Index in W."""
    A = K.A
    Wl = list(W)
    widx = {w: i for i, w in enumerate(Wl)}
    R = []
    for P in B0:
        dP = delta[P]
        for u in Wl:
            Q = (A[P[0]][u[0]], A[P[1]][u[1]])
            R.append((Q[0], Q[1], widx[u], widx[(A[u[0]][dP[0]], A[u[1]][dP[1]])]))
    return R


def check_MR(K, R, v):
    """Drei Bedingungen von M(R) fuer v Symbole je Seite."""
    q = K.q
    pts = {(c, d) for c, d, a, b in R}
    if len(pts) < q * q:
        return False, 'punkte'
    if len({(a, b) for c, d, a, b in R}) < v * v:
        return False, 'paare'
    for side in (2, 3):
        sup = {}
        for rep in R:
            sup.setdefault(rep[side], set()).add((rep[0], rep[1]))
        if len(sup) < v or not all(hits_all_lines(K, s) for s in sup.values()):
            return False, 'geraden'
    return True, 'ok'


# ---------------------------------------------------------------------------
# Listen-Analyse: Zerlegung des Ueberschusses und Schlupf-Audit von Satz C.2
# ---------------------------------------------------------------------------

def carriers(R):
    """side 0 = a, 1 = b: {symbol: (Traegerpunkte, Anzahl Vertreter)}."""
    out = ({}, {})
    for c, d, a, b in R:
        for side, s in ((0, a), (1, b)):
            pts, cnt = out[side].get(s, (set(), 0))
            pts.add((c, d))
            out[side][s] = (pts, cnt + 1)
    return out


def full_lines(K, pts):
    by_d = {}
    for c, d in pts:
        by_d.setdefault(d, set()).add(c)
    return sorted(d for d, cs in by_d.items() if len(cs) == K.q)


def classify(K, R):
    """Je Seite: Klasse je Symbol ('voll' / 'baer' / 'sonst'), |R_s|, Traeger, volle Waagerechte."""
    res = []
    for side in (0, 1):
        info = {}
        for s, (pts, cnt) in carriers(R)[side].items():
            fl = full_lines(K, pts)
            if fl:
                cl = 'voll'
            elif is_tangent_baer(K, pts):
                cl = 'baer'
            else:
                cl = 'sonst'
            info[s] = dict(cls=cl, reps=cnt, pts=pts, full=fl)
        res.append(info)
    return res


def c2_audit(K, R, info):
    """Satz C.2, Rolle X (H_A = volle a-Symbole), an der Liste ausgewertet. Liefert die Groessen
    und den Schlupf jeder Teilungleichung."""
    q, n = K.q, K.n
    ia, ib = info
    E = len(R) - q * q
    HA = [a for a in ia if ia[a]['full']]
    HB = [b for b in ib if ib[b]['full']]
    dA = {a: ia[a]['full'][0] for a in HA}
    DA = sorted(set(dA.values()))
    rep_of = {}
    for a in HA:
        rep_of.setdefault(dA[a], a)
    kA, hA, kB = len(HA), len(DA), len(HB)
    DeltaA = sum(ia[a]['reps'] - q for a in HA)
    c1X = (q - kA) * n
    s1 = sum(ia[a]['reps'] - q - n for a in ia if a not in HA)
    # r_b = Anzahl d in D_A, die B_b meidet
    rows_by = {}
    for c, d, a, b in R:
        rows_by.setdefault(b, set()).add(d)
    r = {b: sum(1 for d in DA if d not in rows_by.get(b, ())) for b in ib}
    s2 = DeltaA - sum(r.values())
    lower = {b: (n if b not in HB else hA - 1) for b in ib}
    s3 = sum((ib[b]['reps'] - q) + r[b] - lower[b] for b in ib)
    c2X_used = sum(lower.values())
    c2X = max((q - kB) * n + (hA - 1) * kB, (hA - 1) * q)
    eX = max(c1X, -(-(c1X + c2X) // 2))
    return dict(E=E, kA=kA, hA=hA, kB=kB, hB=len({ib[b]['full'][0] for b in HB}), DeltaA=DeltaA,
                c1X=c1X, s1=s1, sum_r=sum(r.values()), s2=s2, c2X=c2X, c2X_used=c2X_used, s3=s3, eX=eX,
                lemmaJ_slack_HB=sum((ib[b]['reps'] - q) + r[b] - (hA - 1) for b in HB),
                bruen_slack_nonHB=sum((ib[b]['reps'] - q) + r[b] - n for b in ib if b not in HB))


# ---------------------------------------------------------------------------
# Kreise: Waagerechten-Menge einer tangentialen Baer-Unterebene = Baer-Teilgerade des Buendels
# in P_inf (PG(1, q), l_inf <-> oo), die oo meidet ("Kreis" der inversiven Ebene der Ordnung n).
# ---------------------------------------------------------------------------

def horizontals(B):
    return frozenset(d for c, d in B)


def circles_avoiding_inf(K):
    """Alle Baer-Teilgeraden von PG(1, q) ohne oo, als Teilmengen von F_q (Bilder von F_n u {oo}
    unter x -> (a x + b) / (c x + d))."""
    q = K.q
    INF = q
    A, M = K.A, K.M
    base = list(K.Fn) + [INF]

    def mob(a, b, c, d, x):
        if x == INF:
            num, den = a, c
        else:
            num, den = A[M[a][x]][b], A[M[c][x]][d]
        if den == 0:
            return INF
        return K.div(num, den)

    out = set()
    for a in range(q):
        for c in range(q):
            for b in range(q):
                for d in range(q):
                    if K.sub(M[a][d], M[b][c]) == 0:
                        continue
                    img = frozenset(mob(a, b, c, d, x) for x in base)
                    if INF not in img:
                        out.add(img)
    return sorted(out, key=sorted)
