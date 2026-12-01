# Verifikation Paket A (M_3 und CA(7056; 4, 11, 8)), 01.12.2026 (`results/phase9_m3/VERIFICATION_LOG.md`)

- Branch `claude/m3-einreichung-s2` ab `main @ 6aa2d80`; Hardware Intel Xeon @ 2,10 GHz, 2 vCPU.
- Verifier: `verifiers/ca_verify.c` (SHA-256 `689441c99288ef94ec6b2209cd61d88e00f567dd7290f8b260a562d056ab54d1`) nach `/tmp` kompiliert (`gcc -O3 -march=native -pthread`), `verifiers/verify_independent.py` unverändert. `sha256sum -c verifiers/SHA256SUMS` 3/3 OK; `git diff main -- verifiers/` leer; `test_verifiers.py` nicht gelaufen (braucht das Binary unter `verifiers/`, dorthin wird nicht geschrieben).
- Erzeugung (`M_3`, 12 Arrays): `python3 scripts/phase9_m3_lift.py --q Q --reps data/phase9_m3/LISTE --lift --t T --out CA_N_T_K_Q.txt`; Listen `data/phase9_m3/SHA256SUMS` 22/22 OK. **SHA-256 12/12 gleich den Protokollwerten** (`M3_46_27_IMPROVEMENT_REPORT` §3.1, `M3_DETERMINISTISCH_LOG` §6.2 und §7). `CA_7056_4_11_8.txt` aus `results/t4_nearbush/` übernommen.
- Befehle: `ca_verify FILE T V`; `python3 verifiers/verify_independent.py FILE T V --expected-n N --expected-k K` (gleichwertig zur Kurzform `-n/-k` aus `RULES.md` §3). Negativkontrolle: letzte Zeile gestrichen (`N - 1`).
- Die Arrays liegen nicht im Repo (wie in Phase 8); Neu-Erzeugung mit den Befehlen oben und in `docs/m3einreichung/submission_prep/pkgA/HOW.md`.

| Datei | SHA-256 | Abgleich | `ca_verify` POS / NEG | `verify_independent` POS / NEG |
|---|---|---|---|---|
| `CA_4249_4_10_7.txt` | `5a1243a2bb01f3f590e66b3cbbe31fbefe80db26460e777946c5830d007f797d` | Protokoll (gleich) | `0` (0.01 s) / `1` (0.01 s) | `0` (0.1 s) / `1` (0.2 s) |
| `CA_7056_4_11_8.txt` | `b18c17426dabadd7470245c3f3819e18c52bcd1ec0b060ac7ed8378d117233d7` | results/t4_nearbush/SHA256SUMS (gleich) | `0` (0.02 s) / `1` (0.01 s) | `0` (0.3 s) / `1` (0.4 s) |
| `CA_11871_4_12_9.txt` | `774bff33af29ecfb721cbff2ac4f8b122ec4ec7b016ee8746e5c0ba8f7af16df` | Protokoll (gleich) | `0` (0.02 s) / `1` (0.02 s) | `0` (1.0 s) / `1` (0.9 s) |
| `CA_26587_4_14_11.txt` | `7ff2e3c747d8d63756b66e2469e925291ee1163e7e5efd23f1e6325c9b947dad` | Protokoll (gleich) | `0` (0.06 s) / `1` (0.06 s) | `0` (3.5 s) / `1` (3.7 s) |
| `CA_52338_4_16_13.txt` | `8db4c6c94cf87174b1b05a2f1dd302e894ac2dcbf2c2f7b0210a402ae224c727` | Protokoll (gleich) | `0` (0.21 s) / `1` (0.16 s) | `0` (18.0 s) / `1` (17.9 s) |
| `CA_29743_5_10_7.txt` | `0ada022c05c540ebd45ce99b82450f829bc328705c532c11c43ff1e6b7bfe5bf` | Protokoll (gleich) | `0` (0.05 s) / `1` (0.05 s) | `0` (1.4 s) / `1` (1.7 s) |
| `CA_58496_5_11_8.txt` | `bfb0def6281d2945d729a689c1df0fc518f601a51db9eedeb384a34b17b65afa` | Protokoll (gleich) | `0` (0.15 s) / `1` (0.15 s) | `0` (5.9 s) / `1` (6.3 s) |
| `CA_106839_5_12_9.txt` | `c8515e10248c17727238583063b70297aca6819b3121b588e760e8bd055b6b20` | Protokoll (gleich) | `0` (0.67 s) / `1` (0.63 s) | `0` (23.2 s) / `1` (22.1 s) |
| `CA_292457_5_14_11.txt` | `d3d861ee8e6a899932eadb16075fbd2971712840a94e4b6991c0ac0d2f30a4cf` | Protokoll (gleich) | `0` (7.57 s) / `1` (7.52 s) | `0` (216.6 s) / `1` (243.1 s) |
| `CA_680394_5_16_13.txt` | `bf34433ae9aca6b188d0b1ad78e9573bd34c26a3abe2bbd9faba6429a180d89b` | Protokoll (gleich) | `0` (60.20 s) / `1` (64.32 s) | `0` (1519.5 s) / `1` (1487.4 s) |
| `CA_208201_6_10_7.txt` | `52f7706d45d4f459fbffa9bdf28ec269aa3266df9e070bbaca9319771ea67e9b` | Protokoll (gleich) | `0` (2.18 s) / `1` (2.29 s) | `0` (15.2 s) / `1` (16.5 s) |
| `CA_467968_6_11_8.txt` | `8641ebb329c741318c79f60c733e3a3da9aee53008aa1f4dc7fde19e0a0f1f04` | Protokoll (gleich) | `0` (17.36 s) / `1` (16.33 s) | `0` (109.7 s) / `1` (109.0 s) |
| `CA_961551_6_12_9.txt` | `b0a9ff6ab936765874bed802646820fcf27a32fbf039d5d0118a764d778bcea0` | Protokoll (gleich) | `0` (87.97 s) / `1` (87.16 s) | `0` (487.8 s) / `1` (518.0 s) |

Ergebnis: 13/13 beide Verifier Exit 0, 13/13 Negativkontrollen Exit 1.

## Drittes Programm (RULES „Meldung nach außen“ 2d), 01.12.2026 11:43 UTC

`scripts/pruefer/zaehler.c` (SHA-256 `2e8b1cd78c6b4741b5327c8d61f8fb53fb0b8df1f4a2bf6eae48a344b0cb4750`, wie in [`THIRD_CHECK_PHASE8.md`](../../docs/phase8/THIRD_CHECK_PHASE8.md)), `gcc -O3 -march=native`; Aufruf `zaehler FILE T V N K` (prüft auch Format, `N` und `k`). Negativkontrolle: dieselbe `N - 1`-Datei.

| Datei | POS | NEG | NEG: fehlende Tupel |
|---|---|---|---|
| `CA_4249_4_10_7.txt` | `0` (0.0 s) | `1` (0.0 s) | 55 FAIL |
| `CA_7056_4_11_8.txt` | `0` (0.0 s) | `1` (0.0 s) | 120 FAIL |
| `CA_11871_4_12_9.txt` | `0` (0.0 s) | `1` (0.0 s) | 133 FAIL |
| `CA_26587_4_14_11.txt` | `0` (0.2 s) | `1` (0.2 s) | 248 FAIL |
| `CA_52338_4_16_13.txt` | `0` (0.5 s) | `1` (0.5 s) | 332 FAIL |
| `CA_29743_5_10_7.txt` | `0` (0.0 s) | `1` (0.0 s) | 70 FAIL |
| `CA_58496_5_11_8.txt` | `0` (0.2 s) | `1` (0.2 s) | 130 FAIL |
| `CA_106839_5_12_9.txt` | `0` (0.5 s) | `1` (0.5 s) | 219 FAIL |
| `CA_292457_5_14_11.txt` | `0` (3.8 s) | `1` (3.6 s) | 529 FAIL |
| `CA_680394_5_16_13.txt` | `0` (18.1 s) | `1` (18.4 s) | 924 FAIL |
| `CA_208201_6_10_7.txt` | `0` (0.4 s) | `1` (0.3 s) | 62 FAIL |
| `CA_467968_6_11_8.txt` | `0` (2.0 s) | `1` (1.9 s) | 152 FAIL |
| `CA_961551_6_12_9.txt` | `0` (6.4 s) | `1` (6.0 s) | 267 FAIL |

Ergebnis: 13/13 POS `rc=0`, 13/13 NEG `rc=1`.
