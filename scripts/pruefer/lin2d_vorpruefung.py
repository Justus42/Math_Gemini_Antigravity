#!/usr/bin/env python3
"""LIN-2D-VORPRUEFUNG: Zellen k = q + 2, q = 9, 16, 25, t = 3..6, alle v <= q, gegen alle Vergleichswerte a)-e).

Fuehrt scripts/pruefer/p8rest_vorpruefung.py unveraendert aus (gleiche Vergleichswerte, gleiche
eigene Listen aus data/INDEX.csv, gleiches Kostenmodell) und aendert nur die Ausgabeauswahl:
statt "nur Zellen unter der Tabelle" alle Zellen mit q in {9, 16, 25}; Spalte unter_tabelle gerechnet.

Aufruf (Repo-Wurzel):
  python3 scripts/pruefer/lin2d_vorpruefung.py PFAD/ca-tools > docs/p8rest/lin2d_zellen_COMMIT.csv
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "p8rest_vorpruefung.py")).read()
REPL = [
    ('    if vals["a"] is None or N >= vals["a"][0]:\n        continue  # nur Zellen unter der Tabelle\n',
     '    if c["q"] not in (9, 16, 25):\n        continue\n'),
    ('route(N, t, v, k, size), "ja", "ja" if N < best[0] and not dom else "nein"])',
     'route(N, t, v, k, size), "ja" if vals["a"] and N < vals["a"][0] else "nein",\n'
     '                  "ja" if N < best[0] and not dom else "nein"])'),
]
for old, new in REPL:
    assert src.count(old) == 1, old
    src = src.replace(old, new)
sys.argv[0] = os.path.join(HERE, "p8rest_vorpruefung.py")
exec(compile(src, sys.argv[0], "exec"), {"__name__": "__main__", "__file__": sys.argv[0]})
