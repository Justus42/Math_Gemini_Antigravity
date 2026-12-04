# LIN2D-EXTERN: Vorbereitung externe Einreichung (`jeserigk-lin2d-ext-2026-12`)

## Pflichtfelder (`AGENTS.md` §2)

- **Datum / Phase:** 2026-12-03 / 2026-12-04 / Phase 8 Rest (`LIN2D-EXTERN`, Verfahren nach Pilot `#145` und `P8_ERSATZ_LIN316`)
- **Lauf-ID:** `LIN2D-EXTERN`
- **Zielzellen:**
  - `A1`: `CA(20709376; 6, 18, 16) = L_6(R_q16_lin_m316)`
  - `A2`: `CA(11640625; 5, 27, 25) = L_5(R_q25_lin_m745)`
- **Modus / Algorithmus:** Deterministische Erzeugung der `F_s`-linearen Repräsentantenlisten (`scripts/pruefer/lineare_listen_2d.py`) und deterministischer Koset-Lift (`scripts/phase7_lift.py --check-m`), keine Suche.
- **Zentrale Parameter & Seed:** `A1`: `q = 16, m = 316, t = 6, k = 18, v = 16, N = 316 * 16^4 = 20709376`; `A2`: `q = 25, m = 745, t = 5, k = 27, v = 25, N = 745 * 25^3 = 11640625`; kein Seed (deterministisch über `main @ 4b33d4c8580a2486cb6899c177dc46d302907654`).
- **Hardware (CPU / Threads / RAM):** `2` vCPU Intel Xeon @ `2.30 GHz`, `7.8 GiB` RAM + `8.0 GiB` Swap (`ca_count`: 2 Threads; `zaehler.c`: 1 Thread je Prozess, beide voll POS parallel).
- **Zeitbudget / Laufzeit:** `ca_count` POS/NEG voll (`~116 min` gesamt); `zaehler.c` voll POS parallel über Nacht (`A1`: `~3 h 56 min` aktiv / `real 985m21.060s` inkl. VM-Hibernationspause; `A2`: `~6 h 12 min` aktiv / `real 1121m25.812s` inkl. VM-Hibernationspause), NEG als Ausschnittsprüfung (`k = 8` / `k = 7`).
- **Durchsatz (`moves/sec`):** `n/a` (deterministische Konstruktion ohne Suche); Zähldurchsatz bei `ca_count` (2 Threads): `A1 POS` `18.62` Spaltenmengen/s (`18564` in `973.84 s`), `A2 POS` `32.63` Spaltenmengen/s (`80730` in `2474.11 s`); bei `zaehler.c` (1 Thread, parallel): `A1 POS` `~1.31` Mengen/s (`18564` in `~14142 s` aktiv), `A2 POS` `~3.62` Mengen/s (`80730` in `~22307 s` aktiv).
- **Bestwert (`unc` / Orbits):** `unc = 0` (`fehlende_Tupel = 0`, `0` Lücken in `M(R)`, `0` Duplikatzeilen).
- **Belegart:** `ca_count + zaehler.c voll, POS/NEG` (exakt: `ca_count` @ `35de174` / `ddf07b6` voll POS/NEG über alle `18564` bzw. `80730` Mengen; `zaehler.c` voll POS über alle `18564` bzw. `80730` Mengen, NEG als Ausschnittsprüfung `k = 8` / `k = 7`). `ca_verify` wegen RAM-Schranke (`171.02 GiB` / `24.78 GiB`) nicht voll lauffähig (erfordert `RULES.md`-Ausnahme vor Meldung). Bei `ca-tools`: **Plan: exakt über `ca_count`** (`1` Shard, `4` Threads), nicht `SCREENED`.

---

## Schritt 0 – Gates

- `sha256sum -c verifiers/SHA256SUMS`: `ca_verify.c`, `verify_independent.py`, `test_verifiers.py` -> `3/3 OK`.
- `gcc -O3 -pthread -o verifiers/ca_verify verifiers/ca_verify.c && python3 verifiers/test_verifiers.py` -> `Summary: 23/23 test cases passed.`
- `git diff origin/main -- verifiers/` -> leer.

---

## Schritt 1 – Tagesabgleich `chrispbsmolen/ca-tools` (`2a`, `2b`)

Geprüft gegen `chrispbsmolen/ca-tools` am `2026-12-03` (`ddf07b6`) sowie erneut am `2026-12-04` gegen Commit `35de174ce89b4c3ab5991b08f1dea1a899a9fa0d` (`table/ca_frame.csv` alle `k' >= k`, `table/ca_table.csv.gz`, `table/derived.csv`, `table/EXTERNAL.csv`, `scripts/pruefer/lin2d_vorpruefung.py`):

| Ziel | Unser `N` | `ca_frame.csv` min (`k' >= k`) | `derived.csv` | `EXTERNAL.csv` | `Bai2026c` | Abstand | Status |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- |
| `A1 CA(N; 6, 18, 16)` | `20709376` | `24137567` (`t6-v16-k18-1`, Bush `GF(17)` fuse 1) | `46855279` (`k=26`) | kein Eintrag | `25165824` (Kor. 3.8) | `+14.20 %` | echt unter Tabelle |
| `A2 CA(N; 5, 27, 25)` | `11640625` | `14348903` (`t5-v25-k28-1`, Bush `GF(27)` fuse 2) | `113779825` (`k=916`) | kein Eintrag | `14640625` (Kor. 5.3) | `+18.87 %` | echt unter Tabelle |

- `#145` (`CA_1294336_5_18_16.txt`) ist bereits in `table/EXTERNAL.csv` (`verified`), `#150` (`jeserigk-lin2d-2026-12`) bereits in `table/ca_table.csv.gz`.
- **Offene PRs** (`35de174`): `#132` und `#153` inzwischen gemergt (keine Änderung an `(6,18,16)`/`(5,27,25)` oder Teil B); offen sind `#157`–`#160` (`t = 3`, `v in {3,4,8,9,15,16}`, `k >= 110`). Keine Domination.

---

## Schritt 2 – Reproduzierbare Erzeugung (`2e`)

1. Listen über `python3 scripts/pruefer/lineare_listen_2d.py OUTDIR` neu erzeugt; `sha256sum -c data/phase8_linear2d/SHA256SUMS` -> `4/4 OK`:
   - `R_q16_lin_m316.txt`: `e4dee352085ba36f711ed9f53d359238df19a4cb09c6730f2299238baf691165` (`316` Zeilen)
   - `R_q25_lin_m745.txt`: `b1ce2f28058c7285c0459967fc404f1f5cf3aee41753021498f59662ab2f4431` (`745` Zeilen)
2. Lift über `scripts/phase7_lift.py --check-m` in zwei unabhängigen Läufen (`run1` vs `run2`, `cmp -s` Exit `0` byte-gleich):
   - `A1` (`CA_20709376_6_18_16.txt`): `M(R): 316 rows, 18 columns, uncovered pairs = 0`; `885,522,432` Bytes (`844.50 MiB`), `20,709,376` Zeilen, `0` Duplikatzeilen (`sort | uniq -d`), SHA-256 `d3434f138db8aaf300de6fa2a026fdb2014c84c93d8fee3358c6b76d70972f93`.
   - `A2` (`CA_11640625_5_27_25.txt`): `M(R): 745 rows, 27 columns, uncovered pairs = 0`; `817,265,625` Bytes (`779.41 MiB`), `11,640,625` Zeilen, `0` Duplikatzeilen (`sort | uniq -d`), SHA-256 `5603a35e39af6e9da895b05c52d57d802a9621165a801d952f7fece167f14726`.
3. Negativkontrollen erzeugt durch Streichen der letzten Zeile (`20,709,375` bzw. `11,640,624` Zeilen).

---

## Schritt 3 – Verifikationsläufe (`RULES.md` §3 „Große Arrays“, `2d`)

### (a) `verifiers/ca_verify.c` (SHA-256 `689441c99288ef94ec6b2209cd61d88e00f567dd7290f8b260a562d056ab54d1`)

- `ca_verify` allokiert pro Thread die Tabellen `R[0..T-2]` vor dem Start der Worker (`verifiers/ca_verify.c` Z. 908–913):
  - `A1`: `171.02 GiB` auf `1` Thread (`R[4]` allein `169.65 GB`). Ein lokaler Testlauf (`0/13`) erreichte `6.9 GB` RSS / `13.6 GB` VSZ noch beim Aufbau von `R[3]` und wurde vor OOM abgebrochen.
  - `A2`: `24.78 GiB` auf `1` Thread (`R[3]` allein `22.74 GB`).
- **Wichtige Eigenart:** `SHARD/NSHARDS` (`tools/ca_shard_merge.py` / Sharding in `ca_verify`) halbiert den Speicher `R[0..T-2]` **nicht**, da jeder Shard dieselben `R[0..T-2]`-Tabellen anlegt. Deshalb überschreitet `ca_verify` sowohl unsere VM (`7.8 GiB` RAM + `8.0 GiB` Swap) als auch `14 GiB` GitHub-Actions-Runner (`16 GB`).
- **Governance / Plan in `ca-tools`:** Für eine Einreichung nach `RULES.md` §3 Nr. 2 braucht es vor der Meldung eine ausdrückliche `ca_verify`-Ausnahme von Justus (wie bei `#93`). In `ca-tools` selbst (`tools/check_upgrades.py`, `exact_plan`) fallen beide Zellen automatisch auf `ca_count` zurück:
  - `A1`: `{'method': 'ca_count', 'shards': 1, 'exact': True, 'shard_hours': 0.271, 'threads': 4, 'split': 'column', 'memory_gb': 2.245}`
  - `A2`: `{'method': 'ca_count', 'shards': 1, 'exact': True, 'shard_hours': 0.657, 'threads': 4, 'split': 'column', 'memory_gb': 1.284}`
  - **Plan: exakt über `ca_count`** (Vorhersage aus `exact_plan`, nicht `SCREENED`; die eigentliche `ca-tools`-Prüfung erfolgt erst nach dem Merge dort).

### (b) `ca_count` aus `chrispbsmolen/ca-tools @ ddf07b6` (Quelle identisch mit `35de174`, `ca_count.c` SHA-256 `ab1fdd8d0daf243b492b32c7f3b1a4825d1f8955c1bf73abdba657f5625fe457`, 2 Threads)

- **Schichtmessung vorab:**
  - `A1` Shard `0/78/p`: `1835` Mengen in `163.24 s` (`real 3m5.523s`), `VERIFIED`.
  - `A2` Shard `0/138/p`: `2304` Mengen in `106.81 s` (`real 2m2.132s`), `VERIFIED`.
- **Volle Läufe (alle Spaltenmengen):**
  - `A1 POS`: Start `2026-12-03T17:41:36Z`, Ende `17:58:10Z`, **`RC=0`**, `real 16m33.830s` (`checked 18564 column sets in 973.84 s`), `VERIFIED: CA(N=20709376; t=6, k=18, v=16) - all 18564 column sets fully cover all 16777216 tuples`.
  - `A1 NEG`: Start `2026-12-03T17:58:10Z`, Ende `18:15:38Z`, **`RC=1`**, `real 17m28.453s` (`checked 18564 column sets in 1029.58 s`), `NOT A COVERING ARRAY: 16380 of 18564 column sets have gaps (16380 missing tuples total)`.
  - `A2 POS`: Start `2026-12-03T14:32:04Z`, Ende `15:13:30Z`, **`RC=0`**, `real 41m26.489s` (`checked 80730 column sets in 2474.11 s`), `VERIFIED: CA(N=11640625; t=5, k=27, v=25) - all 80730 column sets fully cover all 9765625 tuples`.
  - `A2 NEG`: Start `2026-12-03T15:13:44Z`, Ende `15:54:43Z`, **`RC=1`**, `real 40m58.655s` (`checked 80730 column sets in 2447.10 s`), `NOT A COVERING ARRAY: 75670 of 80730 column sets have gaps (75670 missing tuples total)`.

### (c) Drittes Programm `scripts/pruefer/zaehler.c` (SHA-256 `2e8b1cd78c6b4741b5327c8d61f8fb53fb0b8df1f4a2bf6eae48a344b0cb4750`, 1 Thread je Prozess)

- **Volle POS-Läufe (parallel auf 2 vCPUs über Nacht):**
  - `A1 POS`: Start `2026-12-03T18:37:14Z`, Ende `2026-12-04T11:02:35Z` (aktive VM-Laufzeit `~3 h 56 min`; `time` inkl. VM-Hibernationspause: `real 985m21.060s`, `user 978m57.869s`, `sys 3m24.833s`), **`RC=0`**, Ausgabe: `N=20709376 k=18 t=6 v=16 Spaltenmengen=18564 davon_lueckenhaft=0 fehlende_Tupel=0 PASS`.
  - `A2 POS`: Start `2026-12-03T18:37:14Z`, Ende `2026-12-04T13:18:40Z` (aktive VM-Laufzeit `~6 h 12 min`; `time` inkl. VM-Hibernationspause: `real 1121m25.812s`, `user 1114m57.204s`, `sys 3m2.742s`), **`RC=0`**, Ausgabe: `N=11640625 k=27 t=5 v=25 Spaltenmengen=80730 davon_lueckenhaft=0 fehlende_Tupel=0 PASS`.
- **NEG-Ausschnittsprüfungen (letzte Zeile gestrichen):**
  - `A1 NEG` (`k = 8`, `28` Spaltenmengen): `N=20709375 k=8 t=6 v=16 Spaltenmengen=28 davon_lueckenhaft=28 fehlende_Tupel=28 FAIL`, **`RC=1`** (`real 0m24.863s`). (POS-Vergleich `k = 8`: `28` Mengen, `fehlende_Tupel=0 PASS`, **`RC=0`**, `real 0m24.700s`.)
  - `A2 NEG` (`k = 7`, `21` Spaltenmengen): `N=11640624 k=7 t=5 v=25 Spaltenmengen=21 davon_lueckenhaft=21 fehlende_Tupel=21 FAIL`, **`RC=1`** (`real 0m7.459s`). (POS-Vergleich `k = 7`: `21` Mengen, `fehlende_Tupel=0 PASS`, **`RC=0`**, `real 0m8.135s`.)

---

## Schritt 4 – Ablage, Zip-Artefakte & `ca-tools`-Vorprüfung

- **Vorschlag Release-Tag (durch Justus anzulegen):** `lin2d-extern-2026-12` auf `Justus42/covering-arrays-theory`
- **Deterministische Zips (`touch -d "2026-12-03 00:00:00 UTC"`, `zip -j -X -9`, unter `/tmp/lin2d_work/`, nicht im Repo eingecheckt):**
  - `CA_20709376_6_18_16.zip`: `228,955,071` Bytes (`218.35 MiB`, 74 % komprimiert), Zip SHA-256 `7662b44c3ce001369255b023356c17d3828a209f5f539ac5bc7b9fe095591d71`, Member-Prüfung `unzip -p ... CA_20709376_6_18_16.txt | sha256sum` -> `d3434f138db8aaf300de6fa2a026fdb2014c84c93d8fee3358c6b76d70972f93`.
  - `CA_11640625_5_27_25.zip`: `225,769,990` Bytes (`215.31 MiB`, 72 % komprimiert), Zip SHA-256 `4518dc02512d2174858684130d5f96ca934f484e1fa68f35e34ef6cf15dfa6da`, Member-Prüfung `unzip -p ... CA_11640625_5_27_25.txt | sha256sum` -> `5603a35e39af6e9da895b05c52d57d802a9621165a801d952f7fece167f14726`.
- **Einreichungsentwurf:** [`docs/p8rest/submission_prep/lin2d_extern/jeserigk-lin2d-ext-2026-12/`](submission_prep/lin2d_extern/jeserigk-lin2d-ext-2026-12/) (`external.csv`, `HOW.md`, `PR_BODY.md`), `builds_on = oa-bush1952;fuse-ckrs2010;polychrome-bai2026;pgl-s2026` (ohne `new`), `no novelty claimed`, `AI tools used: yes` (Gemini, Antigravity, Gegenprüfung Claude; Herkunft Codex), Statement-A-Link fest auf `4b33d4c8580a2486cb6899c177dc46d302907654`. Teil B nicht in `external.csv`, nur als Angebotssatz in `PR_BODY.md`.
- **Lokale `ca-tools`-Prüfung (`35de174`):**
  - `check_submission.py ... --credit-offline`: Exit `0`, `{"passed": true, "maintainer_check": ["external.csv"]}`, `No flags.`
  - `method_review.py ...`: Exit `0`, `No claim says new. Nothing to review.`
- **Vermerk Prüfart je Zelle in `ca-tools`:** Für `A1` und `A2` lautet der **Plan: exakt über `ca_count`** (`1` Shard, `4` Threads, `<= 2.25 GiB` RAM), nicht `SCREENED`.

---

## Schritt 5 – Literaturvermerk (`2c`)

Verweis auf die vorhandenen Prüfungen ohne neue Aussage: [`LIN2D_VORPRUEFUNG.md`](LIN2D_VORPRUEFUNG.md) (§4), [`ANSAETZE.md`](../ANSAETZE.md) (Zeile `LIN-2D`), [`DR_GEOMETRIE_2026-12-02.md`](../extern/DR_GEOMETRIE_2026-12-02.md), [`LIN2D_BEWEIS_codex.md`](../extern/LIN2D_BEWEIS_codex.md), [`LITERATURE_CHECK_OZBUDAK_POTAPOV.md`](../LITERATURE_CHECK_OZBUDAK_POTAPOV.md), [`LITERATURE_CHECK_CAN_QPLUS2.md`](../LITERATURE_CHECK_CAN_QPLUS2.md) und [`THEOREMS.md`](../THEOREMS.md). In `HOW.md` zitiert: Bush (1952 `oa-bush1952`), CKRS (2010 `fuse-ckrs2010`), Bai (2026c `polychrome-bai2026`), Sitjar (2026 `pgl-s2026`), Bruen (1970) sowie Ozbudak–Potapov (SETA 2026, Abgrenzung).

---

## Teil B – Abgleich der 16 `P8_KORREKTUR`-Zellen (`dup > 0`) gegen `ca-tools @ 35de174`

Nur Abgleich (`ca_frame.csv` alle `k' >= k`, `ca_table.csv.gz`, `derived.csv`, `EXTERNAL.csv`, offene PRs `#157`–`#160`); nichts neu erzeugt:

| Zelle `(t, k, v)` | Alt `N` | Korrigiert `N_dedup` | Tabellen-Min `@ 35de174` | Quelle / Domination | Vorschlag |
| --- | ---: | ---: | ---: | --- | --- |
| `(4, 29, 24)` | `672867` | `672840` | `672867` | eigene Phase-8-Zelle `t4-v24-k29-1` | **mitkorrigieren** |
| `(4, 29, 25)` | `691092` | `691072` | `691092` | eigene Phase-8-Zelle `t4-v25-k29-1` | **mitkorrigieren** |
| `(5, 18, 14)` | `1220608` | `1220606` | `1220608` | eigene Phase-8-Zelle `t5-v14-k18-3` | **mitkorrigieren** |
| `(4, 27, 21)` | `431250` | `431246` | `431250` | eigene Phase-8-Zelle `t4-v21-k27-2` | **mitkorrigieren** |
| `(4, 27, 22)` | `442500` | `442497` | `442500` | eigene Phase-8-Zelle `t4-v22-k27-1` | **mitkorrigieren** |
| `(4, 27, 23)` | `458125` | `458123` | `458125` | eigene Phase-8-Zelle `t4-v23-k27-1` | **mitkorrigieren** |
| `(3, 27, 20)` | `17125` | `17120` | `17125` | eigene Phase-8-Zelle `t3-v20-k27-1` | **mitkorrigieren** |
| `(3, 27, 21)` | `17250` | `17246` | `17250` | eigene Phase-8-Zelle `t3-v21-k27-3` | **mitkorrigieren** |
| `(3, 27, 22)` | `17700` | `17697` | `17700` | eigene Phase-8-Zelle `t3-v22-k27-2` | **mitkorrigieren** |
| `(3, 27, 23)` | `18325` | `18323` | `18325` | eigene Phase-8-Zelle `t3-v23-k27-2` | **mitkorrigieren** |
| `(4, 18, 14)` | `76288` | `76286` | `76288` | eigene Phase-8-Zelle `t4-v14-k18-3` | **mitkorrigieren** |
| `(4, 18, 15)` | `80640` | `80637` | `80640` | eigene Phase-8-Zelle `t4-v15-k18-2` | **mitkorrigieren** |
| `(4, 27, 20)` | `428125` | `428120` | `428125` | eigene Phase-8-Zelle `t4-v20-k27-4` | **mitkorrigieren** |
| `(4, 25, 22)` | `381938` | `381929` | `381938` | eigene Phase-8-Zelle `t4-v22-k25-1` | **mitkorrigieren** |
| `(3, 27, 24)` | `19050` | `19048` | `18623` | dominiert von LIN-2D `q=25, m=745` (`#150`, `:fuse` von `18625`) | **entfällt** |
| `(4, 27, 24)` | `476250` | `476248` | `465623` | dominiert von LIN-2D `q=25, m=745` (`#150`, `:fuse` von `465625`) | **entfällt** |

Ergebnis Teil B: **14 Zellen mitkorrigieren** (`2–27` Zeilen weniger je Zelle, alle unbesiegt), **2 Zellen entfallen** (`(3, 27, 24)` und `(4, 27, 24)`, bereits von unserer eigenen gemergten LIN-2D-Familie `#150` unterboten). Keine Domination durch fremde Arrays.
