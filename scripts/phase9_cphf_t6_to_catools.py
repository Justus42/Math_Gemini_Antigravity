#!/usr/bin/env python3
"""Wandelt eine CPHF(2; k, q, 6) aus data/phase9_cphf_t6/*.json in das Familienformat von
chrispbsmolen/ca-tools (submissions/README.md, "Certificates: covering perfect hash families";
tools/cphf/cphfcheck.c): n Zeilen mit je k ganzen Zahlen, jede ein Vektor aus GF(q)^6 in Basis q,
hoechste Stelle zuerst (Stelle j = Koordinate j). Nur q prim. Nur Standardbibliothek.

Affine Form (Sherwood, Martirosyan, Colbourn 2006): Jeder Vektor bekommt die erste Koordinate 1,
damit die Familie N = n(q^t - q) + q Zeilen ergibt. Je Zeile r wird eine Linearform h_r gesucht,
die auf keinem Vektor der Zeile verschwindet (ein "vermiedene Hyperebene"); dann
  u = A_r v,  A_r invertierbar mit erster Zeile h_r,  und  u <- u / u[0].
Ein fester invertierbarer Basiswechsel je Zeile und Skalierung einzelner Vektoren mit Skalaren != 0
aendern die lineare Unabhaengigkeit von 6 Vektoren derselben Zeile nicht; die CPHF-Eigenschaft
bleibt also erhalten. Das Ergebnis wird trotzdem nachgeprueft (eigene Rangpruefung hier,
--selfcheck, und cphfcheck aus ca-tools).

  python3 scripts/phase9_cphf_t6_to_catools.py IN.json OUT.txt [--selfcheck] [--rebuild-check]

--rebuild-check baut beide Zeilen aus den Parametern in "meta" (g1, g2, alpha, beta, m2) mit
build_parametric_rows aus scripts/phase9_cphf_t6_check.py neu, streicht die Spalten aus del_mask
und vergleicht mit R1/R2 der Datei (Regel 2e: Neuerzeugung aus der Beschreibung).
"""
import itertools
import json
import os
import sys

T = 6


def inv(a, q):
    return pow(a, q - 2, q)


def find_h(row, q):
    """Kleinste Linearform h (lexikographisch nach Gewicht, dann Werten) mit h.v != 0 fuer alle v."""
    for w in range(1, T + 1):
        for supp in itertools.combinations(range(T), w):
            for vals in itertools.product(range(1, q), repeat=w):
                if vals[0] != 1:      # bis auf Skalar normiert
                    continue
                h = [0] * T
                for i, x in zip(supp, vals):
                    h[i] = x
                if all(sum(a * b for a, b in zip(h, v)) % q for v in row):
                    return h
    return None


def transform(row, h, q):
    j = next(i for i in range(T) if h[i])          # Pivot: h[j] != 0
    others = [i for i in range(T) if i != j]       # A = (h; e_i fuer i != j), invertierbar
    out = []
    for v in row:
        u = [sum(a * b for a, b in zip(h, v)) % q] + [v[i] % q for i in others]
        s = inv(u[0], q)
        out.append([(x * s) % q for x in u])
    return out


def rank(vs, q):
    m = [list(v) for v in vs]
    r = 0
    for c in range(T):
        p = next((i for i in range(r, len(m)) if m[i][c]), None)
        if p is None:
            continue
        m[r], m[p] = m[p], m[r]
        iv = inv(m[r][c], q)
        m[r] = [(x * iv) % q for x in m[r]]
        for i in range(len(m)):
            if i != r and m[i][c]:
                f = m[i][c]
                m[i] = [(x - f * y) % q for x, y in zip(m[i], m[r])]
        r += 1
    return r


def selfcheck(rows, k, q):
    unc = 0
    for cols in itertools.combinations(range(k), T):
        if not any(rank([row[c] for c in cols], q) == T for row in rows):
            unc += 1
    return unc


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    src, dst = sys.argv[1], sys.argv[2]
    d = json.load(open(src))
    q, k = d["q"], d["k"]
    if any(q % p == 0 for p in range(2, int(q ** 0.5) + 1)):
        sys.exit("nur q prim")
    rows_in = [d["R1"], d["R2"]]
    rows, hs = [], []
    for row in rows_in:
        assert len(row) == k and all(len(v) == T for v in row)
        h = find_h(row, q)
        if h is None:
            sys.exit("keine vermiedene Hyperebene: affine Form nicht moeglich")
        hs.append(h)
        rows.append(transform(row, h, q))
    assert all(v[0] == 1 for row in rows for v in row)
    with open(dst, "w") as fh:
        fh.write(f"# CPHF(2; {k}, {q}, 6) from {src.split('/')[-1]}; per row r: u = A_r v, A_r with first row h_r, "
                 f"then u / u[0]; h = {hs}; vectors (1, a1, ..., a5), base {q}, most significant digit first\n")
        for row in rows:
            fh.write(" ".join(str(sum(x * q ** (T - 1 - i) for i, x in enumerate(v))) for v in row) + "\n")
    print(f"{dst}: q={q} k={k} n=2 h={hs} N_affine={2 * (q ** T - q) + q}")
    if "--rebuild-check" in sys.argv:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import phase9_cphf_t6_check as C
        m = d["meta"]
        ff = C.FiniteField(q)
        b1, b2 = C.build_parametric_rows(ff, g1=tuple(m["g1"]), g2=tuple(m["g2"]), alpha=tuple(m["alpha"]),
                                         beta=tuple(m["beta"]), m2=m["m2"])
        keep = [i for i in range(2 * q + 2) if not (m["del_mask"] >> i) & 1]
        same = [list(b1[i]) for i in keep] == d["R1"] and [list(b2[i]) for i in keep] == d["R2"]
        print(f"rebuild-check: geloeschte Spalten {[i for i in range(2 * q + 2) if i not in keep]}, "
              f"Neuaufbau gleich Datei: {same}")
        if not same:
            sys.exit(1)
    if "--selfcheck" in sys.argv:
        print(f"selfcheck (alle C({k},6) Mengen, Rang): unc={selfcheck(rows, k, q)}")


if __name__ == "__main__":
    main()
