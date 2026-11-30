#!/usr/bin/env python3
"""Landkarte (Auftrag A, 30.11.2026): Tabellenstand gegen Fusion, eigenes Modell und Bai2026d.

Aufruf: python3 scripts/pruefer/landkarte.py PFAD/ca-tools/table/ CA_TOOLS_COMMIT
Schreibt docs/landkarte/zellen.csv; Auswertungen A1-A4 auf stdout (eingefuegt in docs/LANDKARTE.md).
Liest ca-tools nur. Baut kein Array.

Belegarten (Spalte *_beleg bzw. Text):
  T  = Tabellenwert ca-tools am genannten Commit, gelesen (ca_frame.csv, Treppenregel min ueber k' >= k)
  F  = gerechnet aus Formel (Fusion q'^t - 2(q'-q))
  Z  = Listenlaenge |R| bzw. m in data/ gezaehlt (Zeilen ohne Kommentar/Leerzeile), mal Potenz gerechnet
  B  = Bai2026d Tab. 3, Werte von Fable abgelesen (docs/BAI2026D_TAB3_ABGLEICH.md), von uns nur eingesetzt
"""
import csv, glob, gzip, os, re, sys, collections

T = sys.argv[1]
COMMIT = sys.argv[2]
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
QS = [4, 5, 7, 8, 9, 11, 13, 16, 17, 19, 23, 25]
TS = [3, 4, 5, 6]

# ---------- 1. Tabelle ----------
frame = collections.defaultdict(dict)  # (t,v) -> k -> row
for r in csv.DictReader(open(T + 'ca_frame.csv')):
    t, v, k, N = int(r['t']), int(r['v']), int(r['k']), int(r['N'])
    d = frame[(t, v)]
    if k not in d or N < int(d[k]['N']):
        d[k] = r
full = collections.defaultdict(dict)  # wie tabelle.py: frame + table + derived
def put(t, v, k, N):
    d = full[(t, v)]
    if k not in d or N < d[k]:
        d[k] = N
for (t, v), d in frame.items():
    for k, r in d.items():
        put(t, v, k, int(r['N']))
own = set()  # (t,v,k,N) mit Gutschrift Jeserigk in ca_table
foreign = collections.defaultdict(dict)  # ca_table ohne eigene Zeilen (ohne derived): Vergleich "fremde Tabelle"
for r in csv.DictReader(gzip.open(T + 'ca_table.csv.gz', 'rt')):
    if r['tier'] in ('DISPUTED', 'FAILED_PENDING_RECHECK'):
        continue
    t, v, k, N = int(r['t']), int(r['v']), int(r['k']), int(r['N'])
    put(t, v, k, N)
    blob = (r['notes'] + ' ' + r['source_detail']).lower()
    if 'jeserigk' in blob or 'justus42' in blob:
        own.add((t, v, k, N))
    else:
        d = foreign[(t, v)]
        if k not in d or N < d[k]: d[k] = N
for r in csv.DictReader(open(T + 'derived.csv')):
    put(int(r['t']), int(r['v']), int(r['k']), int(r['N']))

def stair(d, k):
    c = [(int(r['N']) if isinstance(r, dict) else r, kk) for kk, r in d.items() if kk >= k]
    return min(c) if c else None

# ---------- 2a. Fusion ----------
def is_pp(n):
    if n < 2: return False
    p = next(d for d in range(2, n + 1) if n % d == 0)
    while n % p == 0: n //= p
    return n == 1
def fusion(t, k, q):
    qq = max(k - 1, q)
    while not is_pp(qq): qq += 1
    return qq, qq**t - 2 * (qq - q)

# ---------- 2b. Modell ----------
def count(f):
    return sum(1 for l in open(f) if l.strip() and not l.lstrip().startswith('#'))
R = {}  # q -> (|R|, Datei)
for f in sorted(glob.glob(os.path.join(REPO, 'data/phase8*/R_q*.txt'))):
    m = re.match(r'R_q(\d+)(?:_v(\d+))?', os.path.basename(f))
    q = int(m.group(1)); v = int(m.group(2) or q)
    if v != q: continue
    n = count(f)
    if q not in R or n < R[q][0]: R[q] = (n, os.path.relpath(f, REPO))
R7 = {}  # Ersatz fuer q ohne phase8*-Liste
for f in sorted(glob.glob(os.path.join(REPO, 'data/phase7/R_q*.txt'))):
    m = re.match(r'R_q(\d+)_m', os.path.basename(f))
    if not m: continue
    q = int(m.group(1)); n = count(f)
    if q not in R7 or n < R7[q][0]: R7[q] = (n, os.path.relpath(f, REPO))
M3 = {}  # q -> (m, Datei, nur_t) ; tspec-Listen gelten nur fuer ihr t
for f in sorted(glob.glob(os.path.join(REPO, 'data/phase9_m3/R3_q*.txt'))):
    b = os.path.basename(f)
    q = int(re.match(r'R3_q(\d+)_', b).group(1))
    ts = re.search(r'_t(\d+)_tspec', b)
    n = count(f)
    if q not in M3 or n < M3[q][0]: M3[q] = (n, os.path.relpath(f, REPO), int(ts.group(1)) if ts else None)

def model(t, k, q):
    """(N, Herkunft, Beleg) oder None. Gueltig nur fuer t <= q (Bush-Basis)."""
    if t > q: return None
    if k == q + 2:
        src = R.get(q) or R7.get(q)
        if not src: return None
        tag = 'Z' if q in R else 'Z(phase7-Ersatz)'
        return src[0] * q**(t - 2), f'|R|={src[0]} ({src[1]})', tag
    if k == q + 3 and q in M3:
        m, f, only = M3[q]
        if only is not None and only != t: return None
        return m * q**(t - 3), f'm={m} ({f})', 'Z'
    return None

# ---------- 2c. Bai2026d ----------
ELL = {7: 13, 8: 14, 9: 16, 11: 18, 13: 21, 16: 25, 17: 26, 19: 28, 23: 33, 25: 36, 27: 38}
G2 = {7: 16, 11: 24, 13: 26, 17: 32, 19: 36, 23: 42}
BAI = []
for t in (4, 5, 6):
    for q, k in ELL.items():
        if t == 4 and q not in (16, 17, 23, 25): continue
        BAI.append((t, k, q, 2 * q**t - q**(t - 1), f'ell q={q}'))
    for q, k in G2.items():
        if t == 4 and q not in (19, 23): continue
        BAI.append((t, k, q, 2 * q**t - q**(t - 2), f'g2 q={q}'))
for (t, k, q, N) in [(5, 17, 9, 166617), (5, 37, 24, 27930000), (6, 17, 9, 1499553), (6, 37, 25, 717390625)]:
    BAI.append((t, k, q, N, f'buendel ({t},{k},{q})'))
def bai(t, k, v):
    best = None
    for (tb, kb, q, N, lab) in BAI:
        if tb != t or kb < k or q < v: continue
        Nf = N - 2 * (q - v)
        if best is None or Nf < best[0]: best = (Nf, lab)
    return best

# ---------- Zellen ----------
cells = []
for q in QS:
    for t in TS:
        for k in range(q + 2, 2 * q + 3):
            st = stair(frame[(t, q)], k)
            r = frame[(t, q)][st[1]] if st else None
            fu = stair(full[(t, q)], k)
            fr = stair(foreign[(t, q)], k)
            qq, Nf = fusion(t, k, q)
            mo = model(t, k, q)
            b = bai(t, k, q)
            c = dict(q=q, t=t, k=k,
                     N=st[0] if st else '', k_quelle=st[1] if st else '', N_qt=f'{st[0] / q**t:.4f}' if st else '',
                     stufe=r['tier'] if r else '', bauart=(r['construction'][:90] if r else ''),
                     familie=(r['family'] or '(leer)') if r else '', eigen='ja' if r and (t, q, st[1], st[0]) in own else 'nein',
                     N_tabelle_py=fu[0] if fu else '', N_fremd=fr[0] if fr else '', N_beleg='T',
                     fusion_q=qq, N_fusion=Nf, fusion_beleg='F',
                     N_modell=mo[0] if mo else '', modell_herkunft=mo[1] if mo else '', modell_beleg=mo[2] if mo else '',
                     N_bai=b[0] if b else '', bai_zeile=b[1] if b else '', bai_beleg='B' if b else '')
            cells.append(c)

out = os.path.join(REPO, 'docs/landkarte')
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, 'zellen.csv'), 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(cells[0]))
    w.writeheader(); w.writerows(cells)

# ---------- 3. Auswertungen ----------
L = []
P = L.append
P(f'Erzeugt von `scripts/pruefer/landkarte.py` gegen `ca-tools @ {COMMIT}`. {len(cells)} Zellen, Rohdaten in [`landkarte/zellen.csv`](landkarte/zellen.csv).\n')
miss = [c for c in cells if c['N'] == '']
diff = [c for c in cells if c['N'] != '' and c['N_tabelle_py'] != c['N']]
P(f'- Zellen ohne Eintrag in `ca_frame.csv` (auch nicht über `k\' > k`): {len(miss)}' + (': ' + ', '.join(f"({c['t']},{c['k']},{c['q']})" for c in miss) if miss else '') + '.')
P(f'- Zellen, in denen `tabelle.py` (frame + table + derived) kleiner ist als `ca_frame.csv` allein: {len(diff)}' + (': ' + ', '.join(f"({c['t']},{c['k']},{c['q']}) {c['N']}→{c['N_tabelle_py']}" for c in diff) if diff else '') + '.\n')

P('### A1. Welche Familie hält welche Zelle\n')
P('Familie laut Spalte `family` in `ca_frame.csv` der Quellzeile (nach Treppenregel). `(leer)` = Feld leer; dort steht die Bauart als Text. Zählung je Familie und `t`, Belegart T.\n')
fam = collections.defaultdict(lambda: collections.Counter())
famq = collections.defaultdict(set)
for c in cells:
    if c['N'] == '': continue
    key = c['familie'] if c['familie'] != '(leer)' else ('(leer, eigene)' if c['eigen'] == 'ja' else '(leer) ' + c['bauart'][:40])
    fam[key][c['t']] += 1; famq[key].add(c['q'])
P('| Familie | t=3 | t=4 | t=5 | t=6 | Summe | q |')
P('|---|---:|---:|---:|---:|---:|---|')
for key, cnt in sorted(fam.items(), key=lambda x: -sum(x[1].values())):
    P(f"| {key} | {cnt[3]} | {cnt[4]} | {cnt[5]} | {cnt[6]} | {sum(cnt.values())} | {','.join(map(str, sorted(famq[key])))} |")
own_n = sum(c['eigen'] == 'ja' for c in cells)
P(f'\nEigene Zellen (Gutschrift Jeserigk in `ca_table`, gleiche `(t, v, k, N)` wie die Quellzeile): {own_n}.\n')
P('Halter je `q` und `t` (Familie der Quellzeile, Spannweite `k`):\n')
P('| q | t | Halter (k-Bereich) |')
P('|---:|---:|---|')
for q in QS:
    for t in TS:
        seg, prev = [], None
        for c in [c for c in cells if c['q'] == q and c['t'] == t]:
            h = 'eigen' if c['eigen'] == 'ja' else (c['familie'] if c['familie'] != '(leer)' else c['bauart'][:28])
            if seg and seg[-1][0] == h: seg[-1][2] = c['k']
            else: seg.append([h, c['k'], c['k']])
        P(f"| {q} | {t} | " + '; '.join(f"{h} ({a}–{b})" if a != b else f"{h} ({a})" for h, a, b in seg) + ' |')

P('\n### A2. Hebungsstrafe `N/q^t`\n')
P('Je `(q, k)`: `N/q^t` aus der Tabelle (Belegart T) für `t = 3..6` und das Verhältnis zu `t = 3`. Hier nur `k = q+2`, `q+3`, `2q+2`; alle `k` in `zellen.csv`.\n')
P('| q | k | t=3 | t=4 | t=5 | t=6 | t4/t3 | t5/t3 | t6/t3 |')
P('|---:|---:|---:|---:|---:|---:|---:|---:|---:|')
idx = {(c['q'], c['t'], c['k']): c for c in cells}
def ratio(q, k, t):
    c = idx[(q, t, k)]
    return None if c['N'] == '' else c['N'] / q**t
for q in QS:
    for k in (q + 2, q + 3, 2 * q + 2):
        rs = [ratio(q, k, t) for t in TS]
        f = lambda x: '–' if x is None else f'{x:.3f}'
        g = lambda x: '–' if x is None or rs[0] is None else f'{x / rs[0]:.3f}'
        P(f"| {q} | {k} | " + ' | '.join(f(x) for x in rs) + ' | ' + ' | '.join(g(x) for x in rs[1:]) + ' |')
pen = collections.defaultdict(list)
for q in QS:
    for k in range(q + 2, 2 * q + 3):
        r3 = ratio(q, k, 3)
        for t in (4, 5, 6):
            x = ratio(q, k, t)
            if r3 and x: pen[t].append(x / r3)
P('\nÜber alle `(q, k)`: ' + '; '.join(f't={t}/t=3 Median {sorted(v)[len(v)//2]:.3f}, Spanne {min(v):.3f}–{max(v):.3f}' for t, v in pen.items()) + '.\n')

P('### A3. Modellwert unter der Tabelle (Phase-8-Rest, neu gezählt)\n')
P('Modell (b): `k = q+2`: `|R| · q^(t-2)`; `k = q+3`: `m · q^(t-3)`; nur `t <= q`. Vergleich gegen `N` aus `ca_frame.csv` (Treppe). Belegart Modell Z, Tabelle T.\n')
P('| q | t | k | Modell | Tabelle | Differenz | Tabelle eigen | fremde Tabelle | Herkunft Modell |')
P('|---:|---:|---:|---:|---:|---:|---|---:|---|')
below, eq_own, above = [], [], []
for c in cells:
    if c['N_modell'] == '' or c['N'] == '': continue
    d = c['N_modell'] - c['N']
    if d < 0: below.append(c)
    elif d == 0: eq_own.append(c)
    else: above.append(c)
for c in below:
    P(f"| {c['q']} | {c['t']} | {c['k']} | {c['N_modell']} | {c['N']} | {c['N_modell'] - c['N']} | {c['eigen']} | {c['N_fremd']} | {c['modell_herkunft']} ({c['modell_beleg']}) |")
P(f'\nModellzellen gesamt: {len(below) + len(eq_own) + len(above)}; darunter: {len(below)}, gleich: {len(eq_own)}, darüber: {len(above)}.')
P('Gleich: ' + (', '.join(f"({c['t']},{c['k']},{c['q']}){' eigen' if c['eigen'] == 'ja' else ''}" for c in eq_own) or '–') + '.')
P('Darüber: ' + (', '.join(f"({c['t']},{c['k']},{c['q']}) +{c['N_modell'] - c['N']}" for c in above) or '–') + '.\n')

P('### A4. Faustformel „wir gewinnen genau dann, wenn `(q\'/q)^t > |R|/q^2`“\n')
P('Nur `k = q+2`, `t <= q` (dort ist `|R|` definiert). `q\'` = nächster Körper `>= k-1 = q+1`. Geprüft gegen drei Lesarten von „gewinnen“: (i) Modell `<` Tabelle (`ca_frame`, eigene Zellen sind dort schon drin, also höchstens Gleichstand), (i\') Modell `<` fremde Tabelle (`ca_table` ohne Zeilen mit Gutschrift Jeserigk, ohne `derived.csv`), (ii) Modell `<` Fusionswert (a). Belegart: gerechnet aus Z, T, F.\n')
P('| q | t | q\' | (q\'/q)^t | |R|/q^2 | Formel sagt | (i) <Tabelle | (i\') <fremd | (ii) <Fusion | Tabelle | fremd | Modell | Fusion |')
P('|---:|---:|---:|---:|---:|---|---|---|---|---:|---:|---:|---:|')
exc_i, exc_f, exc_ii = [], [], []
for c in cells:
    if c['k'] != c['q'] + 2 or c['N_modell'] == '': continue
    q, t = c['q'], c['t']
    Rn = c['N_modell'] // q**(t - 2)
    lhs, rhs = (c['fusion_q'] / q)**t, Rn / q**2
    pred = lhs > rhs
    w1 = c['N'] != '' and c['N_modell'] < c['N']
    w2 = c['N_modell'] < c['N_fusion']
    wf = c['N_fremd'] != '' and c['N_modell'] < c['N_fremd']
    if pred != wf: exc_f.append(c)
    if pred != w1: exc_i.append(c)
    if pred != w2: exc_ii.append(c)
    yn = lambda b: 'ja' if b else 'nein'
    P(f"| {q} | {t} | {c['fusion_q']} | {lhs:.3f} | {rhs:.3f} | {yn(pred)} | {yn(w1)}{'' if pred == w1 else ' ✗'} | {yn(wf)}{'' if pred == wf else ' ✗'} | {yn(w2)}{'' if pred == w2 else ' ✗'} | {c['N']} | {c['N_fremd']} | {c['N_modell']} | {c['N_fusion']} |")
P(f"\nAusnahmen Lesart (i): {len(exc_i)}; (i'): {len(exc_f)}; (ii): {len(exc_ii)}.\n")
P('AUSNAHMEN_F=' + ';'.join(f"{c['q']},{c['t']}" for c in exc_f))
P('AUSNAHMEN_I=' + ';'.join(f"{c['q']},{c['t']}" for c in exc_i))
P('AUSNAHMEN_II=' + ';'.join(f"{c['q']},{c['t']}" for c in exc_ii))

P('\n### Bai2026d je Zelle (Vergleichswert c)\n')
P('Zellen, in denen die Bai-Zeile (mit Fusion auf `v = q`) unter der Tabelle läge, Belegart B gegen T:\n')
bb = [c for c in cells if c['N_bai'] != '' and c['N'] != '' and c['N_bai'] < c['N']]
P(', '.join(f"({c['t']},{c['k']},{c['q']}) {c['N_bai']}<{c['N']} [{c['bai_zeile']}]" for c in bb) or 'keine.')
P(f"\nZellen mit Bai-Wert: {sum(c['N_bai'] != '' for c in cells)}; davon gleich Tabelle: {sum(c['N_bai'] != '' and c['N_bai'] == c['N'] for c in cells)}.")

print('\n'.join(L))
