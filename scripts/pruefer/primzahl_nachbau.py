#!/usr/bin/env python3
"""Unabhaengiger Nachbau der Primzahl-Bauart (docs/PHASE8_ARGUMENTE.md, Rahmen, §1.2-§1.4 bis Formel (a)
und Obergrenze), v = q. Reine Standardbibliothek. Benutzt nichts aus scripts/phase8/.

Koerper: eigene Tabellen fuer F_q (Elemente 0..q-1, Basis-p-Ziffern eines Polynoms ueber F_p, 0 Null,
1 Eins; erstes normiertes irreduzibles Polynom in der Zaehlung der Kandidaten), Aufbau wie
scripts/pruefer/baer_v2_nachbau.py. Vergleich (ii) ruft uncovered_pairs aus scripts/phase7_lift.py auf.

Teile (Auftrag P8-PRIM-NACHBAU):
  A  Aussage 1.2 fuer alle ungeraden Primzahlpotenzen 3 <= q <= 101, jedes e
  B  Bauart 1.3 + Formel (a): Primzahlen 13..101 und q = 25, 27, 49, 81; j = 0, j_max; zwei S je j
  C  q = 7, 9, 11: A und Zaehlformel 1.3 (j = 0)
  D  Stichprobe Obergrenze 7/5: q = 19, 31, 43, 200 zufaellige S, Seed 20261129
  E  Negativkontrollen

Aufruf:  python3 scripts/pruefer/primzahl_nachbau.py [--ii-max-q Q]     (Standardlauf ca. 4 min, 1 Kern)
  --ii-max-q Q : Pruefung (ii) (uncovered_pairs, langsam) nur fuer q <= Q; groesser: nur erstes S
                 bei j_max (Standard Q = 101, also alle Listen).
Exit 0 genau dann, wenn alle Pruefungen wie erwartet ausgehen. Bei einer Stelle, an der die Bauart
nach dem Text scheitert, bricht das Skript mit Meldung der Stelle ab (Exit 2).
"""
import argparse
import hashlib
import math
import os
import random
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from phase7_lift import uncovered_pairs  # noqa: E402


class TextFehler(Exception):
    pass


def prime_power(n):
    for p in range(2, n + 1):
        if n % p == 0:
            k, m = 0, n
            while m % p == 0:
                m //= p
                k += 1
            return (p, k) if m == 1 else None
    return None


class Field:
    def __init__(self, q):
        p, k = prime_power(q)
        self.q, self.p = q, p
        if k == 1:
            self.add = [[(a + b) % p for b in range(q)] for a in range(q)]
            self.mul = [[(a * b) % p for b in range(q)] for a in range(q)]
        else:
            vec = lambda a: [(a // p ** i) % p for i in range(k)]
            num = lambda v: sum(c * p ** i for i, c in enumerate(v))

            def pm(a, b, f):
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
            for cand in range(q):
                f = vec(cand)
                mul = [[num(pm(vec(a), vec(b), f)) for b in range(q)] for a in range(q)]
                if all(sorted(mul[a]) == list(range(q)) for a in range(1, q)):
                    break
            else:
                raise ValueError(q)
            self.mul = mul
            self.add = [[num([(x + y) % p for x, y in zip(vec(a), vec(b))]) for b in range(q)]
                        for a in range(q)]
        A, M = self.add, self.mul
        self.neg = [next(b for b in range(q) if A[a][b] == 0) for a in range(q)]
        self.inv = [None] + [next(b for b in range(q) if M[a][b] == 1) for a in range(1, q)]
        self.sq0 = {M[x][x] for x in range(q)}                    # Quadrate samt 0

    def sub(self, a, b):
        return self.add[a][self.neg[b]]


def classes(F):
    """Vertreter von F_q^x / {+-1}: e mit e < -e (Auslegung 3), aufsteigend."""
    return [e for e in range(1, F.q) if e < F.neg[e]]


def geometry(F, n0):
    """Delta, d0, O aus §1.2. Bei n0 in Quadraten wird s = n0 uebersprungen (nur Negativkontrolle)."""
    q = F.q
    Delta = []
    for s in sorted(F.sq0):
        diff = F.sub(s, n0)
        if diff == 0:
            continue
        Delta.append(F.inv[diff])
    d0 = F.neg[F.inv[n0]]
    return Delta, d0, (0, d0)


def A_delta(F, e, n0, Delta, d0):
    pts = set()
    for d in Delta:
        x = F.mul[F.mul[e][n0]][F.sub(d, d0)]
        pts.add((x, d))
        pts.add((F.neg[x], d))
    return pts


def A_zero(F, e):
    e2 = F.mul[e][e]
    return {(p, 0) for p in range(F.q) if F.sub(F.mul[p][p], e2) in F.sq0}


def hits_all_lines(F, pts):
    """Trifft pts jede Gerade c + al*d = u? Rueckgabe: Liste der verfehlten (al, u)."""
    q = F.q
    miss = []
    for al in range(q):
        row = F.mul[al]
        vals = {F.add[c][row[d]] for (c, d) in pts}
        if len(vals) < q:
            miss += [(al, u) for u in range(q) if u not in vals]
    return miss


def check_12(F, n0):
    """Aussage 1.2, Punkte 1-3, fuer alle e. Rueckgabe: Liste von Befunden (leer = bestanden)."""
    q = F.q
    Delta, d0, O = geometry(F, n0)
    bad = []
    if len(Delta) != (q + 1) // 2 or len(set(Delta)) != len(Delta) or 0 in Delta or d0 not in Delta:
        bad.append(f"Delta: |Delta|={len(set(Delta))}, 0 in Delta={0 in Delta}, d0 in Delta={d0 in Delta}")
        return bad
    AD = {}
    for e in range(1, q):
        ad, a0 = A_delta(F, e, n0, Delta, d0), A_zero(F, e)
        if len(a0) != (q + 1) // 2 or len(ad) != q or len(ad | a0) != (3 * q + 1) // 2:
            bad.append(f"P1 e={e}: |A0|={len(a0)} |AD|={len(ad)} |A|={len(ad | a0)}")
        m = hits_all_lines(F, ad | a0)
        if m:
            bad.append(f"P2 e={e}: {len(m)} Geraden verfehlt, z. B. {m[0]}")
        if O not in ad:
            bad.append(f"P3 e={e}: O fehlt")
        AD[e] = ad
    if AD[1] != AD[F.neg[1]]:
        bad.append("A(e) != A(-e)")
    cl = classes(F)
    for i, e1 in enumerate(cl):
        for e2 in cl[i + 1:]:
            if AD[e1] & AD[e2] != {O}:
                bad.append(f"P3 e1={e1} e2={e2}: Schnitt {sorted(AD[e1] & AD[e2])[:3]}")
    return bad


def smallest_nonsquare(F):
    return next(x for x in range(1, F.q) if x not in F.sq0)


def adel(F, S):
    """adel(p) = |{e in S : p^2 - e^2 nicht in Quadraten samt 0}| fuer alle p."""
    return [sum(1 for e in S if F.sub(F.mul[p][p], F.mul[e][e]) not in F.sq0) for p in range(F.q)]


def count_formula(F, j, S):
    q = F.q
    xb = (q + 1) // 2 + j
    ad = adel(F, S)
    return q * (q + xb) - sum(min(a, 2 + 2 * j) for a in ad) + (len(S) - 1), ad


def formula_a(q, j):
    base = q * q + q * (q - 1) // 2 - q * (1 + j) + (q - 5) // 2 - j
    return base + (2 + 2 * j if q % 4 == 1 else 0)


def j_max(q):
    return (q - 15) // 12 if q % 4 == 3 else (q - 13) // 12


# ---------------------------------------------------------------- Kantenfaerbung (König, selbst)

def edge_colour(edges, h):
    """Echte Kantenfaerbung eines bipartiten Graphen mit Maximalgrad <= h, Farben 0..h-1.
    edges: Liste (u, w), u links, w rechts (beliebige hashbare Namen). Alternierende Pfade."""
    at = {}                                                       # (knoten, farbe) -> nachbar
    col = {}

    def free(x):
        for c in range(h):
            if (x, c) not in at:
                return c
        raise TextFehler(f"Kantenfaerbung: Knoten {x} hat Grad > {h}")
    for (u, w) in edges:
        U, W = ("L", u), ("R", w)
        a, b = free(U), free(W)
        if (W, a) in at:                                          # a an W belegt: a/b-Pfad ab W tauschen
            path, x, c = [], W, a
            while (x, c) in at:
                y = at[(x, c)]
                path.append((x, y, c))
                x, c = y, (b if c == a else a)
            for (x, y, c) in path:
                del at[(x, c)]
                del at[(y, c)]
            for (x, y, c) in path:
                c2 = b if c == a else a
                at[(x, c2)] = y
                at[(y, c2)] = x
        at[(U, a)] = W
        at[(W, a)] = U
    for (x, c), y in at.items():
        if x[0] == "L":
            col[(x[1], y[1])] = c
    return col


# ---------------------------------------------------------------- Bauart 1.3 (v = q)

def build(F, n0, j, S):
    """Liste R nach §1.3 mit Klassen aus §1.2, v = q. Auslegungen 1-9 im Bericht."""
    q = F.q
    v = q
    xb = (q + 1) // 2 + j
    xa = q - 1 - xb
    ha, hb = v - xa, v - xb
    n = len(S)
    if not (xb <= min(v - 1, q - 1) and hb >= 1):
        raise TextFehler(f"§1.3 Voraussetzung x_b <= min(v-1, q-1) verletzt (q={q}, j={j})")
    if not (1 <= n <= min(q - ha, ha, (q - 1) // 2)):
        raise TextFehler(f"§1.3 Packungsbedingung verletzt: n={n}, q-h_a={q - ha}, h_a={ha}")
    Delta, d0, O = geometry(F, n0)
    others = [d for d in range(1, q) if d not in Delta]           # Geraden ausserhalb Delta u {0}
    if len(others) != xa + j:
        raise TextFehler(f"§1.3: {len(others)} Geraden ausserhalb Delta u {{0}}, erwartet x_a + j = {xa + j}")
    Jb, pure_a_lines = others[:j], others[j:]                    # Auslegung 4
    pure_a_sym = list(range(xa))                                  # Auslegung 1: V \ H_a = 0..x_a-1
    Ha = list(range(xa, v))
    pure_b_sym = list(range(xb))                                  # Auslegung 1: V \ H_b = 0..x_b-1
    Hb = list(range(xb, v))
    a_of = {e: Ha[i] for i, e in enumerate(S)}                    # Auslegung 2: e -> a_e injektiv
    Srest = [a for a in Ha if a not in a_of.values()]             # H_a \ S
    R = []
    # 1. reine a-Geraden
    for d, ad in zip(pure_a_lines, pure_a_sym):
        R += [(c, d, ad, c) for c in range(q)]                    # pi = Identitaet (v = q)
    # 2. reine b-Geraden
    b_lines = sorted(Delta, key=lambda d: (d != d0, d)) + Jb
    for d, bd in zip(b_lines, pure_b_sym):
        placed = {}
        if d == d0:
            R += [(0, d0, a_of[e], bd) for e in S]
            placed[0] = True
            free_pts = [c for c in range(q) if c != 0]
            todo = list(Srest)
        elif d in Delta:
            for e in S:
                x = F.mul[F.mul[e][n0]][F.sub(d, d0)]
                for c in (x, F.neg[x]):
                    if c in placed:
                        raise TextFehler(f"§1.3 Schritt 2: Klassenpunkt ({c},{d}) doppelt")
                    R.append((c, d, a_of[e], bd))
                    placed[c] = True
            free_pts = [c for c in range(q) if c not in placed]
            todo = list(Srest)
        else:
            free_pts = list(range(q))
            todo = list(Ha)
        if len(todo) > len(free_pts):
            raise TextFehler(f"§1.3 Schritt 2: {len(todo)} schwere Symbole, nur {len(free_pts)} freie Punkte (d={d})")
        for i, c in enumerate(free_pts):                          # Auslegung 5: Rest zyklisch aus H_a
            a = todo[i] if i < len(todo) else Ha[(i - len(todo)) % len(Ha)]
            R.append((c, d, a, bd))
    # 3. schwere Gerade d = 0
    ad_list = adel(F, S)
    edges = []
    for p in range(q):
        req = list(Srest) + [a_of[e] for e in S if F.sub(F.mul[p][p], F.mul[e][e]) in F.sq0]
        if len(req) != ha - ad_list[p]:
            raise TextFehler(f"§1.3: |A_req({p})| = {len(req)} != h_a - adel = {ha - ad_list[p]}")
        star = list(req)
        if len(star) < hb:                                        # Auslegung 6: kleinste fehlende Symbole
            star += [a for a in Ha if a not in req][:hb - len(star)]
        edges += [(a, p) for a in star]
    M0 = len(edges)
    if M0 != sum(max(ha - a, hb) for a in ad_list):
        raise TextFehler("§1.3: |E| != M_0 (erste Form)")
    if M0 != q * ha - sum(min(a, 2 + 2 * j) for a in ad_list):
        raise TextFehler("§1.3: M_0, erste und zweite Form verschieden")
    deg = {}
    for (a, p) in edges:
        deg[("a", a)] = deg.get(("a", a), 0) + 1
        deg[("p", p)] = deg.get(("p", p), 0) + 1
    low = [x for x, g in deg.items() if g < hb]
    if low or len([x for x in deg if x[0] == "a"]) != ha:
        raise TextFehler(f"§1.3 Argument: Minimalgrad < h_b oder Symbol ohne Kante: {low[:3]}")
    # Knotenaufspaltung (Auslegung 7: Kanten in Listenreihenfolge, Bloecke zu h_b)
    seen = {}
    split = []
    for (a, p) in edges:
        ka = seen.get(("a", a), 0)
        kp = seen.get(("p", p), 0)
        seen[("a", a)], seen[("p", p)] = ka + 1, kp + 1
        split.append(((a, ka // hb), (p, kp // hb)))
    colour = edge_colour(split, hb)
    for (a, p), (sa, sp) in zip(edges, split):
        R.append((p, 0, a, Hb[colour[(sa, sp)]]))
    # Faerbung pruefen: echt, h_b Farben, jeder Hauptknoten sieht alle Farben
    inc = {}
    for (sa, sp) in split:
        c = colour[(sa, sp)]
        for x in (("L", sa), ("R", sp)):
            inc.setdefault(x, []).append(c)
    for x, cs in inc.items():
        if len(set(cs)) != len(cs) or max(cs) >= hb:
            raise TextFehler(f"Kantenfaerbung nicht echt an {x}")
        if x[1][1] == 0 and len(cs) != hb:
            raise TextFehler(f"Hauptknoten {x} hat Grad {len(cs)} != h_b")
    return R, dict(xa=xa, xb=xb, ha=ha, hb=hb, n=n, M0=M0, adel=ad_list)


def own_check(F, R):
    """(i) Die drei Bedingungen aus dem Rahmen, eigener Zaehler. Rueckgabe: Zahl der Verstoesse."""
    q = F.q
    bad = q * q - len({(c, d) for (c, d, a, b) in R})
    As, Bs = {}, {}
    for (c, d, a, b) in R:
        As.setdefault(a, set()).add((c, d))
        Bs.setdefault(b, set()).add((c, d))
    for s in range(q):
        for X in (As.get(s, set()), Bs.get(s, set())):
            bad += len(hits_all_lines(F, X))
    bad += q * q - len({(a, b) for (c, d, a, b) in R})
    return bad


def m_rows(F, R):
    return [[F.add[c][F.mul[al][d]] for al in range(F.q)] + [a, b] for (c, d, a, b) in R]


def list_sha(R):
    return hashlib.sha256("".join(f"{c} {d} {a} {b}\n" for (c, d, a, b) in R).encode()).hexdigest()


# ---------------------------------------------------------------- Hauptprogramm

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ii-max-q", type=int, default=101)
    args = ap.parse_args()
    t0 = time.time()
    fails = 0
    fields = {}

    def fld(q):
        if q not in fields:
            fields[q] = Field(q)
        return fields[q]

    odd_pp = [q for q in range(3, 102, 2) if prime_power(q)]
    print("== A: Aussage 1.2 (n0 = kleinstes Nichtquadrat)")
    for q in odd_pp:
        F = fld(q)
        bad = check_12(F, smallest_nonsquare(F))
        print(f"A q={q:3d} n0={smallest_nonsquare(F):3d} {'ok' if not bad else 'FEHLER ' + bad[0]}")
        if bad:
            raise TextFehler(f"Aussage 1.2 scheitert bei q={q}: {bad[0]}")

    print("== B/C: Bauart 1.3")
    print("q | n0 | j | S | n | |R| | Formel(a) | Zaehlformel | (i) | (ii) | sha256")
    Bq = [q for q in range(13, 102) if prime_power(q) and prime_power(q)[1] == 1] + [25, 27, 49, 81]
    Bq = sorted(set(q for q in Bq if j_max(q) >= 0))
    shas = {}
    for q in [7, 9, 11] + Bq:
        F = fld(q)
        n0 = smallest_nonsquare(F)
        cl = classes(F)
        js = [0] if q in (7, 9, 11) else sorted({0, j_max(q)})
        for j in js:
            n = (q - 3) // 2 - j
            for tag, S in (("erste", cl[:n]), ("letzte", cl[-n:])):
                if q in (7, 9, 11) and tag == "letzte":
                    continue
                R, info = build(F, n0, j, S)
                cf, _ = count_formula(F, j, S)
                fa = formula_a(q, j) if q not in (7, 9, 11) else None
                ok_i = own_check(F, R)
                do_ii = q <= args.ii_max_q or (j == js[-1] and tag == "erste")
                ii = uncovered_pairs(m_rows(F, R), q) if do_ii else None
                good = len(R) == cf and ok_i == 0 and (ii in (None, 0)) and (fa is None or fa == len(R))
                fails += not good
                sha = ""
                if q in (19, 43, 101) and j == js[-1] and tag == "erste":
                    sha = list_sha(R)
                    shas[q] = sha
                print(f"{q} | {n0} | {j} | {tag} | {n} | {len(R)} | {fa if fa is not None else '-'} | {cf} | "
                      f"{ok_i} | {ii if ii is not None else 'n.g.'} | {sha[:16]} {'ok' if good else 'FEHLER'}")

    print("== D: Stichprobe Obergrenze, Seed 20261129, 200 S je q")
    rng = random.Random(20261129)
    for q in (19, 31, 43):
        F = fld(q)
        n0 = smallest_nonsquare(F)
        cl = classes(F)
        j = (q - 11) // 10
        n = (q - 3) // 2 - j
        vals = []
        for _ in range(200):
            S = sorted(rng.sample(cl, n))
            vals.append((count_formula(F, j, S)[0], S))
        vals.sort()
        mn, Smin = vals[0]
        mean = sum(x for x, _ in vals) / len(vals)
        bound = 1.4 * q * q + q ** 1.5 / (4 * math.sqrt(2)) + 2 * q
        R, _ = build(F, n0, j, Smin)
        ok_i = own_check(F, R)
        ii = uncovered_pairs(m_rows(F, R), q)
        good = len(R) == mn and ok_i == 0 and ii == 0 and mn <= bound
        fails += not good
        print(f"D q={q} j={j} n={n} min={mn} mittel={mean:.1f} max={vals[-1][0]} Schranke={bound:.1f} "
              f"(i)={ok_i} (ii)={ii} {'ok' if good else 'FEHLER'}")

    print("== E: Negativkontrollen")
    F = fld(19)
    n0 = smallest_nonsquare(F)
    cl = classes(F)
    R, _ = build(F, n0, 0, cl[:8])
    Rm = R[1:]
    ok_i, ii = own_check(F, Rm), uncovered_pairs(m_rows(F, Rm), 19)
    good = ok_i > 0 and ii > 0
    fails += not good
    print(f"E1 q=19 j=0, erster Vertreter {R[0]} entfernt: (i)={ok_i} (ii)={ii} {'schlaegt an' if good else 'FEHLER: schlaegt nicht an'}")
    for q in (13, 19):
        F = fld(q)
        sq = next(x for x in range(1, q) if x in F.sq0)
        bad = check_12(F, sq)
        try:
            build(F, sq, 0, classes(F)[:(q - 3) // 2])
            bmsg = "Bauart laeuft durch"
        except (TextFehler, KeyError, TypeError, IndexError) as ex:
            bmsg = f"Bauart bricht ab: {type(ex).__name__}: {ex}"
        good = bool(bad)
        fails += not good
        print(f"E2 q={q} n0={sq} (Quadrat): 1.2 {'schlaegt an: ' + bad[0] if bad else 'FEHLER: besteht'}; {bmsg}")

    print(f"SHA-256 (j_max, erstes S): " + ", ".join(f"q={q}: {s}" for q, s in sorted(shas.items())))
    print(f"Laufzeit {time.time() - t0:.0f} s, Fehler {fails}")
    sys.exit(0 if fails == 0 else 1)


if __name__ == "__main__":
    try:
        main()
    except TextFehler as ex:
        print(f"ABBRUCH an Textstelle: {ex}")
        sys.exit(2)
