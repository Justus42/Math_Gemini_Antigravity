# Feld: Blockaden und Brücken (`docs/FELD.md`)

Keine Pflichtlektüre; bei Theorie- und Ideenarbeit lesen ([`AGENTS.md`](../AGENTS.md) §1). Stand 30.11.2026. Nur aus dem Repo und den Übergabenotizen zusammengetragen, nichts aus dem Gedächtnis. Ansatz-IDs: [`ANSAETZE.md`](ANSAETZE.md).

Belegart je Zeile:
- **Primärquelle gelesen**: die Fundstelle im Repo wurde für diese Zeile selbst gelesen.
- **sekundär**: nur über das Register ([`THEOREMS.md`](THEOREMS.md)), einen Kopf oder eine Notiz.
- **Einschätzung**: eigene Formulierung oder Angabe einer Übergabenotiz ohne Text im Repo.

## 1. Blockaden

Spalte „Schwierigkeit / Nutzen“: Einschätzung von Fable (30.11.2026), keine Belegart. `P1`–`P11` sind nicht bewertet, weil Dok. A–C dafür nicht gelesen wurden. **Prüfschulden** (keine neue Mathematik nötig): `BL-B`, `BL-11-15`, `BL-AHX`, `BL-DRAT`. Alle anderen Zeilen sind mathematisch offen.

| ID | fehlende Aussage | was sie freischaltet | bisher versucht | Schwierigkeit / Nutzen | Belegart |
|---|---|---|---|---|---|
| BL-PRIM | Leitkonstante von `min |R|` bei Primzahlen `p`, `v = p`, im Intervall `[91/68, 7/5]` | exakter Stand von `M(R)` für Primzahlen | `TH-PRIM`, `P7-LISTE` | hoch / gering: Lücke 4,4 %, beide Seiten ausgereizt; nur Modell | sekundär (THEOREMS §0) |
| BL-QUAD | ~~Konstante `c` in `[1, 7/4]`~~ **Fenster geschlossen bis auf `O(q)` (01.12.):** `c = 1` durch `LIN-2D` (`q^2 + q^(3/2) - q^(1/2)`) und Satz C.2 (`q^2 + q^(3/2) - (9/8) q`). Offen nur der Term in `q`: `min |R| - q^2 - q^(3/2)` zwischen `-(9/8) q` und `-q^(1/2)` | exakter Wert für Quadrate | `TH-QUAD`, `BAER-FENSTER`, `Q16-HYBRID`, `LIN-2D` | mittel / gering: Lücke `q - s` Zeilen (6, 12, 20 bei `q = 9, 16, 25`); obere Seite bewiesen (LIN-2D, #111); hängt nur noch an Satz C.2 (informell) | sekundär (THEOREMS §0, Aussage LIN-2D) |
| BL-REST | Untergrenze für `|R|` bei Primzahlpotenzen, die weder Primzahl noch Quadrat sind (`q = 8, 27, 32, …`) | Einordnung der Spur-Listen `q = 27` | keiner | mittel / gering: Satz C.1 ohne die Primzahl-Schranke nachbauen | sekundär (Geltungsbereich Satz C.1, C.2) |
| BL-CAN | Jede Untergrenze für `CAN(t, q+2, q)` aus dem Modell; das Register sagt nichts über `CAN` | Aussagen über `CAN` statt über `M(R)` | [`LITERATURE_CHECK_CAN_QPLUS2.md`](LITERATURE_CHECK_CAN_QPLUS2.md) (nur Literatur) | sehr hoch / hoch: das Modell sagt nichts über fremde Arrays; anderer Weg im Projekt can-464 | sekundär (THEOREMS §0) |
| BL-OA | Existenz nichtlinearer `OA(q^t; t, q+2, q)` für `q = 11, 13, 17, 19`, `t = 4..6` (linear ausgeschlossen) | Untergrenze `q^t + 1` für diese Zellen | Literaturkarte | sehr hoch / hoch: laut Literaturkarte in den gelesenen Quellen offen | Primärquelle gelesen (Schluss von `LITERATURE_CHECK_CAN_QPLUS2.md`) |
| BL-LIFT | Aussage A (Liftsatz) formal bewiesen, z. B. in Lean | Konstruktionszertifikat statt ausgerolltem Array: Liste `R`, Stärke-2-Prüfung von `M(R)`, Satz. Betrifft `P8-REST` (12 Zellen, Abstände bis 27 %) | Argument, zweimal von Sol gelesen; nachgezählt nur `q <= 9` | niedrig bis mittel / hoch: elementare Interpolation; offen ist, ob ca-tools den Weg annimmt | Einschätzung (Fable 30.11.); Belegart von Aussage A: sekundär (THEOREMS §1) |
| BL-B | Gegenlesung von Aussage B (Umkehrung des Lifts, Primzahl `q`) durch Fable | Notwendigkeit der `M(R)`-Bedingung als Satz | `RICHTUNG` (Fable 30.11., ungelesen) | niedrig / mittel: mit `RICHTUNG` eine Seite; gäbe zugleich die Fassung für Primzahlpotenzen | sekundär (THEOREMS §1) |
| BL-11-15 | Nachrechnung von Aussage 1.1 (Präzisierung ungelesen), 1.5 und der Untergrenze im Skelett | Belegart der Satz-C-Ketten | Sol-Lesung (Stand `b71b035`) | niedrig / mittel: Lesearbeit | sekundär (THEOREMS §1) |
| BL-AHX | Dritt-Lesung: `L_t(R)` ist für Primzahl `q` ein `A(H, X)` mit `r = t - 2` | Einordnung gegen Özbudak–Potapov; Weg für `P8-REST` | `AHX`; Urteil (3), Manuskript fehlt | niedrig bis mittel / mittel: hängt am fehlenden Manuskript | sekundär (`LITERATURE_CHECK_OZBUDAK_POTAPOV.md`) |
| BL-DRAT | DRAT-Zertifikate für `q = 4` im Repo | Teil (3) von Wert `q = 4` mit Zertifikat | Gegenprobe ohne Zertifikat (CaDiCaL, Glucose) | niedrig / gering: Rechenzeit und Ablage | sekundär (THEOREMS §1) |
| P1 | `exh(q) + pad_light(q) = o(q^3)` | tatsächliche Führungskonstante von `m_det` und der `k`-Block-Familie | numerisch bis `q = 25` | nicht bewertet | sekundär (THEOREMS §3) |
| P2 | `pad_light = 0` für `q >= 9` | exakte Listengröße `m_det` | numerisch 10 Ordnungen | nicht bewertet | sekundär (THEOREMS §3) |
| P3 | Randfälle (`q mod 3, 5, k`, `k ∤ q`) erhalten Blockbilanz und Invarianten | `k`-Block-Familie für alle `q` | geprüft `q <= 25` | nicht bewertet | sekundär (THEOREMS §3) |
| P6 | `_max_bijection_gain` findet stets eine perfekte Zuordnung | M3 Satz 3 ohne Implementierungsvorbehalt | numerisch bis `q = 25` | nicht bewertet | sekundär (THEOREMS §3) |
| P7 | Duplikatfreie Platzierung außerhalb `2e < q - 2` (gerades `q`, `2e = q - 2`) | M3 Satz 2 (4) | keiner | nicht bewertet | sekundär (THEOREMS §3) |
| P8 | Quellredundanzlemma: gleichzeitige `3P`-Entnahmen erhalten `(S0)`–`(S2)` | Einsparung durch `3P`-Splitting allgemein | `suff = 0` für `q = 7..25` | nicht bewertet | sekundär (THEOREMS §3) |
| P9 | `B1_full`-Anschlusslemmata (3D-Abdeckung beim Einsetzen; Satz C.1 für Ersatzlisten) | `(2 + 145/1836) p^3` für `M_3` | Rechnung der Konstante | nicht bewertet | sekundär (THEOREMS §3) |
| P10 | Zeilen-gekoppelte LP-Zertifikate für `46/27`, `1879/1053`, `49/27`; Inventar- und Kostenlemma | Bedingungen 1 und 3 in Dok. C | `M3-H2PLHH` | nicht bewertet | sekundär (THEOREMS §3) |
| P11 | Überlappungslemma mit Deckel `<= 1/2` für `HHH`-Zylinder; Herleitung `38/81` | Bedingung 2 in Dok. C | Gegenbeispiele im Zylindermodell | nicht bewertet | sekundär (THEOREMS §3) |
| BL-HEBB | Erklärung, warum `k = q + 3` ab `t = 4` rund 1,86 statt 1,39–1,74 kostet | Ziele bei `k = q + 3` | `HEBBAR` | niedrig bis mittel / mittel: Kandidat `RICHTUNG` (Richtungsmenge wächst bei `k = q + 3` von `t = 3` auf `t = 4`); Test: Stufe 1 von `M3-TSPEC` | Einschätzung (Übergabenotiz 30.11.) |
| BL-SPIEL | Modell für Arrays ohne Zeilenspielraum (gut 80 % der Tupel genau einmal getroffen) | Untergrenzen für Streichung und Umbau | `RED-T3`, `OHNE-SPIEL` | mittel / unklar: Frage noch nicht scharf gestellt | Primärquelle gelesen (Zahl, `REDUNDANZ_T3.md` §1); Frage: Einschätzung |

## 2. Brücken

„benutzt“ nur mit Fundstelle. „denkbar“ sind Vorschläge von GPT 6.2 Sol (30.11.2026, [`openrouter/FELD_RICHTUNG_REVIEW_gpt-6.2-sol.md`](openrouter/FELD_RICHTUNG_REVIEW_gpt-6.2-sol.md) §4): **Spekulation**, nichts davon geprüft.

| Gebiet | Methode | wo im Repo benutzt | Status | Belegart |
|---|---|---|---|---|
| Codierungstheorie | Reed–Solomon / Bush-OA, Nebenklassen des Kerncodes (CKRS Lemma 3.3) | Gerüst aller Lifts: [`PHASE7_T2_REDUCTION.md`](PHASE7_T2_REDUCTION.md), [README](../README.md) §1 | benutzt | sekundär (README, Kopf) |
| Endliche Geometrie | Blockierende Mengen in `AG(2, q)` / `PG(2, q)` (Jamison, Brouwer–Schrijver, Bruen, Blokhuis) | Lemma J, Satz U, Aussage 1.1, Satz C.1, C.2 ([`THEOREMS.md`](THEOREMS.md) §1) | benutzt | sekundär (THEOREMS) |
| Endliche Geometrie | Baer-Unterebenen, Rédei-Mengen, Spur-Mengen | Klassen in `M(R)`: [`phase8/NOTIZ_3_UNTERGRENZE_BAER.md`](phase8/NOTIZ_3_UNTERGRENZE_BAER.md), Satz B2, Kreislemma | benutzt | sekundär (THEOREMS, README) |
| Graphentheorie | Kantenfärbung nach König | Aussage 1.3 ([`PHASE8_ARGUMENTE.md`](PHASE8_ARGUMENTE.md) §1.3) | benutzt | sekundär (THEOREMS) |
| Graphentheorie | Heiratssatz von Hall | M3 Satz 3 (Dok. A §3) | benutzt | sekundär (THEOREMS) |
| Zahlentheorie | Charaktersummen | Aussage 1.4, Formel (a) | benutzt | sekundär (THEOREMS) |
| Wahrscheinlichkeit | Erwartungswert und Varianz einer hypergeometrischen Größe | Aussage 1.4, Obergrenze | benutzt | sekundär (THEOREMS) |
| Optimierung | Rationale LPs mit Dualzertifikat | M3 Satz 4 (Dok. A §4) | benutzt | sekundär (THEOREMS) |
| Extremale Kombinatorik | Ruzsa–Szemerédi-Barriere | Abgrenzung in Dok. A §4.2 | benutzt | Primärquelle gelesen (Schluss Dok. A) |
| Logik / SAT | CP-SAT, DRAT, CaDiCaL, Glucose | Phase-7-Listen; Wert `q = 4` ([`phase8/q4_min22/NOTIZ.md`](phase8/q4_min22/NOTIZ.md)) | benutzt | sekundär (THEOREMS, RUN_LOG) |
| Gruppen | Orbits unter `PGL(2, q)` | PR #88 ([`LITERATURE_CHECK_PGL_CCL.md`](LITERATURE_CHECK_PGL_CCL.md)) | benutzt | sekundär (Kopf) |
| Perfekte Hashfamilien | CPHF, Hyperebenen-Büschel | Phase 9B ([`phase9/CPHF_T6_EINREICHUNG.md`](phase9/CPHF_T6_EINREICHUNG.md)) | benutzt | sekundär (Kopf) |
| Algebraische Kombinatorik | Semidefinite Schranken aus dem Hamming-Assoziationsschema für beliebige Arrays nahe `q^t` (zielt auf `BL-CAN`) | — | denkbar | Spekulation (Sol) |
| Designtheorie | Stärke-3-Schnitte als Laguerre-Ebenen behandeln (zielt auf `BL-OA`) | — | denkbar | Spekulation (Sol) |
| Additive Kombinatorik | Inverse Sätze für kleine Differenzmengen auf die schweren Mengen in `P11` | — | denkbar | Spekulation (Sol) |
| Probabilistische Hypergraphentheorie | Fast-Matching per Nibble für `P1`, `P2` | — | denkbar | Spekulation (Sol) |

## 3. Nutzen außerhalb

| Gebiet | möglicher Nutzen | Fundstelle | Belegart |
|---|---|---|---|

| Endliche Geometrie (Blocking Sets, lineare Mengen, polychromatische Färbungen) | Kern von `M(R)` ohne CA-Sprache: zwei Färbungen einer Punkt-Multimenge von `AG(2, q)` mit je `q` Farben, jede Farbklasse trifft jede nichtwaagerechte Gerade, alle Farbpaare kommen vor. Für `q = s^2` ist der Kegel über einer Baer-Unterebene optimal (LIN-2D; Untergrenze Astra für `s >= 32`, ungeprüft). Nähe zu Bai (linienpolychromatische Färbungen) und Szőnyi/Blokhuis/Ball/Polverino (kleine Blocking Sets, lineare Mengen). Deep Research (02.12.): nicht gefunden, nur verwandte Stränge (disjunkte Blocking Sets, Baer-Partitionen, Färbungen von `PG(2, q)`); Überschuss `qs - s` ist ein Effekt der `AG(2, q)`-Einbettung | [LIN2D_BEWEIS_codex](extern/LIN2D_BEWEIS_codex.md), [ASTRA_C2_LESEVERMERK](extern/ASTRA_C2_LESEVERMERK.md), [DR_GEOMETRIE](extern/DR_GEOMETRIE_2026-12-02.md) | Einschätzung; Recherche Gemini, Fundstellen nicht nachgelesen |
| Verwandte Nebenklassen-Konstruktionen (CPHF, Überdeckungscodes, Özbudak–Potapov) | Methode übertragbar: Projektionskerne über Teilkörpern plus Blocking-Set-Schranken; LIN-2D/LIN-3D zeigen, wann Teilkörper-Linearität hilft (2D) und wann nicht (3D, Typ 3) | [LIN3D_codex](extern/LIN3D_codex.md) | Einschätzung |
| Praxis (Software-Tests) | keiner: `q >= 9`, `t >= 3`, wenige Prozent weniger Zeilen | — | Einschätzung |

**Einordnung `k = q + 2` bei Quadraten (02.12.2026, mit Justus):** Ergebnis im Modell sauber und klein, kein Durchbruch; über `CAN(t, q + 2, q)` sagt es nichts. Einreichungen in dieser Spalte gelten als abgeschlossen (bessere Werte nur über andere Bauarten). Restfälle `3 <= s < 32` nur mit geringer Priorität; größere Reichweite hätten Primzahlen (führende Konstante offen: `91/68` gegen `17/12`) und Bauarten außerhalb des Modells.
