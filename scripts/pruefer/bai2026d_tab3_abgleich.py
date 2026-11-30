#!/usr/bin/env python3
"""Abgleich eigener Zellen gegen Bai2026d Tab. 3 (Werte abgelesen von Fable, 30.11.2026).

Bai-Zeile (t, k_B, q, N_B). Fusion: v = q - j kostet 2j Zeilen weniger (Angabe Auftrag).
Dominanz: gleiches t, k_B >= k, Symbole >= v, N <= unser N.
Ausgabe: Markdown-Tabelle auf stdout.
"""
ELL = {7: 13, 8: 14, 9: 16, 11: 18, 13: 21, 16: 25, 17: 26, 19: 28, 23: 33, 25: 36, 27: 38}
G2 = {7: 16, 11: 24, 13: 26, 17: 32, 19: 36, 23: 42}
ELL_T4 = {16, 17, 23, 25}
G2_T4 = {19, 23}

rows = []  # (t, k, q, N, label)
for t in (4, 5, 6):
    for q, k in ELL.items():
        if t == 4 and q not in ELL_T4:
            continue
        rows.append((t, k, q, 2 * q**t - q**(t - 1), f"ell. q={q}"))
    for q, k in G2.items():
        if t == 4 and q not in G2_T4:
            continue
        rows.append((t, k, q, 2 * q**t - q**(t - 2), f"Genus 2 q={q}"))
for (t, k, q, N) in [(5, 17, 9, 166617), (5, 37, 24, 27930000), (6, 17, 9, 1499553), (6, 37, 25, 717390625)]:
    rows.append((t, k, q, N, f"Büschel ({t},{k},{q})"))

PH8 = [(4,29,24,672867),(4,29,25,691092),(5,18,14,1220608),
       (4,27,21,431250),(4,27,22,442500),(4,27,23,458125),(4,27,24,476250),(4,27,25,494375),
       (3,11,9,972),(3,13,11,1870),(3,15,13,3094),(3,21,19,9747),(3,27,20,17125),(3,27,21,17250),
       (3,27,22,17700),(3,27,23,18325),(3,27,24,19050),(4,11,9,8748),(4,13,11,20570),(4,15,13,40222),
       (4,18,14,76288),(4,18,15,80640),(4,19,17,119068),(4,21,19,185193),(4,27,20,428125),
       (4,25,22,381938),(5,11,9,78732),(5,13,11,226270),(5,15,13,522886),(6,11,9,708588)]
M3 = [(4,10,7,4249),(5,10,7,29743),(6,10,7,208201),(4,11,8,7312),(5,11,8,58496),(6,11,8,467968),
      (4,12,9,11871),(5,12,9,106839),(6,12,9,961551),(4,14,11,26587),(5,14,11,292457),
      (4,16,13,52338),(5,16,13,680394)]
assert len(PH8) == 30 and len(M3) == 13
for (t, k, v, N) in M3:  # Gegenprobe N = m * q^(t-3)
    m = {7: 607, 8: 914, 9: 1319, 11: 2417, 13: 4026}[v]
    assert N == m * v**(t - 3), (t, k, v, N)

def best(t, k, v):
    """kleinste Bai-Zeilenzahl fuer Staerke t, >= k Spalten, >= v Symbole (mit und ohne Fusion)."""
    direct = fused = None
    for (tb, kb, q, Nb, lab) in rows:
        if tb != t or kb < k or q < v:
            continue
        if direct is None or Nb < direct[0]:
            direct = (Nb, lab, kb, q)
        Nf = Nb - 2 * (q - v)
        if fused is None or Nf < fused[0]:
            fused = (Nf, lab, kb, q)
    return direct, fused

def fmt(x):
    return "–" if x is None else f"`{x[0]}` ({x[1]}, k={x[2]}, v={x[3]})"

print("| # | Gruppe | Zelle `(t, k, v)` | unser `N` | Bai-Zeile ohne Fusion (kleinstes `N`) | dominiert | mit Fusion auf `v` | dominiert (Fusion) | in ca-tools |")
print("|---:|---|---|---:|---|---|---|---|---|")
i = 0
for grp, cells, inct in (("Phase 8", PH8, "ja"), ("M_3", M3, "nein")):
    for (t, k, v, N) in cells:
        i += 1
        d, f = best(t, k, v)
        dd = "ja" if d and d[0] <= N else "nein"
        ff = "–" if f is None else f"`{f[0]}` ({f[1]})"
        fd = "ja" if f and f[0] <= N else "nein"
        print(f"| {i} | {grp} | `({t}, {k}, {v})` | `{N}` | {fmt(d)} | {dd} | {ff} | {fd} | {inct} |")
