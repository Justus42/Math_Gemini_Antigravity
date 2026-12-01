# Richtungsmengen: wovon die Stärke `T` eines Lifts abhängt (`docs/RICHTUNGSMENGEN.md`)

- **Stand:** 30.11.2026, Claude Fable (Zweitprüfer, Theorie). Kein Array, nichts nach außen.
- **Belegart insgesamt:** Argument (Fable), einmal von einem unbeteiligten Modell gelesen (GPT 6.2 Sol, 30.11.2026, [`openrouter/FELD_RICHTUNG_REVIEW_gpt-6.2-sol.md`](openrouter/FELD_RICHTUNG_REVIEW_gpt-6.2-sol.md)): §1 trägt, §2 und §3 tragen mit je einer Lücke, die unten berichtigt ist. Zahlen gerechnet mit [`scripts/pruefer/richtungsmengen.py`](../scripts/pruefer/richtungsmengen.py). Kein formaler Beweis.
- **Einordnung:** Für `k = q + 3` ist §1 der Sache nach der Übersetzungssatz (M3 Satz 1) in anderer Schreibweise; `directions_and_normals()` in `scripts/phase9_m3_lift.py` rechnet dieselben Mengen. Neu gegenüber dem Register sind nur §2 (Aussage B für Primzahlpotenzen) und die Sättigungstabelle in §3.

## 1. Aussage R (Tiefe `r`)

Voraussetzung durchweg: `r <= T <= q`. Zeilen des Lifts: Polynome `P` vom Grad `<= T - 1` über `F_q`, ausgewertet an allen `x`, dazu `r` Zusatzspalten, deren Werte nur von den obersten `r` Koeffizienten `u(P)` abhängen (über die Liste `R`). Alle `q^(T-r)` unteren Koeffizienten kommen vor. `r = 2` ist `M(R)`, `r = 3` ist `M_3`.

Für eine Menge `J` von `j` Zusatzspalten und Werte `lambda` sei `A_(J, lambda)` die Menge der `u`, die in `R` mit diesen Werten vorkommen. Für eine `(T - j)`-Teilmenge `S` von `F_q` sei `m_S = prod (x - s)` und `V_S` der von `u(m_S), u(x m_S), …, u(x^(j-1) m_S)` aufgespannte Unterraum von `F_q^r`.

**Aussage R.** Der Lift hat Stärke `T` genau dann, wenn für jedes `j = 0, …, r`, jedes `J`, jedes `lambda` und jede `(T - j)`-Teilmenge `S` die Menge `A_(J, lambda)` jede Nebenklasse von `V_S` trifft.

**Begründung.** Die Polynome mit vorgegebenen Werten auf `S` sind `P_0 + m_S · g` mit `deg g <= j - 1`. Ihre obersten Koeffizienten durchlaufen genau eine Nebenklasse von `V_S`; über alle Wertevorgaben kommt jede Nebenklasse vor, weil `P_0` (Grad `<= T - j - 1`) die übrigen `r - j` Koordinaten frei belegt. Liegt ein `u` der Nebenklasse mit den verlangten Zusatzwerten in `R`, dann legen die Werte auf `S` die unteren Koeffizienten fest, und diese Zeile steht im Lift.

**Folgerung.** `V_S` hängt von `S` nur über die elementarsymmetrischen Funktionen `e_1(S), …, e_(r-1)(S)` ab. `j = 0` verlangt jedes `u`, `j = r` jede Wertekombination der Zusatzspalten; beides hängt nicht von `T` ab. Von `T` hängen nur die Typen `0 < j < r` ab, und zwar über die Menge der Werte `(e_1, …, e_(r-1))` auf den `(T - j)`-Teilmengen.

## 2. Tiefe 2 (`k = q + 2`): Aussage B für Primzahlpotenzen

Hier ist nur `j = 1` von `T` abhängig. `V_S` ist die Gerade mit Richtung `(-e_1(S), 1)` in den Koordinaten `(c, d)`. Die Bedingung lautet: Jede Klasse `A_a`, `B_b` trifft jede Gerade mit Richtung `(-sigma, 1)`, `sigma` aus `Sigma_(T-1)` = Menge der Summen von `T - 1` verschiedenen Elementen von `F_q`.

**Summenlemma.** Für die 15 Körper `q = 3, 4, 5, 7, 8, 9, 11, 13, 16, 17, 19, 23, 25, 27, 32` und alle `1 <= h <= q - 1` ist `Sigma_h = F_q`, außer für gerades `q` mit `h = 2` oder `h = q - 2`; dort fehlt genau die Summe `0`. Für `p ∤ h` folgt `Sigma_h = F_q` allgemein durch Verschieben von `S`. Für `p | h` gibt Sol einen Beweis für alle `q` (Vereinigungen von Nebenklassen einer `F_p`-Geraden, für `p = 2` und `h ≡ 2 mod 4` eine Nullsummenmenge der Größe 6 in einem vierdimensionalen Unterraum); von Fable Schritt für Schritt nachvollzogen, deckt sich mit der Rechnung. Das Lemma gilt damit für jede Primzahlpotenz, mit genau den genannten Ausnahmen.

**Folgerung.** Für `2 <= T <= q` ist die Bedingung an `R` dieselbe wie bei `T = 2`, also „`M(R)` hat Stärke 2“. Damit gelten Aussage A und Aussage B für jede Primzahlpotenz, nicht nur für Primzahlen. Ausnahme: gerades `q` mit `T = 3` oder `T = q - 1`. Dort ist die Richtung `(0, 1)` nicht verlangt, die Bedingung ist echt schwächer, und Aussage B ist falsch. Gegenbeispiel (Sol): `R = {(c, d, a = c, b = d)}`; der Lift hat `q^T` Zeilen und ist ein OA, `M(R)` hat keine Stärke 2. Das sind genau die Fälle, in denen **diese Lift-Familie** ein `OA(q^T; T, q+2, q)` enthält (Hyperoval und sein Dual). Über OAs außerhalb der Familie sagt das nichts; ob es dort nichtlineare gibt, ist die offene Frage `BL-OA` in [`FELD.md`](FELD.md).

**Bedeutung.** Innerhalb des Modells mit zwei Zusatzspalten gibt es für kein `T` außerhalb der Ausnahmen eine kürzere Liste, als `M(R)` erlaubt. Die Fenster aus [`THEOREMS.md`](THEOREMS.md) §0 begrenzen also die ganze Lift-Familie.

## 3. Tiefe 3 (`k = q + 3`): Sättigung

Typ 1 hängt an den Paaren `(e_1, e_2)` der `(T - 1)`-Teilmengen, Typ 2 an denen der `(T - 2)`-Teilmengen. Anzahl verschiedener Paare (Primzahlen, gerechnet):

| `q` | `h = 1` | `2` | `3` | `4` | `5` | `6` | von |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 5 | 5 | 10 | 10 | 5 | | | 25 |
| 7 | 7 | 21 | 28 | 28 | 21 | 7 | 49 |
| 11 | 11 | 55 | 110 | 110 | 121 | 121 | 121 |
| 13 | 13 | 78 | 169 | 169 | 169 | 169 | 169 |

Abgleich mit der Zählung in [`phase9/M3_TSPEC_MESSUNG.md`](phase9/M3_TSPEC_MESSUNG.md) (zwei Programme des Repos): Typ 1 (`|D1|`, `h = T - 1`) 9/9 gleich, vorhergesagt. Typ 2 (`|N2|`, `h = T - 2`) 9/9 gleich, erst nach der Zählung zugeordnet.

**Lesart.** `tspec` und `full-bg3` fallen zusammen, sobald beide Spalten `h = T - 1` und `h = T - 2` gesättigt sind: bei `q = 13` genau für `5 <= T <= 11` (gesättigt sind `h = 3, …, 10`; Berichtigung nach Sol, vorher stand „ab `T = 5`“). Bei `q = 7` wird nie gesättigt. Das erklärt, dass die Zahl der Bedingungen von `T = 3` auf `T = 4, 5` steigt und dann gleich bleibt. Mehr Paare heißt nicht, dass die frühere Richtungsmenge enthalten ist: `(0, 0)` kommt bei `h = 1` vor, bei `h = 2` nicht. Es erklärt nicht die Zahl `1,86`; dafür fehlt eine Untergrenze für `|R_3|` aus diesen Bedingungen.

## Nicht geprüft

- Aussage R und die Folgerungen sind einmal gelesen (Sol), nicht formal bewiesen. Sols Beweis des Summenlemmas ist nur von Fable nachvollzogen.
- §3 nur für Primzahlen gerechnet (`q = 8, 9` fehlen).
- Der Fall `v < q` (Symbolabbildung) ist nicht behandelt.
