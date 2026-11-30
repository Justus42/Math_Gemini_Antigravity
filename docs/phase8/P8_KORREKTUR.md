# P8-KORR: Duplikatzeilen in Phase 8 und Lift `(5, 18, 16)` (`docs/phase8/P8_KORREKTUR.md`)

- **Datum/Phase:** 30.11.2026, Phase 8, nur Vorbereitung, nichts nach außen. Lauf-ID `P8-KORR`.
- **Basis:** `main @ 0897fec`, Branch `claude/p8-korrektur`. Checkliste 2a–2e **nicht** gelaufen (erst bei Freigabe).
- **Modus:** keine Suche. Lift (`scripts/phase7_lift.py`), Duplikat-Entfernung `awk '!s[$0]++'`, Zählung mit beiden Verifiern.
- **Programme:** [`scripts/p8korr/p8_korrektur.py`](../../scripts/p8korr/p8_korrektur.py), [`run_ca_verify.sh`](../../scripts/p8korr/run_ca_verify.sh), [`run_verify_independent.sh`](../../scripts/p8korr/run_verify_independent.sh). Rohdaten: [`p8korr_counts.json`](p8korr_counts.json). Log: [`results/phase8_korr/VERIFICATION_LOG.md`](../../results/phase8_korr/VERIFICATION_LOG.md).
- **Hardware:** 2 vCPU Intel Xeon @ 2,30 GHz, Python 3.13.18. Seed: keiner (deterministisch).
- **Zeitbudget:** 60 min CPU. Verbraucht höchstens **≈ 30 min** (Lift + Zählung 58 s, Lift Teil B 7 s, `ca_verify` 753 s Wandzeit mit 2 Threads ≤ 1506 s CPU, `verify_independent` 136 s, abgebrochener erster `ca_verify`-Lauf mit `-O2` 54 s, Test 50 s). Kein Durchsatz (keine Züge).

## Positivkontrolle (Gate 0)

`(3, 27, 20)` ergibt `17120` Zeilen, SHA-256 `aa29f2e5…cd5498` wie in [`REDUNDANZ_T3.md`](../REDUNDANZ_T3.md). **Bestanden.**

## Teil A: Duplikate

Alle **30/30** Arrays byte-gleich neu erzeugt (SHA-256 gleich `pkg*/SHA256SUMS`). Alle **30/30** Duplikatzahlen gleich der Vorhersage (16 Zellen > 0, 14 Zellen = 0). Kein Abbruch.

| Zelle `(t, k, v)` | eingereicht `N` | Duplikate | ohne Duplikate `N` | SHA-256 (ohne Duplikate) | MiB | `ca_verify` | `verify_independent` | dual-verifiziert |
|---|---:|---:|---:|---|---:|---|---|---|
| `(4, 29, 24)` | 672867 | 27 | **672840** | `81464b2c7a68621f2c314e7d945cc96414e9a558d1407e88a9d315f51141fa88` | 46.98 | Exit 0 (57.1 s) | nicht gelaufen (Budget) | nein |
| `(4, 29, 25)` | 691092 | 20 | **691072** | `9e7874bc2f5f5ead1f465a6b61a55e710ed859def83ecdc53395491c4d555b47` | 48.93 | Exit 0 (62.7 s) | nicht gelaufen (Budget) | nein |
| `(5, 18, 14)` | 1220608 | 2 | **1220606** | `7269dc872b767fcd1c0be3a28aeae5e69d219174392f0b079c84404b5ab108b5` | 47.20 | Exit 0 (201.1 s) | nicht gelaufen (Budget) | nein |
| `(4, 27, 21)` | 431250 | 4 | **431246** | `acf43ca3292a70ea35b89c6a3c9e0f9cd1b78e67b3b4b52dbb7bde5e78335ee7` | 27.14 | Exit 0 (19.0 s) | nicht gelaufen (Budget) | nein |
| `(4, 27, 22)` | 442500 | 3 | **442497** | `d0c82b52922ff59a271bdb82d383cf167c13409735dc7309c1f4de285d4299fe` | 28.30 | Exit 0 (20.2 s) | nicht gelaufen (Budget) | nein |
| `(4, 27, 23)` | 458125 | 2 | **458123** | `c307cef520b630671ead75cab6302d1d2336bd4a9f8f7364c40a21d05676cedd` | 29.76 | Exit 0 (22.5 s) | nicht gelaufen (Budget) | nein |
| `(4, 27, 24)` | 476250 | 2 | **476248** | `0e1d055954b0a030c0f676529a352f905e116f3599728012842fc332ca68df41` | 31.40 | Exit 0 (26.9 s) | nicht gelaufen (Budget) | nein |
| `(3, 27, 20)` | 17125 | 5 | **17120** | `aa29f2e54c76b4a1fcd725f968994766124398cc44861978642b1727e4cd5498` | 1.06 | Exit 0 (0.1 s) | Exit 0 (4.3 s) | ja |
| `(3, 27, 21)` | 17250 | 4 | **17246** | `06557b80a371d923f502a4587516a4edc81ff07f973f35f103d039bb37c1c473` | 1.09 | Exit 0 (0.1 s) | Exit 0 (4.8 s) | ja |
| `(3, 27, 22)` | 17700 | 3 | **17697** | `c9e3afc6da2a3951d20ffb836f3289280449d603f0d24cdcf2f4fc33dcd65dbf` | 1.13 | Exit 0 (0.1 s) | Exit 0 (5.4 s) | ja |
| `(3, 27, 23)` | 18325 | 2 | **18323** | `cf543ee2d3a161535d5cf479f666726fe315e2d18f2b9f204f5824b4430b38cc` | 1.19 | Exit 0 (0.0 s) | Exit 0 (5.6 s) | ja |
| `(3, 27, 24)` | 19050 | 2 | **19048** | `144735e5c93d2a2a7f59f53904c427611c24ffdbb9311fb00b85bee01ef7fa01` | 1.26 | Exit 0 (0.0 s) | Exit 0 (6.0 s) | ja |
| `(4, 18, 14)` | 76288 | 2 | **76286** | `5ee9719a595094537b8d5c9be745b2738a90078f005d0dcf68895144c62e8b06` | 2.95 | Exit 0 (0.3 s) | Exit 0 (48.9 s) | ja |
| `(4, 18, 15)` | 80640 | 3 | **80637** | `8d9bd9798b76348ba5d88665c09da429bda71d50251371f2df968a6d551c4c32` | 3.21 | Exit 0 (0.3 s) | Exit 0 (61.9 s) | ja |
| `(4, 27, 20)` | 428125 | 5 | **428120** | `eeb4defb22d83c89e884781f2d7a99a42e27ef7bb80ab09f7b2ee10d5e2cdf35` | 26.54 | Exit 0 (17.0 s) | nicht gelaufen (Budget) | nein |
| `(4, 25, 22)` | 381938 | 9 | **381929** | `c2c6bc99f5952ccdb7e06c8b9eed487052e949fc184e3f8d42b4dc36c5d81d36` | 22.95 | Exit 0 (11.9 s) | nicht gelaufen (Budget) | nein |

Übrige 14 Zellen: 0 Duplikate (Vorhersage 0): `(4,27,25)`, `(3,11,9)`, `(3,13,11)`, `(3,15,13)`, `(3,21,19)`, `(4,11,9)`, `(4,13,11)`, `(4,15,13)`, `(4,19,17)`, `(4,21,19)`, `(5,11,9)`, `(5,13,11)`, `(5,15,13)`, `(6,11,9)`.

## Teil B: `(5, 18, 16)`

- **Tabelle:** `table/ca_frame.csv` von `chrispbsmolen/ca-tools @ 0ec0695` (Commit 2026-11-30 14:56 UTC, heute neu gelesen): `(5, 18, 16) = 1419855`; größere `k` derselben Reihe `(t, v) = (5, 16)` ab `k = 25` mit `N >= 2031616`. Tabelle `> 1359872`, Teil B läuft.
- **Liste:** `data/phase8_q16_hybrid/R_q16_v16_trace_m332.txt`, SHA-256 gleich `data/phase8_q16_hybrid/SHA256SUMS`; `M(R)`: 332 Zeilen, 0 Lücken.
- **Ergebnis:** `N = 1359872` (= Vorhersage `332 · 16^3`), 0 Duplikate, SHA-256 `78a54efeca901232b8147c79d7ac0cac65e2ff7d1ed7d003e31d23443fd03837`, **55,50 MiB** (`58195968` B).
- `ca_verify` Exit 0 (313,3 s, 2 Threads). `verify_independent`: **nicht gelaufen** (Schätzung ≈ 38 min CPU, Restbudget reichte nicht). Damit nach `RULES.md` §3 **noch nicht gültig**, nicht abgelegt.
- **Nachtrag 30.11. (Zweitprüfer):** `55,50 MiB` liegt über dem `50 MiB`-Einzeldatei-Limit, nach dem das Repo Zellen sortiert (Herkunft des Limits nicht geprüft). Die Zelle zählt damit zum Phase-8-Rest und wartet auf den Prüfweg für große Arrays; die Angabe „knapp unter 50 MiB“ in [`LANDKARTE.md`](../LANDKARTE.md) A3 war eine Schätzung (`2·N·k` Byte) und ist dort berichtigt.

## Belegart

- 7 Arrays: **dual-verifiziert** (beide Verifier Exit 0, SHA-256, Log, abgelegt in `results/phase8_korr/`).
- 10 Arrays (9 aus Teil A, `(5, 18, 16)`): nur `ca_verify` Exit 0; `verify_independent` nicht gelaufen, Ursache Budget. Schätzung für alle 10 zusammen ≈ 5,3 h CPU (`N · C(k, t)`, skaliert an `(4, 18, 14)` mit 45 s).
- Die Duplikat-freien Arrays für 9 der Zellen sind Teilmengen der eingereichten, von `ca-tools` geprüften Arrays (identische Zeilen entfernt); Gültigkeit folgt daraus durch Argument, ist aber nach §3 nicht der Beleg.
