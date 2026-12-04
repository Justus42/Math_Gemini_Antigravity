# R1-BAUPLAN: ganzzahlige Annäherung der fraktionalen Gegenkonstruktion (`docs/fernziel/R1_BAUPLAN_TEST.md`)

- **Datum/Phase:** 04.12.2026, Fernziel R1 (Zeile „Methodengrenze“ / „Obergrenze, Tabelle“). Lauf-ID `R1-BAUPLAN`. Claude (Opus), Branch `claude/r1-bauplan`.
- **Frage:** Lässt sich die fraktionale Gegenkonstruktion aus [`R1_GEGENLESE_K_CLAUDE.md`](R1_GEGENLESE_K_CLAUDE.md) §2 (Überschuss nur auf gleichen Symbolen, Zeilen mit einem mehrfach vorkommenden Symbol, `d ≈ 4 q^{3/2}`) ganzzahlig annähern, also ein `CA(q³ + d; 3, q + 2, q)` mit `d` deutlich unter der Tabelle bauen?

## 1. Vorhersage (festgehalten 04.12.2026, 05:11 UTC, vor jeder Rechnung)

Vergleichswert: `ca-tools @ 35de174` (`main`, 04.12.), `table/ca_frame.csv`, auch größere `k` derselben Reihe geprüft.

| q | Zelle | Tabelle N | Tabellen-Δ | Bauplan `4q^{3/2}` | `q·⌈4√q⌉` | Abbruchschwelle `0,9 · Δ` |
|---|---|---|---|---|---|---|
| 7 | `CA(N; 3, 9, 7)` | 470 (`t3-v7-k9-1`; `k = 10`: 477) | 127 | 74,1 | 77 | 114,3 → `N ≤ 457` nötig |
| 9 | `CA(N; 3, 11, 9)` | 945 (`t3-v9-k11-6`, LIN-2D; `k = 12`: 1185) | 216 | 108 | 108 | 194,4 |

Vorhersage des Bauplans: `Δ ≈ 74–77` (`q = 7`), `≈ 108` (`q = 9`). Eigene Einschätzung vor der Rechnung (D): Die fraktionale Lösung verlangt, dass alle Paare `(a, b)`, `a ≠ b`, genau `q`-mal und alle nicht konstanten Tripel genau einmal vorkommen; das ist fast ein OA und ganzzahlig sehr starr. Eine Heuristik wird vermutlich weit darüber landen. Reihenfolge: `q = 7` zuerst; `q = 9` nur bei `Δ < 114,3`.

## 2. Verfahren und Parameter

- **Löser:** [`solvers/r1_bauplan/ca3sa.c`](../../solvers/r1_bauplan/ca3sa.c) (C, `std`-Bibliothek, `cc -O2`), inkrementelle Deckungszähler je Tripel und Paar, Zug „fehlendes Tripel wählen, eine Zeile darauf setzen“, exakte Delta-Rechnung ohne Anwenden; Metropolis (`--T0/--Tmin`) oder Tabu nach Nurmela (`--tabu L`); `--descend` streicht nach jedem Treffer die Zeile mit den wenigsten allein gedeckten Tripeln; `--freeze-rows R` hält die ersten `R` Zeilen fest; Strukturbias `--bias` (Paarüberschuss auf `a ≠ b`) und `--tbias` (Überschuss auf nicht konstanten Tripeln); Checkpoint alle 60 s (`<out>.ckpt`, Wiederaufnahme mit `--in`).
- **Stufe 1, neue Spalte:** [`col_opt.py`](../../solvers/r1_bauplan/col_opt.py): Spalte `q + 2` über `OA(343; 3, 8, 7)` (Reed–Solomon, Zeilen `αx² + βx + γ`, Spalte ∞ = `α`, [`r1tools.py rs`](../../solvers/r1_bauplan/r1tools.py)) per SA; Ziel `max`, `sq` (Summe der Quadrate der Lücken je Paar) oder `neq` (erst Lücken auf Klassen `(a, b)`, `a ≠ b`). Eine Zusatzzeile deckt je Spaltenpaar `(i, j)` höchstens ein fehlendes Tripel `(i, j, 9)`, also `E ≥ max_ij Lücken(i, j)`.
- **Stufe 2 (Ansatz A):** OA-Teil fest, `E` Zusatzzeilen per Tabu, absteigend. **Ansatz B:** alle Zeilen veränderlich, Start aus A bzw. aus dem Tabellen-Array.
- **Messung:** `r1tools.py measure` (`δ_ij(a, b) = n_ij(a, b) − q` getrennt nach `a = b` / `a ≠ b`, Tripelüberschuss nach Muster, `L` = größte Vielfachheit eines Symbols je Zeile); [`maxrow.py`](../../solvers/r1_bauplan/maxrow.py): exakt über alle `7⁹` Zeilen, wie viele Lücken eine einzelne Zeile höchstens schließt.
- **Hardware:** Intel Xeon @ 2,30 GHz, 4 Threads, je Lauf 1 Thread. **Zeit:** 05:10–06:12 UTC, Wandzeit ≈ 62 min (Budget 3 h), Summe Rechenzeit ≈ 3,1 CPU-h. Repro-Läufe: keine (kein Treffer). **Seeds** in der Tabelle.
- **Durchsatz:** Tabu mit allen Zeilen als Kandidaten 3 000–4 000 Züge/s bei `N ≈ 470–520` frei, 12 000–40 000 Züge/s mit festem OA-Teil; Metropolis mit Stichprobe 40: ≈ 15 000/s.

## 3. Positivkontrollen (Gate 0)

| Lauf | Ziel | Ergebnis |
|---|---|---|
| `tt2..20` | `CA(33; 3, 6, 3)` (Tabelle 33), Tabu, Zufallsstart | gefunden in 80–5 000 Zügen |
| `t3` | `OA(64; 3, 6, 4)`, Metropolis | gefunden (5 586 Züge) |
| `H5a` / `H5b` | `(3, 7, 5)` absteigend ab 240, Zufallsstart, 180 s | bestes 205 (Tabu) / 221 (SA); Tabelle 165 |
| `H7a` / `H7b` | `(3, 9, 7)` absteigend ab 700, Zufallsstart, 180 s | bestes 689 (Tabu); SA 700 nicht erreicht; Tabelle 470 |
| `PS*`, `PT*`, `G7*` | `(3, 9, 7)`, `N = 520`, Zufallsstart, je 120–150 s, 12 Einstellungen | nie unter 1 228 Lücken |
| `B2` | Tabu ab Tabellen-Array 470, absteigend, 600 s | 469: bestes 5 Lücken |

Folgerung: Der Löser deckt kleine Fälle sofort, erreicht aber aus Zufallsstart bei `q = 5, 7` die Tabelle bei weitem nicht. Ein Treffer unter der Tabelle war nur aus einer Struktur zu erwarten; Aussagen unten beziehen sich daher auf die strukturierten Starts.

## 4. Läufe `q = 7`

| Lauf | Start | Einstellung | Ergebnis |
|---|---|---|---|
| `A1_s1/s2` | RS-OA + Spalte 9 frei (SA, nur Spalte 9 veränderlich), 40 s | Summe der Lücken | 1 512 Lücken; Spalte hängt nur von `(β, γ)` ab; je Paar 0 bis **210** (also `E ≥ 210`) |
| `C1_g`, `C1_free` | wie oben, Ziel `max` | 60 s, Seed 1 | max 91 / 95 |
| `C2_free_sq` | Ziel `sq`, Seed 2, 300 s | | Summe 1 548, **max 76** (bester Rahmen: `E ≥ 76`) |
| `C5_free_neq` | Ziel `neq`, Seed 5, 150 s | | Summe 1 512 = 756 auf `a = a` + 756 auf `a ≠ b`; `a ≠ b` nicht unter 756 |
| `A3f/A4f/A4g/A4h` | OA fest + 130 Zeilen (`N = 473`), Rahmen A1/C1/C2 | SA 600 s bzw. Tabu `L = 4, 10`, 600 s, Seeds 11, 41–43 | bestes **338 Lücken** (C1, Tabu) |
| `A5` | wie oben, Rahmen C5 | Tabu, Seed 51, 600 s | 366 Lücken |
| `A6` | OA fest + 260 Zeilen, Rahmen C2, absteigend | Tabu 10, Seed 52, 600 s | **`CA(595; 3, 9, 7)`**, Δ = 252 (594: 3 Lücken) |
| `B1` | Ansatz B: alles veränderlich, Start bestes A (`N = 473`, 338 Lücken) | Tabu 10, Seed 53, 600 s | 314 Lücken |
| `D1–D3` | Rahmen C5 + 42 Diagonalzeilen `(a, …, a, c)` fest + 72 freie Zeilen (`N = 457`, Δ = 114) | Tabu 10, Seeds 61–63, 300 s | je **540 Lücken** (von 756) |
| `D4` | wie D, 160 freie Zeilen (`N = 545`) | Seed 64, 300 s | 276 Lücken |

**Bestwert:** `CA(595; 3, 9, 7)`, Δ = 252 (Ansatz A), `ca_verify` und `verify_independent.py` Exit 0, Negativkontrolle (letzte Zeile gestrichen) beide Exit 1. Liegt über der Tabelle (470) und wird nicht unter `results/` abgelegt; Datei mit SHA-256 in [`data/r1_bauplan/`](../../data/r1_bauplan/SHA256SUMS) (`6b74eca7…`). `q = 9` nicht gerechnet (Bedingung `Δ < 114,3` bei `q = 7` nicht erfüllt).

## 5. Wo die Struktur bricht

1. **Lückenzahl der neuen Spalte.** Über dem RS-OA blieben bei jedem Lauf mindestens 1 512 = 28 · 54 fehlende Tripel mit Spalte 9 (vier Läufe, drei Ziele; gezählt, nicht bewiesen). Gleichmäßig verteilt hieße das `E ≥ 54`; erreicht wurde als größter Fehlbestand je Paar höchstens 76 (C2).
2. **Packung.** Die Untergrenze `E ≥ max_ij Lücken(i, j)` ist weit weg von der Wirklichkeit, weil eine Zusatzzeile nur wenige Lücken gleichzeitig trifft. Exakt über alle `7⁹` Zeilen (`maxrow.py`): im Rahmen C2 höchstens 21, die meisten Zeilen 3–7 von 28 möglichen; im Rahmen C5 trifft **keine Zeile mehr als 3** der 756 Lücken auf verschiedenen Symbolen, also braucht C5 allein dafür mindestens 252 Zusatzzeilen.
3. **Bauplan wörtlich (Rahmen C5).** Die Lücken auf gleichen Symbolen lassen sich wie im Bauplan billig schließen: Sie liegen in nur 42 Paaren `(a, c)`, und 42 Zeilen `(a, …, a, c)` (`L = 8`) decken sie für alle 28 Spaltenpaare zugleich. Dann bleiben aber 756 Lücken auf `a ≠ b`, von denen jede Zeile höchstens 3 schließt (D1–D4: 216 in 72 Zeilen). Der Bauplan verlangt, dass alle Paare `(a, b)`, `a ≠ b`, genau `q`-mal vorkommen; über einem Index-1-OA heißt das, die neue Spalte müsste auf allen Klassen `(a, b)`, `a ≠ b`, injektiv sein. Die Suche kommt dort nicht unter 756 fehlende Tripel. **Hier bricht die Struktur:** Gleiche Symbole lassen sich gebündelt nachliefern, verschiedene nicht.
4. **Ganzzahligkeit des Zeilentyps (gerechnet, ungelesen: C).** Bei `k = q + 2 = 9` hat jede Zeile mit nur einem mehrfachen Symbol `L ≥ k − q + 1 = 3`; der Wert `L = 12⌊√q⌋ = 24` aus der Gegenlese §2 passt bei `q = 7` nicht in 9 Spalten. Die Momentbedingungen `E[(L)₂] = (k)₂(q+m)/(q²+m)`, `E[(L)₃] = (k)₃(1+m)/(q²+m)` sind mit `L ∈ [3, 9]` schon ab `m = 2` (`d = 14`) erfüllbar, für `m = 11` (`d = 77`) etwa mit Gewichten auf `L = 3` und `L = 9`. Ungeprüft, ob diese Verteilungen (4.1) erfüllen.

## 6. Messung: Überschuss nach Symbolmuster

`share_equal` = Anteil von `Σ_ij Σ_a δ_ij(a, a)` am gesamten Paarüberschuss `C(k, 2) · d`. Zufallsniveau `1/q = 0,143`. Bauplan: 1.

| Array | Δ | `δ` auf `a = b` | `δ` auf `a ≠ b` | Anteil gleich | Tripelüberschuss `aaa / aab / abc` | Verteilung `L` (größte Vielfachheit je Zeile) |
|---|---|---|---|---|---|---|
| Tabelle `CA(470; 3, 9, 7)` (ca-tools @ 35de174) | 127 | 628 | 3 944 | 0,137 | 197 / 3 805 / 6 666 | 2: 271, 3: 169, 4: 24, 9: 6 |
| Ansatz A `CA(595; 3, 9, 7)` | 252 | 1 274 | 7 798 | 0,140 | 413 / 7 679 / 13 076 | 2: 198, 3: 328, 4: 53, 5: 9, 7: 5, 8: 2 |
| nur die 252 Zusatzzeilen davon | | | | | | 2: 67, 3: 140, 4: 36, 5: 9 |

Häufigstes Wiederholungsmuster im Tabellen-Array: `(2, 2, 2, 2)` (235 von 470 Zeilen), also vier verschiedene doppelte Symbole statt eines vielfachen. Beide Arrays liegen beim Anteil auf Zufallsniveau; vom Bauplan (Anteil 1, ein Symbol mit `L ≥ 3`) sind sie weit entfernt. Einschränkung: „gleiches Symbol“ hängt von der Benennung je Spalte ab; gemessen wurde mit der vorliegenden Benennung (beim Tabellen-Array beliebig, bei Ansatz A die des RS-OA). Eine Optimierung über Umbenennungen wurde nicht gerechnet.

## 7. Belegart und Ergebnis

**Heuristische Suche erfolglos**, Abbruch nach Kriterium (Bestwert Δ = 252 > 0,9 · 127). Ursache konkret: Über dem RS-OA bleiben mindestens rund 756 fehlende Tripel `(a, b, c)` mit `a ≠ b` (gezählt, nicht bewiesen), und solche Lücken lassen sich nicht bündeln (exakt: höchstens 3 je Zeile im Rahmen C5, Kopfwerte 3–7 im Rahmen C2). Der Bauplan setzt aber voraus, dass Überschuss nur auf gleichen Symbolen anfällt. Positivkontrolle aus Zufallsstart nicht bestanden (Löser erreicht die Tabelle nicht); deshalb sagt der Lauf nichts über Existenz, nur über diese Bauart. Kein Array unter der Tabelle, keine Ablage in `results/`.

Rückbezug zur Theorie (D): Die Relaxation in R1 lässt `d ≈ 4q^{3/2}` zu, weil sie Paare `a ≠ b` exakt mit `q` ansetzen kann. Ganzzahlig über einem OA-Gerüst erzwingt die Nichtexistenz des `(q + 2)`-Bogens Lücken auf `a ≠ b`. Ein Ansatz für eine bessere Untergrenze wäre eine Ungleichung, die `Σ_{a≠b} δ_ij(a, b)` nach unten beschränkt. Das ist eine Einschätzung und nicht bewiesen.
