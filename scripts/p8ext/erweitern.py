#!/usr/bin/env python3
"""Vorversuch Spaltenerweiterung: CA(N; t, k, v) -> CA(N + E; t, k + 1, v).

1. Neue Spalte z (ein Symbol je Basiszeile) per Simulated Annealing: minimiert die Zahl
   fehlender t-Tupel, die die neue Spalte enthalten (Tupel ohne sie deckt die Basis schon).
2. Fehlende Tupel gierig zu Zusatzzeilen packen (Dichteverfahren, Spalte für Spalte).
Ausgabe: Datei mit N + E Zeilen und k + 1 Spalten; Prüfung extern (ca_verify, verify_independent).

Aufruf: python3 erweitern.py BASIS T V ZUEGE SEED AUS
"""
import itertools
import math
import random
import sys
import time

path, t, v, moves, seed, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
rnd = random.Random(seed)
A = [list(map(int, l.split())) for l in open(path) if l.strip()]
N, k = len(A), len(A[0])
S = list(itertools.combinations(range(k), t - 1))          # Spaltenmengen ohne die neue Spalte
VT = v ** (t - 1)
# Index des (t-1)-Musters je Zeile und Spaltenmenge
pat = [[0] * len(S) for _ in range(N)]
for r, row in enumerate(A):
    for j, cols in enumerate(S):
        x = 0
        for c in cols:
            x = x * v + row[c]
        pat[r][j] = x
cnt = [[0] * (v * VT) for _ in S]                          # cnt[j][z * VT + muster]
z = [rnd.randrange(v) for _ in range(N)]
for r in range(N):
    for j in range(len(S)):
        cnt[j][z[r] * VT + pat[r][j]] += 1
miss = sum(c.count(0) for c in cnt)
t0 = time.time()
best, bestz = miss, z[:]
T0 = 2.0
for it in range(moves):
    T = T0 * (1 - it / moves) + 1e-3
    r = rnd.randrange(N)
    u, w = z[r], rnd.randrange(v - 1)
    if w >= u:
        w += 1
    d = 0
    pr = pat[r]
    for j in range(len(S)):
        cj = cnt[j]
        if cj[u * VT + pr[j]] == 1:
            d += 1
        if cj[w * VT + pr[j]] == 0:
            d -= 1
    if d <= 0 or rnd.random() < math.exp(-d / T):
        for j in range(len(S)):
            cnt[j][u * VT + pr[j]] -= 1
            cnt[j][w * VT + pr[j]] += 1
        z[r] = w
        miss += d
        if miss < best:
            best, bestz = miss, z[:]
print(f"SA: N={N} k={k} t={t} v={v} Zuege={moves} fehlend_start->best={best} zeit={time.time()-t0:.1f}s", flush=True)
# Zustand auf beste Spalte zurücksetzen
z = bestz
cnt = [[0] * (v * VT) for _ in S]
for r in range(N):
    for j in range(len(S)):
        cnt[j][z[r] * VT + pat[r][j]] += 1
missing = []
for j, cols in enumerate(S):
    for idx, c in enumerate(cnt[j]):
        if c == 0:
            w, x = divmod(idx, VT)
            vals = []
            for _ in cols:
                vals.append(x % v)
                x //= v
            missing.append((w, cols, vals[::-1]))
# Dichte-Packen: je Zusatzzeile erst Symbol w der neuen Spalte (meiste offenen Tupel),
# dann die Basisspalten in Zufallsreihenfolge; Wert je Spalte = meiste Tupel, die damit vollständig
# gesetzt und offen sind. Tupel ohne Treffer bleiben offen; Abbruch, wenn alle gedeckt.
open_t = {}
for w, cols, vals in missing:
    open_t.setdefault(w, set()).add((cols, tuple(vals)))
bycol = {c: [cols for cols in S if c in cols] for c in range(k)}
rows = []
while any(open_t.values()):
    w = max(open_t, key=lambda x: len(open_t[x]))
    O = open_t[w]
    row = [None] * k
    cols0, vals0 = rnd.choice(tuple(O))  # Saat: ein offenes Tupel
    for c, x in zip(cols0, vals0):
        row[c] = x
    order = [c for c in range(k) if row[c] is None]
    rnd.shuffle(order)
    for c in order:
        score = [0] * v
        for cols in bycol[c]:
            others = [cc for cc in cols if cc != c]
            if any(row[cc] is None for cc in others):
                continue
            for x in range(v):
                key = tuple(x if cc == c else row[cc] for cc in cols)
                if (cols, key) in O:
                    score[x] += 1
        row[c] = max(range(v), key=lambda x: (score[x], -x))
    covered = {(cols, tuple(row[c] for c in cols)) for cols in S} & O
    if not covered:  # Sicherheitsnetz: ein offenes Tupel direkt setzen
        cols, vals = next(iter(O))
        for c, x in zip(cols, vals):
            row[c] = x
        covered = {(cols, tuple(row[c] for c in cols)) for cols in S} & O
    O -= covered
    rows.append(row + [w])
E = len(rows)
with open(out, "w") as f:
    for r in range(N):
        f.write(" ".join(map(str, A[r] + [z[r]])) + "\n")
    for row in rows:
        f.write(" ".join(map(str, row)) + "\n")
print(f"Ergebnis: fehlende Tupel {len(missing)}, Zusatzzeilen E={E}, N_neu={N+E}, k_neu={k+1}", flush=True)
