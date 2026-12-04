#!/usr/bin/env python3
"""TB-SDP: Momente und Blockzerlegung fuer CA(N; t, t+2, q) als Flaechenueberdeckung.

Ein CA(N; t, n=t+2, q) ohne doppelte Zeilen ist eine Menge C in [q]^n, die jede
2-Flaeche F = {w : w_k = c_k fuer k nicht in {i,j}} trifft. (Doppelte Zeilen streichen
haelt die Ueberdeckung, also wird das Minimum von einer Menge angenommen.)

Relaxation (Lasserre-Stufe 2, auf Tripel beschraenkt, wie Gijswijt-Polak 2025):
  y_T = Pr_sigma[T in sigma C], T Menge mit |T| <= 3, gemittelt ueber G = S_q wr S_n.
  y haengt nur von der G-Bahn von T ab:
    ()            -> 1
    ('1',)        -> |C|/q^n
    ('2', d)      -> Paar im Abstand d
    ('3', (a,b,c), e) -> Tripel; a,b,c = Anzahl Koordinaten mit genau einem gleichen
                     Paar (sortiert), e = Koordinaten mit drei verschiedenen Werten.

Blockzerlegung: je Koordinate C^q = U + W (Stabilisator von 0: U = <e0, f>, W Rest)
bzw. C^q = triv + std (volle S_q, freie Flaechenkoordinaten). Eine invariante Matrix
wirkt auf der Komponente zu (B, A) als X_{B,A} (x) I; PSD <=> alle X_{B,A} PSD.
Eintraege von X_{B,A} werden exakt als Linearform in y berechnet (Produkt ueber
Koordinaten der Musterverteilungen).
"""
import itertools
from functools import lru_cache
from math import sqrt

import numpy as np

# ---------------------------------------------------------------- Bahnen
def ptype(a, b, c):
    if a == b == c:
        return 0
    if a == b:
        return 1
    if a == c:
        return 2
    if b == c:
        return 3
    return 4


def key_from_counts(n, cnt):
    """Bahn der Menge {alpha, beta, w} aus den Musterzahlen (n0..n4) des geordneten Tripels."""
    n0, n1, n2, n3, n4 = cnt
    ab = (n2 + n3 + n4) == 0
    aw = (n1 + n3 + n4) == 0
    bw = (n1 + n2 + n4) == 0
    if ab and aw:
        return ('1',)
    if ab or aw or bw:
        return ('2', n - n0)
    return ('3', tuple(sorted((n1, n2, n3))), n4)


def key_of_words(ws):
    """Bahnschluessel einer Menge von 0..3 Woertern (Tupel)."""
    s = sorted(set(ws))
    if len(s) == 0:
        return ()
    if len(s) == 1:
        return ('1',)
    n = len(s[0])
    if len(s) == 2:
        return ('2', sum(1 for x, y in zip(s[0], s[1]) if x != y))
    a, b, c = s
    cnt = [0] * 5
    for k in range(n):
        cnt[ptype(a[k], b[k], c[k])] += 1
    return key_from_counts(n, tuple(cnt))


def all_keys(n, q, maxsize=3):
    keys = [('1',)] + [('2', d) for d in range(1, n + 1)]
    if maxsize >= 3:
        seen = set()
        for cnt in itertools.product(range(n + 1), repeat=5):
            if sum(cnt) != n:
                continue
            if q < 3 and cnt[4] > 0:
                continue
            k = key_from_counts(n, cnt)
            if k[0] == '3' and k not in seen:
                seen.add(k)
        keys += sorted(seen)
    return keys


def rep_of_key(key, n):
    """Konkrete Woerter einer Bahn."""
    if key == ('1',):
        return [tuple([0] * n)]
    if key[0] == '2':
        d = key[1]
        return [tuple([0] * n), tuple([1] * d + [0] * (n - d))]
    (s1, s2, s3), e = key[1], key[2]
    pats = [(0, 0, 1)] * s1 + [(0, 1, 0)] * s2 + [(1, 0, 0)] * s3 + [(0, 1, 2)] * e
    pats += [(0, 0, 0)] * (n - len(pats))
    return [tuple(p[i] for p in pats) for i in range(3)]


# ---------------------------------------------------------------- Basisvektoren
def basis_vectors(q):
    V = {}
    e0 = np.zeros(q); e0[0] = 1
    V['e0'] = e0
    f = np.ones(q); f[0] = 0; f /= sqrt(q - 1)
    V['f'] = f
    if q >= 3:
        w = np.zeros(q); w[1] = 1; w[2] = -1; w /= sqrt(2)
        V['w'] = w
    V['triv'] = np.ones(q) / sqrt(q)
    s = np.zeros(q); s[0] = 1; s[1] = -1; s /= sqrt(2)
    V['std'] = s
    V['one'] = np.ones(q)
    return V


class Ctx:
    def __init__(self, n, q):
        self.n, self.q = n, q
        self.V = basis_vectors(q)
        self._wcache = {}
        self._pcache = {}

    # Gewichtsvektor einer Koordinate ueber die 5 Muster.
    # ct: 'w0' (w_k = 0), 'wfree' (w_k beliebig), 'wa' (w_k = alpha_k, nur Paar)
    # vx == 'diag': Randzeile (alpha = beta, nur beta gewichtet)
    def wvec(self, vx, vy, ct):
        kk = (vx, vy, ct)
        if kk in self._wcache:
            return self._wcache[kk]
        q = self.q
        out = np.zeros(5)
        y = self.V[vy]
        for a in range(q):
            for b in range(q):
                if vx == 'diag':
                    if a != b:
                        continue
                    xa = 1.0
                else:
                    xa = self.V[vx][a]
                wab = xa * y[b]
                if wab == 0:
                    continue
                for c in range(q):
                    if ct == 'w0' and c != 0:
                        continue
                    if ct == 'wa' and c != a:
                        continue
                    out[ptype(a, b, c)] += wab
        self._wcache[kk] = out
        return out

    def poly(self, kinds):
        """kinds: sortiertes Tupel ((vx,vy,ct), m). Liefert dict Musterzahlen -> Koeffizient."""
        if kinds in self._pcache:
            return self._pcache[kinds]
        P = {(0, 0, 0, 0, 0): 1.0}
        for kind, m in kinds:
            wv = self.wvec(*kind)
            nz = [i for i in range(5) if abs(wv[i]) > 1e-15]
            for _ in range(m):
                Q = {}
                for mon, c in P.items():
                    for i in nz:
                        mm = list(mon); mm[i] += 1; mm = tuple(mm)
                        Q[mm] = Q.get(mm, 0.0) + c * wv[i]
                P = Q
        self._pcache[kinds] = P
        return P

    def entry(self, coords):
        """coords: Liste (vx, vy, ct) je Koordinate. Rueckgabe: dict Bahnschluessel -> Koeffizient."""
        from collections import Counter
        kinds = tuple(sorted(Counter(coords).items()))
        ek = ('E',) + kinds
        if ek in self._pcache:
            return dict(self._pcache[ek])
        P = self.poly(kinds)
        out = {}
        for mon, c in P.items():
            if abs(c) < 1e-14:
                continue
            k = key_from_counts(self.n, mon)
            out[k] = out.get(k, 0.0) + c
        self._pcache[ek] = out
        return dict(out)


def lin_add(acc, d, s=1.0):
    for k, v in d.items():
        acc[k] = acc.get(k, 0.0) + s * v
    return acc


# ---------------------------------------------------------------- Matrixtypen
# Jede Matrix: Liste von Bloecken; Block = (Multiplizitaet, Matrix aus Linearformen, Randinfo)
# Linearform: dict key -> coef, Konstante unter key ().

def fixed_blocks(n, q):
    """Komponenten fuer Aut_0 = S_{q-1} wr S_n: a = Anzahl W-Faktoren."""
    out = []
    for a in range(0, n + 1):
        if a > 0 and q < 3:
            break
        m = n - a
        rows = list(itertools.product(('e0', 'f'), repeat=m))
        rows = [r + ('w',) * a for r in rows]
        mult = __import__('math').comb(n, a) * (q - 2) ** a
        out.append((a, mult, rows))
    return out


def build_aut0_matrix(ctx, terms, border=None):
    """Aut_0-invariante Matrix auf [q]^n.
    terms: Liste (ct, s): Eintrag(alpha,beta) = sum s * y({alpha,beta,w}) mit w nach ct.
    border: None oder (corner_linform, border_terms) fuer Randzeile/-spalte (leere Menge).
    """
    n = ctx.n
    blocks = []
    for a, mult, rows in fixed_blocks(n, ctx.q):
        s = len(rows)
        M = [[None] * s for _ in range(s)]
        for i in range(s):
            for j in range(i, s):
                acc = {}
                for ct, sg in terms:
                    lin_add(acc, ctx.entry([(rows[i][k], rows[j][k], ct) for k in range(n)]), sg)
                M[i][j] = M[j][i] = acc
        bd = None
        if border is not None and a == 0:
            corner, bterms = border
            vec = []
            for j in range(s):
                acc = {}
                for ct, sg in bterms:
                    lin_add(acc, ctx.entry([('diag', rows[j][k], ct) for k in range(n)]), sg)
                vec.append(acc)
            bd = (corner, vec)
        blocks.append(dict(mult=mult, M=M, border=bd, label=f"a={a}"))
    return blocks


def face_blocks(n, q):
    """Komponenten fuer Stab(F), F = 2-Flaeche durch 0 mit freien Koordinaten 0,1."""
    from math import comb
    out = []
    for nb, (b0, b1), multB in ((0, ('triv', 'triv'), 1), (1, ('std', 'triv'), 2 * (q - 1)),
                               (2, ('std', 'std'), (q - 1) ** 2)):
        for a in range(0, n - 1):
            if a > 0 and q < 3:
                break
            m = n - 2 - a
            rows = [(b0, b1) + r + ('w',) * a for r in itertools.product(('e0', 'f'), repeat=m)]
            out.append((nb, a, multB * comb(n - 2, a) * (q - 2) ** a, rows))
    return out


def build_face_matrix(ctx, extra_x0=False):
    """Lasserre-Lokalisierung der Flaechenbedingung |C cap F| - 1 >= 0, mit Rand.
    N[alpha,beta] = sum_{w in F} y({alpha,beta,w}) - y({alpha,beta})."""
    n, q = ctx.n, ctx.q
    cts = ['wfree', 'wfree'] + ['w0'] * (n - 2)
    blocks = []
    for nb, a, mult, rows in face_blocks(n, q):
        s = len(rows)
        M = [[None] * s for _ in range(s)]
        for i in range(s):
            for j in range(i, s):
                acc = {}
                lin_add(acc, ctx.entry([(rows[i][k], rows[j][k], cts[k]) for k in range(n)]), 1.0)
                lin_add(acc, ctx.entry([(rows[i][k], rows[j][k], 'wa') for k in range(n)]), -1.0)
                M[i][j] = M[j][i] = acc
        bd = None
        if nb == 0 and a == 0:
            corner = {('1',): float(q * q), (): -1.0}
            vec = []
            for j in range(s):
                acc = {}
                lin_add(acc, ctx.entry([('diag', rows[j][k], cts[k]) for k in range(n)]), 1.0)
                lin_add(acc, ctx.entry([('diag', rows[j][k], 'wa') for k in range(n)]), -1.0)
                vec.append(acc)
            bd = (corner, vec)
        blocks.append(dict(mult=mult, M=M, border=bd, label=f"B={nb},a={a}"))
    return blocks


def moment_blocks(ctx):
    """Momentmatrix Stufe 1: [1, y1; y1, y({a,b})]  (Delsarte-LP)."""
    return build_aut0_matrix(ctx, [('wa', 1.0)], border=({(): 1.0}, [('wa', 1.0)]))


def mprime_blocks(ctx):
    """M'[a,b] = y({0,a,b})  (Lokalisierung mit x_0)."""
    return build_aut0_matrix(ctx, [('w0', 1.0)])


def mdprime_blocks(ctx):
    """R(1 - y1, M''), M''[a,b] = y({a,b}) - y({0,a,b})  (Lokalisierung mit 1 - x_0)."""
    return build_aut0_matrix(ctx, [('wa', 1.0), ('w0', -1.0)],
                             border=({(): 1.0, ('1',): -1.0}, [('wa', 1.0), ('w0', -1.0)]))


# ---------------------------------------------------------------- lineare Schnitte
def sa_triple_cuts(n, q, maxsize=3):
    """Sherali-Adams: Produkte von Literalen x_u, (1-x_u) ueber Bahnvertreter >= 0."""
    cuts = []
    for key in all_keys(n, q, maxsize):
        ws = rep_of_key(key, n)
        r = len(ws)
        for signs in itertools.product((0, 1), repeat=r):
            P = [ws[i] for i in range(r) if signs[i] == 0]
            Q = [ws[i] for i in range(r) if signs[i] == 1]
            acc = {}
            for m in range(len(Q) + 1):
                for T in itertools.combinations(Q, m):
                    k = key_of_words(P + list(T))
                    acc[k] = acc.get(k, 0.0) + (-1) ** m
            cuts.append(acc)
    return cuts


def face_words(n, q):
    return [tuple([a, b] + [0] * (n - 2)) for a in range(q) for b in range(q)]


def pair_reps_face(n, q):
    """Vertreter der Stab(F)-Bahnen geordneter Paare (alpha, beta); alpha_{01} = (0,0)."""
    reps = []
    for b12 in ((0, 0), (1, 0), (1, 1)):
        for cnt in itertools.product(range(n - 1), repeat=4):
            # Muster auf festen Koordinaten (alpha_k, beta_k): (0,0),(0,s),(s,0),(s,s),(s,s')
            if sum(cnt) > n - 2:
                continue
            c2, c3, c4, c5 = cnt
            if q < 3 and c5 > 0:
                continue
            al = [0, 0] + [0] * c2 + [1] * c3 + [1] * c4 + [1] * c5
            be = list(b12) + [1] * c2 + [0] * c3 + [1] * c4 + [2] * c5
            al += [0] * (n - len(al)); be += [0] * (n - len(be))
            reps.append((tuple(al), tuple(be)))
    return reps


def face_product_cuts(n, q, level):
    """level 1: x_a*g, (1-x_a)*g; level 2: zusaetzlich x_a x_b g, x_a(1-x_b) g, (1-x_a)(1-x_b) g."""
    F = face_words(n, q)

    def g_times(P):  # prod_{u in P} x_u * (|C cap F| - 1)
        acc = {}
        for w in F:
            k = key_of_words(list(P) + [w]); acc[k] = acc.get(k, 0.0) + 1
        k = key_of_words(list(P)); acc[k] = acc.get(k, 0.0) - 1
        return acc

    cuts = [g_times([])]
    seen = set()
    reps = pair_reps_face(n, q)
    alphas = sorted(set(a for a, b in reps) | set(b for a, b in reps))
    for al in alphas:
        c1 = g_times([al])
        c2 = lin_add(dict(g_times([])), c1, -1.0)
        cuts += [c1, c2]
    if level >= 2:
        for al, be in reps:
            if al == be:
                continue
            xx = g_times([al, be])
            xa = g_times([al]); xb = g_times([be]); g = g_times([])
            c_ab = lin_add(dict(xa), xx, -1.0)              # x_a (1-x_b) g
            c_ba = lin_add(dict(xb), xx, -1.0)              # x_b (1-x_a) g
            c_nn = lin_add(lin_add(lin_add(dict(g), xa, -1.0), xb, -1.0), xx, 1.0)
            for c in (xx, c_ab, c_ba, c_nn):
                t = tuple(sorted((k, round(v, 9)) for k, v in c.items() if abs(v) > 1e-12))
                if t not in seen:
                    seen.add(t); cuts.append(c)
    return cuts


# ---------------------------------------------------------------- Zielfunktionen
def obj_linear(ctx):
    """|C| = q^n y1."""
    return {('1',): float(ctx.q ** ctx.n)}


def obj_cube(ctx):
    """|C|^3 = q^n sum_{u,v} y({0,u,v})."""
    d = ctx.entry([('one', 'one', 'w0')] * ctx.n)
    return {k: v * ctx.q ** ctx.n for k, v in d.items()}


def obj_square(ctx):
    """|C|^2 = q^n sum_u y({0,u})."""
    d = ctx.entry([('diag', 'one', 'w0')] * ctx.n)
    return {k: v * ctx.q ** ctx.n for k, v in d.items()}


# ---------------------------------------------------------------- Kugelschnitte (ganzzahlig)
def sphere_words(n, q, l):
    out = []
    for S in itertools.combinations(range(n), l):
        for vals in itertools.product(range(1, q), repeat=l):
            w = [0] * n
            for k, v in zip(S, vals):
                w[k] = v
            out.append(tuple(w))
    return out


def sphere_hull_cuts(n, q, level):
    """Fuer v nicht in C (v = 0): A_1, A_2 = Anzahl Codewoerter im Abstand 1, 2.
    Ist D die Menge der Koordinaten mit Nachbar im Abstand 1, |D| = d, so liegen die
    C(n-d,2) Flaechen ohne Koordinate aus D nur ueber Abstand-2-Woertern:
        h_d := (n-d-1) A_1 + A_2 - (n-d-1) d - C(n-d, 2) >= 0   (d = 0..n-2)
    (Tangenten der konvexen Folge d -> C(n-d,2)). Gueltig: (1 - x_v) h_d >= 0.
    level 1: (1-x_v) h_d >= 0 (Paarvariablen);
    level 2: zusaetzlich x_u (1-x_v) h_d >= 0 und (1-x_u)(1-x_v) h_d >= 0, u in Bahnen um v."""
    from math import comb
    zero = tuple([0] * n)
    S1 = sphere_words(n, q, 1); S2 = sphere_words(n, q, 2)

    def E(P, neg):
        """E[ prod_{p in P} x_p * prod_{r in neg}(1-x_r) * h_d ] als Funktion (Koeff fuer A1, A2, const)."""
        def lin_of(extra):  # E[prod x over P+extra * prod (1-x) over neg]
            acc = {}
            for m in range(len(neg) + 1):
                for T in itertools.combinations(neg, m):
                    k = key_of_words(list(P) + list(extra) + list(T))
                    acc[k] = acc.get(k, 0.0) + (-1) ** m
            return acc
        base = lin_of([])
        a1 = {}
        for w in S1:
            lin_add(a1, lin_of([w]))
        a2 = {}
        for w in S2:
            lin_add(a2, lin_of([w]))
        return base, a1, a2

    cuts = []
    us = [None] if level == 1 else [None] + [tuple([1] * e + [0] * (n - e)) for e in range(1, n + 1)]
    for u in us:
        variants = [([], [zero])] if u is None else [([u], [zero]), ([], [u, zero])]
        for P, neg in variants:
            base, a1, a2 = E(P, neg)
            for d in range(0, n - 1):
                c1 = n - d - 1
                c0 = c1 * d + comb(n - d, 2)
                acc = {}
                lin_add(acc, a1, c1); lin_add(acc, a2, 1.0); lin_add(acc, base, -c0)
                cuts.append(acc)
    return cuts


# ---------------------------------------------------------------- S_m-Reduktion (binaere Terwilliger)
def sm_basis(m):
    """Fuer (C^2)^{(x) m}: Liste (k, V_k, dimSpecht_k); V_k hat orthonormale Spalten
    v_{k,i} = L^{i-k} h_k (normiert), i = k..m-k; h_k = Singuletts auf k Paaren, Rest |0>."""
    from math import comb
    out = []
    for k in range(0, m // 2 + 1):
        h = np.zeros(2 ** m); h[0] = 1.0
        vec = np.array([1.0])
        for p in range(k):
            vec = np.kron(vec, np.array([0, 1, -1, 0]) / sqrt(2))
        rest = np.zeros(2 ** (m - 2 * k)); rest[0] = 1.0
        h = np.kron(vec, rest)
        cols = []
        v = h.copy()
        for i in range(k, m - k + 1):
            cols.append(v / np.linalg.norm(v))
            # Absenkung: |0> -> |1> an jeder Stelle
            w = np.zeros_like(v)
            for j in range(m):
                bit = 1 << (m - 1 - j)
                idx = np.nonzero(v)[0]
                for x in idx:
                    if not x & bit:
                        w[x | bit] += v[x]
            v = w
        dimS = comb(m, k) - (comb(m, k - 1) if k > 0 else 0)
        out.append((k, np.array(cols).T, dimS))
    return out


def reduce_blocks(blocks, n_u_of):
    """Reduziert jeden Block (Zeilen = {e0,f}^m-Teil, m = n_u_of(block)) auf S_m-Bloecke."""
    out = []
    for b in blocks:
        m = n_u_of(b)
        M = b['M']; s = len(M)
        assert s == 2 ** m
        keys = sorted({k for row in M for d in row for k in d}, key=str)
        kid = {k: i for i, k in enumerate(keys)}
        T = np.zeros((len(keys), s, s))
        for i in range(s):
            for j in range(s):
                for k, v in M[i][j].items():
                    T[kid[k], i, j] += v
        if b['border'] is not None:
            bkeys = sorted({k for d in b['border'][1] for k in d}, key=str)
            for k in bkeys:
                if k not in kid:
                    kid[k] = len(keys); keys.append(k)
            T = np.concatenate([T, np.zeros((len(keys) - T.shape[0], s, s))])
            Bv = np.zeros((len(keys), s))
            for j, d in enumerate(b['border'][1]):
                for k, v in d.items():
                    Bv[kid[k], j] += v
        for k, V, dimS in sm_basis(m):
            R = np.einsum('xi,kxy,yj->kij', V, T, V, optimize=True)
            r = V.shape[1]
            Mr = [[{keys[z]: R[z, i, j] for z in range(len(keys)) if abs(R[z, i, j]) > 1e-12}
                   for j in range(r)] for i in range(r)]
            bd = None
            if b['border'] is not None and k == 0:
                Bp = Bv @ V
                vec = [{keys[z]: Bp[z, i] for z in range(len(keys)) if abs(Bp[z, i]) > 1e-12}
                       for i in range(r)]
                bd = (b['border'][0], vec)
            elif b['border'] is not None:
                # Randvektor ist S_m-invariant: Anteil in k > 0 muss verschwinden
                assert np.allclose(Bv @ V, 0)
            out.append(dict(mult=b['mult'] * dimS, M=Mr, border=bd, label=b['label'] + f",k={k}"))
    return out


def n_u_aut0(n):
    return lambda b: n - int(b['label'].split('a=')[1].split(',')[0])


def n_u_face(n):
    def f(b):
        a = int(b['label'].split('a=')[1].split(',')[0])
        return n - 2 - a
    return f
