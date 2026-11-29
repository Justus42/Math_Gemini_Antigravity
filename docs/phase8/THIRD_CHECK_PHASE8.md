# Phase 8 — Regel-2d-Drittpruefung & Pre-Flight-Protokoll (`docs/phase8/THIRD_CHECK_PHASE8.md`)

- **Stand:** 2026-11-29 (Branch `chore/phase8-submission-prep` ab `origin/main @ 4e11c365fc1175bac1eb59bedbcb6dd953d4640b`; Nachtrag CI-Lauf `46252032700` am 29.11.2026, Branch `claude/phase8-prep-n1-n4`)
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
| 18 | `pkg3` | `CA(428125; 4, 27, 20)` | — | `rc=0` (37,87 s, CI) | `rc=1` (38,03 s, CI) | **PASS (CI `46252032700`)** |
| 19 | `pkg2` | `CA(431250; 4, 27, 21)` | — | `rc=0` (45,71 s, CI) | `rc=1` (45,79 s, CI) | **PASS (CI `46252032700`)** |
| 20 | `pkg2` | `CA(442500; 4, 27, 22)` | — | `rc=0` (38,06 s, CI) | `rc=1` (38,03 s, CI) | **PASS (CI `46252032700`)** |
| 21 | `pkg2` | `CA(458125; 4, 27, 23)` | — | `rc=0` (44,46 s, CI) | `rc=1` (44,27 s, CI) | **PASS (CI `46252032700`)** |
| 22 | `pkg2` | `CA(476250; 4, 27, 24)` | — | `rc=0` (33,58 s, CI) | `rc=1` (33,89 s, CI) | **PASS (CI `46252032700`)** |
| 23 | `pkg2` | `CA(494375; 4, 27, 25)` | — | `rc=0` (56.03s) | `rc=1` (50.70s) | **PASS (lokal)** |
| 24 | `pkg1` | `CA(672867; 4, 29, 24)` | — | `rc=0` (89,65 s, CI) | `rc=1` (89,69 s, CI) | **PASS (CI `46252032700`)** |
| 25 | `pkg1` | `CA(691092; 4, 29, 25)` | — | `rc=0` (82,23 s, CI) | `rc=1` (81,99 s, CI) | **PASS (CI `46252032700`)** |
| 26 | `pkg3` | `CA(78732; 5, 11, 9)` | — | `rc=0` (0.22s) | `rc=1` (0.21s) | **PASS (lokal)** |
| 27 | `pkg3` | `CA(226270; 5, 13, 11)` | — | `rc=0` (1.69s) | `rc=1` (1.64s) | **PASS (lokal)** |
| 28 | `pkg3` | `CA(522886; 5, 15, 13)` | — | `rc=0` (9.97s) | `rc=1` (10.20s) | **PASS (lokal)** |
| 29 | `pkg1` | `CA(1220608; 5, 18, 14)` | — | `rc=0` (88,59 s, CI) | `rc=1` (88,41 s, CI) | **PASS (CI `46252032700`)** |
| 30 | `pkg3` | `CA(708588; 6, 11, 9)` | — | `rc=0` (2.72s) | `rc=1` (2.55s) | **PASS (lokal)** |

**Zusammenfassung Regel 2d:**
- **22/30** Zellen lokal mit `zaehler.c` POS (`rc=0`) & NEG (`rc=1`) bestanden (darunter alle 5 Zellen mit `np_count.py` sowie 17 der 25 zuvor offenen Zellen).
- **8/30** schwere Zellen (`pkg1`: 3, `pkg2`: 4, `pkg3`: 1 [`CA_428125_4_27_20`]) in GitHub Actions `verify-phase8-third-check`, Lauf **`46252032700`** (`main @ 8e2ecb6`, `scope = remaining8`) **8/8 PASS** (§5).
- **Gesamt: 30/30** Zellen mit `zaehler.c` POS `rc=0` und NEG `rc=1` geprüft.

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

## 5. GitHub-Actions-Lauf `46252032700` (`remaining8`, 8/8 PASS)

- **Lauf:** `verify-phase8-third-check`, Lauf [`46252032700`](https://github.com/Justus42/covering-arrays-theory/actions/runs/46252032700), `workflow_dispatch` (`scope = remaining8`), Checkout `main @ 8e2ecb6ad4a319d6542809f2a6a2780cb4ce8e57` (Merge PR `#64`), 29.11.2026 10:22:52–10:26:30 UTC. Jobs `plan`, 8 Zellen, `summarize`: `10/10 success`. In jedem Zell-Job vorab `verifiers/SHA256SUMS` `3/3 OK`.
- **Je Zelle:** Neu-Lift mit `scripts/phase7_lift.py`; Größe und SHA-256 per `assert` gegen `docs/phase8/pareto_le50MiB_b689967.csv` (Lauf bricht sonst ab); `zaehler.c` POS mit Soll-`N`, NEG mit letzter Zeile entfernt und `N - 1` (rc `1` nur bei fehlenden Tupeln, Formatfehler ergäben rc `2`).
- **Quelle:** Job-Logs über die GitHub-API, im Prüferchat am 29.11.2026 ausgewertet (Artefakte `third-*` und `phase8-third-check-combined` verfallen am 13.12.2026).

| Pkg | Zelle | CA SHA-256 (= Soll) | Bytes | `zaehler.c` POS | `zaehler.c` NEG | Job |
|:---:|---|---|---:|---|---|---|
| `pkg1` | `CA(672867; 4, 29, 24)` | `ba70713f10b7539fe44cba550a1e3426c124bc14eaa38c74c1136982e81f5a92` | `49259988` | `rc=0` (89,65 s), `0` fehlende Tupel | `rc=1` (89,69 s), `1260` fehlende Tupel | `141312247245` |
| `pkg1` | `CA(691092; 4, 29, 25)` | `ea88c870f9ba1764aea2862587f64cb5e377edb7de3110fa86f7cbe4f8bbaf07` | `51307020` | `rc=0` (82,23 s), `0` fehlende Tupel | `rc=1` (81,99 s), `13624` fehlende Tupel | `141312247264` |
| `pkg1` | `CA(1220608; 5, 18, 14)` | `25a06e98b674cddddf8d1cd2905acf606d2f52bdc455c129b63ae27ed27439e8` | `49491968` | `rc=0` (88,59 s), `0` fehlende Tupel | `rc=1` (88,41 s), `686` fehlende Tupel | `141312247255` |
| `pkg2` | `CA(431250; 4, 27, 21)` | `5d68e0adf8764e91ccffd81d9651a79f1f97e2403c396ba43b5f5fe891818016` | `28463125` | `rc=0` (45,71 s), `0` fehlende Tupel | `rc=1` (45,79 s), `4519` fehlende Tupel | `141312247299` |
| `pkg2` | `CA(442500; 4, 27, 22)` | `4e3949f9d29f68e31db2283265352eb877681c147589329e92283e12d6c01b10` | `29676875` | `rc=0` (38,06 s), `0` fehlende Tupel | `rc=1` (38,03 s), `5597` fehlende Tupel | `141312247229` |
| `pkg2` | `CA(458125; 4, 27, 23)` | `f933784fedb236f149c4f4739cb7d097bc21ae6d1b0bf139884f5f30d5640697` | `31200625` | `rc=0` (44,46 s), `0` fehlende Tupel | `rc=1` (44,27 s), `5597` fehlende Tupel | `141312247248` |
| `pkg2` | `CA(476250; 4, 27, 24)` | `5121333795a5ad8c5294261dfa992da540188322e0de2de0a3e023f73ce924d4` | `32927500` | `rc=0` (33,58 s), `0` fehlende Tupel | `rc=1` (33,89 s), `5597` fehlende Tupel | `141312247317` |
| `pkg3` | `CA(428125; 4, 27, 20)` | `2ccd878d419ca6cce254b35f0b6cddcf1563f8ea52280943d446727db0cc761e` | `27825000` | `rc=0` (37,87 s), `0` fehlende Tupel | `rc=1` (38,03 s), `3604` fehlende Tupel | `141312247263` |
