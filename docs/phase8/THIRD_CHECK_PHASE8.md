# Phase 8 — Regel-2d-Drittpruefung & Pre-Flight-Protokoll (`docs/phase8/THIRD_CHECK_PHASE8.md`)

- **Stand:** 2026-11-29 (Branch `chore/phase8-submission-prep` ab `origin/main @ 4e11c365fc1175bac1eb59bedbcb6dd953d4640b`)
- **Vergleichsstand `chrispbsmolen/ca-tools`:** `HEAD = 2be5ad698b2d84eed71d9bd1839c5d32d7153664` (`2026-11-29T05:56:48Z`)
- **Drittprogramm (Regel 2d):** Unabhaengiger C-Zaehler [`scripts/pruefer/zaehler.c`](../../scripts/pruefer/zaehler.c) (Claude Prueferchat, 26.11.2026; kompiliert mit `gcc -O3 -march=native`), zusaetzlich zu `verifiers/ca_verify` und `verifiers/verify_independent.py` (sowie `np_count.py` fuer die 5 Zellen aus `P8-FINAL-NACHPRUEFUNG`).
- **Hinweis zu `np_count.py`:** Das im Prueferchat (`P8-FINAL-NACHPRUEFUNG`) ad hoc genutzte Skript `np_count.py` ist nicht im Repo versioniert und `numpy` ist in der lokalen Devbox nicht installiert. Stattdessen wird der bereits auf `main` versionierte, unabhaengige C-Zaehler `scripts/pruefer/zaehler.c` verwendet.

## 1. Benchmark & Fall-Entscheidung (10-Min.-Shell-Cap)

| Benchmark-Zelle | `zaehler.c` POS | `zaehler.c` NEG | Ergebnis |
| --- | ---: | ---: | --- |
| `q = 9`: `CA(8748; 4, 11, 9)` | `0,03 s` (`rc=0`) | `0,03 s` (`rc=1`) | PASS / FAIL (Soll) |
| `q = 16`: `CA(80640; 4, 18, 15)` | `2,51 s` (`rc=0`) | `2,31 s` (`rc=1`) | PASS / FAIL (Soll) |
| `q = 25`: `CA(494375; 4, 27, 25)` | `56,03 s` (`rc=0`) | `50,70 s` (`rc=1`) | PASS / FAIL (Soll) |

- **Extrapolation:** Die 8 uebrigen schweren Zellen (`q=25 t=4 v=20..24`, `q=27 t=4 v=24..25`, `q=16 t=5 v=14`) benoetigen zusammen ~18–20 CPU-Minuten (~9–10 Min. Wall-Clock auf 2 vCPUs) -> **Fall 2 (> 7 Min. lokal)**.
- **Umsetzung:** Alle **22 schnellen/gebenchten Zellen** (`21` schnelle Zellen in `79,70 s` + `CA_494375_4_27_25` aus dem Benchmark) wurden direkt lokal mit `zaehler.c` POS (`rc=0`) + NEG (`rc=1`) bestanden. Die verbleibenden **8 schweren Zellen** sind im manuellen Workflow [`.github/workflows/verify-phase8-third-check.yml`](../../.github/workflows/verify-phase8-third-check.yml) (`workflow_dispatch`, `scope: remaining8 | open25 | all30`) angelegt (YAML-Check via Ruby `PASS`, Matrix-Check `8/25/30` `PASS`).

## 2. Gesamtstatus aller 30 Pareto-Zellen

| # | Pkg | Zelle | `np_count.py` (Prueferchat) | `zaehler.c` POS (`rc=0`) | `zaehler.c` NEG (`rc=1`) | Status Regel 2d |
| ---: | :---: | --- | :---: | --- | --- | --- |
| 1 | `pkg3` | `CA(972; 3, 11, 9)` | — | `rc=0` (0.01s) | `rc=1` (0.00s) | **PASS (lokal)** |
| 2 | `pkg3` | `CA(1870; 3, 13, 11)` | — | `rc=0` (0.01s) | `rc=1` (0.01s) | **PASS (lokal)** |
| 3 | `pkg3` | `CA(3094; 3, 15, 13)` | — | `rc=0` (0.01s) | `rc=1` (0.01s) | **PASS (lokal)** |
| 4 | `pkg3` | `CA(9747; 3, 21, 19)` | — | `rc=0` (0.06s) | `rc=1` (0.06s) | **PASS (lokal)** |
| 5 | `pkg3` | `CA(17125; 3, 27, 20)` | PASS (28.11.) | `rc=0` (0.30s) | `rc=1` (0.30s) | **PASS (lokal)** |
| 6 | `pkg3` | `CA(17250; 3, 27, 21)` | PASS (28.11.) | `rc=0` (0.36s) | `rc=1` (0.37s) | **PASS (lokal)** |
| 7 | `pkg3` | `CA(17700; 3, 27, 22)` | PASS (28.11.) | `rc=0` (0.37s) | `rc=1` (0.37s) | **PASS (lokal)** |
| 8 | `pkg3` | `CA(18325; 3, 27, 23)` | PASS (28.11.) | `rc=0` (0.37s) | `rc=1` (0.34s) | **PASS (lokal)** |
| 9 | `pkg3` | `CA(19050; 3, 27, 24)` | — | `rc=0` (0.29s) | `rc=1` (0.28s) | **PASS (lokal)** |
| 10 | `pkg3` | `CA(8748; 4, 11, 9)` | — | `rc=0` (0.01s) | `rc=1` (0.02s) | **PASS (lokal)** |
| 11 | `pkg3` | `CA(20570; 4, 13, 11)` | — | `rc=0` (0.07s) | `rc=1` (0.07s) | **PASS (lokal)** |
| 12 | `pkg3` | `CA(40222; 4, 15, 13)` | — | `rc=0` (0.25s) | `rc=1` (0.25s) | **PASS (lokal)** |
| 13 | `pkg3` | `CA(76288; 4, 18, 14)` | PASS (28.11.) | `rc=0` (2.16s) | `rc=1` (2.12s) | **PASS (lokal)** |
| 14 | `pkg3` | `CA(80640; 4, 18, 15)` | — | `rc=0` (1.78s) | `rc=1` (1.79s) | **PASS (lokal)** |
| 15 | `pkg3` | `CA(119068; 4, 19, 17)` | — | `rc=0` (2.15s) | `rc=1` (2.27s) | **PASS (lokal)** |
| 16 | `pkg3` | `CA(185193; 4, 21, 19)` | — | `rc=0` (5.35s) | `rc=1` (5.29s) | **PASS (lokal)** |
| 17 | `pkg3` | `CA(381938; 4, 25, 22)` | — | `rc=0` (34.90s) | `rc=1` (34.31s) | **PASS (lokal)** |
| 18 | `pkg3` | `CA(428125; 4, 27, 20)` | — | offen (CI `remaining8`) | offen (CI `remaining8`) | CI-Workflow bereit |
| 19 | `pkg2` | `CA(431250; 4, 27, 21)` | — | offen (CI `remaining8`) | offen (CI `remaining8`) | CI-Workflow bereit |
| 20 | `pkg2` | `CA(442500; 4, 27, 22)` | — | offen (CI `remaining8`) | offen (CI `remaining8`) | CI-Workflow bereit |
| 21 | `pkg2` | `CA(458125; 4, 27, 23)` | — | offen (CI `remaining8`) | offen (CI `remaining8`) | CI-Workflow bereit |
| 22 | `pkg2` | `CA(476250; 4, 27, 24)` | — | offen (CI `remaining8`) | offen (CI `remaining8`) | CI-Workflow bereit |
| 23 | `pkg2` | `CA(494375; 4, 27, 25)` | — | `rc=0` (56.03s) | `rc=1` (50.70s) | **PASS (lokal)** |
| 24 | `pkg1` | `CA(672867; 4, 29, 24)` | — | offen (CI `remaining8`) | offen (CI `remaining8`) | CI-Workflow bereit |
| 25 | `pkg1` | `CA(691092; 4, 29, 25)` | — | offen (CI `remaining8`) | offen (CI `remaining8`) | CI-Workflow bereit |
| 26 | `pkg3` | `CA(78732; 5, 11, 9)` | — | `rc=0` (0.22s) | `rc=1` (0.21s) | **PASS (lokal)** |
| 27 | `pkg3` | `CA(226270; 5, 13, 11)` | — | `rc=0` (1.69s) | `rc=1` (1.64s) | **PASS (lokal)** |
| 28 | `pkg3` | `CA(522886; 5, 15, 13)` | — | `rc=0` (9.97s) | `rc=1` (10.20s) | **PASS (lokal)** |
| 29 | `pkg1` | `CA(1220608; 5, 18, 14)` | — | offen (CI `remaining8`) | offen (CI `remaining8`) | CI-Workflow bereit |
| 30 | `pkg3` | `CA(708588; 6, 11, 9)` | — | `rc=0` (2.72s) | `rc=1` (2.55s) | **PASS (lokal)** |

**Zusammenfassung Regel 2d:**
- **22/30** Zellen lokal mit `zaehler.c` POS (`rc=0`) & NEG (`rc=1`) bestanden (darunter alle 5 Zellen mit `np_count.py` sowie 17 der 25 zuvor offenen Zellen).
- **8/30** schwere Zellen (`pkg1`: 3, `pkg2`: 4, `pkg3`: 1 [`CA_428125_4_27_20`]) liegen in `.github/workflows/verify-phase8-third-check.yml` (`scope=remaining8`) fuer den Start nach Merge auf `main`.

## 3. Regel 2a/2b/3 Live-Abgleich (`chrispbsmolen/ca-tools @ 2be5ad6`)

- **Commit:** `2be5ad698b2d84eed71d9bd1839c5d32d7153664` (`2026-11-29T05:56:48Z`).
- **Regel 2a:** **30/30** Zellen strikt kleiner als `table/ca_frame.csv`, `table/ca_table.csv.gz` und `table/derived.csv` (keine Aenderung seit `b689967`).
- **Regel 2b (offene PRs):** PR `#98` (64 cyclo-1-Zertifikate, `k >= 569`), PR `#99` (`(3, 33, 2)`), PR `#100` (6 Arrays, `t=2` und `(3, 1936, 2)`) — **0 Ueberschneidungen**, keine Dominanz.
- **Regel 2b (Issues `#85`/`#86`):** `#85` sucht 6 binaere `t=5`-Zellen (kein Bezug). `#86` sucht explizite Arrays fuer `CITED`-Zeilen — **12 der 30 Zellen** tragen am Minimum `CITED` (`pkg1`: 3, `pkg2`: 4, `pkg3`: 5).
- **Regel 3 (eigene Zeilen aus PR `#88`/`#91`):** **17 Zellen** (alle in `pkg3`) verbessern eigene fruehere Eintraege: **16** Coset-Lift-Zeilen aus PR `#91` (`(3,11,9)`, `(3,13,11)`, `(3,15,13)`, `(3,21,19)`, `(3,27,21)`, `(4,11,9)`, `(4,13,11)`, `(4,15,13)`, `(4,18,14)`, `(4,19,17)`, `(4,21,19)`, `(4,27,20)`, `(5,11,9)`, `(5,13,11)`, `(5,15,13)`, `(6,11,9)`) plus **1** PGL(2,19)-Orbit-Zeile aus PR `#88` (`(3,27,20)`: `17125 < 17670` bei `k=29`).

## 4. Regel 2e Re-Lift & Paketgroessen (`/tmp/phase8_staging/`)

- **30/30** Arrays frisch ab `origin/main @ 4e11c365fc1175bac1eb59bedbcb6dd953d4640b` in `/tmp/phase8_staging/pkg{1,2,3}/` erzeugt (`88,61 s`, 2 Worker).
- **30/30** SHA-256 exakt gleich `docs/phase8/pareto_le50MiB_b689967.csv`, alle Einzeldateien `<= 50,0 MiB`, saubere Zeilenanzahl, keine Leerzeilen.
- **Paketgroessen:** `pkg1` = `143,1074 MiB` (`150.058.976 B`, 3 Dateien), `pkg2` = `149,6851 MiB` (`156.956.250 B`, 5 Dateien), `pkg3` = `117,3971 MiB` (`123.099.756 B`, 22 Dateien) — alle `<= 200,0 MiB`.
