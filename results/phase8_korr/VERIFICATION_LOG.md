# Verifikations-Log P8-KORR (`results/phase8_korr/`)

- **Datum:** 2026-11-30, 16:05–16:25 MEZ. Lauf-ID `P8-KORR`. Branch `claude/p8-korrektur`, Basis `main @ 0897fec`.
- **Vorab:** `sha256sum -c verifiers/SHA256SUMS` 3/3 OK, `python3 verifiers/test_verifiers.py` 23/23, `git diff main -- verifiers/` leer.
- **ca_verify:** `gcc -O3 -march=native -pthread -o verifiers/ca_verify verifiers/ca_verify.c -lm`, Aufruf `ca_verify DATEI t v 2` über `scripts/p8korr/run_ca_verify.sh`.
- **verify_independent:** `python3 verifiers/verify_independent.py --expected-n N --expected-k k DATEI t v` über `scripts/p8korr/run_verify_independent.sh`.
- **Hardware:** Cloud-Sitzung, 2 vCPU Intel Xeon @ 2,30 GHz, Python 3.13.18. Eine Maschine, keine Fremd-Reproduktion.
- **Erzeugung:** `scripts/p8korr/p8_korrektur.py count WORKDIR` (Lift mit dem `cmd` aus `pkg*/claims.csv`, SHA gegen `pkg*/SHA256SUMS`, dann `awk '!s[$0]++'`); Teil B: `python3 scripts/phase7_lift.py --q 16 --reps data/phase8_q16_hybrid/R_q16_v16_trace_m332.txt --check-m --t 5 --out CA_1359872_5_18_16.txt`.
- **Abgelegt** sind nur die 7 dual-verifizierten Arrays (`SHA256SUMS` hier). Die übrigen 10 bestehen nur `ca_verify` und gelten nach `RULES.md` §3 noch **nicht** als gültig; sie sind mit den Befehlen oben erzeugbar (SHA-256 in der Tabelle).

| Datei | SHA-256 | MiB | `ca_verify` | `verify_independent` | abgelegt |
| --- | --- | ---: | --- | --- | --- |
| `CA_672840_4_29_24.txt` | `81464b2c7a68621f2c314e7d945cc96414e9a558d1407e88a9d315f51141fa88` | 46.98 | Exit 0 (57.1 s, 2026-11-30T15:10:46Z) | nicht gelaufen (Budget) | nein |
| `CA_691072_4_29_25.txt` | `9e7874bc2f5f5ead1f465a6b61a55e710ed859def83ecdc53395491c4d555b47` | 48.93 | Exit 0 (62.7 s, 2026-11-30T15:11:43Z) | nicht gelaufen (Budget) | nein |
| `CA_1220606_5_18_14.txt` | `7269dc872b767fcd1c0be3a28aeae5e69d219174392f0b079c84404b5ab108b5` | 47.20 | Exit 0 (201.1 s, 2026-11-30T15:12:46Z) | nicht gelaufen (Budget) | nein |
| `CA_431246_4_27_21.txt` | `acf43ca3292a70ea35b89c6a3c9e0f9cd1b78e67b3b4b52dbb7bde5e78335ee7` | 27.14 | Exit 0 (19.0 s, 2026-11-30T15:16:07Z) | nicht gelaufen (Budget) | nein |
| `CA_442497_4_27_22.txt` | `d0c82b52922ff59a271bdb82d383cf167c13409735dc7309c1f4de285d4299fe` | 28.30 | Exit 0 (20.2 s, 2026-11-30T15:16:26Z) | nicht gelaufen (Budget) | nein |
| `CA_458123_4_27_23.txt` | `c307cef520b630671ead75cab6302d1d2336bd4a9f8f7364c40a21d05676cedd` | 29.76 | Exit 0 (22.5 s, 2026-11-30T15:16:46Z) | nicht gelaufen (Budget) | nein |
| `CA_476248_4_27_24.txt` | `0e1d055954b0a030c0f676529a352f905e116f3599728012842fc332ca68df41` | 31.40 | Exit 0 (26.9 s, 2026-11-30T15:17:09Z) | nicht gelaufen (Budget) | nein |
| `CA_17120_3_27_20.txt` | `aa29f2e54c76b4a1fcd725f968994766124398cc44861978642b1727e4cd5498` | 1.06 | Exit 0 (0.1 s, 2026-11-30T15:17:36Z) | Exit 0 (4.3 s, 2026-11-30T15:23:32Z) | ja |
| `CA_17246_3_27_21.txt` | `06557b80a371d923f502a4587516a4edc81ff07f973f35f103d039bb37c1c473` | 1.09 | Exit 0 (0.1 s, 2026-11-30T15:17:36Z) | Exit 0 (4.8 s, 2026-11-30T15:23:37Z) | ja |
| `CA_17697_3_27_22.txt` | `c9e3afc6da2a3951d20ffb836f3289280449d603f0d24cdcf2f4fc33dcd65dbf` | 1.13 | Exit 0 (0.1 s, 2026-11-30T15:17:36Z) | Exit 0 (5.4 s, 2026-11-30T15:23:42Z) | ja |
| `CA_18323_3_27_23.txt` | `cf543ee2d3a161535d5cf479f666726fe315e2d18f2b9f204f5824b4430b38cc` | 1.19 | Exit 0 (0.0 s, 2026-11-30T15:17:36Z) | Exit 0 (5.6 s, 2026-11-30T15:23:47Z) | ja |
| `CA_19048_3_27_24.txt` | `144735e5c93d2a2a7f59f53904c427611c24ffdbb9311fb00b85bee01ef7fa01` | 1.26 | Exit 0 (0.0 s, 2026-11-30T15:17:36Z) | Exit 0 (6.0 s, 2026-11-30T15:23:53Z) | ja |
| `CA_76286_4_18_14.txt` | `5ee9719a595094537b8d5c9be745b2738a90078f005d0dcf68895144c62e8b06` | 2.95 | Exit 0 (0.3 s, 2026-11-30T15:17:36Z) | Exit 0 (48.9 s, 2026-11-30T15:23:59Z) | ja |
| `CA_80637_4_18_15.txt` | `8d9bd9798b76348ba5d88665c09da429bda71d50251371f2df968a6d551c4c32` | 3.21 | Exit 0 (0.3 s, 2026-11-30T15:17:36Z) | Exit 0 (61.9 s, 2026-11-30T15:24:47Z) | ja |
| `CA_428120_4_27_20.txt` | `eeb4defb22d83c89e884781f2d7a99a42e27ef7bb80ab09f7b2ee10d5e2cdf35` | 26.54 | Exit 0 (17.0 s, 2026-11-30T15:17:37Z) | nicht gelaufen (Budget) | nein |
| `CA_381929_4_25_22.txt` | `c2c6bc99f5952ccdb7e06c8b9eed487052e949fc184e3f8d42b4dc36c5d81d36` | 22.95 | Exit 0 (11.9 s, 2026-11-30T15:17:54Z) | nicht gelaufen (Budget) | nein |
| `CA_1359872_5_18_16.txt` | `78a54efeca901232b8147c79d7ac0cac65e2ff7d1ed7d003e31d23443fd03837` | 55.50 | Exit 0 (313.2 s, 2026-11-30T15:18:06Z) | nicht gelaufen (Budget) | nein |

## Ausgaben (letzte Zeile je Verifier, abgelegte Arrays)

```
VERIFIED: CA(N=17120; t=3, k=27, v=20) - all 2925 column sets fully cover all 8000 tuples
VERIFIED: CA(N=17120; t=3, k=27, v=20) - all 2925 column sets cover all 8000 tuples (23400000 total interactions) [elapsed: 4.2848s]
VERIFIED: CA(N=17246; t=3, k=27, v=21) - all 2925 column sets fully cover all 9261 tuples
VERIFIED: CA(N=17246; t=3, k=27, v=21) - all 2925 column sets cover all 9261 tuples (27088425 total interactions) [elapsed: 4.8190s]
VERIFIED: CA(N=17697; t=3, k=27, v=22) - all 2925 column sets fully cover all 10648 tuples
VERIFIED: CA(N=17697; t=3, k=27, v=22) - all 2925 column sets cover all 10648 tuples (31145400 total interactions) [elapsed: 5.3662s]
VERIFIED: CA(N=18323; t=3, k=27, v=23) - all 2925 column sets fully cover all 12167 tuples
VERIFIED: CA(N=18323; t=3, k=27, v=23) - all 2925 column sets cover all 12167 tuples (35588475 total interactions) [elapsed: 5.5431s]
VERIFIED: CA(N=19048; t=3, k=27, v=24) - all 2925 column sets fully cover all 13824 tuples
VERIFIED: CA(N=19048; t=3, k=27, v=24) - all 2925 column sets cover all 13824 tuples (40435200 total interactions) [elapsed: 5.9627s]
VERIFIED: CA(N=76286; t=4, k=18, v=14) - all 3060 column sets fully cover all 38416 tuples
VERIFIED: CA(N=76286; t=4, k=18, v=14) - all 3060 column sets cover all 38416 tuples (117552960 total interactions) [elapsed: 48.8109s]
VERIFIED: CA(N=80637; t=4, k=18, v=15) - all 3060 column sets fully cover all 50625 tuples
VERIFIED: CA(N=80637; t=4, k=18, v=15) - all 3060 column sets cover all 50625 tuples (154912500 total interactions) [elapsed: 61.8171s]

# nur ca_verify:
VERIFIED: CA(N=672840; t=4, k=29, v=24) - all 23751 column sets fully cover all 331776 tuples
VERIFIED: CA(N=691072; t=4, k=29, v=25) - all 23751 column sets fully cover all 390625 tuples
VERIFIED: CA(N=1220606; t=5, k=18, v=14) - all 8568 column sets fully cover all 537824 tuples
VERIFIED: CA(N=431246; t=4, k=27, v=21) - all 17550 column sets fully cover all 194481 tuples
VERIFIED: CA(N=442497; t=4, k=27, v=22) - all 17550 column sets fully cover all 234256 tuples
VERIFIED: CA(N=458123; t=4, k=27, v=23) - all 17550 column sets fully cover all 279841 tuples
VERIFIED: CA(N=476248; t=4, k=27, v=24) - all 17550 column sets fully cover all 331776 tuples
VERIFIED: CA(N=428120; t=4, k=27, v=20) - all 17550 column sets fully cover all 160000 tuples
VERIFIED: CA(N=381929; t=4, k=25, v=22) - all 12650 column sets fully cover all 234256 tuples
VERIFIED: CA(N=1359872; t=5, k=18, v=16) - all 8568 column sets fully cover all 1048576 tuples
```
