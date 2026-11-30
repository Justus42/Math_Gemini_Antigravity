#!/usr/bin/env python3
"""P8-REST-VORPRUEFUNG: eigene Zellen k = q+2 (Lift L_t(R), Fusion) gegen alle Vergleichswerte a)-e).

Nur lesen und zaehlen. Kein Array wird erzeugt; die Dateigroesse wird aus der Liste R
genau aus der Ziffernzahl berechnet (siehe size_bytes).

Aufruf (Repo-Wurzel):
  python3 scripts/pruefer/p8rest_vorpruefung.py PFAD/ca-tools [PFAD/pr123_table] > docs/p8rest/zellen.csv

Vergleichsregel fuer jede Quelle: ein Wert N' bei (t, v', k') mit v' >= v, k' >= k gibt
N' - 2 (v' - v) bei (t, k, v) (Treppe ueber k, Fusion CKRS10 Lemma 3.1 ueber v).

Wegklassen (submissions/README.md "Size limits", "Which route to use", ca-tools @ 4f06702):
  Datei          <= 50 MiB Klartext
  extern direkt  external.csv, voller Check im Tabellenlauf (Vorhersage <= 0,4 * 15 min auf
                 2 Threads und Speicher <= 14 GB auf 1 Thread)
  extern Teill.  external.csv, exakter Check in <= 20 Teillaeufen zu 5 h auf <= 4 Threads
                 (ca_verify, sonst ca_count)
  ueber Budget   nur Stichprobe (SCREENED)
Das Kostenmodell ist eine eigene Nachschrift der Formeln aus ca-tools tools/check_submission.py
(verify_cost_terms, verify_memory_bytes, predict_verify_seconds) und tools/check_upgrades.py
(array_plan, count_plan, count_memory_bytes) am Commit 4f06702; die ca-tools-Programme selbst
liefen hier nicht. Belegart der Wegspalte: Schaetzung nach diesem Modell.
"""
import collections
import csv
import glob
import gzip
import math
import os
import sys

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CAT = sys.argv[1]
PR123 = sys.argv[2] if len(sys.argv) > 2 else None
MIB = 2 ** 20
VMAX = 25  # Geltungsbereich der Tabelle (check_submission.SCOPE_V_MAX)


def is_pp(n):
    if n < 2:
        return False
    p = next(d for d in range(2, n + 1) if n % d == 0)
    while n % p == 0:
        n //= p
    return n == 1


# ---------------------------------------------------------------- Vergleichswerte
class Best:
    """min ueber Quellen je Klasse; Schluessel (t, v, k) exakt, Abfrage mit Treppe + Fusion"""

    def __init__(self):
        self.rows = collections.defaultdict(list)  # klasse -> [(t, v, k, N, quelle)]

    def add(self, cls, t, v, k, N, src):
        if 2 <= t <= 6:
            self.rows[cls].append((t, v, k, N, src))

    def index(self):
        self.idx = {}
        for cls, rows in self.rows.items():
            d = collections.defaultdict(list)
            for r in rows:
                d[r[0]].append(r)
            self.idx[cls] = d

    def query(self, cls, t, v, k):
        best = None
        for (tt, vv, kk, N, src) in self.idx.get(cls, {}).get(t, ()):
            if vv >= v and kk >= k:
                val = N - 2 * (vv - v)
                if best is None or val < best[0]:
                    best = (val, f"{src} ({tt},{kk},{vv}) {N}" + (f" -2*{vv - v}" if vv > v else ""))
        return best


B = Best()

# a) Tabelle: frame, table, derived
T = os.path.join(CAT, "table")
for r in csv.DictReader(open(os.path.join(T, "ca_frame.csv"))):
    B.add("a", int(r["t"]), int(r["v"]), int(r["k"]), int(r["N"]), "frame")
table_keys = set()
for r in csv.DictReader(gzip.open(os.path.join(T, "ca_table.csv.gz"), "rt")):
    t, v, k, N = int(r["t"]), int(r["v"]), int(r["k"]), int(r["N"])
    table_keys.add((t, v, k, N))
    B.add("a", t, v, k, N, "table:" + r["tier"])
for r in csv.DictReader(open(os.path.join(T, "derived.csv"))):
    B.add("a", int(r["t"]), int(r["v"]), int(r["k"]), int(r["N"]), "derived:" + r["law"])

# b) nicht in der Tabelle: submissions/*/{claims,external,constructions,certificates}.csv, PR #123
pending = []
na_dirs = sorted(os.path.basename(os.path.dirname(p)) for p in glob.glob(os.path.join(CAT, "submissions/*/NOT_APPLIED.md")))
for name in ("claims", "external", "constructions", "certificates"):
    for p in glob.glob(os.path.join(CAT, "submissions/*/%s.csv" % name)):
        slug = os.path.basename(os.path.dirname(p))
        for r in csv.DictReader(open(p)):
            try:
                t, v, k, N = int(r["t"]), int(r["v"]), int(r["k"]), int(r["N"])
            except (KeyError, ValueError, TypeError):
                continue
            if (t, v, k, N) not in table_keys:
                pending.append((t, v, k, N, slug, name))
                B.add("b", t, v, k, N, f"{slug}/{name}.csv")
if PR123:
    for r in csv.DictReader(open(PR123)):
        t, v, k, N = int(r["t"]), int(r["v"]), int(r["k"]), int(r["N"])
        if (t, v, k, N) not in table_keys:
            pending.append((t, v, k, N, "PR#123", "ca_table"))
            B.add("b", t, v, k, N, "PR#123")

# c) Bai XunDi
for r in csv.DictReader(open(os.path.join(REPO, "docs/p8rest/bai_records_t56.csv"))):
    B.add("c", int(r["t"]), int(r["v"]), int(r["k"]), int(r["N"]), "Bai-Ablage records.csv")
PP = [q for q in range(2, 60) if is_pp(q)]
for q in PP:
    if q >= 3:  # Bai2026-Singer Thm 6.2: CAN(5, 2q+2, q-j) <= 2q^5 - q - 2j
        B.add("c", 5, q, 2 * q + 2, 2 * q ** 5 - q, f"Bai-Singer Thm6.2 q={q}")
for q, k in ((8, 15), (9, 16), (11, 19), (13, 22), (16, 23), (17, 26), (19, 30), (23, 32), (25, 34)):
    B.add("c", 6, q, k, 2 * q ** 6 - q, f"Bai-Singer §6 CPHF(2;{k},{q},6)")
ELL = {7: 13, 8: 14, 9: 16, 11: 18, 13: 21, 16: 25, 17: 26, 19: 28, 23: 33, 25: 36, 27: 38}
G2 = {7: 16, 11: 24, 13: 26, 17: 32, 19: 36, 23: 42}
for t in (4, 5, 6):
    for q, k in ELL.items():
        if t >= 5 or q in (16, 17, 23, 25):
            B.add("c", t, q, k, 2 * q ** t - q ** (t - 1), f"Bai2026d ell. q={q}")
    for q, k in G2.items():
        if t >= 5 or q in (19, 23):
            B.add("c", t, q, k, 2 * q ** t - q ** (t - 2), f"Bai2026d g2 q={q}")
for (t, k, v, N) in ((5, 17, 9, 166617), (5, 37, 24, 27930000), (6, 17, 9, 1499553), (6, 37, 25, 717390625)):
    B.add("c", t, v, k, N, "Bai2026d Buendel")
for q in PP:
    for t in (3, 4, 5, 6):
        if q % 2 and q >= 5 and t <= q + 1:  # Bai2026c Kor. 5.3 (Buendel), (q+1)/2 <= v <= q
            for v in range((q + 1) // 2, q + 1):
                B.add("c", t, v, q + 2, q ** t + (v - (q + 1) // 2) * q ** (t - 1) + (q - 1) // 2 * q ** (t - 2),
                      f"Bai2026c Kor5.3 q={q}")
for t in (3, 4, 5, 6):  # Bai2026c Kor. 3.8, q = 16, c = 8 (Tab. 1)
    for v in range(8, 17):
        B.add("c", t, v, 18, 16 ** t + (v - 8) * 16 ** (t - 1), "Bai2026c Kor3.8 q=16 c=8")

# d) Sitjar v1.4 Tab. 1, t = 5, 6 (gelesen); Ordner der uebrigen in ca-tools stecken in a) / b)
for (t, v, k, N) in ((5, 4, 13, 2595), (5, 5, 14, 8353), (5, 6, 13, 27222), (5, 6, 14, 28082), (5, 6, 16, 30264),
                     (5, 6, 21, 42436), (5, 6, 22, 43440), (5, 6, 23, 44155), (5, 8, 10, 49128), (5, 10, 13, 224844),
                     (5, 10, 15, 306455), (5, 10, 16, 307024), (5, 10, 17, 307215), (5, 10, 18, 307356),
                     (5, 12, 15, 527205), (5, 12, 16, 713888), (6, 6, 14, 222949), (6, 6, 15, 228773),
                     (6, 6, 16, 232101), (6, 8, 10, 393018)):
    B.add("d", t, v, k, N, "Sitjar v1.4 Tab.1")

# e) Bush ueber dem naechsten Koerper; Ableitung aus Staerke t+1 (aus a und b)
for q in PP:
    for t in (3, 4, 5, 6):
        if t <= q:
            B.add("e", t, q, q + 1, q ** t, f"Bush GF({q})")
B.index()
for cls in ("a", "b"):
    for (t, v, k, N, src) in list(B.rows[cls]):
        if t == 6 and v >= 2:
            B.add("e", 5, v, k - 1, N // v, f"Ableitung aus t=6 ({src}, {N})")
B.index()

# ---------------------------------------------------------------- eigene Zellen
lists = {}
for r in csv.DictReader(open(os.path.join(REPO, "data/INDEX.csv"))):
    if r["Bauart"].startswith("M3"):
        continue
    q, v, m = int(r["q"]), int(r["v"]), int(r["m"])
    key = (q, v)
    if key not in lists or m < lists[key][0]:
        lists[key] = (m, r["Datei"])
m3 = {}
for r in csv.DictReader(open(os.path.join(REPO, "data/INDEX.csv"))):
    if r["Bauart"].startswith("M3") and r["bester_Stand"] == "ja":
        m3[int(r["q"])] = (int(r["m"]), r["Datei"])


def ab_digits(path, v):
    s = 0
    for line in open(os.path.join(REPO, path)):
        line = line.split("#")[0].split()
        if len(line) != 4:
            continue
        a, b = int(line[2]), int(line[3])
        a, b = (a if a < v else 0), (b if b < v else 0)
        s += len(str(a)) + len(str(b))
    return s


def size_bytes(q, t, v, m, path):
    """Bytes des Lifts mit Symbolabbildung z -> z (z < v), sonst 0, auf allen Spalten.
    Jede Auswertungsspalte nimmt je Vertreter jeden Koerperindex q^(t-3)-mal an
    (freier konstanter Koeffizient); Trenner: k je Zeile (k-1 Leerzeichen, 1 Zeilenende)."""
    k = q + 2
    N = m * q ** (t - 2)
    two = max(0, min(v, q) - 10)
    poly = q * m * q ** (t - 3) * (q + two)
    return N * k + poly + q ** (t - 2) * ab_digits(path, v)


cells = {}
for (q, vL), (m, path) in lists.items():
    for t in (3, 4, 5, 6):
        if t > q:
            continue
        for v in range(2, min(vL, VMAX) + 1):
            N = m * q ** (t - 2) - 2 * (vL - v)
            key = (t, q + 2, v)
            if key not in cells or N < cells[key]["N"]:
                cells[key] = dict(t=t, k=q + 2, v=v, q=q, vL=vL, m=m, N=N, path=path,
                                  bauart="L_t(R)" if v == vL else f"L_t(R) v={vL}, Fusion -2*{vL - v}")
own = [(c["t"], c["v"], c["k"], c["N"], f"eigen L_t(R) q={c['q']} v={c['vL']}") for c in cells.values()]
for q, (m, path) in m3.items():
    for t in (4, 5, 6):
        if t <= q:
            for v in range(2, q + 1):
                own.append((t, v, q + 3, m * q ** (t - 3) - 2 * (q - v), f"eigen M_3 q={q}"))

# ---------------------------------------------------------------- Kostenmodell (nachgeschrieben)
COST_NS = dict(read=12.0, bin_load=0.61, gen_load=0.71, oh_load=1.06, cls=3.2, sort=2.6, far=3.6)
COST_SAFETY, COST_STARTUP, FIXED = 2.0, 0.05, 24 * MIB
GB = 1024 ** 3


def cost_terms(N, t, v, k):
    W = (N + 63) // 64
    nch_all = ((k + 63) // 64 + 3) // 4
    vt1 = v ** (t - 1)
    bitset = vt1 * W <= 8 * N
    lb = 8 if v <= 8 else 16 if v <= 16 else 32 if v <= 32 else 64
    cand = k / t
    onehot = cand * lb / 256.0 < v * max(1.0, cand / 256.0)
    cpu = 256 // lb
    nu = (k + cpu - 1) // cpu
    plane = 32 * N * (nu if onehot else nch_all * v)
    T = dict((n, 0.0) for n in COST_NS)
    T["read"] = float(N) * k
    mm = 1
    for c in range(t - 2, k - 1):
        nch = nch_all - ((c + 1) >> 8)
        if onehot:
            units = nu - (c + 1) // cpu
            T["oh_load"] += mm * N * units
            T["cls"] += mm * vt1 * (W + units // 4 + units % 4)
        else:
            T["gen_load"] += mm * N * nch * v
            T["cls"] += mm * vt1 * (W + nch * v)
        if not bitset:
            T["sort"] += mm * N
        mm = mm * (c + 1) // (c + 1 - (t - 2))
    if plane > (2 << 20):
        ramp = min(1.0, math.log2(plane / float(2 << 20)) / 4.0)
        T["far"] = ramp * (T["gen_load"] + T["oh_load"])
    return T


def mem_verify(N, t, v, k, th):
    W = (N + 63) // 64
    NCH = ((k + 63) // 64 + 3) // 4
    bitset = v ** (t - 1) * W <= 8 * N
    LB = 8 if v <= 8 else 16 if v <= 16 else 32 if v <= 32 else 64
    onehot = (k / float(t)) * LB / 256.0 < v * max(1.0, (k / float(t)) / 256.0)
    nu = (k + 256 // LB - 1) // (256 // LB)
    shared = N * k + k * v * W * 8 + 2 * W * 8 + NCH * 32
    shared += N * nu * 32 if onehot else v * NCH * N * 32
    per = 0
    for j in range(t):
        if j == t - 1 and j > 0 and not bitset:
            break
        per += v ** j * W * 8
    per += 2 * NCH * 32 + v * 32 + (N + 8 * W + 8) * 4 + (N + 1) * 5 + (v + 2) * 8 + k * 16
    per += nu * 32 if onehot else 0
    return shared + th * per + FIXED


def predict(N, t, v, k, th):
    T = cost_terms(N, t, v, k)
    work = sum(T[n] * COST_NS[n] for n in COST_NS if n != "read")
    return COST_SAFETY * (COST_STARTUP + 1e-9 * (T["read"] * COST_NS["read"] + work / max(1, th))), T


def shard_sets(t, k, i, n):
    return sum(math.comb(k - 1 - a, t - 1) for a in range(i, k - t + 1, n))


def plan(N, t, v, k):
    """(methode, teile, stunden je Teil, threads) oder None"""
    _, T = predict(N, t, v, k, 1)
    read = COST_SAFETY * (COST_STARTUP + 1e-9 * T["read"] * COST_NS["read"])
    total = math.comb(k, t)
    cap = 5.0 * 3600
    fit = [th for th in range(1, 5) if mem_verify(N, t, v, k, th) <= 14 * GB]
    if fit:
        th = max(fit)
        work = COST_SAFETY * 1e-9 * sum(T[n] * COST_NS[n] for n in COST_NS if n != "read")
        for m in range(1, min(20, k - t + 1) + 1):
            worst = max(shard_sets(t, k, i, m) for i in range(m)) / float(total)
            if read + work * worst / th <= cap:
                return ("ca_verify", m, (read + work * worst / th) / 3600, th)
    if v ** t <= 1 << 34:
        fitc = [th for th in range(1, 5)
                if 2 * N * k + th * ((t - 1) * N * 4 + (v ** t + 63) // 64 * 8) <= 14 * GB]
        if fitc:
            th = max(fitc)
            work = COST_SAFETY * 1e-9 * (N * 5.0 + (v ** t / 8.0) * 0.2) * total
            for m in range(1, min(20, k - t + 1) + 1):
                worst = max(shard_sets(t, k, i, m) for i in range(m)) / float(total)
                if read + work * worst / th <= cap:
                    return ("ca_count", m, (read + work * worst / th) / 3600, th)
    return None


def route(N, t, v, k, size):
    if size <= 50 * MIB:
        return "Datei"
    pred, _ = predict(N, t, v, k, 2)
    if pred <= 0.4 * 15 * 60 and mem_verify(N, t, v, k, 1) <= 14 * GB:
        return "extern direkt (%.0f s)" % pred
    p = plan(N, t, v, k)
    if p:
        return "extern Teilläufe (%s, %d × %.1f h, %d Thr.)" % (p[0], p[1], p[2], p[3])
    return "über Teillauf-Budget (SCREENED)"


# ---------------------------------------------------------------- Auswertung
w = csv.writer(sys.stdout)
w.writerow(["t", "k", "v", "q", "N", "bauart", "liste", "a", "a_quelle", "b", "b_quelle", "c", "c_quelle", "d", "d_quelle",
            "e", "e_quelle", "eigen_dominiert", "min_vergleich", "min_klasse", "abstand_pct", "bytes", "mib",
            "aufwand_N_Ckt", "weg", "unter_tabelle", "unter_allen"])
for key in sorted(cells):
    c = cells[key]
    t, k, v, N = c["t"], c["k"], c["v"], c["N"]
    vals = {cls: B.query(cls, t, v, k) for cls in "abcde"}
    if vals["a"] is None or N >= vals["a"][0]:
        continue  # nur Zellen unter der Tabelle
    dom = [o for o in own if o[0] == t and o[1] >= v and o[2] >= k and o[3] <= N
           and (o[1], o[2]) != (v, k)]  # RULES Meldung Nr. 3: andere eigene Datei, gleiches/kleineres N
    best = min((val[0], cls, val[1]) for cls, val in vals.items() if val)
    size = size_bytes(c["q"], t, v, c["m"], c["path"])
    w.writerow([t, k, v, c["q"], N, c["bauart"], c["path"]]
               + sum(([vals[x][0], vals[x][1]] if vals[x] else ["", ""] for x in "abcde"), [])
               + ["; ".join(f"{o[4]} {o[3]}" for o in dom), best[0], best[1],
                  "%.2f" % (100.0 * (best[0] - N) / best[0]), size, "%.2f" % (size / MIB),
                  N * math.comb(k, t), route(N, t, v, k, size), "ja", "ja" if N < best[0] and not dom else "nein"])
print("# pending rows (b): %d; NOT_APPLIED: %s" % (len(pending), ", ".join(na_dirs)), file=sys.stderr)
