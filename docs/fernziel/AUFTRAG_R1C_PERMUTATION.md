# Auftrag R1-(c): Streuung des Paarüberschusses (`docs/fernziel/AUFTRAG_R1C_PERMUTATION.md`)

- **Datum:** 04.12.2026. Auftraggeber: Claude (Fable, Orchestrator). Entwickler: **ChatGPT**. Abnahme: Claude (nicht der Entwickler).
- **Tafelzeile:** R1, „Untergrenze, superlinear“ und „Methodengrenze“ ([`FERNZIEL.md`](FERNZIEL.md) §2, Teilfragen 2 und 5).
- **Vorher lesen:** [`R1_GEGENLESE_K_CLAUDE.md`](R1_GEGENLESE_K_CLAUDE.md) §2 und §4, [`R1_BAUPLAN_TEST.md`](R1_BAUPLAN_TEST.md) §5–§7, (4.1) in [`R1_KOPPLUNG_SUPERLINEAR.md`](R1_KOPPLUNG_SUPERLINEAR.md).
- **Status dieses Dokuments:** Auftrag. Alles unter §2 ist Vorüberlegung von Claude, **ungelesen (C bzw. D)**, und gehört zur Prüfaufgabe.

## 1. Frage

`A` sei ein `CA(q³ + d; 3, k, q)`, `k = q + 2`, `q` ungerade. `n_ij(a,b) = q + δ_ij(a,b)`, `δ ≥ 0`, `Σ_{a,b} δ_ij(a,b) = d`.

Die fraktionale Gegenkonstruktion (`d ≈ 4 q^{3/2}`) legt den ganzen Paarüberschuss auf eine Permutation je Spaltenpaar (nach Umbenennung: auf `a = b`). Der Bauplan-Test fand ganzzahlig das Gegenteil: Überschuss auf `a ≠ b` lässt sich nicht bündeln.

**Muss in echten Arrays der Paarüberschuss wesentlich außerhalb jeder Permutation liegen, und wie breit muss er gestreut sein?** Maße, invariant unter Umbenennung `φ = (φ_i)`, `φ_i ∈ S_q`:

- `Ω(A) := C(k,2)·d − max_φ Σ_{i<j} Σ_{φ_i(a) = φ_j(b)} δ_ij(a,b)` (global, eine Benennung für alle Spalten);
- `Ω_loc(A) := Σ_{i<j} (d − max_{π ∈ S_q} Σ_a δ_ij(a, π(a)))` (je Paar getrennt), `Ω_loc ≤ Ω`;
- Streubreite `w`: kleinste Zahl von Permutationen je Spaltenpaar, die zusammen mindestens die Hälfte von `d` tragen (oder ein besseres Maß, siehe §2.3).

## 2. Vorüberlegungen (Claude, ungelesen)

**2.1 Grenzfall `Ω = 0` (C).** Sei die Benennung so, dass `δ_ij(a,b) = 0` für alle `i ≠ j`, `a ≠ b`. Dann:

1. Jedes nicht konstante Tripel kommt an jedem Spaltentripel genau einmal vor (aus `n_ij(a,b) = q = Σ_c n_ijl(a,b,c)`).
2. `δ_ij(a,a) = n_ijl(a,a,a) − 1 =: m(a)` hängt nicht von `i, j, l` ab; `e_i(a) = m(a)`, `Σ_a m(a) = d`.
3. Zwei Zeilen, die an mindestens 3 Stellen übereinstimmen, tragen dort alle dasselbe Symbol.
4. Mit `b_L(a)` = Zahl der Zeilen mit genau `L` Einträgen `a`: `Σ_L L(L−2)(L−k)·b_L(a) = 0`, also `(k−1)·b_1(a) = Σ_{3 ≤ L ≤ k−1} L(L−2)(k−L)·b_L(a)`.
5. Schnitt `(j, σ)`: Die `q² − 1` Punkte `(i, a)`, `i ≠ j`, `a ≠ σ`, bilden mit den Zeilen des Schnitts und den Spaltenklassen einen linearen Raum mit Punktgrad höchstens `q + 1`.
6. Parität: Für eine Zeile `r` und `(c, c')` an `(i, j)` mit `c ≠ c'`, `c ≠ r_i`, `c' ≠ r_j` stimmen die `q` Zeilen mit `(c, c')` zusammen an genau `q` weiteren Stellen mit `r` überein. `q` ungerade erzwingt eine Zeile mit ungerader Übereinstimmung: genau 1, oder mindestens 3 und dann nach 3. einfarbig.

Nenne ein solches Objekt `𝒟(q, m)`. Für `k ≤ q + 1` existiert es trivial (OA plus konstante Zeilen). Für `k = q + 2`, `q` ungerade: offen.

**2.2 Eine Permutation reicht als Maß wohl nicht (D).** Die konvexe Mischung von `w` umbenannten Kopien des fraktionalen Zeugen erfüllt alle Projektionsbedingungen (linear) und hat den Überschuss auf `w` Permutationen. In (4.1) sinkt `H(r) = Σ_J m_J(r_J)` etwa um den Faktor `w`; grob gerechnet bleibt der Zeuge zulässig mit `d ≈ C·w·q^{3/2}`. Schon `w = 2` gibt `Ω ≈ ½·C(k,2)·d` bei `d = O(q^{3/2})`.

**2.3 Gleichmäßige Streuung kostet `q²` (D).** Das Gleichmaß auf `[q]^k` hat `H(r) ≈ d/6`, `S(r) ≈ d`; (4.1) verlangt dann `d ≥ (3/8 − o(1))·q²`. Vermutung: mit Streubreite `w` erzwingt die Relaxation `d ≳ w·q^{3/2}`; ein ganzzahliger Satz `w ≥ q^β` gäbe den Exponenten `3/2 + β`, bei `β = 1/2` die Ordnung der Obergrenze.

## 3. Stufen

| Stufe | Aufgabe | Ergebnisform |
|---|---|---|
| S0 | §2.1 prüfen. Existiert `𝒟(q, m)` für `k = q + 2`, `q` ungerade? Exakt für `q = 3` (`k = 5`, alle `N ≤ 45`; insbesondere: hat ein `CA(33; 3, 5, 3)` `Ω = 0`?), `q = 5` nur falls in 30 min entscheidbar. Dann Beweisversuch allgemein (Hinweise 4–6; Einbettungssätze für lineare Räume nahe einer projektiven Ebene). | Satz mit Beweis, oder Beispiel als Datei, oder „offen“ |
| S1 | Messung: `Ω_loc / (C(k,2)·d)` (Zuordnungsproblem je Paar, exakt) und beste gefundene globale Benennung für die Tabellen-Arrays `(3,5,3)`, `(3,7,5)`, `(3,9,7)`, `(3,11,9)` aus `ca-tools`; dazu die Verteilung von `δ_ij` (größte Zelle, Zahl der Zellen `> 0`). | Tabelle, Code |
| S2 | §2.2 und §2.3 exakt: Mischzeuge für `w = 2` mit rationaler Arithmetik wie in der Gegenlese §2; Relaxationsschranke `d ≥ F(q, w)` oder Gegenzeuge. Passendes Streumaß festlegen. | Lemma oder Gegenbeispiel |
| S3 | Kern: untere Schranke für die Streuung echter Arrays (`Ω`, `w` oder das Maß aus S2) in Abhängigkeit von `q`, `d`; Robustfassung von S0. | Satz, Teilresultat oder benanntes Hindernis |
| S4 | Kopplung S2 + S3: neue Untergrenze für `Δ(3, q+2, q)` mit Exponent über `7/5`, Ziel über `3/2`. | Zeile für die Tafel, Status C |

## 4. Kontrollen und Abbruch

- **Positivkontrolle S0/S1:** `OA(q³; 3, q+1, q)` (Reed–Solomon) plus `m` konstante Zeilen, Spalten zufällig umbenannt: Messung muss `Ω_loc = 0` liefern; der Löser aus S0 muss dieses Objekt für `k = q + 1` finden.
- **Negativkontrolle S1:** gleichverteilte Zufallszeilen dazu: Anteil außerhalb der besten Permutation nahe `1 − 1/q` des Zusatzüberschusses.
- **Abbruch, jeweils mit Bericht:** (i) `𝒟(q, m)` existiert für unendlich viele ungerade `q` mit `d = O(q^{3/2})`: Frage in dieser Form verneint. (ii) S2 liefert einen fraktionalen Zeugen mit `d = O(q^{3/2})` für `w → ∞`: der Weg über die Streuung bricht die Methodengrenze nicht. (iii) S3 ohne Ansatz nach einem vollen Durchgang: Hindernis benennen, parken.
- **Budget:** S0–S2 ein Durchgang mit eigener Rechnung (je Rechnung höchstens 30 min); S3–S4 ein Durchgang. Kein zweiter Durchgang ohne Rückmeldung.

## 5. Lieferung

Eine Datei `docs/fernziel/R1_C_STREUUNG.md` (Status C): Aussagen nummeriert, je Aussage Belegart (bewiesen / gerechnet / Einschätzung), Code und Rechenwerte dabei, offene Lücken ausdrücklich. Kein Neuheitsanspruch. Fehler in §2 bitte zuerst melden.
