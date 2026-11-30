#!/usr/bin/env python3
"""Zahlen zu docs/RICHTUNGSMENGEN.md. Nur Zaehlung, keine Suche, kein Array.

Teil 1 (Summenlemma): fuer F_q die Menge der Summen von h verschiedenen
Elementen, 1 <= h <= q - 1. Braucht nur die Addition von F_q.
Teil 2 (Tiefe 3): fuer Primzahlen p die Zahl der Paare (e_1, e_2) von
h-Teilmengen von F_p.

Aufruf: python3 scripts/pruefer/richtungsmengen.py   (Exit 0 = alle Kontrollen bestanden)
"""
import sys

FIELDS = [(2, 2), (2, 3), (2, 4), (2, 5), (3, 1), (3, 2), (3, 3), (5, 1), (5, 2),
          (7, 1), (11, 1), (13, 1), (17, 1), (19, 1), (23, 1)]


def add_table(p, m):
    q = p ** m
    dig = lambda x: [(x // p ** i) % p for i in range(m)]
    und = lambda d: sum(d[i] * p ** i for i in range(m))
    return q, [[und([(a + b) % p for a, b in zip(dig(x), dig(y))]) for y in range(q)]
               for x in range(q)]


def missing_sums(p, m):
    """Liste (h, Zahl fehlender Summen) fuer 1 <= h <= q - 1."""
    q, add = add_table(p, m)
    reach = [set() for _ in range(q + 1)]
    reach[0].add(0)
    for s in range(q):
        for h in range(min(s, q - 1), -1, -1):
            for x in list(reach[h]):
                reach[h + 1].add(add[x][s])
    return q, [(h, q - len(reach[h])) for h in range(1, q) if len(reach[h]) < q]


def pair_counts(p):
    """Zahl der Paare (e_1, e_2) ueber die h-Teilmengen von F_p, h = 1..p-1."""
    reach = [set() for _ in range(p + 1)]
    reach[0].add((0, 0))
    for s in range(p):
        for h in range(min(s, p - 1), -1, -1):
            for (e1, e2) in list(reach[h]):
                reach[h + 1].add(((e1 + s) % p, (e2 + s * e1) % p))
    return [len(reach[h]) for h in range(1, p)]


def main():
    ok = True
    print("Teil 1: fehlende Summen (h, Anzahl) je q")
    for p, m in FIELDS:
        q, bad = missing_sums(p, m)
        want = [] if p != 2 else sorted({(2, 1), (q - 2, 1)})
        print(f"  q={q}: {bad}")
        ok &= bad == want
    print("Teil 2: Paare (e_1, e_2) je h")
    want2 = {5: [5, 10, 10, 5], 7: [7, 21, 28, 28, 21, 7],
             11: [11, 55, 110, 110, 121, 121, 110, 110, 55, 11],
             13: [13, 78] + [169] * 8 + [78, 13]}
    for p in (5, 7, 11, 13):
        c = pair_counts(p)
        print(f"  p={p}: {c} von {p * p}")
        ok &= c == want2[p]
    # Negativkontrolle: fuer q = 4 darf h = 2 nicht alle Summen liefern
    ok &= missing_sums(2, 2)[1] == [(2, 1)]
    print("Kontrollen:", "bestanden" if ok else "NICHT bestanden")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
