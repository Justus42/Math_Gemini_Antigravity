# Phase 9 / PR #54 — Regel-2d-Prüfmappe (`M_3(R_3)`, `k = q + 3`, `3 <= t <= q`)

- **Branch / Stand:** `exp/phase9-biaffine-3d` (PR `#54`, Korrekturstand K1–K13 nach Regel-2d-Gutachten GPT 6.2 Sol [PR `#62`]; Basis-Commits der Einzelberichte: A `0d6e9f5`, B `00c3653`, C `0686d85`; Regel-2d-Prüfstand `a5fff87`; Literaturabgleich `192fb91`; Merge `origin/main @ 35d2739`; Abnahme K1–K13 durch Prüferchat auf `9d8e992`; PR `#54` gemergt als `main @ 5e6cb51`; CI-Lauf `46191417356` `3/3 PASS`), Datum `2026-11-28`, Nachtrag `2026-11-29`.
- **Zweck:** Selbsttragende Prüfliste für einen unabhängigen Prüfer-Chat / ein unbeteiligtes Drittmodell nach [`RULES.md`](../../RULES.md) Regel 2d. **Status:** Erstprüfung durch `openai/gpt-6.2-sol` am `2026-11-28` durchgeführt (**mit Beanstandungen**, Wortlaut in [`PHASE9_M3_REGEL2D_REVIEW_gpt-6.2-sol.md`](../openrouter/PHASE9_M3_REGEL2D_REVIEW_gpt-6.2-sol.md)); Korrekturen K1–K13 gemäß [`M3_REGEL2D_KORREKTURAUFTRAG.md`](M3_REGEL2D_KORREKTURAUFTRAG.md) eingearbeitet und vom Prüferchat auf `9d8e992` abgenommen (28.11.2026; gemergt mit PR `#54` als `main @ 5e6cb51`). Kompaktvermerk Regel 2c in [`LITERATURE_CHECK_M3.md`](LITERATURE_CHECK_M3.md) (Restliste offen). **Belegart: Argument mit offenen Lemmata; keine Ablage in `results/`, keine Außenwirkung.**
- **Verifier-Integrität (READ-ONLY):** `sha256sum -c verifiers/SHA256SUMS` `3/3 OK`, `git diff origin/main -- verifiers/` leer, `python3 verifiers/test_verifiers.py` `23/23 PASS`, `data/phase9_m3/SHA256SUMS` `22/22 OK`.

---

## 1. Prüfstand der Aussagen (Checkliste nach Regel-2d-Gutachten GPT 6.2 Sol)

Legende: `[x]` = im Gutachten als `TRAGFÄHIG` beurteilt; `[ ]` = im Gutachten mit Lücke/Beanstandung versehen, korrigiert/herabgestuft (Verweis `K1`–`K10`) und/oder mit offenen Lemmata (`P1`–`P11`).

### A. [`M3_DETERMINISTIC_CONSTRUCTION_PROOF.md`](M3_DETERMINISTIC_CONSTRUCTION_PROOF.md) (Basis `0d6e9f5`; `scripts/phase9_m3_lift.py`, `scripts/phase9_m3_construct.py`)
- [x] **Satz 1 (Übersetzungssatz, §1.2 — `TRAGFÄHIG`):** `M_3^(t)(R_3)` ist genau dann ein `CA(|R_3| q^(t-3); t, q+3, q)`, wenn `R_3` die Bedingungen Typ 0–3 über `(D_1^(t), N_2^(t))` (`tspec`) erfüllt; `check_m3(full-bg3) = 0` (`D_1 = N_2 = F_q^2`) impliziert Gültigkeit für alle `3 <= t <= q` (inkl. `t = 3`, `g = 0`; beide Charakteristiken und Primzahlpotenzen).
- [x] **Lemma 1 (§1.3 — `TRAGFÄHIG`):** Körperunabhängige hinreichende Bedingung `suff = 0` (`(S0)`–`(S3)`: volle `x,y,z`-Punkte, volle `z`-Ebenen für Typ 1, volle `x`-Geraden für Typ 2, volle `(a,b,c)`-Tripel) impliziert `check_m3(full-bg3) = 0` für jede Primzahlpotenz `q`.
- [x] **Satz 2, Rohzählungen (§2.4 (1)–(3) — `TRAGFÄHIG`, Korrekturen `K1`):** Für jedes `q >= 3` und `1 <= e = q - r <= floor((q-1)/2)` ist `Phi` bijektiv auf `U` (mit `d_1 in D`, auch für gerades `q`), `AP3(q, q-e) = q^2 - 3qe + kappa(q,e) - q + e`, `m_raw(q, e) = 2q^3 - q^2 e + kappa(q,e)q - q^2 + qe`; **für jedes `q >= 4`** minimiert `e* = floor((q+1)/5)` die Rohgröße (`q = 3`: einziges zulässiges `e = 1`, `m_raw = 45`; Gleichstände bei `q ≡ 3, 4 mod 5`, z. B. `q = 9: e = 1, 2 -> 1323`) mit Rohasymptotik **`19/10 q^3 - 4/5 q^2 + O(q)`** (Fehlerterm mit `(e* mod 2)`).
- [ ] **Satz 2, tatsächliche Listengröße (§2.4 (4) — `K1.5`, `P7` `[OFFEN]`):** `|R_3| = m_raw + pad_light + exh` setzt duplikatfreie Platzierung voraus; Satz 3 deckt nur `2e < q - 2` ab, für die übrigen Parameter fehlt ein Platzierungslemma (`P7`).
- [ ] **Satz 3 (§3 — `K2`, `P6` `[OFFEN]`):** Mathematisches Platzierungsargument (Hall-Bedingung für alle drei Paartypen `1P_ab`, `1P_ac`, `1P_bc` inkl. geradem-`q`-Zwischenschritt `b_0 = -a - c` in `Z_q`; `S3`: „mindestens einmal gedeckt“) für `q >= 5` und `2e < q - 2` (inkl. `q = 5, e = 1`; ohne `2e = q - 2` bei geradem `q`) nach Ergänzung tragfähig; **Implementierungslemma („Builder-Garantie“ für `_max_bijection_gain`) `[OFFEN]` (`P6`)**.
- [x] **Satz 4 (§4.1 — `TRAGFÄHIG` für die ausgeschriebenen asymptotischen LPs, `K3`):** Im **asymptotischen** Light+Heavy-`x`-Geraden-LP (`l=1/3, h=2/3`, Bonferroni 1. Ordnung, getrennte Kostenrechnung) sind **`46/27`** (frei, 9-Term-Dual `y*`) und **`49/27`** (ohne `3P` in `LLL/LLH`, 5-Term-Dual; ebenso ohne `1P_LH`) exakte rationale Optima. Keine endlichen CA-Untergrenzen; Ruzsa–Szemerédi in §4.2 auf PLS mit gleichmäßiger Dichte `>= rho > 0` eingeschränkt (`K3`).

### B. [`M3_46_27_IMPROVEMENT_REPORT.md`](M3_46_27_IMPROVEMENT_REPORT.md) (Basis `00c3653`; `scripts/phase9_m3_cyclic_opt.py`, `scripts/phase9_m3_search.c`)
- [x] **`k`-Block-Rohformel (§2.1 — `TRAGFÄHIG` als Rohzählung, `K7.1`):** Für `k | q` und einen vollständigen internen lateinischen Block je Off-Diagonalblock gilt die Rohzählung `m_raw(q, k) = (2 - 1/k + 2/k^2) q^3 - (1 - 1/k) q^2`; speziell `k = 4` ergibt **`15/8 q^3 - 3/4 q^2`** (`4 | q` umfasst unter Primzahlpotenzen nur Zweierpotenzen; `k = 5`: `47/25 q^3`).
- [ ] **`k`-Block-Skalierung & `k ∤ q` (§2.1 — `K7.2–K7.4`, `P1`/`P3` `[OFFEN]`):** Tatsächliche Führungskonstante nach Platzierung/Auffüllung sowie der Fall `k ∤ q` sind offen (`P1`/`P3`). Zahlen bereinigt: `q = 23` enthält `pad = 2` (`22701 + 199 + 2 - 53 = 22849`); alte `m_det`-Referenzen `q = 19, 23, 25` gegen `scripts/phase9_m3_construct.py` (`0d6e9f5`) auf `12928, 22978, 29618` korrigiert.
- [ ] **`3P`-Splitting (§1.1, §2.1, §2.2 — `K4.1`, `K8`, `P8` `[OFFEN]`):** Ersetzen eines `3P`-Punkts durch 3 neue Punkte kostet `+2`; Nettoeinsparung `-1` entsteht nur bei gleichzeitiger Entfernung von 3 vorhandenen `U`-Quellpunkten. **Quellredundanzlemma `[OFFEN]` (`P8`)**; kein allgemeiner Verlustterm `2 · sum 1_H`. Endlicher Wert `q = 9: m = 1319 < 1323 = (49/27) · 9^3` ist kein Widerspruch zum asymptotischen LP; Ursache (Splitting / großskalige Umbauten) als Vermutung gekennzeichnet (`K8`).
- [ ] **`B1_full` Nicht-Übertragbarkeit (§1.2 — `K5`, `P9` `[OFFEN]`):** Rechnung `91/68 + 20/27 = 3817/1836 = 2 + 145/1836 > 2` (mit Satz C.1 für ungerade Primzahlen `p`) korrekt; **beide Anschlusslemmata `[OFFEN]` (`P9`)**; Aussage auf die unveränderte Substitution eingeschränkt.
- [ ] **Aggregat-LP-Abgrenzung (§1.1 — `K4.2`, `P10` `[OFFEN]`):** Die Aggregat-Lösungen `LP_2P = 1885/1107` und `LP_2P_no3PLL = 143/81` sind im engeren zeilen-gekoppelten LP in Dokument C nicht zulässig; lokaler Dualtest `13/12 > 1` zeigt nur Ungültigkeit des alten Duals `y*`.

### C. [`M3_H2PLHH_OBSTRUCTION_REPORT.md`](M3_H2PLHH_OBSTRUCTION_REPORT.md) (Basis `0686d85`; `scripts/phase9_m3_h2plhh.py`)
- [ ] **Bedingung 1 (Zeilen-Vielfachheit auf `z*`, §2 — `K10.1–K10.2`, `P10` `[OFFEN]`):** Notwendige Zeilenungleichung `u_b + u_c + w >= 2q/3` (normiert `2/3`) `TRAGFÄHIG`; `s <= 1/3` gilt für gleich breite, überlappungsfrei gekoppelte Blöcke auf derselben Zeile. Zeilen-gekoppelte LP-Werte **`46/27` (`H_2P = 0`)**, **`1879/1053`** und **`49/27`** (bei `s = 1/3`: kein niedrigerer Zielwert) sind **Solverwerte ohne Zertifikat (`P10`)**.
- [ ] **Bedingung 2 (`HHH`-3-Zylinder-Überlappung, §2 — `K10.3`, `P11` `[OFFEN]`):** Frühere Eindeutigkeitsbehauptung falsch (Gegenbeispiel `|H| = 2`); Deckel `1/2` im Zylindermodell nicht hergeleitet (Gegenrechnung `19/36 > 1/2` bei `|H| = 6`); **quantitatives Überlappungslemma & Herleitung `38/81` `[OFFEN]` (`P11`)**; LP-Wert `49/27` unter unbewiesener Cap-Annahme, nicht zertifiziert (`P10`).
- [ ] **Bedingung 3 (Light-Plane-Bilanz auf `z(a_0)` & verteiltes `H_2P_a`, §2–§3 — `K10.4–K10.5`, `P10` `[OFFEN]`):** `pad(a_0) >= q^2/3` nur als Bilanz unter expliziten Inventarannahmen (**Inventar-/Kostenlemma `[OFFEN]`**, `P10`; einzelner Block `Omega(q^2)`). Einzelpaar-Aussage für verteiltes `H_2P_a` falsch (Gegenbeispiel `q = 7, alpha = -1`); Skript Teil 3 misst aggregiert über `C_H` (`q = 7..13`). Empirische Bilanz `q = 25` auf Spaltenüberschneidung bereinigt (`27525 + 3450 + 398 = 31373` mit `764` bereits in `skel` enthaltenen `U`-Tripeln; `27525` nahe, nicht exakt gleich `27584,88`; keine summierbaren Mehrkosten).

---

## 2. Explizite Liste aller offenen Beweispunkte (`P1`–`P11`)

| ID | Offener Punkt | Aktuelle Belegart | Was für einen allgemeinen Beweis fehlt |
| :---: | --- | --- | --- |
| **`P1`** (`[OFFEN 1]`, `K11.2`) | **Nettofehler `exh(q) + pad_light(q) = o(q^3)`** | Numerisch bis `q = 25` (`10/10` Primzahlpotenzen) | Aus `exh + pad_light = o(q^3)` folgt für die Bandfamilie höchstens ein **eventueller** Gewinn gegenüber `2 q^3 - q^2` (nicht für jedes `q >= 7`); gegenüber `15/8 q^3` folgt für die Bandfamilie **nichts**, weil deren Rohkonstante `19/10 > 15/8` ist (A-Tabelle: `q = 19` mit `12928 > 12860,625`). Für die `k`-Block-Familie ist eine eigene Nettofehlerrechnung nötig. |
| **`P2`** (`[OFFEN 2]`) | **`pad_light = 0` ab `q >= 9`** | Numerisch `0` für `q in {5,7,9,11,13,16,17,19,23,25}` (`2` bei `q = 8` in A; `2` bei `q = 23` in B) | Analytische Schranke für die **nach konkurrierenden Entnahmen noch verfügbaren** `U`-Tripel je Light-Symbol gegenüber `q` mal der Zahl ungematchter Light-Slots. |
| **`P3`** (`[OFFEN 3]`, `K11.3`) | **Rundungs-, `k ∤ q`- & Suchreduktions-Randfälle** | Rechnerisch geprüft `q <= 25` (`construct_best`, `cyclic_opt`) | Blockbilanz und Platzierungsinvarianten für `k ∤ q` (`k`-Block-Greedy), formale Prüfung aller Restklassen (`q mod 3, 5, k`) sowie Qualitätsgarantie der Suchreduktion (`c_shift = (2q)//3`) ab `q > 13`. **Ausdrücklich getrennt (nicht offen):** Gleichstände beim Rohminimum (`q ≡ 3, 4 mod 5`, z. B. `q = 9: e = 1, 2`) und der von Satz 3 bereits erfasste Fall `q = 5, e = 1` (`2e = 2 < 3 = q - 2`). |
| **`P4`** (`[OFFEN 4]`, `K11.4`) | **Numerische Prüfgrenzen (getrennt nach Erzeuger)** | **A (`construct.py`):** `check_m3(full-bg3) = 0` für `8` Ordnungen bis `q = 17` (`5,7,8,9,11,13,16,17`), `q in {19,23,25}` nur `suff = 0`. **B (`cyclic_opt.py`):** `check_m3(full-bg3) = 0` bis `q = 17` (`7..17`), `q in {19,23,25}` nur `suff = 0`. **C (`h2plhh.py`):** `check_m3(full-bg3) = 0` nur bis `q = 13` (`7..13`), `q in {16..25}` nur `suff = 0`. | Hinweis: Ein korrekt ausgeführter `suff`-Check impliziert nach Lemma 1 bereits die mathematische Gültigkeit (`check_m3 = 0`); der direkte `check_m3`-Lauf ist eine zusätzliche Implementierungskontrolle. Für `q > 25` keine Läufe. |
| **`P5`** | **Externe Governance (Regel 2c & 2d, CI)** | Regel 2c Kompaktvermerk in `LITERATURE_CHECK_M3.md` (Restliste offen); Regel-2d-Erstprüfung (GPT 6.2 Sol, 28.11.2026) mit Beanstandungen erfolgt, K1–K13 eingearbeitet | Erledigt: Abnahme K1–K13 (Prüferchat, `9d8e992`) und CI-Lauf `46191417356` (`3/3 PASS`, §3.1). Offen: Restliste Regel 2c (`Bai 2026d` Voll-PDF, `CA_Database`) vor jeder Ablage in `results/` oder Außenmeldung. |
| **`P6`** (`[OFFEN 5]` in A, `K2.2`) | **Builder-Garantie (`_max_bijection_gain`)** | Hall-Existenz in Satz 3 bewiesen (`2e < q - 2`); numerisch fehlerfrei bis `q = 25` | Implementierungslemma: Nachweis, dass `_max_bijection_gain` stets eine perfekte Zuordnung in `valid_adj` findet (maximales Matching in `gain_adj` nicht automatisch erweiterbar) und der Code alle Platzierungsinvarianten einhält. |
| **`P7`** (`[OFFEN 6]` in A, `K1.5`) | **Platzierungslemma außerhalb Satz 3** | Rohzählungen Satz 2 gelten für alle `1 <= e <= floor((q-1)/2)` | Duplikatfreie Platzierung (und damit `|R_3| = m_raw + pad_light + exh`) außerhalb `2e < q - 2`, insbesondere `2e = q - 2` bei geradem `q`. |
| **`P8`** (`K4.1`) | **Quellredundanzlemma (`3P`-Splitting)** | Nach Splitting direkt `suff = 0` geprüft für `q = 7..25` in B §2.1 | Analytischer Nachweis, dass gleichzeitige Entnahmen von `U`-Quellvertretern `(S0)`–`(S2)` an allen Quellzellen bewahren. |
| **`P9`** (`K5`) | **`B1_full`-Anschlusslemmata** | Rechnung `91/68 + 20/27 = 2 + 145/1836` geprüft | (i) Charakterisierung der 2D-`M(R)`-Listen, die beim Einsetzen 3D-Paar- und Tripelabdeckung erhalten; (ii) Gültigkeit der Phase-8-Untergrenze (Satz C.1) für genau diese Ersatzlisten. |
| **`P10`** (`K10.2`, `K10.4`) | **LP-Zertifikate & Inventarlemma in Dokument C** | `Fraction`-Simplex-Solverwerte in `scripts/phase9_m3_h2plhh.py` berichtet | Vollständige zeilen-gekoppelte LP-Matrizen samt primalen und dualen Zertifikatsvektoren für `46/27`, `1879/1053`, `49/27` sowie allgemeines Inventar- und Kostenlemma für die Light-Pad-Bilanz in C §2. |
| **`P11`** (`K10.3`) | **Überlappungslemma Deckel `1/2` & `38/81` in C** | Gegenbeispiele im abstrakten Zylindermodell (`|H|=2`, `|H|=6 -> 19/36 > 1/2`) dokumentiert | Quantitatives Überlappungslemma aus zusätzlichen PLS-/Symmetrie-/Platzierungsbedingungen für einen Deckel `<= 1/2` sowie Herleitung für `38/81`. |

---

## 3. Übersicht aller dual-verifizierten `M_3`-Bestwerte auf PR #54 (in `/tmp/phase9_m3/`, `10/10 PASS`)

Alle `10` Zellen stammen aus den `5` PAWS-Bestwert-Seeds `data/phase9_m3/R3_q*_fullbg3_opt_paws_m*.txt`, wurden `2×` byte-identisch geliftet, mit beiden unveränderten Verifiern (`ca_verify` + `verify_independent.py`) positiv (`rc = 0/0`) und negativ (`N - 1`, `rc = 1/1`) bestanden und liegen strikt unter `ca-tools @ b689967` (`2026-11-28T02:10:53Z`, `0` offene PRs) sowie unter dem `50 MiB`-Dateilimit. **Konvention für `k'` (K9.1):** Die Spalte `k'` nennt hier (wie in [`LITERATURE_CHECK_M3.md`](LITERATURE_CHECK_M3.md) §2) das **größte** `k' >= k`, an dem das Tabellenminimum `N` auftritt (während [`M3_46_27_IMPROVEMENT_REPORT.md`](M3_46_27_IMPROVEMENT_REPORT.md) §3.2 das kleinste solche `k'` nennt; alle `N`-Werte sind identisch). **Belegart: `Dual-Verify PASS (in /tmp)`; die `3` weiteren Zellen in §3.1 (GitHub Actions).**

| `q` | `k` | `t` | `m` | **`N`** | Größe (MiB) | `ca-tools@b689967` (`k'`, größtes) | **`-Delta`** | Array SHA-256 (Prefix, 16 Hex; voll im Log) | Seed SHA-256 (Prefix) |
|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| `7` | `10` | `4` | `607` | **`4.249`** | `0,0810` | `4.459` (`15`) | **`-210`** | `5a1243a2bb01f3f5` | `662191d6347614de` |
| `7` | `10` | `5` | `607` | **`29.743`** | `0,5673` | `31.213` (`13`) | **`-1.470`** | `0ada022c05c540eb` | `662191d6347614de` |
| `7` | `10` | `6` | `607` | **`208.201`** | `3,9711` | `218.491` (`13`) | **`-10.290`** | `52f7706d45d4f459` | `662191d6347614de` |
| `8` | `11` | `4` | `914` | **`7.312`** | `0,1534` | `7.680` (`15`) | **`-368`**\* | `5fc8b4a2c45e2b4c` | `7b777bb8998834f5` |
| `8` | `11` | `5` | `914` | **`58.496`** | `1,2273` | `61.440` (`14`) | **`-2.944`** | `bfb0def6281d2945` | `7b777bb8998834f5` |
| `9` | `12` | `4` | `1.319` | **`11.871`** | `0,2717` | `12.393` (`17`) | **`-522`** | `774bff33af29ecfb` | `19ab9ff1b20eec11` |
| `9` | `12` | `5` | `1.319` | **`106.839`** | `2,4454` | `111.537` (`16`) | **`-4.698`** | `c8515e10248c1772` | `19ab9ff1b20eec11` |
| `11` | `14` | `4` | `2.417` | **`26.587`** | `0,7422` | `27.544` (`14`) | **`-957`** | `7ff2e3c747d8d637` | `cb3ceece0b67e84e` |
| `11` | `14` | `5` | `2.417` | **`292.457`** | `8,1646` | `307.461` (`18`) | **`-15.004`** | `d3d861ee8e6a8999` | `cb3ceece0b67e84e` |
| `13` | `16` | `4` | `4.026` | **`52.338`** | `1,7814` | `54.925` (`21`) | **`-2.587`** | `8db4c6c94cf87174` | `26f2d265008b19b2` |

*\*Hinweis zu `(4, 11, 8)`: Lokal in `results/t4_nearbush/` existiert `CA(7056; 4, 11, 8) < 7312` (Regel 3 beachten).*
- **Überholte frühere Dual-Verify-Zellen auf diesem Branch** (ersetzt durch obige PAWS-Bestwerte): `q=7 m=620` (`t=4,5,6`), `q=8 m=930` (`t=4,5`), `q=9 m=1324` (`t=4`), `q=11 m=2454` (`t=4`), `q=13 m=4088` (`t=4`).
- **Frühere CI-Kandidaten** `q=8 t=6`, `q=9 t=6`, `q=13 t=5`: im Lauf `46191417356` geprüft, siehe §3.1. **Nicht ausgerollt (`> 50 MiB`):** `q=11 t=6` (`~94 MiB`) und `q=13 t=6` (`~301 MiB`).

### 3.1 GitHub-Actions-Lauf `46191417356` (`3/3 PASS`)

- **Lauf:** GitHub Actions `verify-phase9-m3`, Lauf `46191417356` (`workflow_dispatch`, `scope = remaining3`, gestartet von Justus), Commit `main @ 5e6cb51` (Merge PR `#54`), 28.11.2026 21:24:17–21:37:11 UTC; Jobs `plan`, `q8 t6 m914`, `q9 t6 m1319`, `q13 t5 m4026`, `summarize`: `5/5 success`. In jedem Job vorab `verifiers/SHA256SUMS` `3/3 OK`, `data/phase9_m3/SHA256SUMS` OK, `test_verifiers.py` `23/23 PASS`.
- **Quelle der Werte:** Job-Logs des Laufs, im Prüferchat am 29.11.2026 über die GitHub-API abgerufen (`actions/jobs/{id}/logs`). Die Artefakt-ZIPs (`phase9-m3-combined-summary`, `summary-q*-t*-m*`, verfügbar bis 12.12.2026) konnte der Prüferchat nicht herunterladen (Netzsperre für den Speicher-Host); die Tabelle unten stammt daher aus den Job-Logs, nicht aus dem Combined-JSON.
- **Hinweis:** Die Workflow-Variable `SHA_SOLL` war leer; der Lauf hat die CA-SHA-256 also **erzeugt und protokolliert**, nicht gegen einen vorher festgelegten Sollwert geprüft.
- **Nachprüfung im Prüferchat (29.11.2026, `main @ 5e6cb51`):** Alle `3` Arrays mit `scripts/phase9_m3_lift.py --mode full-bg3 --lift` lokal neu erzeugt: Größe und SHA-256 stimmen byte-genau mit dem Lauf überein (`3/3`). `verifiers/ca_verify` (lokal kompiliert, 4 Threads): POS `rc=0`, NEG (letzte Zeile entfernt) `rc=1` für alle `3` (`21 s`, `118 s`, `77 s` je Paar). `verify_independent.py` lokal nicht wiederholt (im Lauf je POS/NEG gelaufen).

| Zelle | Seed (SHA-256) | Größe | 2× Lift | `ca_verify` POS / NEG | `verify_independent.py` POS / NEG | `ca-tools @ b689967` (`k'`, `Delta`) | CA SHA-256 | NEG SHA-256 (`N-1`) | Status |
|---|---|---:|:---:|---|---|---|---|---|---|
| `CA(467968; 6, 11, 8)` | `R3_q8_fullbg3_opt_paws_m914.txt` (`7b777bb8998834f58cbf02ae10f2fd8d83e2ede99afead92a9f43473fd8a458a`) | `10295296 B` (`9,8184 MiB`) | `YES` | `rc=0` (`7,629 s`) / `rc=1` (`7,628 s`) | `rc=0` (`61,548 s`) / `rc=1` (`64,554 s`) | `491520` (`14`, `-23552`) | `8641ebb329c741318c79f60c733e3a3da9aee53008aa1f4dc7fde19e0a0f1f04` | `11bd863c14924db08ddd51dca94d9da475137f57c93c2c7beace7e7999e47678` | **PASS** |
| `CA(961551; 6, 12, 9)` | `R3_q9_fullbg3_opt_paws_m1319.txt` (`19ab9ff1b20eec11f3e00239a4f3c3723f826a28ed1f3fa3f543cd8772cdfecc`) | `23077224 B` (`22,0082 MiB`) | `YES` | `rc=0` (`38,259 s`) / `rc=1` (`37,926 s`) | `rc=0` (`268,456 s`) / `rc=1` (`276,676 s`) | `1003833` (`16`, `-42282`) | `b0a9ff6ab936765874bed802646820fcf27a32fbf039d5d0118a764d778bcea0` | `8d6a5c11e74e3c66a7787efbee8c80f3436a6742e4710a0b5f252ec20ef312d7` | **PASS** |
| `CA(680394; 5, 16, 13)` | `R3_q13_fullbg3_opt_paws_m4026.txt` (`26f2d265008b19b21a45a255612b6af36023822b260305cbc6debd31f41f947a`) | `24283272 B` (`23,1583 MiB`) | `YES` | `rc=0` (`15,984 s`) / `rc=1` (`17,008 s`) | `rc=0` (`686,625 s`) / `rc=1` (`709,124 s`) | `714025` (`21`, `-33631`) | `bf34433ae9aca6b188d0b1ad78e9573bd34c26a3abe2bbd9faba6429a180d89b` | `8b7fa03244419162447ddd1bf5880d6f6a639eb324a4376884b9e20f940c381f` | **PASS** |

Stand: alle `13` `<= 50 MiB`-Zellen mit beiden Verifiern positiv und negativ geprüft (`10` in `/tmp`, `3` in GitHub Actions).

---

## 4. Repro-Befehle für den Prüfer (vollständige Hashes in [`M3_DETERMINISTISCH_LOG.md`](M3_DETERMINISTISCH_LOG.md) §6 & [`M3_46_27_IMPROVEMENT_REPORT.md`](M3_46_27_IMPROVEMENT_REPORT.md) §3)

```bash
sha256sum -c verifiers/SHA256SUMS && git diff main -- verifiers/ && python3 verifiers/test_verifiers.py
(cd data/phase9_m3 && sha256sum -c SHA256SUMS)
python3 scripts/phase9_m3_lift.py --q 11 --t 5 --mode full-bg3 --reps data/phase9_m3/R3_q11_fullbg3_opt_paws_m2417.txt --check-m3 --lift --out /tmp/CA_292457_5_14_11.txt
./verifiers/ca_verify /tmp/CA_292457_5_14_11.txt 5 11 2 && python3 verifiers/verify_independent.py /tmp/CA_292457_5_14_11.txt 5 11 -n 292457 -k 14
python3 scripts/phase9_m3_h2plhh.py --qs 7,8,9,11,13,16,17,19,23,25 --check-m3-max 13
```
