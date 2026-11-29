# Phase 9B: Einreichungsvorbereitung `CPHF(2; k, q, 6)` (`docs/phase9/CPHF_T6_EINREICHUNG.md`)

- **Stand:** 29.11.2026, Claude (Phase-9B-Chat, Auftrag von Fable über Justus). Branch `phase9b/cphf-t6-einreichung` ab `main @ 69a83c1`.
- **Übernahme aus PR `#55`** (`exp/phase9-cphf-t6-pencil @ 26434fa`): `data/phase9_cphf_t6/` (`SHA256SUMS` 8/8 OK), `docs/phase9/CPHF_T6_*.md` (4 Dateien), `scripts/phase9_ap1_analyze.py`, `scripts/phase9_cphf_t6_check.py`, `scripts/phase9_cphf_t6_pencil.c`, `scripts/phase9_cphf_t6_verify.c`, `scripts/phase9_t6_pencil_scan.c`. **Nicht übernommen:** `STATUS.md` und `docs/RUN_LOG.md` (Vorschläge in §6).
- **Paket:** [`submission_prep_cphf_t6/`](submission_prep_cphf_t6/) mit `certificates.csv`, `CPHF_2_20_11_6.txt`, `CPHF_2_27_17_6.txt`, `HOW.md`, `PR_BODY.md`, `SHA256SUMS`. Slug-Vorschlag: `jeserigk-phase9b-cphf-t6-2026-11`.
- **Keine Außenwirkung.** Nichts eingereicht; Freigabe durch Justus.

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
| `verifiers/ca_verify` auf dem ausgerollten Array | **nicht gelaufen** (Prozess beim Einlesen von 3,5 Mio. Zeilen beendet, Speichergrenze der Sitzung) | nicht versucht | offen |
| `pr_contact.py` auf `PR_BODY.md` | PASS | | gerechnet |

## 3. Regel 2a/2b (live, 29.11.2026)

- **2a:** `chrispbsmolen/ca-tools` HEAD `2be5ad698b2d84eed71d9bd1839c5d32d7153664` (`2026-11-29T05:56:48Z`, per `git ls-remote` bestätigt); Abgleich mit `scripts/pruefer/tabelle.py` gegen `ca_frame.csv`, `ca_table.csv.gz`, `derived.csv`: beide Zellen kleiner (Tabelle §1).
- **2b:** Offene Pull Requests nach `refs/pull/*/merge`: `#98`, `#99`, `#100`, `#101` (eigener, Phase 8 Paket 1). Keiner hat eine Zeile mit `t = 6` und `v = 11` oder `17` (alle hinzugefügten `submissions/*.csv` gelesen). Offene Issues (Seitenabruf): `#85`, `#86`. `#86` sucht Arrays für Größen, die die Tabelle nur zitiert; beide Vergleichswerte sind CITED. Die GitHub-API von `ca-tools` war in dieser Sitzung gesperrt; ein Seitenabruf der PR-Liste lieferte einen veralteten Stand (31.10.) und wurde nicht verwendet.

## 4. Regel 2c (Herkunft)

Gelesen: Bai, paper B, `v2` (alphaXiv-Index), S. 1–3, 11–12, 17–20. Eintrag in [`../LITERATURE.md`](../LITERATURE.md) (Bai2026-Singer, SMC2006).

- **Gerüst:** Theorem 3.2 (Stärke 4): Zeile 1 zwei Bahnen der symmetrischen Potenz eines Singer-Zyklus von `PG(1, q)`, Zeile 2 zwei Bahnen einer zyklischen Gruppe der Ordnung `q + 1` auf Kegelschnitten eines Büschels.
- **Stärke 6:** §6, „Computer results: strength six“: Die analoge Bauart lässt einige 6-Mengen vom Typ `3A + 3B` ungedeckt; Streichen einer kleinsten treffenden Spaltenmenge gibt Sherwood-`CPHF(2; k, q, 6)` für `(q, k) = (8,15), (9,16), (11,19), (13,22), (16,23), (17,26), (19,30), (23,32), (25,34)`; ausdrücklich Computerergebnisse ([4, §7.2] = Fassung 1).
- **`ca-tools`:** Diese Familien stehen in `submissions/bai-xundi-2026-11-cphf/` (`builds_on` `cphf-smc2006;new doi:10.5281/zenodo.23787053`); `references.csv` führt heute `singer-cphf-bai2026`.
- **Unser Schritt:** dieselbe Form mit anderer Wahl der Verdrehungen `(g1, g2, alpha, beta, m2)`; bei `q = 11` und `q = 17` bleiben weniger `3 + 3`-Mengen ungedeckt, und es müssen 4 bzw. 9 Spalten gestrichen werden statt 5 bzw. 10 (aus `2q + 2` minus Bais `k`). Dass unsere Zeile 2 Bais Bauart für `t = 6` entspricht, ist unsere Lesart; Bais Familiendateien haben wir nicht mit unseren verglichen.
- **Belegart:** Lektüre von paper B in Teilen; keine Neuheitsaussage.

## 5. Offen vor einer Einreichung

1. Freigabe durch Justus (Regel 1).
2. Optional: `ca_verify` auf `CA(3543111; 6, 20, 11)` in GitHub Actions (hier Speichergrenze). Für die Einreichung nicht nötig: `ca-tools` prüft die Familie exakt.
3. Regel 2a/2b am Einreichungstag wiederholen.
4. Nach Merge dieses Branches PR `#55` mit Verweis schließen (erledigt, siehe PR).

## 6. Vorschläge für den Einreichungs-Chat (nicht eingetragen)

**`docs/RUN_LOG.md`, neue Zeile:**

`| P9B-CPHF-PREP | 2026-11-29 / Phase 9B Einreichungsvorbereitung (Claude, Branch phase9b/cphf-t6-einreichung ab main @ 69a83c1) | CPHF(2; 20, 11, 6) → CA(3543111; 6, 20, 11); CPHF(2; 27, 17, 6) → CA(48275121; 6, 27, 17) | Übernahme aus PR #55 (data/scripts/docs), Umwandlung in affine Form (scripts/phase9_cphf_t6_to_catools.py --rebuild-check), eigene Prüfer C + Python, ca-tools cphfcheck.c (full/auto) und check_certificates.py (light + exakt), Regel 2a/2b gegen ca-tools @ 2be5ad6 | deterministisch, keine Suche | < 30 s je Schritt | n/a | beide unc = 0 in drei Programmen; Neg.-Kontrollen FAIL; exceeds_table 5300031 / 72412673; Array-SHA 2db2ad30… / 858683b2… | Paket docs/phase9/submission_prep_cphf_t6/ vorbereitet; ca_verify auf dem ausgerollten Array nicht gelaufen (Speicher); keine Außenwirkung |`

**`STATUS.md`, neuer Abschnitt oder Punkt unter Phase 9:**

`- **Phase 9B CPHF t = 6, Einreichungsvorbereitung (29.11.2026, Branch phase9b/cphf-t6-einreichung):** zwei Familien CPHF(2; 20, 11, 6) und CPHF(2; 27, 17, 6), je eine Spalte mehr als Bais paper B bei gleichem N (3543111 bzw. 48275121), kleiner als ca-tools @ 2be5ad6 bei dieser Spaltenzahl (5300031 bzw. 72412673). Drei Prüfprogramme (eigen C, eigen Python, ca-tools cphfcheck.c) unc = 0; check_certificates.py PASS. Paket in docs/phase9/submission_prep_cphf_t6/, Vermerk docs/phase9/CPHF_T6_EINREICHUNG.md. Einreichung gesperrt bis Freigabe durch Justus. PR #55 geschlossen (Inhalte übernommen).`
