#!/usr/bin/env python3
"""Nachbau Baer-v2 (docs/phase8/BAER_V2_SPEZIFIKATION.md §1-§2) mit eigener Koerperarithmetik.

Siehe docs/phase8/BAER_V2_BEWEIS_ALLGEMEIN.md. Reine Standardbibliothek, unabhaengig von
scripts/gen_general_tqv.py und scripts/phase8_baer_v2.py.

Koerper: F_n fuer jede Primzahlpotenz n (Polynomdarstellung ueber F_p, Tabellen), darueber
F_q = F_n[om] mit om^2 = e0 + e1*om, wobei x^2 - e1*x - e0 ueber F_n keine Nullstelle hat.
Das deckt Charakteristik 2 ab (dort ist e1 != 0 noetig). Die Elemente von F_n sind die Zahlen
0..n-1 mit 0 als Null; num() ist die Identitaet. Die Nummerierung weicht von GeneralGF ab,
verglichen werden deshalb Gueltigkeit und Groesse, nicht Bytes.

Geprueft je Liste: Punktabdeckung, Geradentreffer beider Seiten (alle q^2 nicht-waagerechten
Geraden c = beta - alpha*d je Symbol), Paarabdeckung (v^2 Paare), |R| gleich Zaehlformel.

Aufruf:  python3 scripts/pruefer/baer_v2_nachbau.py            (Standardlauf, ca. 2 min)
         python3 scripts/pruefer/baer_v2_nachbau.py --quick    (nur n <= 5 vollstaendig)
Exit 0 genau dann, wenn kein Fall fehlschlaegt.
"""
import itertools
import sys


def prime_power(n):
    for p in range(2, n + 1):
        if n % p == 0:
            k, m = 0, n
            while m % p == 0:
                m //= p
                k += 1
            return (p, k) if m == 1 else None
    return None


def make_fn(n):
    """Tabellen (add, mul, neg) fuer F_n, Elemente 0..n-1, 0 ist die Null, 1 die Eins."""
    p, k = prime_power(n)
    if k == 1:
        add = [[(a + b) % p for b in range(n)] for a in range(n)]
        mul = [[(a * b) % p for b in range(n)] for a in range(n)]
        return add, mul
    vec = lambda a: [(a // p ** i) % p for i in range(k)]
    num = lambda v: sum(c * p ** i for i, c in enumerate(v))

    def polymul_mod(a, b, f):
        res = [0] * (2 * k - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                res[i + j] = (res[i + j] + x * y) % p
        for d in range(2 * k - 2, k - 1, -1):
            c = res[d]
            if c:
                for i in range(k):
                    res[d - k + i] = (res[d - k + i] - c * f[i]) % p
                res[d] = 0
        return res[:k]

    # normiertes irreduzibles f = x^k + sum f[i] x^i: suche, bis die Multiplikation ein Koerper ist
    for cand in range(n):
        f = vec(cand)
        mul = [[num(polymul_mod(vec(a), vec(b), f)) for b in range(n)] for a in range(n)]
        if all(sorted(mul[a]) == list(range(n)) for a in range(1, n)):
            add = [[num([(x + y) % p for x, y in zip(vec(a), vec(b))]) for b in range(n)] for a in range(n)]
            return add, mul
    raise ValueError(n)


class Fq:
    def __init__(self, n):
        self.n = n
        self.add_n, self.mul_n = make_fn(n)
        A, M = self.add_n, self.mul_n
        self.neg_n = [next(b for b in range(n) if A[a][b] == 0) for a in range(n)]
        # om^2 = e0 + e1*om mit x^2 - e1*x - e0 ohne Nullstelle in F_n
        for e1, e0 in itertools.product(range(n), range(1, n)):
            if all(A[M[x][x]][self.neg_n[A[M[e1][x]][e0]]] != 0 for x in range(n)):
                self.e0, self.e1 = e0, e1
                break
        else:
            raise ValueError("kein irreduzibles Quadrat")
        self.E = [(a, b) for a in range(n) for b in range(n)]
        self.inv = {}
        for x in self.E:
            if x != (0, 0):
                self.inv[x] = next(y for y in self.E if self.mul(x, y) == (1, 0))

    def add(self, x, y):
        A = self.add_n
        return (A[x[0]][y[0]], A[x[1]][y[1]])

    def sub(self, x, y):
        A, N = self.add_n, self.neg_n
        return (A[x[0]][N[y[0]]], A[x[1]][N[y[1]]])

    def mul(self, x, y):
        A, M = self.add_n, self.mul_n
        t = M[x[1]][y[1]]
        return (A[M[x[0]][y[0]]][M[t][self.e0]],
                A[A[M[x[0]][y[1]]][M[x[1]][y[0]]]][M[t][self.e1]])


def build(K_, F, r):
    """Liste R(n, F, r) nach Spezifikation §2; Vertreter (c, d, a, b) mit c, d in F_q."""
    n = K_.n
    q = n * n
    om = (0, 1)
    K = lambda i, j: (i - 1) * n + j
    V = lambda m: q - n + m
    fuell = V(0) if F >= 1 else 0
    s = F - r
    Z = (0, 0)
    R = []
    for c in K_.E:                                   # (B) Gerade d = 0
        c1, c2 = c
        t = c1
        if c2 != 0:
            iota = c2 - 1
            L = [V(m) for m in range(F) if m != iota] if iota < r else [V(m) for m in range(r, F)]
            for l in range(n):
                k = K(c2, (t + l) % n)
                if l < len(L):
                    R.append((c, Z, L[l], k))
                    R.append((c, Z, k, L[l]))
                else:
                    R.append((c, Z, k, k))
        elif F == 0:
            R.append((c, Z, fuell, fuell))
        elif s == 0:
            prs = [(ma, mb) for ma in range(F) for mb in range(F) if (ma * F + mb) % n == t]
            R += [(c, Z, V(a), V(b)) for a, b in prs] if prs else [(c, Z, fuell, fuell)]
        elif t < F:
            R += [(c, Z, V(m), V((m + t) % F)) for m in range(F)]
        else:
            R += [(c, Z, V(m), V(m)) for m in range(r, F)]
    for d in K_.E:                                   # (A) Geraden d != 0
        if d == Z:
            continue
        w = K_.inv[d]
        w1, w2 = w
        for c in K_.E:
            if w2 != 0:
                a = K(w2, K_.mul(K_.sub(c, K_.mul((w2, 0), om)), w)[1])
            elif w1 - 1 < r:
                a = V(w1 - 1)
            else:
                m = K_.mul(c, w)[1]
                a = V(m) if m < r else fuell
            if w1 != 0:
                b = K(w1, K_.mul(K_.sub(c, K_.mul((w1, 0), om)), w)[0])
            elif w2 - 1 < r:
                b = V(w2 - 1)
            else:
                m = K_.mul(c, w)[0]
                b = V(m) if m < r else fuell
            R.append((c, d, a, b))
    return R


def check(K_, F, r):
    n = K_.n
    q = n * n
    v = q - n + F
    R = build(K_, F, r)
    formula = q * (q - 1) + (q - n) * (n + F) - n * r * (n - r) + max(n, F * F + (n - F) * (F - r))
    ok_pts = len({(c, d) for c, d, a, b in R}) == q * q
    ok_pairs = len({(a, b) for c, d, a, b in R}) == v * v
    ok_lines = True
    for side in (2, 3):
        sup = {}
        for rep in R:
            sup.setdefault(rep[side], set()).add((rep[0], rep[1]))
        if len(sup) != v:
            ok_lines = False
        for pts in sup.values():
            hit = {(al, K_.add(c, K_.mul(al, d))) for c, d in pts for al in K_.E}
            if len(hit) != q * q:
                ok_lines = False
    return len(R), formula, ok_pts, ok_lines, ok_pairs


def main():
    quick = "--quick" in sys.argv
    bad = 0
    full = (2, 3, 4, 5) if quick else (2, 3, 4, 5, 7, 8, 9)
    for n in full:
        K_ = Fq(n)
        cases = [(F, r) for F in range(n + 1) for r in range(min(F, n - 1) + 1)]
        for F, r in cases:
            res = check(K_, F, r)
            if not (res[0] == res[1] and all(res[2:])):
                bad += 1
                print("FAIL", n, F, r, res)
        vq = check(K_, n, n // 2)
        print(f"n = {n} (q = {n*n}, om^2 = {K_.e0} + {K_.e1}*om): {len(cases)} Faelle (F, r), Fehler bisher {bad}; "
              f"v = q, r = {n//2}: |R| = {vq[0]}", flush=True)
    if not quick:
        for n in (11, 13):
            K_ = Fq(n)
            res = check(K_, n, n // 2)
            exp = n ** 4 + 2 * n ** 3 - 2 * n * n - n * (n // 2) * ((n + 1) // 2)
            ok = res[0] == res[1] == exp and all(res[2:])
            bad += 0 if ok else 1
            print(f"n = {n} (q = {n*n}): v = q, r = {n//2}: |R| = {res[0]}, Formel = {res[1]}, gueltig = {all(res[2:])}", flush=True)
    print("Fehler gesamt:", bad)
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
