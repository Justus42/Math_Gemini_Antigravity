# LIN2D-Q9-EXAKT: Gibt es bei `q = 9` eine Liste unter 105? (`docs/p8rest/LIN2D_Q9_EXAKT.md`)

- **Datum/Phase:** 02.12.2026, 07:00–08:15 UTC, Phase-8-Rest. Lauf-ID `LIN2D-Q9-EXAKT`. Freigabe Justus (02.12., 08:18 MEZ). Claude (Opus), Branch `claude/lin2d-q9-exakt`.
- **Ziel:** `min |R|` im Modell `M(R)`, `q = v = 9`, `k = 11` (Liste `105` aus `LIN-2D`, Untergrenze Satz C.2: `99`, informell). Lift wäre `CA(|R| · 9^(t-2); t, 11, 9)`.
- **Modus:** CP-SAT (OR-Tools 9.15), [`scripts/p8lin/m2_exakt.py`](../../scripts/p8lin/m2_exakt.py): 6561 Binärvariablen `x(c, d, a, b)`, Bedingungen Typ 0, 1, 2 als Klauseln; Symmetriebrechung abschaltbar (Klassengrößen absteigend, `(0, 0, 0, 0)` in `R`). Keine Schranke aus Satz C.2 im Modell.
- **Hardware:** Intel Xeon @ 2,10 GHz, 2 vCPU, 2 Worker. Seed: Vorgabe von CP-SAT.
- **Abbruch:** Zeitgrenze je Lauf; Gesamtbudget 1 h.

| Lauf | Einstellung | Zeit | Ergebnis | Schranke |
|---|---|---|---|---|
| Kontrolle `q = 4`, min | mit Symmetriebrechung | 300 s | **22** gefunden (= bekanntes Minimum) | 1 |
| Kontrolle `q = 4`, `<= 21` | mit Symmetriebrechung | 240 s | UNKNOWN (bekannt: unmöglich) | 0 |
| `q = 9`, min, Hinweis Liste 105 | mit Symmetriebrechung | 1500 s | 108 | 1 |
| `q = 9`, min, Hinweis Liste 105 (LNS um die Liste) | ohne Symmetriebrechung | 1200 s | **105**, keine kleinere gefunden | 0 |

## Ergebnis

**Erfolglos, unentschieden.** Keine Liste unter 105 gefunden; Optimalität nicht belegt. Ursache: Die Formulierung hat keine brauchbare untere Schranke (LP-Wert `q^2`, Solver-Schranke 0–1); schon bei `q = 4` beweist sie `>= 22` in 4 min nicht (dort war eine Fallunterscheidung mit Hilfssatz zu blockierenden Mengen nötig, THEOREMS „Wert `q = 4`“). Die Symmetriebrechung verträgt sich nicht mit dem Hinweis (Lauf 3 landet bei 108).

Bewertung für die Einreichung: kein Hinweis auf eine kleinere Liste aus 20 min Nachbarschaftssuche um die lineare Liste; das ist schwacher Beleg. Ein Beweis von `min = 105` bräuchte die Struktur der Klassen (blockierende Mengen für `q` Richtungen in `AG(2, 9)`), nicht rohe Suche.

## Belegart

Heuristische Suche erfolglos (Ursache oben); Positivkontrolle `q = 4`: Minimum gefunden, Unmöglichkeit nicht gezeigt.
