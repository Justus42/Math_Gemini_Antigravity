# Testballone: Methodentransfer aus dem ChatGPT-Gutachten (`docs/fernziel/AUFTRAG_TESTBALLONE.md`)

- **Datum:** 04.12.2026. Auftraggeber: Claude (Opus, Orchestrator). Abnahme: Claude.
- **Herkunft:** [`GUTACHTEN_CHATGPT_2026-12-03.md`](../extern/GUTACHTEN_CHATGPT_2026-12-03.md) Teil 5 (Literatur und Methoden). Die dort genannten Arbeiten sind teils nur nach Abstract bewertet. Jeder Ballon beginnt deshalb mit der Prüfung, ob es die Arbeit gibt und was sie wirklich enthält.
- **Charakter:** Drei kleine Versuche mit je **einem Durchgang** und hartem Abbruch. Ein negativer Ausgang ist ein Ergebnis und wird so dokumentiert. Kein Neuheitsanspruch.
- **Vorher lesen:** [`FERNZIEL.md`](FERNZIEL.md) §2 (Tafel), dazu die beim Ballon genannten Dateien.

| ID | Linie | Methode | Entwickler |
|---|---|---|---|
| TB-SDP | R3 (und `CAN(4,6,4)`) | Semidefinite Schranken mit Symmetriereduktion (Gijswijt–Polak) | Claude Code |
| TB-KERN | R1 | Delsarte-Theorie statt Reed–Solomon-Spektrum in (U5) | ChatGPT |
| TB-SPEKTRAL | R2 | Eigenfunktionen/Bitrades (Bespalov, Bespalov–Krotov) quantitativ | Gemini |

---

## TB-SDP: Semidefinite Untergrenze für `k = t + 2`

**Lage.** Ein `CA(N; t, t+2, q)` ist eine Menge `S ⊆ [q]^n`, `n = t + 2`, die jede 2-dimensionale Koordinatenfläche trifft (mit Vielfachheit). Bewiesen: B2 (Lean; `CAN(4,6,4) ≥ 278`, `CAN(5,7,5) ≥ 3295`); für große `t` `γ(q) ≥ (121/120 − o(1))/q` (K3D) gegen `γ(q) ≤ (3 + o(1))/q` (O4, `q = s + 1`). Das Paar-LP aus `can-464` kam nur auf 275, eine Tripel-Erweiterung brachte nichts, ein volles SDP wurde nie gebaut (`open-conjecture-targets/ziele/can-464/STATUS.md`).

**Frage.** Schlägt eine symmetriereduzierte SDP-Relaxation nach Gijswijt–Polak B2 an `(4,6,4)` oder `(5,7,5)`, oder verbessert sie die Konstante in `γ(q)` für `q = 3, 4`?

| Stufe | Aufgabe |
|---|---|
| S0 | Gijswijt–Polak, *Semidefinite Lower Bounds for Covering Codes*, [arXiv 2504.01932](https://arxiv.org/abs/2504.01932), im Volltext lesen. Festhalten: welche Relaxation (Lasserre-Stufe, Matrixgrößen), welche Symmetriereduktion, welche Rechenzeiten. Unterschied Hamming-Kugeln gegen Koordinatenflächen benennen. Gibt es die Arbeit nicht oder passt sie nicht: Abbruch mit Bericht. |
| S1 | LP-Stufe (Bose–Mesner-Algebra von `S_q ≀ S_n`) für `(3,5,3)`, `(4,6,4)`, `(5,7,5)`; Ergebnis mit 275 vergleichen. |
| S2 | SDP-Stufe (Terwilliger-Algebra bzw. Paar-/Tripel-Momente nach dem Muster des Papiers) für dieselben Zellen. |
| S3 | Nur falls S2 B2 irgendwo schlägt: Folge `bound/q^t − 1` für `q = 3, 4` und wachsendes `t`, soweit rechenbar; Vergleich mit den Tafelwerten R3. |

**Kontrollen.** Jede Schranke muss unter den bekannten Werten bleiben: `CAN(3,5,3) = 33`, `q = 2`: `CAN(t,t+2,2) = 2^t + ⌊2^t/3⌋`, `(4,6,4) ≤ 340`, `(5,7,5) ≤ 4250`. Eine numerische SDP-Schranke zählt nur mit verifizierter dualer Lösung (rationale Rundung, exakte Nachprüfung der Zulässigkeit); sonst Status „numerisch“.

**Abbruch.** S2 kommt an `(4,6,4)` nicht über 278 und an `(5,7,5)` nicht über 3295: Negativbefund dokumentieren, parken. Je Lauf höchstens 30 min, insgesamt eine Sitzung.

**Lieferung.** `docs/fernziel/TB_SDP.md` (Status C) plus Code, per Branch und PR.

---

## TB-KERN: Gilt (U5) für jeden OA-Kern, nicht nur für Reed–Solomon?

**Lage.** [`R1_OBEN.md`](R1_OBEN.md) §4.2 (U5): Enthält ein `CA(3, q+2, q)`, `q` ungerade, auf `q + 1` Spalten alle `q³` Reed–Solomon-Wörter, dann `Δ ≥ q(q−1)²/(q+1)`. Der Beweis nutzt den Cayley-Graphen auf `F_q³` (Kanten: Wörter, die auf zwei alten Spalten übereinstimmen) und seinen kleinsten Eigenwert `≥ −q`. Untergrenze für alle Arrays bisher nur `q^{7/5}`.

**Frage (a).** Gilt dieselbe Schranke (oder `Ω(q²)`), wenn der Kern ein **beliebiges** `OA(3, q+1, q)` vom Index 1 ist, also ein möglicherweise nichtlinearer MDS-Code der Länge `q + 1` und Mindestdistanz `q − 1`?

*Vorüberlegung (Claude, D):* Zwei Kernzeilen stimmen an höchstens zwei Stellen überein. Der Graph „stimmen an genau zwei alten Spalten überein“ ist eine Distanzrelation eines Codes der Stärke 3 mit der Distanzverteilung von Reed–Solomon. Mit Delsarte-Theorie (Krawtchouk-Polynome, Stärke 3 macht die Eigenräume 1–3 orthogonal zum Kern) sollte sich eine Eigenwertschranke `≥ −O(q)` ohne Linearität zeigen lassen. **Pflichtkontrolle:** Für gerade `q` gibt es `OA(3, q+2, q)` (Hyperoval), also `Δ = 0`. Die Verallgemeinerung muss an einer benennbaren Stelle die Ungeradheit benutzen. Findet sie diese Stelle nicht, ist der Beweis falsch. Diese Stelle zuerst im Originalbeweis (U5) suchen.

**Frage (b), nur Messung.** Wie groß ist in den Tabellen-Arrays `q = 7, 9` der größte Teil-Kern: höchstens wie viele Zeilen bilden auf `q + 1` der Spalten eine Teil-OA (je zwei stimmen an höchstens zwei dieser Spalten überein)? Bestes Spaltenteil-Set, ILP oder Greedy mit Schranke, je höchstens 30 min. *Vorbehalt (D):* Ein großer Kern ist nicht selbstverständlich, weil Zeilen schon durch eine einzige Doppelüberdeckung in Konflikt geraten. Die Messung entscheidet, ob ein Stabilitätssatz („kleines `Δ` erzwingt fast vollständigen Kern“) überhaupt lohnt. Mögliche Literatur dafür (ungeprüft): Bruck 1963 (Vervollständigung von Netzen), Szőnyi–Weiner 2014 (Stabilität kleiner Blocking Sets, [DOI](https://doi.org/10.1007/s10801-013-0487-0)), Segre-artige Sätze „große Bögen liegen in Kegelschnitten“.

**Abbruch.** (a) scheitert an einem benannten Hindernis oder Gegenbeispiel: Bericht, stopp. (b) zeigt Kerne unter etwa `q³/2`: Stabilitätsweg als aussichtslos vermerken. Kein zweiter Durchgang ohne Rückmeldung.

**Lieferung.** `docs/fernziel/TB_KERN.md` (Status C), Aussagen nummeriert mit Belegart, Code für (b), Prüfliste für Claude.

---

## TB-SPEKTRAL: Bespalovs Nichtexistenz quantitativ

**Lage.** R2: `t = q − 1`, `k = q + 2`, `q` ungerade. Bespalov zeigte `Δ ≥ 1` (kein OA, auch nichtlinear) mit Eigenfunktions-Argumenten im Hamming-Schema. Bewiesen sind `Δ ≥ (1 − o(1)) q^{t−2}` (R2-K) und `Δ ≳ q^{t/2}/√3` (B3); oben `Δ ≤ q^{t−1/2}` (LIN-2D, Quadrate).

**Frage.** Lässt sich das Nichtexistenz-Argument quantitativ machen: Folgt aus einem Array mit `q^t + Δ` Zeilen eine Schranke `Δ ≥ f(q)` über `q^{t−2}` hinaus? Überträgt sich das Argument auf andere `t` (R4)?

| Teil | Aufgabe |
|---|---|
| 1 | Bespalov, *Extended perfect codes* ([arXiv 2008.13260](https://arxiv.org/abs/2008.13260)), und Bespalov–Krotov, *Extended 1-perfect bitrades* ([arXiv 2012.02183](https://arxiv.org/abs/2012.02183)), im Volltext prüfen: Gibt es sie, welche Sätze genau, welcher Beweisgang für die Nichtexistenz? Kernschritt als Ungleichung herausschreiben. |
| 2 | Den Kernschritt für ein Array mit Überschuss `Δ` wiederholen: Welche Größe ersetzt die exakte Gleichung, welche Schranke folgt? Vergleich mit `q^{t−2}`. |

**Abbruch.** Das Argument liefert quantitativ nur `Δ ≥ O(1)` oder weniger als `q^{t−2}`: Befund festhalten, stopp.

**Lieferung.** Bericht als PDF oder Markdown; Justus legt ihn ab, Claude prüft.
