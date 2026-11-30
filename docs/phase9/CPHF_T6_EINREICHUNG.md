# Phase 9B: Einreichungsvorbereitung `CPHF(2; k, q, 6)` (`docs/phase9/CPHF_T6_EINREICHUNG.md`)

- **Stand:** 29.11.2026, Claude (Phase-9B-Chat, Auftrag von Fable über Justus). Branch `phase9b/cphf-t6-einreichung` ab `main @ 69a83c1`.
- **Übernahme aus PR `#55`** (`exp/phase9-cphf-t6-pencil @ 26434fa`): `data/phase9_cphf_t6/` (`SHA256SUMS` 8/8 OK), `docs/phase9/CPHF_T6_*.md` (4 Dateien), `scripts/phase9_ap1_analyze.py`, `scripts/phase9_cphf_t6_check.py`, `scripts/phase9_cphf_t6_pencil.c`, `scripts/phase9_cphf_t6_verify.c`, `scripts/phase9_t6_pencil_scan.c`. **Nicht übernommen:** `STATUS.md` und `docs/RUN_LOG.md` (Vorschläge in §6).
- **Paket:** [`submission_prep_cphf_t6/`](submission_prep_cphf_t6/) mit `certificates.csv`, `CPHF_2_20_11_6.txt`, `CPHF_2_27_17_6.txt`, `HOW.md`, `PR_BODY.md`, `SHA256SUMS`. Slug-Vorschlag: `jeserigk-phase9b-cphf-t6-2026-11`.
- **Keine Außenwirkung.** Nichts eingereicht.
- **Eingestellt am 30.11.2026 (Entscheidung Justus):** intern verifiziert, Einreichung eingestellt wegen Bai2026d Tab. 3. Nicht eingereicht, dominiert durch Bai2026d Tab. 3 (Genus 2, Thm. 5.2): `CA(3528481; 6, 24, 11)` und `CA(48191617; 6, 32, 17)`. Abbruchvermerk §10.5. Paketordner auf dem Stand von `main @ 3a50317` (zuletzt geprüft konsistent, §10.2).

## 1. Kandidaten

| Familie | Array | Datei (Repo) | Spalten gestrichen | Tabelle `ca-tools @ 2be5ad6` (bei `k' >= k`) | gleiches `N` bei |
| --- | --- | --- | --- | --- | --- |
| `CPHF(2; 20, 11, 6)` | `CA(3543111; 6, 20, 11)` | `data/phase9_cphf_t6/cphf_q11_k20_punc.json` | `0, 2, 17, 19` | `5300031` (`k' = 21`, CITED, „4-Restricted SCPHF RE (CL)“) | `(6, 19, 11) = 3543111`, Bai paper B (VERIFIED) |
| `CPHF(2; 27, 17, 6)` | `CA(48275121; 6, 27, 17)` | `data/phase9_cphf_t6/cphf_q17_k27_punc.json` | `0, 2, …, 16` (9 Spalten) | `72412673` (`k' = 27`, CITED, „SCPHF Random Extension (CLS)“) | `(6, 26, 17) = 48275121`, Bai paper B (VERIFIED) |

`N = 2q^6 - q` (affine Ausrollung nach Sherwood, Martirosyan und Colbourn). **Wortwahl:** jeweils „eine Spalte mehr als `CPHF(2; 19, 11, 6)` bzw. `CPHF(2; 26, 17, 6)` von Bai (paper B) bei gleichem `N`“; gegenüber der Tabelle „kleiner als die Tabelle am Commit `2be5ad6` bei dieser Spaltenzahl“. Kein „neu“, kein „Rekord“.

`CPHF(2; 21, 13, 6)` (`cphf_q13_k21_punc.json`) ist kein Kandidat: Bai hat `k = 22` bei `q = 13`.

## 2. Prüfungen (je Kandidat)

| Prüfung | `q = 11, k = 20` | `q = 17, k = 27` | Belegart |
| --- | --- | --- | --- |
| eigener C-Prüfer `scripts/phase9_cphf_t6_verify.c` (alle 6-Mengen) | `unc = 0` von `38760`; Neg. doppelte Spalte `3060`, Nullspalte `11628` | `unc = 0` von `296010`; Neg. `12650`, `65780` | gerechnet, 29.11. |
| eigener Python-Prüfer `scripts/phase9_cphf_t6_check.py --verify-json` | `unc = 0`; Neg. `3060` | `unc = 0`; Neg. `12650` | gerechnet, 29.11. |
| Neuaufbau aus den Parametern (`--rebuild-check`) | gleich | gleich | gerechnet (Regel 2e) |
| Umwandlung in die affine Form, eigene Rangprüfung (`--selfcheck`) | `unc = 0` | nicht gelaufen | gerechnet |
| `ca-tools` `tools/cphf/cphfcheck.c` (SHA-256 `25349e3a…`), Modi `full` und `auto` | `uncovered 0`; Neg. Zeile 2 = Zeile 1: `2820`, ein Eintrag ersetzt: `291` | `uncovered 0`; Neg. `14787`, `759` | drittes Programm (Regel 2d), gerechnet |
| `ca-tools` `tools/check_certificates.py --light` und exakt (lokale Kopie, Ordner unter `submissions/`) | PASS, `exceeds_table`, VERIFIED-Plan | PASS, `exceeds_table`, VERIFIED-Plan | gerechnet |
| Ausrollung `cphfcheck expand … affine`, SHA-256 des Arrays | `2db2ad30a967bb9ce52b2e8be1885cc2b54a47da94c41d8009dc0889d567da99` | `858683b2d49bd8472fe7bcc6ba5746e9bd66d14fe2659a1b1f13361794f92cf2` (als Datenstrom) | gerechnet; gleich dem Wert von `check_certificates.py` |
| `verifiers/ca_verify` auf dem ausgerollten Array | **nicht gelaufen** (Prozess beim Einlesen von 3,5 Mio. Zeilen beendet, Speichergrenze der Sitzung) | nicht versucht | offen; ersetzt durch den Brückentest §8 und den Regelvorschlag §7 |
| `verifiers/verify_independent.py` auf dem ausgerollten Array | nicht gelaufen | nicht gelaufen | **Abweichung von `RULES.md` §3, offen bis zur Entscheidung über §7** |
| `pr_contact.py` auf `PR_BODY.md` | PASS | | gerechnet |

## 3. Regel 2a/2b (live, 29.11.2026)

- **2a:** `chrispbsmolen/ca-tools` HEAD `2be5ad698b2d84eed71d9bd1839c5d32d7153664` (`2026-11-29T05:56:48Z`, per `git ls-remote` bestätigt); Abgleich mit `scripts/pruefer/tabelle.py` gegen `ca_frame.csv`, `ca_table.csv.gz`, `derived.csv`: beide Zellen kleiner (Tabelle §1).
- **2b:** Offene Pull Requests nach `refs/pull/*/merge`: `#98`, `#99`, `#100`, `#101` (eigener, Phase 8 Paket 1). Keiner hat eine Zeile mit `t = 6` und `v = 11` oder `17` (alle hinzugefügten `submissions/*.csv` gelesen). Offene Issues (Seitenabruf): `#85`, `#86`. `#86` sucht Arrays für Größen, die die Tabelle nur zitiert; beide Vergleichswerte sind CITED. Die GitHub-API von `ca-tools` war in dieser Sitzung gesperrt; ein Seitenabruf der PR-Liste lieferte einen veralteten Stand (31.10.) und wurde nicht verwendet.

## 4. Regel 2c (Herkunft) und Vergleich mit Bais Familien

> **Nachtrag 30.11.2026: 2c war unvollständig.** Gelesen waren nur S. 1–3, 11–12, 17–20 von paper B; Theorem 9.1 und Tabelle 4 (elliptische Zwei-Block-Arrays, `N = 2q^6 - q^5` bei `t = 6`) und Bai2026d (`twoblock-bai2026`, `doi:10.5281/zenodo.24055371`, Theorem 5.2, Genus 2, `N = 2q^6 - q^4`) fehlten. Beide Bauarten ergäben bei `q = 11, 17` mit genug Spalten kleinere `N` als unsere. Stand der Nachprüfung: §10.4.

Gelesen: Bai, paper B, `v2` (alphaXiv-Index), S. 1–3, 11–12, 17–20. Eintrag in [`../LITERATURE.md`](../LITERATURE.md) (Bai2026-Singer, SMC2006).

- **Muster:** Theorem 3.2 (Stärke 4): Zeile 1 zwei Bahnen der symmetrischen Potenz eines Singer-Zyklus von `PG(1, q)`, Zeile 2 zwei Bahnen einer zyklischen Gruppe der Ordnung `q + 1` auf Kegelschnitten eines Büschels. Unsere Familien übertragen dieses Muster auf `t = 6`: Zeile 1 `Sym^5`-Bahnen, Zeile 2 zwei Bahnen in den beiden Hyperebenen eines Büschels. Die Parameter wurden durch Suche gefunden.
- **Bais `t = 6`-Familien** (`ca-tools` `submissions/bai-xundi-2026-11-cphf/CPHF_2_19_11_6.txt`, SHA-256 `cd0ed1ae…`, und `CPHF_2_26_17_6.txt`, `95b0450b…`, am Commit `2be5ad6`) sind dort als „t = 6 analogue of the two-orbit Singer family T(rho, tau)“ beschrieben, also nach dem Muster von Theorem 6.2 mit Singer-Bahnen in beiden Zeilen. Paper B §6 nennt sie Computerergebnisse ([4, §7.2] = Fassung 1).
- **Vergleich** mit [`scripts/pruefer/cphf_hyperebenen_invariante.py`](../../scripts/pruefer/cphf_hyperebenen_invariante.py) (`28 s`). Die Invariante je Zeile ist die größte Zahl von Punkten in einer Hyperebene von `PG(5, q)`, die Zahl solcher Hyperebenen und die Zahl der abhängigen 6-Mengen:

| Familie | Zeile 1 | Zeile 2 |
| --- | --- | --- |
| Bai `CPHF(2; 19, 11, 6)` | `8` (9 Hyperebenen), `1949` abhängig | `8` (9), `1949` |
| unsere `CPHF(2; 20, 11, 6)` | `8` (8), `2820` | `10` (2), `2912` |
| Bai `CPHF(2; 26, 17, 6)` | `9` (8), `11090` | `9` (8), `11090` |
| unsere `CPHF(2; 27, 17, 6)` | `8` (45), `14787` | `18` (1), `29781` |

- **Ergebnis zu Frage 1 (Darstellbarkeit, Teilfamilie):**
  - In jedem Mitglied unserer Parametrisierung (`scripts/phase9_cphf_t6_check.py`, `build_parametric_rows`) liegt Bahn A von Zeile 2 in `x_6 = 0` und Bahn B in `x_5 = 0`, je mit `q + 1` Punkten. Jede Auswahl von 19 der 24 Spalten (`q = 11`) lässt in Zeile 2 mindestens 10 Punkte in einer Hyperebene, jede Auswahl von 26 der 36 Spalten (`q = 17`) mindestens 13.
  - Bais Familien haben in **keiner** Zeile mehr als 8 bzw. 9 Punkte in einer Hyperebene. Die Zahl ändert sich nicht unter Basiswechsel je Zeile, Skalierung einzelner Vektoren, Spaltenpermutation oder Vertauschen der Zeilen, und Streichen von Spalten kann sie nur senken.
  - **Bais Familien sind also weder in unserer Parametrisierung darstellbar noch eine Teilfamilie eines Mitglieds.** Es sind andere Familien einer anderen Bauart: Zeile 2 ist verschieden, Zeile 1 hat dieselbe Form (`Sym^5`-Singer-Bahnen). Belegart: gerechnet, mit einem Argument über die Invariante.
- **Wortwahl danach:**
  - „Bauart nach dem Muster von Bai (paper B, Thm. 3.2), auf `t = 6` übertragen, Parameter durch Suche gefunden; Bais `t = 6`-Familien bei gleichem `N` sind anders gebaut (Muster Thm. 6.2).“
  - „Hyperebenen-Büschel“ wird **nicht** als eigene Bauart geführt. Das Büschel in Zeile 2 ist Bais Muster aus Thm. 3.2; eigen ist nur die Übertragung auf `t = 6` mit gesuchten Parametern, ohne Neuheitsaussage.
- **Belegart der Herkunft:** Lektüre von paper B in Teilen. Ob Bai die Übertragung von Thm. 3.2 auf `t = 6` irgendwo untersucht hat, ist in den gelesenen Seiten nicht zu sehen. Paper B §6 sagt nur, dass die zweite Zeile von Thm. 3.2 für `t = 5` kein Analogon hat.

## 5. Offen vor einer Einreichung

> **Nicht eingereicht, dominiert durch Bai2026d Tab. 3** (§10.5; Phase 9B eingestellt, Entscheidung Justus 30.11.2026). Die Punkte unten sind Stand vor dem Abbruch.

1. Freigabe durch Justus (Regel 1).
2. ~~Abweichung von `RULES.md` §3~~ **erledigt:** Justus hat den Regelzusatz „CPHF-Zertifikate“ am 29.11.2026 angenommen, mit zwei Schärfungen (Aussage zu `ca_verify` je Einreichung; Brücke nur für denselben Konverter-Commit und dieselbe Ausrollart, Programme mit Commit). Er steht jetzt in `RULES.md` §3. Erfüllung für dieses Paket: §9.
3. Regel 2a/2b am Einreichungstag wiederholen.
4. ~~Eingereicht wird erst nach der ersten Reaktion des Maintainers auf PR `#101` (Phase 8, Paket 1); Entscheidung Justus, 29.11.2026.~~ **erledigt:** `#101` am 29.11. gemergt (`1ca212f`), Paket 2 (`#111`, `09dbc40`) und Paket 3 (`#113`, `b4bfc95`) ebenfalls.
5. **Verkürzter Ablauf am Einreichungstag (Entscheidung Justus, 29.11.2026).** Statt des vollen Laufs vom 29.11. (§2, §3, §8):
   - a) `sha256sum` der Familien- und Paketdateien gegen diesen Vermerk (`submission_prep_cphf_t6/SHA256SUMS`, `data/phase9_cphf_t6/SHA256SUMS`, Konverter-SHA in §9).
   - b) `ca-tools`: `git diff 2be5ad6..HEAD` für `tools/cphf/cphfcheck.c`, `tools/check_certificates.py` und die von `check_certificates.py` importierten Module `tools/check_submission.py`, `tools/cphf_cert.py`, `tools/builds_on.py`, `tools/provenance.py` (Ergänzung, Entscheidung Justus, 30.11.2026). Eigenes Repo: `git log` für `scripts/phase9_cphf_t6_to_catools.py` seit dem Brückentest (`b6b94b5`; `RULES.md` §3, CPHF Punkt 4).
   - c) ~~`python3 tools/consistency.py --check --pr`~~ entfällt (Entscheidung Justus, 30.11.2026; Grund in der Tabelle unten).
   - d) `python3 tools/check_certificates.py submissions/<slug> --light`.
   - e) Tagescheck 2a/2b am ca-tools-HEAD.
   - f) Neuaufbau beider Familien mit `--rebuild-check`, SHA-256 gleich (Regel 2e).

   **Regel:** Ist b) bei `cphfcheck.c`, `check_certificates.py` oder dem Konverter nicht leer, gilt der volle Ablauf. Ein Diff nur in den importierten Modulen löst allein d) neu aus.

   **Entfällt gegenüber dem Lauf vom 29.11., mit Grund** (gilt nur, wenn a) und b) bestanden):

   | Schritt vom 29.11. | Grund für den Wegfall |
   | --- | --- |
   | eigener C-Prüfer und Python-Prüfer über alle 6-Mengen, mit Negativkontrollen (§2) | Familien byte-gleich (a), Prüfer unverändert; das Ergebnis ist deterministisch. |
   | `cphfcheck.c` `full`/`auto` und Negativkontrollen (§2) | `cphfcheck.c` ohne Diff (b), Familien gleich (a). |
   | `check_certificates.py` exakt (§2) | Programm ohne Diff (b); die exakte Prüfung macht der Maintainer-Workflow nach dem Merge; `--light` bleibt (d). |
   | Ausrollung `expand … affine`, Array-SHA-256 (§2) | Familie, `cphfcheck.c` und Ausrollart gleich; der Array-SHA folgt daraus. |
   | Umwandlung `--selfcheck` (§2) | Konverter ohne Änderung seit `b6b94b5` (b); `--rebuild-check` läuft (f). |
   | Brückentest `q = 5, 7` (§8) | `RULES.md` §3 Punkt 4 verlangt die Wiederholung nur bei geändertem Konverter-Commit oder geänderter Ausrollart; beides unverändert (b). |
   | Literaturprüfung und Hyperebenen-Vergleich mit Bai (§4, Regel 2c) | **Nachtrag 30.11.: Wegfall nicht gerechtfertigt, 2c war schon am 29.11. unvollständig (§4, §10.4).** Für den Hyperebenen-Vergleich gilt weiter: Bais `t = 6`-Dateien und `table/references.csv` (Einträge `cphf-smc2006`, `singer-cphf-bai2026`) seit `2be5ad6` ohne Diff; neue Bai-Zeilen nur unterhalb `k = 20` bzw. bei anderem `v` (§10). |
   | `consistency.py --check --pr` (Nachtrag, Entscheidung Justus, 30.11.2026) | Das Skript prüft Tabelle, `MANIFEST` und Dokumente des Ziels, nicht den Paketordner; es läuft als `consistency.yml` an jedem Pull Request des Ziels; lokal in 2 h nicht fertig geworden (§10). |
   | `ca_verify` auf dem Array | lief schon am 29.11. nicht (Speicher, §9 Punkt 2); daran ändert sich nichts. |
   | `pr_contact.py` auf `PR_BODY.md` | nur nach einer Änderung von `PR_BODY.md` nötig; zuletzt geändert und PASS am 30.11. (§10.1), SHA-256 dort. |

## 6. Vorschläge für den Einreichungs-Chat (nicht eingetragen)

> **Nicht eingereicht, dominiert durch Bai2026d Tab. 3** (§10.5). Die Vorschläge unten sind gegenstandslos.

**`docs/RUN_LOG.md`, neue Zeile:**

`| P9B-CPHF-PREP | 2026-11-29 / Phase 9B Einreichungsvorbereitung (Claude, Branch phase9b/cphf-t6-einreichung ab main @ 69a83c1) | CPHF(2; 20, 11, 6) → CA(3543111; 6, 20, 11); CPHF(2; 27, 17, 6) → CA(48275121; 6, 27, 17) | Übernahme aus PR #55 (data/scripts/docs), Umwandlung in affine Form (scripts/phase9_cphf_t6_to_catools.py --rebuild-check), eigene Prüfer C + Python, ca-tools cphfcheck.c (full/auto) und check_certificates.py (light + exakt), Regel 2a/2b gegen ca-tools @ 2be5ad6 | deterministisch, keine Suche | < 30 s je Schritt | n/a | beide unc = 0 in drei Programmen; Neg.-Kontrollen FAIL; exceeds_table 5300031 / 72412673; Array-SHA 2db2ad30… / 858683b2…; Bais t=6-Familien per Hyperebenen-Invariante nicht in unserer Parametrisierung; Brückentest q = 5, 7 mit ca_verify und verify_independent.py POS/NEG bestanden | Paket docs/phase9/submission_prep_cphf_t6/ vorbereitet; Dual-Verifikation am Array für q = 11, 17 nicht gelaufen (Regelvorschlag §7 offen); keine Außenwirkung |`

**`STATUS.md`, neuer Abschnitt oder Punkt unter Phase 9:**

`- **Phase 9B CPHF t = 6, Einreichungsvorbereitung (29.11.2026, Branch phase9b/cphf-t6-einreichung):** zwei Familien CPHF(2; 20, 11, 6) und CPHF(2; 27, 17, 6), Bauart nach dem Muster von Bai (paper B, Thm. 3.2) auf t = 6 übertragen, Parameter durch Suche; je eine Spalte mehr als Bais anders gebaute t = 6-Familien bei gleichem N (3543111 bzw. 48275121), kleiner als ca-tools @ 2be5ad6 bei dieser Spaltenzahl (5300031 bzw. 72412673). Drei Prüfprogramme (eigen C, eigen Python, ca-tools cphfcheck.c) unc = 0; check_certificates.py PASS; Brückentest q = 5, 7 mit beiden Verifiern bestanden; Abweichung von RULES.md §3 (keine Dual-Verifikation am Array für q = 11, 17) offen bis zur Entscheidung über den Regelvorschlag. Paket in docs/phase9/submission_prep_cphf_t6/, Vermerk docs/phase9/CPHF_T6_EINREICHUNG.md. Einreichung gesperrt bis Freigabe durch Justus. PR #55 geschlossen (Inhalte übernommen).`

## 7. Vorschlag für `RULES.md` (Fassung vor der Entscheidung; angenommen mit Schärfungen, siehe `RULES.md` §3)

Neuer Absatz unter §3 „Dual-Verification & Dokumentationspflicht“:

> **CPHF-Zertifikate.** Wird ein Covering Array als covering perfect hash family (CPHF) eingereicht, ist das Prüfobjekt die Familie. Sie wird von drei unabhängigen Programmen über alle `t`-Mengen von Spalten geprüft (mindestens eines davon fremd, z. B. `cphfcheck.c` von `ca-tools`), jeweils mit Negativkontrolle. `ca_verify` läuft auf dem ausgerollten Array, wo Speicher und Zeit es erlauben. `verify_independent.py` entfällt für diese Arrays. Die Kette Familie → Array (Ausrollregel, auch affin) ist einmal an kleinen Fällen mit beiden Verifiern positiv und negativ belegt (§8 dieses Vermerks) und wird bei einer Änderung der Ausrollung wiederholt.

Begründung: Die Ausrollung nach Sherwood, Martirosyan und Colbourn macht aus einer CPHF ein Covering Array. Die Arrays sind hier 3,5 Mio. bzw. 48 Mio. Zeilen lang; `verify_independent.py` ist für diese Größen nicht gebaut, und `ca_verify` scheiterte in der Sitzung am Speicher. `ca-tools` prüft CPHF-Einreichungen selbst nur an der Familie.

## 8. Brückentest Familie → affine Form → Array (q = 5, 7)

Ausgangsdateien `data/phase9_cphf_t6/cphf_q5_k12_stage1.json` und `cphf_q7_k16_stage1.json` (keine gestrichenen Spalten). Arbeitsverzeichnis `/tmp`, Arrays nicht im Repo.

1. `python3 scripts/phase9_cphf_t6_to_catools.py <json> CPHF_2_<k>_<q>_6.txt --rebuild-check --selfcheck`: Neuaufbau gleich Datei, Rangprüfung `unc = 0` (beide).
2. `cphfcheck CPHF_2_<k>_<q>_6.txt 6 <q> full`: `uncovered 0` (beide).
3. `cphfcheck … expand CA_<N>_6_<k>_<q>.txt affine`; Negativkontrolle: letzte Zeile gestrichen.
4. Beide eingefrorenen Verifier (`verifiers/SHA256SUMS` 3/3 OK), positiv und negativ:

| Array | Familie (SHA-256) | Array (SHA-256) | `ca_verify` POS / NEG | `verify_independent.py` POS / NEG |
| --- | --- | --- | --- | --- |
| `CA(31245; 6, 12, 5)` | `CPHF_2_12_5_6.txt` (`ae6e047b7bb26132fceb0e82c23be2a3d13a260fdc56cd21ebc876e04d5475e2`) | `5015a819d4cacd93c517571f493a879d591b8e8bd03163f03fb7d1c572b1654d`; NEG (`N = 31244`) `65789599de0bd8b6114c1c69eceb48f70cf2605bb591c013cfaa07130ea0e99c` | rc `0` (`0,16 s`) / rc `1` (`0,16 s`) | rc `0` (`3,6 s`, alle `924` Mengen, `14.437.500` Interaktionen) / rc `1` (`4,1 s`) |
| `CA(235291; 6, 16, 7)` | `CPHF_2_16_7_6.txt` (`6b973ef5a5014c5a7f5505851617e20a8b29b789abe88f6cb6d7651069c4577c`) | `25ed82d23d8ad73255f24295677d3942252678f111af7555a59304f3a236120d`; NEG (`N = 235290`) `38b263b18ee964839c61846d7283ac2bed7fdd125908d481f0cceef0e267c4a7` | rc `0` (`28,7 s`) / rc `1` (`28,2 s`) | rc `0` (`593,7 s`, alle `8008` Mengen, `942.133.192` Interaktionen) / rc `1` (`561,6 s`) |

Hardware: 2 vCPU, `ca_verify` mit 2 Threads. **Ergebnis:** Die Kette Familie → affine Form (`scripts/phase9_cphf_t6_to_catools.py`) → Array (`cphfcheck expand … affine`) ist an diesen zwei Fällen mit beiden eingefrorenen Verifiern positiv und negativ belegt. Belegart: gerechnet am 29.11.2026. Für `q = 11, 17` gilt dieselbe Kette mit denselben Programmen; die Arrays selbst sind dort nicht mit den Verifiern geprüft (§5 Punkt 2).

## 9. Erfüllung von `RULES.md` §3 „CPHF-Zertifikate“ für dieses Paket

| Punkt | Erfüllung |
| --- | --- |
| 1. Drei Programme mit Commit und SHA-256 | (a) `scripts/phase9_cphf_t6_verify.c`, Commit `b6b94b5` (unverändert bis `d8020da`), SHA-256 `8ce713041a90e543…`; (b) `scripts/phase9_cphf_t6_check.py`, Commit `b6b94b5`, `c74b2ddf70a5154d…`; (c) fremd: `chrispbsmolen/ca-tools` `tools/cphf/cphfcheck.c` am Commit `2be5ad6`, `25349e3acdf31e7b…`. Alle drei `0` ungedeckt über alle 6-Mengen, Negativkontrollen schlagen an (§2). |
| 2. `ca_verify` auf dem Array | **nicht gelaufen**: `CA(3543111; 6, 20, 11)` wurde beim Einlesen wegen der Speichergrenze der Sitzung beendet, `CA(48275121; 6, 27, 17)` nicht versucht. |
| 3. `verify_independent.py` | entfällt. |
| 4. Brücke, gleicher Konverter-Commit und gleiche Ausrollart | Brückentest §8 und beide Kandidaten mit demselben Konverter `scripts/phase9_cphf_t6_to_catools.py` (Commit `b6b94b5`, SHA-256 `6a10f52ff5a10576…`) und derselben Ausrollart `cphfcheck … expand … affine` (ca-tools `2be5ad6`). |
| 5. Ablage | Familien und SHA-256 im Paketordner `submission_prep_cphf_t6/`, Array-SHA-256 und Logs hier (§2, §8); keine Arrays unter `results/`. Stand 30.11.2026 (nach §10.4): `HOW.md` `6a9f57008a86492bfdcc2bcdc851463633da968f40c81c92433790e86b97d95c`, `PR_BODY.md` `a70b9c2879660a66f146244d78eba5dc10430047a2a3cc429bf0d12f49bfc74d`; Familien unverändert. |

## 10. Tagesprüfung am 30.11.2026 (verkürzter Ablauf, §5 Punkt 5)

Claude, Branch `claude/phase9b-tagespruefung` ab `main @ 39789da`. Ziel `chrispbsmolen/ca-tools` HEAD **`7b924c6e42baab74fb41ee68a9deaeb067967b06`** (`2026-11-29T18:17:13-06:00`, per `git ls-remote` bestätigt). Lokale Kopie (`git worktree` am HEAD, Paket als `submissions/jeserigk-phase9b-cphf-t6-2026-11/` mit `certificates.csv`, beiden Familien, `HOW.md`); nichts nach außen. Gates: `verifiers/SHA256SUMS` 3/3, `test_verifiers.py` 23/23, `git diff main` auf geschützten Pfaden leer.

| Schritt | Befehl | Exit | Ergebnis |
| --- | --- | --- | --- |
| a) | `sha256sum -c SHA256SUMS` in `docs/phase9/submission_prep_cphf_t6/` und `data/phase9_cphf_t6/`; `sha256sum` Konverter und `PR_BODY.md` | `0`, `0` | Paket 4/4 OK, Daten 8/8 OK. `CPHF_2_20_11_6.txt` `4ab6bfc718ebcf3dbc0e8dbd595ae8eeaf135425b3ffbaa21c467dd3229d0b2d`, `CPHF_2_27_17_6.txt` `6ffcc3078b6b844f973d214784638ed6caefffb54ea23457b73aa3bcc8453ebc`, Konverter `6a10f52ff5a10576…` (= §9), `PR_BODY.md` `9fd1537de41d0096…` (letzter Commit `d2d20c4`, 29.11.) |
| b) ca-tools | `git diff --stat 2be5ad6..7b924c6 -- tools/cphf/cphfcheck.c tools/check_certificates.py tools/consistency.py` | `0` | **leer** (53 Commits dazwischen) |
| b) eigenes Repo | `git log -- scripts/phase9_cphf_t6_to_catools.py` | `0` | einziger Commit `b6b94b5` (= Brückentest-Commit, §9 Punkt 4); keine Änderung seither |
| c) | `python3 tools/consistency.py --check --pr` | — | **entfallen** per Nachtrag (§5 Punkt 5). Lauf: **nicht abgeschlossen.** Zwei Läufe (Start 00:53 und 01:34 UTC) am Zeitlimit der Sitzung beendet (zuletzt 2 h), ohne Ausgabe; das Skript gibt erst am Ende aus. Es lief in `check_constructions`/`check_constant_rows` (wiederholte `ca_verify`-Aufrufe an `t = 5, v = 3`-Arrays fremder Zeilen), 2 vCPU. Das Skript prüft Tabelle, Arrays und versionierte Markdown-Dateien; der unversionierte Paketordner wird davon nicht erfasst, und `HOW.md` nennt keine Repo-Pfade. |
| d) | `python3 tools/check_certificates.py submissions/jeserigk-phase9b-cphf-t6-2026-11 --light` | `0` | **PASS** beide, `exceeds_table` (5300031 bei `k = 21`; 72412673 bei `k = 27`), Ausrollung `smc-1-affine`, `family_sha256` `4351094d7c4ca8a8…` bzw. `094d710091ed9e8d…`, Zufallsscreen je 100000 6-Mengen ohne Lücke (Hinweis, kein Beweis); `2 s` |
| e) 2a | `python3 scripts/pruefer/tabelle.py <ca-tools>/table/ 3543111,6,20,11 48275121,6,27,17` | `0` | `(6,20,11)`: Tabelle **5300031** (`k' = 21`, CITED), unser N 3543111 kleiner. `(6,27,17)`: Tabelle **72412673** (`k' = 27`, CITED), unser N 48275121 kleiner. Werte gleich wie an `2be5ad6`. |
| e) 2b | `git ls-remote origin 'refs/pull/*/merge'`; Diff der offenen PRs gegen HEAD | `0` | offen: `#116` (smolen, `t = 5, v = 3`), `#117` (vanhorn, `t = 5, v = 3`); **keine** Zeile mit `t = 6` und `v = 11` oder `17`. Issues: nicht lesbar (API für ca-tools in der Sitzung gesperrt, Seitenabruf von `robots.txt` verboten); die PR-Liste per Seitenabruf war veraltet (Stand 31.10.) und wurde nicht verwendet. |
| f) | `python3 scripts/phase9_cphf_t6_to_catools.py data/phase9_cphf_t6/cphf_q11_k20_punc.json CPHF_2_20_11_6.txt --rebuild-check`, ebenso `q17_k27` | `0`, `0` | „Neuaufbau gleich Datei: True“ beide; SHA-256 gleich a) |

**Seit `2be5ad6` neu, geprüft:** `#106` (Bai, `submissions/bai-xundi-2026-11-deposit-t5t6/external.csv`) legt `CA(3382071; 6, 18, 11)` und `CA(9282325; 6, 21, 13)` ab, beide „elliptic two-block (Thm 9.1)“. **Berichtigung 30.11.:** Das sind Ablagen, keine Zeilen von `ca_table.csv.gz` (an `7f522b4` geprüft); die frühere Angabe „neu in der Tabelle“ war falsch. Beide berühren `k >= 20` bei `v = 11` bzw. `v = 17` nicht. Bais Dateien `submissions/bai-xundi-2026-11-cphf/` und die Einträge `cphf-smc2006`, `singer-cphf-bai2026` in `table/references.csv` ohne Diff.

**Regel 3 (Dominanz):** Keine eigene Datei aus Paket 1–3 dominiert die beiden Arrays. Geprüft: `claims.csv` aller fünf `submissions/jeserigk-*` am HEAD (80 Zeilen) und `docs/phase8/submission_prep/pkg1..3/claims.csv`, `staging/`, `submission/`: keine Zeile mit `t = 6` und `v = 11` oder `17`.

**Nicht gelaufen:** `ca_verify` auf den ausgerollten Arrays (wie §9 Punkt 2). Issue-Liste des Ziels (s. 2b).

**Ergebnis:** a), b), d), e), f) bestanden; kein Abbruchkriterium erfüllt (b leer, Hashes gleich, keine Kollision, beide Tabellenwerte größer als unser N). c) nicht abgeschlossen; per Nachtrag entfallen (Entscheidung Justus, 30.11.2026: `consistency.yml` am Pull Request des Ziels genügt). Belegart: gerechnet am 30.11.2026, außer c).

### 10.1 Nachtrag am 30.11.2026 (ca-tools `ed85c95`)

Ziel-HEAD **`ed85c95de881f8c8766b776c35cea578df5d0eb6`** (`2026-11-29T21:17:57-06:00`, Merge von `#117`; per `git ls-remote` bestätigt). Seit `7b924c6` neu: `#116`, `#117` gemergt, dazu `dae916b` (Paket 1 u. a. in die Tabelle übernommen).

| Schritt | Befehl | Exit | Ergebnis |
| --- | --- | --- | --- |
| b) ca-tools | `git diff --stat 2be5ad6..ed85c95 -- tools/cphf/cphfcheck.c tools/check_certificates.py` | `0` | **leer** |
| b) eigenes Repo | `git log -- scripts/phase9_cphf_t6_to_catools.py` | `0` | einziger Commit `b6b94b5`; unverändert |
| e) 2a | `python3 scripts/pruefer/tabelle.py <ca-tools @ ed85c95>/table/ 3543111,6,20,11 48275121,6,27,17` | `0` | `(6,20,11)`: Tabelle **5300031** (`k' = 21`, CITED) > 3543111. `(6,27,17)`: Tabelle **72412673** (`k' = 27`, CITED) > 48275121. Unverändert. |
| e) 2b | `git ls-remote origin 'refs/pull/*/head'`; nicht gemergte Köpfe ab `#110` gegen `ed85c95` | `0` | nicht gemergt: `#118` (`tools/consistency.py`, `tools/construction_cert.py`), `#119` (`tools/check_submission.py`, `tools/external_array.py`), `#120` (vanhorn, 10 Zeilen mit `t = 2, 3`). **Keine** Zeile mit `t = 6` und `v = 11` oder `17`; keiner berührt `cphfcheck.c` oder `check_certificates.py`. Ob die drei offen oder geschlossen sind, ist ohne API nicht lesbar. Issues weiter nicht lesbar. |
| Paket | `PR_BODY.md` Zeile 10 und `HOW.md` Zeile 14 auf `ed85c95` (Tabellenstand); `HOW.md` Zeile 43 bleibt `2be5ad6` (Werkzeug `cphfcheck.c`, dort gerechnet, seither ohne Diff) | | |
| Paket | `python3 tools/pr_contact.py PR_BODY.md` (ca-tools `ed85c95`) | `0` | **PASS** |
| Paket | `sha256sum CPHF_2_20_11_6.txt CPHF_2_27_17_6.txt certificates.csv HOW.md > SHA256SUMS`; `sha256sum -c SHA256SUMS` | `0` | 4/4 OK. Neu: `HOW.md` `0870521457d6475b4577aa31fa0118f212247fb8f4e1bde1bfd0947857942f78`; `PR_BODY.md` `6e45421aefb7cbf6ecd5c4a1dce5c00689c1588de8794c6a4d2ad7c071592a7c`. Familien und `certificates.csv` unverändert. |

**Ergebnis Nachtrag:** kein Abbruchkriterium erfüllt (b leer, keine Kollision, beide Tabellenwerte größer als unser N). Einreichung frei mit Freigabe von Justus; am Einreichungstag a), b), d), e), f) nach §5 Punkt 5 am dann gültigen HEAD.

### 10.2 Nachtrag am 30.11.2026 (ca-tools `23d7331`)

Ziel-HEAD **`23d7331d43e74d237bb5d652a16032c7d71304ee`** (Merge von `#119`; per `git ls-remote` bestätigt). Seit `ed85c95` gemergt: `#118` (`tools/consistency.py`, `tools/construction_cert.py`), `#119` (`tools/check_submission.py`, `tools/external_array.py`). Branch `claude/phase9b-d-wiederholung` ab `main @ f14a3ab`.

| Schritt | Befehl | Exit | Ergebnis |
| --- | --- | --- | --- |
| b) ca-tools | `git diff --stat 2be5ad6..23d7331 -- tools/cphf/cphfcheck.c tools/check_certificates.py tools/check_submission.py tools/cphf_cert.py tools/builds_on.py tools/provenance.py` | `0` | nur `tools/check_submission.py` (12 +, 3 −, aus `#119`); die übrigen fünf leer. Nach Regel §5 Punkt 5: nur d) neu. |
| b) eigenes Repo | `git log -- scripts/phase9_cphf_t6_to_catools.py` | `0` | einziger Commit `b6b94b5`; unverändert |
| b) Ziel | `git diff --stat ed85c95..23d7331 -- table/ submissions/` | `0` | **leer**; daher Pakettext (`HOW.md`, `PR_BODY.md` mit Tabellenstand `ed85c95`) unverändert, Paket-`SHA256SUMS` 4/4 OK |
| d) | `python3 tools/check_certificates.py submissions/jeserigk-phase9b-cphf-t6-2026-11 --light` (lokale Kopie am HEAD) | `0` | **PASS** beide, `exceeds_table` (5300031 bei `k = 21`; 72412673 bei `k = 27`), `family_sha256` `4351094d7c4ca8a8…` bzw. `094d710091ed9e8d…` (gleich §10), Zufallsscreen je 100000 6-Mengen ohne Lücke; `2 s` |
| e) 2a | `python3 scripts/pruefer/tabelle.py <ca-tools @ 23d7331>/table/ 3543111,6,20,11 48275121,6,27,17` | `0` | `(6,20,11)`: **5300031** > 3543111; `(6,27,17)`: **72412673** > 48275121; unverändert |
| e) 2b | Köpfe `refs/pull/*/head` gegen `23d7331` | `0` | nicht gemergt: `#120` (vanhorn, 10 Zeilen mit `t = 2, 3`), `#121` (smolen, `ca_count.c`, `tools/check_upgrades.py`, `tools/external_array.py`, Tests; keine Tabellenzeile). **Keine** Zeile mit `t = 6` und `v = 11` oder `17`; keiner berührt die sechs Dateien aus b). Status offen/geschlossen und Issues ohne API nicht lesbar. |

**Ergebnis 10.2:** d) PASS, kein Abbruchkriterium erfüllt. Einreichung frei mit Freigabe von Justus.

### 10.3 Nachtrag am 30.11.2026 (ca-tools `7f522b4`, HOW.md Zeile 18)

Ziel-HEAD **`7f522b458093adc09eda22310bd6a417fa0a7f74`** (`2026-11-30T01:31:35-06:00`, Merge von `#120`; per `git ls-remote` bestätigt). Seit `23d7331` gemergt: `#122` (kukuiev, `t = 2, 3, 4`), `#120` (vanhorn, `t = 2, 3`). Branch `claude/phase9b-how-zeile18` ab `main @ 3a50317`.

**Änderung (Bedingung der Freigabe, Justus 30.11.):** `HOW.md` Zeile 18 nannte „at that commit“ (seit §10.1 `ed85c95`) zusammen mit den PRs `#98`–`#101` und den Issues `#85`, `#86` vom 29.11. Neu: Tabellenabgleich am Commit aus Zeile 14 (`ed85c95`), mit dem Hinweis, dass die drei Tabellendateien bis `7f522b4` unverändert sind; PRs mit Datum und nur die gelesenen (29.11.: `#98`–`#101`; 30.11. nicht gemergt gelesen: `#116`–`#121`, §10 bis §10.3); Issues `#85`, `#86` ausdrücklich „read on 29 November“. Zeile 14 und `PR_BODY.md` bleiben bei `ed85c95`, weil die Tabellendateien seither gleich sind. Familien, `certificates.csv`, `PR_BODY.md` unverändert.

| Schritt | Befehl | Exit | Ergebnis |
| --- | --- | --- | --- |
| a) | `sha256sum … > SHA256SUMS`; `sha256sum -c` im Paketordner und in `data/phase9_cphf_t6/` | `0` | Paket 4/4, Daten 8/8. Neu nur `HOW.md` `951c6d76c2a954a3c15f344c76277ff67f5ec66c8d8c09250721557ead439e8d`; `PR_BODY.md` `6e45421a…` (gleich §10.1) |
| b) ca-tools | `git diff --stat 2be5ad6..7f522b4 --` die sechs Dateien aus §5 Punkt 5 b) | `0` | nur `tools/check_submission.py` (aus `#119`, wie §10.2); seit `23d7331` keiner der sechs geändert |
| b) eigenes Repo | `git log -- scripts/phase9_cphf_t6_to_catools.py` | `0` | einziger Commit `b6b94b5` |
| b) Ziel | `git diff --stat ed85c95..7f522b4 -- table/` | `0` | **leer**. `submissions/`: neue Ordner von `#120`, `#122` mit 169 Zeilen, `t = 2, 3, 4`; keine mit `t = 6` |
| d) | `python3 tools/check_certificates.py submissions/jeserigk-phase9b-cphf-t6-2026-11 --light` (lokale Kopie am HEAD, neue `HOW.md`) | `0` | **PASS** beide, `exceeds_table`, `family_sha256` `4351094d…` / `094d7100…` (gleich §10) |
| e) 2a | `python3 scripts/pruefer/tabelle.py <ca-tools @ 7f522b4>/table/ 3543111,6,20,11 48275121,6,27,17` | `0` | **5300031** > 3543111; **72412673** > 48275121; unverändert |
| e) 2b | Köpfe `refs/pull/*/head` gegen `7f522b4` | `0` | nicht gemergt nur `#121` (Werkzeuge, keine Tabellenzeile, unverändert seit §10.2). Issues nicht gelesen. |

**Ergebnis 10.3:** d) PASS, kein Abbruchkriterium erfüllt. Fork-Zweig erst nach Ja von Justus zu diesem PR.

### 10.4 Nachtrag am 30.11.2026 (Regel 2c, Zwei-Block-Arrays von Bai; ca-tools `7f522b4`)

Auftrag Justus 30.11.: Bai-Satz zu `(6, 18, 11)` verworfen; §10 berichtigt (Ablage, keine Tabellenzeile). 2c nachholen für paper B, Thm. 9.1 und Tabelle 4, sowie Bai2026d (`twoblock-bai2026`, `doi:10.5281/zenodo.24055371`), Thm. 5.2. Ziel-HEAD weiter **`7f522b458093adc09eda22310bd6a417fa0a7f74`** (per `git ls-remote` bestätigt).

**Primärquellen nicht gelesen.** Der Abruf der Zenodo-Seiten `24054350` (paper B, v2) und `24055371` (Bai2026d) braucht in dieser Sitzung eine Freigabe, die nicht beantwortet wurde. Die Frage „Schließt Thm. 5.2 `t = 6` bei `q = 11, 17` aus, oder fehlt nur eine Instanz?“ ist **offen**. Gelesen wurde nur, was in ca-tools steht (Bais eigene Texte und Zeilen):

| Quelle in ca-tools @ `7f522b4` | Inhalt |
| --- | --- |
| `submissions/bai-xundi-2026-11-deposit-t5t6/external.csv`, `HOW.md` | „elliptic two-block (Thm 9.1)“, Zeilen nach paper B, Tabelle 4: `CA(3382071; 6, 18, 11)`, `CA(9282325; 6, 21, 13)`; `N = 2q^6 - q^5` (nachgerechnet) |
| `table/ca_table.csv` (Quelle paper B, Thm. 9.1, `cert_ell_t6_q*.json`) | `t = 6`: `(q, k, N) = (16, 25, 33554431)`, `(23, 33, 296071777)`, `(25, 36, 488281249)`; `N = 2q^6 - 1` (nachgerechnet) |
| `submissions/bai-xundi-2026-11-genus2/HOW.md`, `claims.csv` | Thm. 5.2 (Bai2026d): Kurve `y^2 = f(x)` vom Geschlecht 2 mit zwei rationalen Punkten im Unendlichen, `V = L(a Inf+ + b Inf-)`, `a + b = t + 3`, zwei Stellen `Q1, Q2` vom Grad 2; `2q^t - q^(t-2)` Zeilen; Spalten = rationale Punkte; das Paar `Q1, Q2` „is chosen so that“ auf jeder `t`-Menge ein Block ein OA vom Index 1 ist. `t = 6`: nur `CA(232897; 6, 16, 7)` |
| `table/ca_table.csv`, alle Zeilen mit `24055371` oder `24216385` | `t = 6` nur `(7, 16, 232897)` |

**Keine Instanz** mit `t = 6`, `v = 11`, `k >= 20` oder `v = 17`, `k >= 27` aus diesen Bauarten am Tagescommit. Eine solche wäre kleiner als unsere: elliptisch `2q^6 - q^5` = 3382071 / 46855281, Genus 2 `2q^6 - q^4` = 3528481 / 48191617, unsere 3543111 / 48275121. Die Form `2q^6 - 1` (3543121 bei `q = 11`) wäre nicht kleiner.

**Argument, nicht belegt (nicht im Pakettext):** Alle fünf elliptischen `t = 6`-Instanzen haben genau `k = q + 1 + floor(2 sqrt q)` Spalten, die Hasse-Weil-Höchstzahl rationaler Punkte (18, 21, 25, 33, 36). Wenn die Spalten bei Thm. 9.1 die rationalen Punkte sind (für Genus 2 sagt Bais Text das, für Thm. 9.1 nicht gelesen), ist elliptisch höchstens `k = 18` bei `q = 11` und `k = 26` bei `q = 17` möglich, also nie 20 bzw. 27. Für Genus 2 lässt die Serre-Schranke `q + 1 + 2 floor(2 sqrt q)` 24 (`q = 11`) und 34 (`q = 17`) Punkte zu; das schließt **nichts** aus. Ob Thm. 5.2 bei `t = 6` zusätzliche Bedingungen stellt (z. B. an `q` oder die Existenz von `Q1, Q2`), ist ungeklärt. Keine Genus-2-Rechnung (Auftrag).

**Pakettext:** `HOW.md` Zeile 3 um einen Absatz ergänzt (an Zeile 3 angehängt, damit die Zeilenbezüge 14, 18, 43 gleich bleiben), nur mit den Angaben der Tabelle oben; `PR_BODY.md` Zeile 15 ein Halbsatz. Familien, `certificates.csv` unverändert.

| Schritt | Befehl | Exit | Ergebnis |
| --- | --- | --- | --- |
| a) | `sha256sum … > SHA256SUMS`; `sha256sum -c` Paket und `data/phase9_cphf_t6/` | `0` | 4/4, 8/8. `HOW.md` `6a9f57008a86492bfdcc2bcdc851463633da968f40c81c92433790e86b97d95c`, `PR_BODY.md` `a70b9c2879660a66f146244d78eba5dc10430047a2a3cc429bf0d12f49bfc74d` |
| `pr_contact.py` | `python3 tools/pr_contact.py PR_BODY.md` (ca-tools `7f522b4`) | `0` | **PASS** |
| b) | `git diff --stat 2be5ad6..7f522b4` (sechs Dateien); Konverter-`git log` | `0` | wie §10.3: nur `check_submission.py` (`#119`); Konverter nur `b6b94b5` |
| d) | `python3 tools/check_certificates.py submissions/jeserigk-phase9b-cphf-t6-2026-11 --light` | `0` | **PASS** beide, `exceeds_table`, `family_sha256` unverändert |
| e) 2a | `tabelle.py` am HEAD | `0` | 5300031 > 3543111; 72412673 > 48275121 |
| e) 2b | Köpfe `refs/pull/*/head` | `0` | nicht gemergt nur `#121` (Kopf `8c71ef2`, unverändert seit §10.2) |

**Ergebnis 10.4:** d) PASS. **Einreichung bleibt gesperrt**, bis Thm. 9.1/Tabelle 4 (paper B) und Thm. 5.2 (Bai2026d) im Original gelesen sind.

### 10.5 Abbruchvermerk 30.11.2026: Bai2026d dominiert beide Arrays

**Entscheidung Justus, 30.11.2026: Phase 9B eingestellt (Option A).** Nicht eingereicht. `HOW.md`, `PR_BODY.md`, `SHA256SUMS` im Paketordner auf den Stand von `main @ 3a50317` zurückgesetzt (`HOW.md` `0870521457d6475b…`, `PR_BODY.md` `6e45421aefb7cbf6…`, `sha256sum -c` 4/4); die Ergänzungen und Hashes aus §10.3–10.4 gelten damit nicht mehr. Suchlinie CPHF `t = 6` geparkt. Kein Fork-Zweig, nichts nach außen.

Gelesen (Abruf freigegeben von Justus, 30.11.): Bai XunDi, „Two-block covering arrays from elliptic curves and curves of genus two“, Preprint vom 8.11.2026 (`twoblock-bai2026`), Fassung `v1` im alphaXiv-Index (`2611.two-block-covering-arrays-curves`), S. 1–2, 7–13. Die Zenodo-Seiten selbst blieben gesperrt (Rate-Limit, API per `robots.txt`); paper B Thm. 9.1/Tab. 4 nicht gelesen, für den Befund nicht nötig (Bai2026d zitiert es als [3, Thm. 9.1]).

- **Thm. 5.2 (Blockkriterium):** Die Zeilen `C_Q1 ∪ C_Q2` bilden ein CA der Stärke `t` genau dann, wenn kein `x_T` in `([Q1] + W) ∩ ([Q2] + W)` liegt; die Bedingung (S2) hängt weder von `t` noch von `D` ab, für Genus 2: `[Q1 − Q2] ∉ Δ`. Zeilenzahl `2q^t − q^(t−2)`. **Keine Einschränkung auf `t` außer `t ≥ g`; `t = 6` ist nicht ausgeschlossen.**
- **Thm. 6.4 / Kor. 6.5:** Existenz eines guten Paares bewiesen für `q ≥ 23`; für `q ≤ 19` durch die Kurven der Tabelle 2 belegt, mit (S2) per Programm nach Prop. 6.2 geprüft. Tabelle 2 enthält `q = 11, n = 24` und `q = 17, n = 32`.
- **Tabelle 3 (Rekorde, Genus 2, Thm. 5.2), Zeilen `t = 6`:** `CA(3528481; 6, 24, 11)` (und `v = 10`: 3528479); `CA(48191617; 6, 32, 17)` bis `v = 14`. Zusätzlich elliptisch (Kor. 3.3) `CA(46855281; 6, 26, 17)` und `CA(3382071; 6, 18, 11)`.
- **Prüfung in Abschnitt 6.6 (b):** Rangbedingung numerisch auf allen bzw. bis zu 1947792 `t`-Mengen für die Kurven der Tabelle 2 mit `q ≤ 19`, `t ∈ {4, 5, 6}` (außer `(q, t) = (11, 4)`); explizit ausgerollt und geprüft nur `CA(33271; 5, 16, 7)` und `CA(232897; 6, 16, 7)`.

**Folge:** `CA(3528481; 6, 24, 11)` dominiert unser `CA(3543111; 6, 20, 11)` (4 Spalten mehr, 14630 Zeilen weniger); `CA(48191617; 6, 32, 17)` dominiert unser `CA(48275121; 6, 27, 17)` (5 Spalten mehr, 83504 Zeilen weniger). Beide sind veröffentlicht (Zenodo, 8.11.2026) und als Rekord unterhalb der Tabelle angegeben, nur nicht als Instanz in ca-tools abgelegt. Antwort auf die Frage aus §10.4: **Thm. 5.2 schließt `t = 6` bei `q = 11, 17` nicht aus; es fehlt nur die Instanz in ca-tools.**

**Abbruch.** Die Einreichung Phase 9B ist mit dem jetzigen Inhalt nicht vertretbar: eine Meldung „exceeds table“ ohne Hinweis auf eine veröffentlichte, dominierende Konstruktion widerspricht Regel 2c. Der Satz in `HOW.md` Zeile 3 („no two-block array … at commit 7f522b4“) ist für ca-tools wahr, aber ohne die Tabelle-3-Angabe irreführend; Der Pakettext wurde danach zurückgesetzt (siehe oben). Belegart: gelesen (Primärquelle, Fassung v1 über alphaXiv), nichts nachgerechnet.
