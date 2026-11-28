# Korrekturauftrag an Antigravity: PR `#54` nach dem Regel-2d-Gutachten

- **Stand:** 2026-11-28, ca. 21:15 MEZ. **Verfasser:** Claude (Prüferchat). **Freigabe:** Justus, 28.11.2026, 20:51 MEZ.
- **Branch:** `exp/phase9-biaffine-3d`, **Basis `192fb91`** (enthält `origin/main @ 9558681` und `docs/phase9/LITERATURE_CHECK_M3.md`).
- **Grundlage:** [`docs/openrouter/PHASE9_M3_REGEL2D_REVIEW_gpt-6.2-sol.md`](../openrouter/PHASE9_M3_REGEL2D_REVIEW_gpt-6.2-sol.md) (GPT 6.2 Sol, Batch `openrouter:batch-1795890706-gW0rE5xQVmBa3MzOP7aV`, geprüfter Stand `a5fff87`). Die vier `M3_*`-Dokumente sind zwischen `a5fff87` und `192fb91` unverändert (`git diff a5fff87 192fb91 -- docs/phase9/M3_*` leer); die Zeilenangaben unten beziehen sich auf `192fb91`.
- **Vorab nachgeprüft im Prüferchat:** `15/8 · 19^3 = 12860,625`; `91/68 + 20/27 = 2 + 145/1836`; `27525 + 4214 + 398 = 32137`; `143 · 25^3 / 81 = 27584,88`; im `q = 7`-Beispiel (K10.3) ist `x - y(x) mod 7` eine Permutation; alle 13 Tabellenwerte in `LITERATURE_CHECK_M3.md` §2 stimmen mit `ca-tools @ b689967` (lokal, Minimum über `k' >= k`, `v' >= v`) überein.

## 0. Leitplanken

- **Nur Text.** Keine Änderung an `data/`, `scripts/`, `verifiers/`, `.github/workflows/`, `results/`, `submission/`, `staging/`. Danach `git diff origin/main -- verifiers/ submission/ staging/ results/ data/phase8_baer/ results/phase8_baer/` leer.
- **Nichts löschen, was ein Ergebnis war; herabstufen.** Wo ein Beweis fehlt: Aussage als `[OFFEN]` oder „Rechnung/Solverwert, nicht zertifiziert“ kennzeichnen. Keine neuen mathematischen Behauptungen, keine neuen Konstruktionen.
- **Wortwahl nach Regel 4:** kein „exakt bewiesen“, „widerlegt“, „100 %“, „durchbrochen“ für Aussagen, die nur numerisch oder im LP-Modell gelten.
- **Keine Rechnungen nötig.** Falls doch etwas nachgerechnet wird: Positivkontrolle, Abbruchkriterium und Zeitgrenze vorher nennen.

## 1. Korrekturen

Kürzel: **A** = `M3_DETERMINISTIC_CONSTRUCTION_PROOF.md`, **B** = `M3_46_27_IMPROVEMENT_REPORT.md`, **C** = `M3_H2PLHH_OBSTRUCTION_REPORT.md`, **BRIEF** = `M3_REGEL2D_BRIEF.md`, **LIT** = `LITERATURE_CHECK_M3.md`. „Gutachten §…“ meint die Abschnitte der Sol-Datei.

### K1 — A §2.4, Satz 2 (Z. 113–147) — Gutachten A3

1. **Z. 141:** Die Optimierer-Angabe `e^* = floor((q+1)/5)` gilt erst für `q >= 4`. Bei `q = 3` ist `e^* = 0` nicht zulässig; einziges zulässiges `e` ist `1` mit `m_raw = 45`. Einschränkung ergänzen.
2. **Gleichstände ergänzen:** In den Restklassen `q ≡ 3, 4 (mod 5)` gibt es zwei Minimierer, sofern beide zulässig sind; Beispiel `q = 9`: `e = 1` und `e = 2` liefern beide `1323`. Begründung aus Gutachten A3 (Differenzformel mit `σ_q`) übernehmen.
3. **Z. 142, Fehlerterm:** Beim Beitrag `± 1/2` fehlt der Faktor `(e^* mod 2)`. Korrigieren.
4. **Beweis Z. 127–140:** In der Zeile „`(a, b, c) ∈ T ⟺ a + b + c = 0`“ die Voraussetzung `d ∈ D` ausdrücklich nennen.
5. **Z. 115, Überschrift:** „vollständig algebraisch bewiesen“ nur für die **Rohzählungen** (`|U|`, `AP3`, `m_raw`) stehen lassen. Einen Satz ergänzen: Die tatsächliche Listengröße `m_raw + pad_light + exh` setzt eine duplikatfreie Platzierung voraus; Satz 3 deckt nur `2e < q - 2` ab, für die übrigen Parameter fehlt ein Platzierungslemma `[OFFEN]`.
6. **BRIEF Z. 14:** „Für jedes `q >= 3`“ beim Optimierer auf `q >= 4` ändern (Bijektion und Rohformel bleiben für `q >= 3`).

### K2 — A §3, Satz 3 (Z. 167–189, 197) — Gutachten A4

1. **Z. 175–176, Hall-Bedingung:** „o. B. d. A.“ ersetzen durch die drei Paartypen `1P_ab`, `1P_ac`, `1P_bc` und den Zwischenschritt aus Gutachten A4.2 übernehmen: Bei geradem `q` kann die Zahl komplementärer Paare bei festem Symbol `e + 1` statt `e` sein; die beiden Mengen potenziell verbotener Symbole haben aber das Symbol `b = -a - c` gemeinsam (alle drei Differenzen gleich, in `E`), daher ist ihre Vereinigung höchstens `e + (e + 1) - 1 = 2e`. Rechnung in `Z_q`, nicht in der Charakteristik des Liftkörpers.
2. **Z. 182:** Die Klammer „`_max_bijection_gain` findet stets eine gültige Bijektion“ streichen oder als `[OFFEN]` kennzeichnen. Hall garantiert eine perfekte Zuordnung in `valid_adj`; dass die Routine sie findet (ein maximales Matching in `gain_adj` ist nicht automatisch erweiterbar), ist ein **Implementierungslemma**, das fehlt. Als neuen offenen Punkt „Builder-Garantie“ in die Liste Z. 191–198 aufnehmen.
3. **Z. 189, (S3):** „exakt gedeckt“ durch „mindestens einmal gedeckt“ ersetzen (ein Tripel kann auf mehreren `1P`-Geraden liegen).
4. **Z. 197, `[OFFEN 3]`:** Den Widerspruch zu `q = 5` beheben: `q = 5, e = 1` erfüllt `2e = 2 < 3 = q - 2` und ist von Satz 3 erfasst. Ergänzen: Der Fall `2e = q - 2` bei geradem `q` ist von Satz 3 nicht erfasst.

### K3 — A §4 (Z. 202–247) — Gutachten A5, B (Ω-Absatz)

1. **§4.1 und Tabelle Z. 240:** `46/27` und `49/27` sind exakte Optima eines **asymptotischen** LP, keine endlichen Untergrenzen. „für **alle** balancierten Light+Heavy-`x`-Geraden-Bauarten“ ersetzen durch „für Bauarten, die die LP-Annahmen erfüllen (Owner, Geradentypen, Bijektionen, getrennte Kostenrechnung)“. Ergänzen: Ein endliches `m < 49 q^3 / 27` ist kein Gegenbeispiel zu Satz 4.
2. **Z. 242:** „Tatsächliche Asymptotik … `19/10`“ ändern in „Rohasymptotik `m_raw(q, e^*)`; die tatsächliche Größe hängt an `P1`“.
3. **Z. 246, Ruzsa–Szemerédi-Absatz:** auf partielle lateinische Quadrate `T` mit **gleichmäßiger** Dichte `>= ρ > 0` einschränken; keine Schranke für allgemeines `R_3`. Ergänzen: `|U(T)| = Ω(q^3)` allein beweist keine Überlappung der komplementären Zylinder. Optional das direkte Argument aus dem Gutachten (fehlende `ab`- und `ac`-Paare bei festem `a` gleich `d_a`, Schnitt `sum_a d_a^2 >= s^2 q^3`) für echte PLS-Komplemente übernehmen.

### K4 — B §1.1 und §2.1, `3P`-Splitting (Z. 22–23, 39, 81) — Gutachten B

1. **Z. 39 und Z. 81:** „erhält 100 % `suff = 0`“ und „`-1` Punkt pro Split“ herabstufen. Richtig ist: Ersetzen eines Punkts durch drei kostet `+2`; die Einsparung `-1` entsteht nur, wenn zugleich drei **vorhandene** `U`-Vertreter an ihren Quellzellen entfernt werden. Dass das S0–S2 an den Quellzellen erhält (auch bei mehreren Entnahmen), ist ein fehlendes **Quellredundanzlemma** `[OFFEN]`. Der feste Verlustterm `2 · sum 1_H` folgt nicht allgemein.
2. **Z. 22–23 (und C Z. 14, 26, 35–36):** „Aggregat-Artefakt“/„widerlegt“ ersetzen durch: „Die Lösung des aggregierten LP ist im zeilen-gekoppelten LP nicht zulässig“. Ein engeres LP widerlegt nicht das Optimum des weiteren. Der lokale Dualtest (Belastung `13/12 > 1`) zeigt nur, dass das alte Dual für die erweiterte Matrix nicht gilt.

### K5 — B §1.2, `B1_full` (Z. 42–47) — Gutachten B

Herabstufen auf: Unter zwei Voraussetzungen liefert **diese unveränderte Substitution** asymptotisch keine Verbesserung gegenüber `2 q^3`. Die Voraussetzungen als `[OFFEN]` nennen: (i) welche 2D-`M(R)`-Listen beim Einsetzen die 3D-Paar- und Tripelabdeckung erhalten; (ii) ob die Phase-8-Untergrenze für genau diese Ersatzlisten gilt. Dazu: Satz C.1 aus Phase 8 lautet asymptotisch `(91/68) p^2 - O(p)` und gilt für ungerade Primzahlen `p` (siehe `docs/phase8/NOTIZ_4_UNTERGRENZEN_C1_C2.md`). Rechnung `91/68 + 20/27 = 2 + 145/1836` bleibt.

### K6 — B §1.3 (Z. 49–52) — Gutachten Konsistenz

„exakt“ bei `m_raw / q^3 = 2 - s + (5/2) s^2` durch „führender Ausdruck“ ersetzen; endliche Terme stehen in A §2.4. Beispiel ergänzen: `q = 9, e = 1` ergibt exakt `1323 / 729 = 49/27`.

### K7 — B §2.1, `k`-Block (Z. 74–98) — Gutachten B

1. **Z. 74–77:** Die Formel `(2 - 1/k + 2/k^2) q^3 - (1 - 1/k) q^2` als **Rohzählung** kennzeichnen, vorausgesetzt ein vollständiger interner lateinischer Block je Off-Diagonalblock und `k | q`. `4 | q` umfasst unter Primzahlpotenzen nur Zweierpotenzen.
2. **Z. 98, Fazit:** „Die reale Führungskonstante sinkt deterministisch … auf `<= 15/8`“ ersetzen durch „Rohformel `15/8` für `4 | q`; tatsächliche Führungskonstante und der Fall `k ∤ q` offen (`P3`)“.
3. **Z. 95, `q = 23`:** `22701 + 199 - 53 = 22847`, nicht `22849`. Zahl korrigieren oder die zwei fehlenden Punkte in der Tabelle ausweisen.
4. **Z. 94–96 gegen A §2.4:** Die alten `m_det`-Werte weichen ab (`q = 19`: B `12899` / A `12928`; `q = 23`: `23036` / `22978`; `q = 25`: `29705` / `29618`). Lauf, Parameter und Commit je Wert kennzeichnen.

### K8 — B §2.2 (Z. 110–116) — Gutachten B, Liste Punkt 4

1. **Z. 115:** „`49/27` ist auch innerhalb von reinem `suff = 0` durchbrochen“ ersetzen durch „endlicher Wert `1319 < 1323 = (49/27) · 9^3`; kein Widerspruch zum asymptotischen LP (K3.1)“.
2. Die ausschließliche Zuschreibung des Gewinns an Splitting und die Notwendigkeit großskaliger Umbauten als **Vermutung** kennzeichnen.

### K9 — B §3.2 und LIT §2 (Tabellenabgleich) — Gutachten Konsistenz

1. Die `k'`-Abweichungen zwischen B §3.2 und BRIEF/LIT entstehen aus der Konvention: B nennt das **kleinste**, LIT das **größte** `k'` mit dem Tabellenminimum; die `N`-Werte sind gleich (Prüferchat: 13/13 gegen `ca-tools @ b689967`). Konvention in beiden Tabellen in einem Satz angeben.
2. B §3.2 Spalte „`check_m3=0` (nicht ausgerollt)“ auf den heutigen Stand bringen (Dual-Verify-Status wie in BRIEF §3), mit Verweis auf den späteren Lauf.

### K10 — C, Obstruktionen (ganzes Dokument) — Gutachten C1–C3

1. **Z. 6, Kopf:** „drei unabhängige, exakt bewiesene `Ω(q^3)`-Obstruktionen“ ersetzen durch „notwendige Zeilenbedingungen und bedingte Kosten für bestimmte Blockmuster der Familie `H_2P_L_HH`; Solver-LP-Werte ohne Zertifikat“. Keine Aussage über allgemeines `R_3`, alle `suff = 0`-Listen oder additive Mehrkosten.
2. **Obstruktion 1 (Z. 26–36):** Die Zeilenungleichung bleibt. Einheiten vereinheitlichen (`2q/3` pro Spalte bzw. `2/3` nach Division durch `q`). `s <= 1/3` nur für **gleich breite, überlappungsfrei gekoppelte** Blöcke auf derselben Zeile. `1879/1053` und `49/27`: entweder primalen und dualen Vektor je LP-Variante angeben oder als „Solverwert, nicht zertifiziert“ kennzeichnen. Bei `s = 1/3` heißt „nutzlos“ nur „kein niedrigerer Zielwert“.
3. **Obstruktion 2 (Z. 38–39, Tabelle Z. 58):** Die Eindeutigkeit der degenerierten Partition ist falsch. Gegenbeispiel aus Gutachten C2 übernehmen: `|A| = |B| = |C| = 2`, `A = A_1 ⊔ A_2`, `E_ab = A_1 × B`, `E_ac = A_2 × C`, `E_bc = ∅`. Der Deckel `1/2` ist nicht hergeleitet (Gegenrechnung bei Heavy-Größe 6: Quote mindestens `19/36 > 1/2`); als `[OFFEN]` („quantitatives Überlappungslemma fehlt“) kennzeichnen. Der Verweis auf einen Beweis in B §1.1 existiert nicht; streichen. Herleitung für `38/81` fehlt; ergänzen oder als offen markieren.
4. **Obstruktion 3 (Z. 41–47):** `pad(a_0) >= q^2/3` nur als **Bilanz** unter den Inventarannahmen aus Gutachten C3 (kein erneutes Verwenden, kein `3P` mit zwei Light-Symbolen, nur die `1P_LL`-Zeilen) formulieren; ein einzelner Block erzwingt `Ω(q^2)`, `Ω(q^3)` erst bei `Ω(q)` betroffenen Ownern. Z. 47 „verteilt man `b_u` …“: Für ein **festes** Paar fällt nicht jedes `α ≠ 0` aus; Gegenbeispiel `q = 7`, Blockbreite 5, `v = 0`, `y(x) = (0,4,3,2,1,0,4)`, `α = -1` (Typ 2 erfüllt). Entweder als Aussage über alle `c_v` aggregiert kennzeichnen oder streichen.
5. **Z. 87 und Z. 91:** `27525` ist nicht „exakt“ der LP-Wert (`143 · 25^3 / 81 = 27584,88`). Die Schlussbilanz `27525 + 4214 + 398 = 32137` passt nicht zu `31373`; Überschneidungen oder entfernte Punkte ausweisen, sonst Zahl korrigieren. Das Wort „addieren“/„additiv“ streichen.
6. **Kopfzeile Z. 4:** Basis `0686d85` belassen, aber in BRIEF zuordnen (K11.1).

### K11 — BRIEF (Z. 1–74)

1. **Z. 3:** Basis aktualisieren (Commit nach diesen Korrekturen) und die Basen der Dokumente auflisten: A `0d6e9f5`, B `00c3653`, C `0686d85`; Regel-2d-Prüfstand `a5fff87`.
2. **Z. 35, `P1`:** Die Folgerung „damit `m_det(q) < 2q^3 - q^2` bzw. `< 15/8 q^3` für alle `q >= 7`“ ist falsch. Ersetzen: Aus `exh + pad_light = o(q^3)` folgt für die Bandfamilie höchstens ein **eventueller** Gewinn gegenüber `2 q^3 - q^2`; gegenüber `15/8 q^3` folgt nichts, weil die Rohkonstante `19/10 > 15/8` ist (A-Tabelle: `q = 19` mit `12928 > 12860,625`). Für die `k`-Block-Familie ist eine eigene Nettofehlerrechnung nötig.
3. **Z. 37, `P3`:** erweitern um Blockbilanz und Platzierungsinvarianten für `k ∤ q`; Gleichstände beim Rohminimum und den erfassten Fall `q = 5, e = 1` getrennt nennen.
4. **Z. 38, `P4`:** nach Erzeuger und Prüflauf trennen (A: `full-bg3` bis `q = 17` für acht Ordnungen; C: nur bis `q = 13`). Hinweis: Ein korrekter `suff`-Check impliziert nach Lemma 1 die Gültigkeit; der direkte Check ist Implementierungskontrolle.
5. **Neue offene Punkte aufnehmen:** Builder-Garantie (K2.2), Quellredundanzlemma (K4.1), `B1_full`-Anschlusslemmata (K5), Platzierungslemma außerhalb Satz 3 (K1.5), LP-Zertifikate in C (K10.2), Überlappungslemma für den Deckel `1/2` (K10.3).
6. **Checkliste §1:** Haken nach Gutachten setzen: tragfähig Satz 1, Lemma 1, Rohzählungen, Satz 4 (asymptotisch); übrige mit Verweis auf K-Nummer.

### K12 — LIT `LITERATURE_CHECK_M3.md`

1. **Z. 24–26:** Prüfen, dass nur die **Rohformel** `15/8` genannt wird und keine tatsächliche Führungskonstante; `P1` gemäß K11.2 nachziehen.
2. **Z. 61:** Regel-2d-Status ändern: „durchgeführt (GPT 6.2 Sol, 28.11.2026, mit Beanstandungen; Korrekturen K1–K11)“.
3. Konvention für `k_table` nennen (K9.1). Keine Zahl, kein Basis-Commit und keine `P1`-Aussage darf dem korrigierten Stand von A, B, C, BRIEF widersprechen.

### K13 — STATUS.md und docs/RUN_LOG.md

Eintrag `P9-M3-REGEL2D-KORR` (Datum, Basis, K1–K12 erledigt/offen, Belegart „Argument mit offenen Lemmata“). Den Phase-9-Abschnitt in `STATUS.md` so formulieren, dass kein Satz aus A–C als vollständig bewiesen dasteht, der im Gutachten als LÜCKE oder FALSCH markiert ist.

## 2. Abnahme (Prüferchat)

- Jede K-Nummer im HANDOVER mit Datei und Zeile der Änderung, oder als `[OFFEN]` begründet.
- Suche im Diff: keine verbleibenden Fundstellen für „exakt bewiesen“ (C Kopf), „100% `suff=0`“, „durchbrochen“, „widerlegt“ (in Bezug auf LP-Werte), „additiv“ (C §3).
- `git diff 192fb91 -- data/ scripts/ verifiers/ .github/ results/` leer.
- `sha256sum -c verifiers/SHA256SUMS` 3/3; `data/phase9_m3/SHA256SUMS` alle OK.
