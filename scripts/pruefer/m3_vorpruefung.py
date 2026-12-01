#!/usr/bin/env python3
"""M3-Einreichung, Stufe 1: M_3-Zellen (k = q+3) gegen alle Vergleichswerte a)-e).

Nur lesen und rechnen; kein Array wird erzeugt. Nutzt die Vergleichswerte aus
scripts/pruefer/p8rest_vorpruefung.py (a Tabelle, b eingereichte Zeilen ausserhalb der
Tabelle und offene PR-Tabelle, c Bai, d Sitjar, e Bush/Ableitung) und ergaenzt:
  c) elliptische und Genus-2-Zweiblock-Formel fuer alle t = 4..6 und alle k bis zur
     Punktzahl (Bai2026d), (2q-1) q^(t-1) bzw. 2q^t - q^(t-2), mit Fusion;
  b) Zeilen aus offenen PRs (Datei mit t,v,k,N je Zeile, drittes Argument);
  eigen) alle eigenen Arrays in results/ und alle eigenen Lift-Zellen (Regel Nr. 3).
Aufruf: python3 scripts/pruefer/m3_vorpruefung.py CA_TOOLS PR_TABLE PR_ROWS > docs/m3einreichung/zellen.csv
"""
import contextlib
import csv
import glob
import io
import math
import os
import re
import runpy
import sys

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CAT, PRTAB, PRROWS = sys.argv[1], sys.argv[2], sys.argv[3]
argv = sys.argv
sys.argv = ["p8rest", CAT, PRTAB]
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path(os.path.join(REPO, "scripts/pruefer/p8rest_vorpruefung.py"))
sys.argv = argv
B, PP, plan_route = g["B"], g["PP"], g["route"]
MIB = 2 ** 20

ELL = {7: 13, 8: 14, 9: 16, 11: 18, 13: 21, 16: 25, 17: 26, 19: 28, 23: 33, 25: 36, 27: 38}
G2 = {7: 16, 11: 24, 13: 26, 17: 32, 19: 36, 23: 42}
for t in (4, 5, 6):
    for q, k in ELL.items():
        B.add("c", t, q, k, 2 * q ** t - q ** (t - 1), f"Bai2026d ell. Formel q={q} k<={k}")
    for q, k in G2.items():
        B.add("c", t, q, k, 2 * q ** t - q ** (t - 2), f"Bai2026d g2 Formel q={q} k<={k}")
for line in open(PRROWS):
    t, v, k, N, src = line.strip().split(",", 4)
    B.add("b", int(t), int(v), int(k), int(N), src)
B.index()

# eigene Arrays und Zellen (Dominanz, RULES "Meldung nach aussen" Nr. 3)
own = []
for p in glob.glob(os.path.join(REPO, "results/**/CA_*.txt"), recursive=True):
    m = re.match(r"CA_(\d+)_(\d+)_(\d+)_(\d+)\.txt$", os.path.basename(p))
    if m:
        N, t, k, v = map(int, m.groups())
        own.append((t, v, k, N, os.path.relpath(p, REPO)))
for c in g["cells"].values():
    own.append((c["t"], c["v"], c["k"], c["N"], f"L_t(R) q={c['q']} v={c['vL']} (Liste)"))

# M_3-Zellen
SHA = {  # CA-SHA-256 der ausgerollten Arrays aus den Protokollen (Datei nicht unter results/)
    (4, 10, 7): ("5a1243a2bb01f3f590e66b3cbbe31fbefe80db26460e777946c5830d007f797d", "M3_46_27_IMPROVEMENT_REPORT §3.1"),
    (4, 11, 8): ("5fc8b4a2c45e2b4cdebe7553ce1a907e8799abd33c8ad839f05668b345adf1ee", "M3_46_27_IMPROVEMENT_REPORT §3.1"),
    (4, 12, 9): ("774bff33af29ecfb721cbff2ac4f8b122ec4ec7b016ee8746e5c0ba8f7af16df", "M3_46_27_IMPROVEMENT_REPORT §3.1"),
    (4, 14, 11): ("7ff2e3c747d8d63756b66e2469e925291ee1163e7e5efd23f1e6325c9b947dad", "M3_46_27_IMPROVEMENT_REPORT §3.1"),
    (4, 16, 13): ("8db4c6c94cf87174b1b05a2f1dd302e894ac2dcbf2c2f7b0210a402ae224c727", "M3_46_27_IMPROVEMENT_REPORT §3.1"),
    (5, 10, 7): ("0ada022c05c540ebd45ce99b82450f829bc328705c532c11c43ff1e6b7bfe5bf", "M3_DETERMINISTISCH_LOG §6.2"),
    (5, 11, 8): ("bfb0def6281d2945d729a689c1df0fc518f601a51db9eedeb384a34b17b65afa", "M3_DETERMINISTISCH_LOG §6.2"),
    (5, 12, 9): ("c8515e10248c17727238583063b70297aca6819b3121b588e760e8bd055b6b20", "M3_DETERMINISTISCH_LOG §6.2"),
    (6, 10, 7): ("52f7706d45d4f459fbffa9bdf28ec269aa3266df9e070bbaca9319771ea67e9b", "M3_DETERMINISTISCH_LOG §6.2"),
    (5, 14, 11): ("d3d861ee8e6a899932eadb16075fbd2971712840a94e4b6991c0ac0d2f30a4cf", "M3_DETERMINISTISCH_LOG §6.2"),
    (6, 11, 8): ("8641ebb329c741318c79f60c733e3a3da9aee53008aa1f4dc7fde19e0a0f1f04", "M3_DETERMINISTISCH_LOG §7 (Actions 46191417356)"),
    (6, 12, 9): ("b0a9ff6ab936765874bed802646820fcf27a32fbf039d5d0118a764d778bcea0", "M3_DETERMINISTISCH_LOG §7 (Actions 46191417356)"),
    (5, 16, 13): ("bf34433ae9aca6b188d0b1ad78e9573bd34c26a3abe2bbd9faba6429a180d89b", "M3_DETERMINISTISCH_LOG §7 (Actions 46191417356)"),
}
LISTS = {7: "R3_q7_fullbg3_opt_paws_m607.txt", 8: "R3_q8_fullbg3_opt_paws_m914.txt", 9: "R3_q9_fullbg3_opt_paws_m1319.txt",
         11: "R3_q11_fullbg3_opt_paws_m2417.txt", 13: "R3_q13_fullbg3_opt_paws_m4026.txt"}


def m3_size(q, t, path):
    """Bytes des Lifts lift_rows (scripts/phase9_m3_lift.py): q Auswertungsspalten, je Vertreter
    jeder Koerperindex q^(t-4)-mal (Kern deg <= t-4 mit freiem konstantem Glied), dazu (a, b, c)."""
    reps = [list(map(int, l.split())) for l in open(path) if l.strip()]
    m, k = len(reps), q + 3
    N = m * q ** (t - 3)
    poly = q * m * q ** (t - 4) * (q + max(0, q - 10))
    tail = q ** (t - 3) * sum(len(str(x)) for r in reps for x in r[3:6])
    return N, N * k + poly + tail


w = csv.writer(sys.stdout)
w.writerow(["t", "k", "v", "N", "liste", "a", "a_quelle", "b", "b_quelle", "c", "c_quelle", "d", "d_quelle", "e",
            "e_quelle", "eigen_dominiert", "min_vergleich", "min_klasse", "abstand_pct", "bytes", "mib",
            "aufwand_N_Ckt", "weg", "ca_sha256", "sha_quelle"])
for q, f in sorted(LISTS.items()):
    path = os.path.join(REPO, "data/phase9_m3", f)
    for t in (4, 5, 6):
        k, v = q + 3, q
        N, size = m3_size(q, t, path)
        vals = {c: B.query(c, t, v, k) for c in "abcde"}
        best = min((val[0], c, val[1]) for c, val in vals.items() if val)
        dom = [o for o in own if o[0] == t and o[1] >= v and o[2] >= k and o[3] <= N]
        sha = SHA.get((t, k, v), ("", ""))
        w.writerow([t, k, v, N, f] + sum(([vals[x][0], vals[x][1]] if vals[x] else ["", ""] for x in "abcde"), [])
                   + ["; ".join(f"{o[4]} N={o[3]} (t={o[0]},k={o[2]},v={o[1]})" for o in dom), best[0], best[1],
                      "%.2f" % (100.0 * (best[0] - N) / best[0]), size, "%.4f" % (size / MIB), N * math.comb(k, t),
                      plan_route(N, t, v, k, size), sha[0], sha[1]])
