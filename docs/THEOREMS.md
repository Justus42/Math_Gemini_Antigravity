# Satzregister (`docs/THEOREMS.md`)

Eine Zeile je Aussage. Die Spalte **Belegart** übernimmt den Stand aus der Fundstelle; dieses Register stuft nichts hoch oder herab. Bei Abweichung gilt die Fundstelle. Stand: `main @ a02814b` (29.11.2026).

Die Gültigkeit der gemeldeten und gelisteten Arrays hängt an keiner Zeile dieses Registers: Jedes Array ist für sich mit beiden Verifiern geprüft ([`RULES.md`](../RULES.md) §3). Die Aussagen erklären die Bauart, verallgemeinern sie über gerechnete Fälle hinaus oder begrenzen sie.

Abkürzungen: **Dok. A** = [`phase9/M3_DETERMINISTIC_CONSTRUCTION_PROOF.md`](phase9/M3_DETERMINISTIC_CONSTRUCTION_PROOF.md), **Dok. B** = [`phase9/M3_46_27_IMPROVEMENT_REPORT.md`](phase9/M3_46_27_IMPROVEMENT_REPORT.md), **Dok. C** = [`phase9/M3_H2PLHH_OBSTRUCTION_REPORT.md`](phase9/M3_H2PLHH_OBSTRUCTION_REPORT.md), **BRIEF** = [`phase9/M3_REGEL2D_BRIEF.md`](phase9/M3_REGEL2D_BRIEF.md), **Sol** = `openai/gpt-6.2-sol` über OpenRouter als unbeteiligtes Modell (Regel 2d).

## 1. Modell `M(R)`, `k = q + 2`

| Name | Aussage in einem Satz | Geltungsbereich | Belegart | Fundstelle | benutzt in |
| --- | --- | --- | --- | --- | --- |
| Aussage A | Ist `M(R)` ein `CA(m; 2, q+2, q)`, dann ist der Lift `L_t(R)` ein `CA(m · q^(t-2); t, q+2, q)` (hinreichend; Variante A' mit Symbolabbildung `pi` für `v < q`). | Primzahlpotenz `q`, `2 <= t <= q + 2`; A' für `2 <= v <= q` | Argument, zweimal von Sol gelesen ohne Befund; für `q = 5, 7, 8, 9` und einzelne `t` nachgezählt | [`PHASE7_T2_REDUCTION.md`](PHASE7_T2_REDUCTION.md) §3 (A), §11.1 (A'), §14.4; [`THIRD_MODEL_REVIEW_PHASE7.md`](THIRD_MODEL_REVIEW_PHASE7.md) | jeder Lift mit `scripts/phase7_lift.py`: PR `#91`, Phase-8-Pakete; Formel Phase 8 ([`PHASE8_UEBERSICHT.md`](PHASE8_UEBERSICHT.md) Zeile 5) |
| Lemma J | Trifft `A ⊂ F_q^2` jede nicht-waagerechte Gerade und genau `m` Waagerechte, dann `|A| >= q + m - 1`. | jede Primzahlpotenz `q`, jede Symbolklasse `A_s`, `B_s` | Argument aus Jamison / Brouwer–Schrijver, von Sol als korrekt gelesen; an `52` Listen gezählt, `0` Verletzungen. Literatur: Blokhuis–Brouwer (1986) nur sekundär über Bartoli u. a. Result 3.11 | [`phase8/NOTIZ_3_UNTERGRENZE_BAER.md`](phase8/NOTIZ_3_UNTERGRENZE_BAER.md) §2.1, §2.3, §9; [`LITERATURE_CHECK_PHASE8.md`](LITERATURE_CHECK_PHASE8.md) §3 | Satz U (b); Satz C.1 (`e_{5a}`, `e_{5b}`); Satz C.2 (`c_{2X}`, `c_{2Y}`) |
| Satz U | Jede gültige Vertreterliste hat `|R| >= q^2 + q·sqrt(q)·(sqrt(q) - 1)/(sqrt(q) + 1)`. | Primzahlpotenz `q`, `v = q`; für `v < q` nur die schwächere Form aus Notiz 3 §9 | Argument, von Sol gelesen (Schritte a–d korrekt für `v = q`); an `25` Listen mit `v = q` gezählt, `0` Verletzungen; exakt entschieden nur `q = 2` | Notiz 3 §2.2, §2.3, §9 | Aussage U'; Vergleichswert `L(q)` in Notiz 4 Tab. 4.1/4.2 |
| Aussage U' | Unter den Voraussetzungen von Satz U gilt `|R| >= q^2 + (q^2 - q)/(sqrt(q) + 2)`. | wie Satz U | Argument (Gemini), vom Erzeuger nachgerechnet, von Sol als korrekt gelesen; an `72` Listen gezählt, `0` Verletzungen | Notiz 3 §2.4, §9 | Spalte `L'(q)` in Notiz 4; Satz C.2 verschärft sie bei Quadraten |
| Satz C.1 | Für ungerade Primzahlen `p` ist `|R|` mindestens das Minimum über `(h_a, h_b, U, V, t_11)` des Maximums von acht Termen `e_1, …, e_6`; asymptotisch `|R| >= (91/68) p^2 - O(p)`. Untergrenze für `|R|` im Modell, **nicht** für `CAN`. | ungerade Primzahl `p`, `v = p`; nicht `v < p` | informelles Argument; von Sol gelesen („trägt mit Lücke“ in der Asymptotik), Reparatur eingearbeitet und von Claude Fable gegengelesen (Bericht nicht im Repo); endliche Formel `p <= 101` ausgewertet, gegen alle `v = p` Listen `0` Verletzungen; kein formaler Beweis | [`phase8/NOTIZ_4_UNTERGRENZEN_C1_C2.md`](phase8/NOTIZ_4_UNTERGRENZEN_C1_C2.md) §2, Tab. 4.1; [`scripts/phase8_bounds_c1_c2.py`](../scripts/phase8_bounds_c1_c2.py); [`openrouter/PHASE8_NOTIZ4_REVIEW_gpt-6.2-sol.md`](openrouter/PHASE8_NOTIZ4_REVIEW_gpt-6.2-sol.md) | Vergleich der Primzahl-Listen (Notiz 4 Tab. 4.1); `B1_full`-Rechnung in Dok. B §1.2 (`P9`) |
| Satz C.2 | Für Quadrate `q = n^2` ist `|R| >= q^2 + min E(k_A, k_B, h_A, h_B)`, insbesondere `|R| >= q^2 + q^(3/2) - (9/8) q` ohne Fehlerterm. Untergrenze für `|R|` im Modell, **nicht** für `CAN`. | Quadrat einer Primzahlpotenz, `v = q`; nicht `q = 8, 27, 32, …`, nicht `v < q` | wie Satz C.1; ausgewertet für `q = 4..81`, gegen alle `v = q` Listen und die Baer-v3-Werte `0` Verletzungen | Notiz 4 §3, Tab. 4.2 | Vergleich der Baer- und Spur-Listen (Notiz 4 Tab. 4.2) |

## 2. Modell `M_3(R_3)`, `k = q + 3` (Phase 9)

| Name | Aussage in einem Satz | Geltungsbereich | Belegart | Fundstelle | benutzt in |
| --- | --- | --- | --- | --- | --- |
| M3 Satz 1 (Übersetzungssatz) | `M_3^(t)(R_3)` ist genau dann ein `CA(|R_3| · q^(t-3); t, q+3, q)`, wenn `R_3` die Bedingungen Typ 0–3 erfüllt; `check_m3(full-bg3) = 0` reicht für alle `t`. | Primzahlpotenz `q`, `3 <= t <= q` | Argument; Sol: tragfähig; Gate 0 und an den dual-verifizierten Arrays geprüft | Dok. A §1.2; BRIEF §1 A | jeder Lift mit `scripts/phase9_m3_lift.py`; die 13 Phase-9-Zellen |
| M3 Lemma 1 | Die körperunabhängige Bedingung `suff = 0` (`(S0)`–`(S3)`) impliziert `check_m3(full-bg3) = 0`. | jede Primzahlpotenz `q` | Argument; Sol: tragfähig | Dok. A §1.3; BRIEF §1 A | Satz 3; Prüfungen `suff = 0` in Dok. A und Dok. B §2.1 |
| M3 Satz 2 | Rohzählungen: `Phi` ist bijektiv auf `U`, `AP3(q, q-e)` und `m_raw(q, e)` haben geschlossene Formen, `e* = floor((q+1)/5)` minimiert `m_raw` mit `m_raw = (19/10) q^3 - (4/5) q^2 + O(q)`; die tatsächliche Listengröße `|R_3| = m_raw + pad_light + exh` setzt duplikatfreie Platzierung voraus. | Rohzählungen: `q >= 3`, `1 <= e <= floor((q-1)/2)`, Minimierung ab `q >= 4`; Listengröße nur unter Satz 3 (`2e < q - 2`) bzw. `P7` | Rohzählungen (1)–(3): algebraisches Argument, Sol: tragfähig, für `q = 5..49` nachgerechnet; Teil (4): bedingt, offen `P7` | Dok. A §2.4; BRIEF §1 A | Rohasymptotik `19/10` in Dok. A §4.2; `m_det`-Werte in `STATUS.md` |
| M3 Satz 3 | In jedem Schritt der Light+Heavy-Platzierung existiert eine kollisionsfreie Fortsetzung (Hall), also `suff = 0`. | Primzahlpotenz `q >= 5`, `1 <= e` mit `2e < q - 2` | Argument nach Ergänzung tragfähig (Sol, Korrektur K2); Implementierungslemma offen (`P6`); numerisch fehlerfrei bis `q = 25` | Dok. A §3; BRIEF §1 A | Gültigkeit der deterministischen Listen `R3_q*_fullbg3_det_*` (zusätzlich direkt geprüft) |
| M3 Satz 4 | Im asymptotischen Light+Heavy-`x`-Geraden-LP sind `46/27` (frei) und `49/27` (ohne `3P` in `LLL/LLH`) exakte rationale Optima mit Dualzertifikat. Keine endliche Untergrenze für `|R_3|` oder `CAN`. | nur die ausgeschriebenen asymptotischen LPs | primal und dual in `Fraction`-Arithmetik geprüft; Sol: tragfähig für diese LPs | Dok. A §4.1, §4.2; BRIEF §1 A | Abgrenzung in Dok. B §1, Dok. C §1 |

## 3. Offene Lemmata `P1`–`P11` (Phase 9)

Zuordnung der Marken `[OFFEN n]` in Dok. A zu den `P`-Nummern des BRIEF (aus Dok. A, „Explizite Liste aller offenen Prüfpunkte“, und BRIEF §2):

| `[OFFEN n]` in Dok. A | `P` im BRIEF |
| --- | --- |
| `[OFFEN 1]` | `P1` |
| `[OFFEN 2]` | `P2` |
| `[OFFEN 3]` | `P3` |
| `[OFFEN 4]` | `P4` und `P5` |
| `[OFFEN 5]` | `P6` |
| `[OFFEN 6]` | `P7` |
| — | `P8`–`P11` (nur in Dok. B und Dok. C) |

| Name | Aussage in einem Satz | Geltungsbereich | Belegart | Fundstelle | benutzt in |
| --- | --- | --- | --- | --- | --- |
| P1 (= `[OFFEN 1]`) | Der Nettofehler `exh(q) + pad_light(q)` ist `o(q^3)`. | Bandfamilie aus Dok. A, `q -> ∞` | offen; numerisch bis `q = 25` (10 Ordnungen) | Dok. A §3 (Liste der Prüfpunkte); BRIEF §2 | tatsächliche Führungskonstante von `m_det` und der `k`-Block-Familie (Dok. B §2.1) |
| P2 (= `[OFFEN 2]`) | Die Light-Slots lassen sich ohne Auffüllung füllen (`pad_light = 0`). | `q >= 9` | offen; numerisch `0` für 10 Ordnungen, `2` bei `q = 8` (A) und `q = 23` (B) | Dok. A §3; BRIEF §2 | Listengröße `m_det` |
| P3 (= `[OFFEN 3]`) | Rundungs-, `k ∤ q`- und Suchreduktions-Randfälle erhalten Blockbilanz und Platzierungsinvarianten. | alle Restklassen `q mod 3, 5, k` | offen; rechnerisch geprüft `q <= 25` | Dok. A §3; BRIEF §2 | `k`-Block-Familie, `construct_best` |
| P4 (= `[OFFEN 4]`, Teil) | Die numerischen Prüfgrenzen je Erzeuger sind vollständig ausgewiesen (`check_m3 = 0` bis `q = 17`, darüber nur `suff = 0`). | Erzeuger A und B | offen als Prüfgrenze; Rechnungen dokumentiert | Dok. A §3; BRIEF §2 | Aussagen über `q = 19, 23, 25` |
| P5 (= `[OFFEN 4]`, Teil) | Externe Prüfung nach Regel 2c und 2d sowie CI-Lauf. | Phase 9 | laut BRIEF erledigt (Abnahme K1–K13 auf `9d8e992`, Lauf `46191417356`); Regel-2c-Restliste offen | BRIEF §2; [`phase9/LITERATURE_CHECK_M3.md`](phase9/LITERATURE_CHECK_M3.md) | Freigabe einer Meldung |
| P6 (= `[OFFEN 5]`) | `_max_bijection_gain` findet stets eine perfekte Zuordnung in `valid_adj` (Builder-Garantie). | Satz 3, `2e < q - 2` | offen; numerisch fehlerfrei bis `q = 25` | Dok. A §3 (Satz 3 Schritt 3); BRIEF §2 | M3 Satz 3 |
| P7 (= `[OFFEN 6]`) | Die Platzierung bleibt duplikatfrei auch außerhalb von Satz 3, insbesondere bei `2e = q - 2` (gerades `q`). | `1 <= e <= floor((q-1)/2)` außerhalb `2e < q - 2` | offen | Dok. A §2.4 (4), §3; BRIEF §2 | M3 Satz 2 (4) |
| P8 | Gleichzeitige Entnahmen von `U`-Quellvertretern beim `3P`-Splitting erhalten `(S0)`–`(S2)` (Quellredundanzlemma). | Ansatz 1, Dok. B | offen; nach Splitting `suff = 0` für `q = 7..25` geprüft | Dok. B §2.1; BRIEF §2 | Einsparung durch `3P`-Splitting |
| P9 | `B1_full`-Anschlusslemmata: (i) welche 2D-Listen beim Einsetzen 3D-Abdeckung erhalten, (ii) Satz C.1 gilt für genau diese Ersatzlisten. | ungerade Primzahlen `p` | offen; Rechnung `91/68 + 20/27 = 2 + 145/1836` geprüft | Dok. B §1.2; BRIEF §2 | Abgrenzung `B1_full` gegen `49/27` |
| P10 | Vollständige zeilen-gekoppelte LP-Zertifikate für `46/27`, `1879/1053`, `49/27` sowie ein allgemeines Inventar- und Kostenlemma. | Dok. C | offen; Werte sind Solverwerte ohne Zertifikat | Dok. C §2; BRIEF §2 | Bedingungen 1 und 3 in Dok. C |
| P11 | Quantitatives Überlappungslemma mit Deckel `<= 1/2` für `HHH`-Zylinder und Herleitung von `38/81`. | Dok. C | offen; Gegenbeispiele im Zylindermodell (`|H| = 2`, `|H| = 6`) | Dok. C §2 (Bedingung 2); BRIEF §2 | Bedingung 2 in Dok. C |
