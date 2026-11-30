# Landkarte `q ∈ {4, …, 25}`, `t = 3..6`, `k = q+2 .. 2q+2` (`docs/LANDKARTE.md`)

- **Stand:** 30.11.2026, Claude (Auftrag A), Branch `claude/landkarte` ab `main @ 228ca5e`. Rein intern, kein Array gebaut, nichts eingereicht.
- **Tagescommit `ca-tools`:** `758e276a5cd521a96b39a0c6db3e88eeb897064c` (`2026-11-30T13:45:40Z`), nur gelesen (flacher Klon). Neuer als der in `STATUS.md` notierte `7f522b4`; enthält laut Commit-Text u. a. `jeserigk-phase8-pkg2/-pkg3`.
- **Skript:** [`scripts/pruefer/landkarte.py`](../scripts/pruefer/landkarte.py) `PFAD/ca-tools/table/ 758e276`. Rohdaten aller 676 Zellen: [`landkarte/zellen.csv`](landkarte/zellen.csv) (N, `N/q^t`, Stufe, Bauart, Familie, eigen, Vergleichswerte a–c, Belegart je Spalte).
- **Belegarten:** `T` Tabellenwert `ca-tools @ 758e276` gelesen (`ca_frame.csv`, Treppenregel `min` über `k' >= k` wie `tabelle.py`); `F` aus Formel gerechnet; `Z` Listenlänge in `data/` gezählt (Zeilen, mit Dateinamen übereinstimmend) mal Potenz von `q`; `B` Bai2026d Tab. 3, Werte von Fable abgelesen, von uns nur eingesetzt (unbegutachteter Preprint).

## Festlegungen und Vorbehalte

1. **Tabelle:** `ca_frame.csv` mit Treppenregel. Gegenprobe mit allen drei Quellen von `tabelle.py` (frame + table + derived): in keiner Zelle kleiner. „Eigene Zelle“ = in `ca_table` steht eine Zeile mit gleichem `(t, v, k, N)` und Gutschrift Jeserigk bzw. Quelle `Justus42`. Bei eigenen Zellen ist das `family`-Feld leer.
2. **Fusion (a):** `q'` = kleinste Primzahlpotenz `>= max(k-1, q)`, Wert `q'^t - 2(q' - q)` wie im Auftrag. Nicht geprüft, ob Bush für `t = 3` und gerades `q'` schon `k = q'+2` erlaubt (dann wäre manchmal ein kleineres `q'` zulässig).
3. **Modell (b):** nur `t <= q` (Bush-Basis). `|R|` = kleinste Liste mit `v = q` aus `data/phase8*`. **Für `q = 5, 7, 8` gibt es dort keine Liste;** ersatzweise `data/phase7` (in `zellen.csv` als `Z(phase7-Ersatz)` markiert). `M_3`-Grundwert = kleinste Liste je `q` aus `data/phase9_m3`; für `q = 4` gibt es nur `R3_q4_t4_tspec_m105` und die gilt nur bei `t = 4`; für `q >= 16` gibt es keine `M_3`-Liste.
4. **Bai2026d (c):** Formeln und Spaltenzahlen aus [`BAI2026D_TAB3_ABGLEICH.md`](BAI2026D_TAB3_ABGLEICH.md); je Zelle die kleinste Bai-Zeile gleicher Stärke mit `k_B >= k`, `q_B >= q`, Fusion `-2(q_B - q)`.

## Kurzbefund

- **A1 Halter:** `t >= 4` gehört überwiegend `scphfCA` (310 von 676 Zellen), `t = 3` überwiegend `CK_doublingCA` (120); `polynomial` 107; eigene Zellen 26, alle bei `k = q+2 .. q+4` (über `k = q+2` hinaus nur Fusionszellen aus größerem Körper, z. B. `(4, 29, 25)` aus `GF(27)`).
- **A2 Hebungsstrafe:** `t = 4` und `t = 5` kosten gegenüber `t = 3` im Median nur rund 3 % (`N/q^t`), `t = 6` im Median 34 %. Am rechten Rand (`k = 2q+2`) springt `t = 6` auf etwa das Doppelte (`N/q^6 ≈ 4` statt `≈ 2`).
- **A3 Modell unter Tabelle:** 27 Zellen. Davon 15 `M_3` (`k = q+3`): die bekannten 13 plus `(6, 14, 11)` und `(6, 16, 13)`. Dazu **12 Phase-8-Rest-Zellen** (`k = q+2`): `(6, 13, 11)`, `(6, 15, 13)` und `t = 5, 6` für `q = 16, 17, 19, 23, 25`. Alle `t = 5, 6` bei `q >= 16`; Arraygröße grob `2·N·k` Byte: `(5, 18, 16)` nach dieser Schätzung etwa 49 MB, **gemessen 55,50 MiB, also über 50 MiB** (Korrektur 30.11., [P8-KORR](phase8/P8_KORREKTUR.md): bei `q >= 11` sind Symbole zweistellig, bei `q = 16` rund `2,4` Byte je Eintrag), alle übrigen darüber bis rund 17 GB (`(6, 27, 25)`). Keine Neuheitsaussage, nur „kleiner als `ca-tools @ 758e276`“.
- **A4 Faustformel:** Gegen die fremde Tabelle (ohne eigene Zeilen) stimmt sie in 40 von 46 Fällen. Die 6 Ausnahmen `(q, t) = (4,3), (4,4), (5,3), (5,4), (7,3), (8,3)` sind alle kleines `q` und `t <= 4`: Dort hält die Tabelle eine Direktbauart weit unter der Fusion (z. B. `q^3` für gerades `q`, `t = 3`), die Formel unterstellt aber „Tabelle ≈ Fusion“. Gegen den Fusionswert selbst gibt es nur eine Ausnahme, `(8, 3)`: `728` gegen `727`, also der Abzug `2(q'-q)`. Gegen `ca_frame` mit unseren eigenen Zellen (Gleichstand zählt nicht als Gewinn) wären es 27 Ausnahmen; das ist keine sinnvolle Lesart und nur der Vollständigkeit halber aufgeführt.
- **Nebenbefund Bai2026d:** Bei `(t, v) = (6, 11)`, `k = 14..24`, lägen die Bai-Zeilen (elliptisch bzw. Genus 2, `q = 11`) unter der Tabelle; offenbar ist Tab. 3 für `t = 6`, `q = 11` noch nicht eingetragen. Unser `M_3`-Wert `(6, 14, 11) = 3217027` liegt auch unter Bai (`3382071`). Belegart B gegen T.

## Auswertungen (vom Skript erzeugt)

Erzeugt von `scripts/pruefer/landkarte.py` gegen `ca-tools @ 758e276`. 676 Zellen, Rohdaten in [`landkarte/zellen.csv`](landkarte/zellen.csv).

- Zellen ohne Eintrag in `ca_frame.csv` (auch nicht über `k' > k`): 0.
- Zellen, in denen `tabelle.py` (frame + table + derived) kleiner ist als `ca_frame.csv` allein: 0.

### A1. Welche Familie hält welche Zelle

Familie laut Spalte `family` in `ca_frame.csv` der Quellzeile (nach Treppenregel). `(leer)` = Feld leer; dort steht die Bauart als Text. Zählung je Familie und `t`, Belegart T.

| Familie | t=3 | t=4 | t=5 | t=6 | Summe | q |
|---|---:|---:|---:|---:|---:|---|
| scphfCA | 0 | 93 | 106 | 111 | 310 | 4,5,8,9,11,13,16,17,19,23,25 |
| CK_doublingCA | 120 | 0 | 0 | 0 | 120 | 5,7,9,11,13,16,17,19,23,25 |
| polynomial | 2 | 40 | 47 | 18 | 107 | 7,8,9,11,13,16,17,19,23,25 |
| SCA_Busht | 22 | 8 | 7 | 9 | 46 | 4,5,8,11,13,16,17,19,23,25 |
| cphfCA | 0 | 10 | 2 | 24 | 36 | 4,5,7,11,13,16,17,19,23,25 |
| (leer, eigene) | 6 | 11 | 6 | 3 | 26 | 5,7,8,9,11,13,16,17,19,23,25 |
| groupOrbit | 5 | 1 | 0 | 0 | 6 | 5,8 |
| (leer) Row-deletion post-optimization by tabu s | 3 | 2 | 0 | 0 | 5 | 5,7,9 |
| CK_NRB | 4 | 0 | 0 | 0 | 4 | 4,5 |
| derive | 0 | 3 | 0 | 0 | 3 | 4,5 |
| columnExtension | 3 | 0 | 0 | 0 | 3 | 5 |
| augmentOA | 0 | 0 | 0 | 3 | 3 | 13,17,19 |
| TJ | 2 | 0 | 0 | 0 | 2 | 4 |
| transversalDesign | 0 | 0 | 1 | 1 | 2 | 5 |
| (leer) GPU frozen-core missing-tuple guided sim | 2 | 0 | 0 | 0 | 2 | 8 |
| CKRS | 0 | 1 | 0 | 0 | 1 | 4 |

Eigene Zellen (Gutschrift Jeserigk in `ca_table`, gleiche `(t, v, k, N)` wie die Quellzeile): 26.

Halter je `q` und `t` (Familie der Quellzeile, Spannweite `k`):

| q | t | Halter (k-Bereich) |
|---:|---:|---|
| 4 | 3 | SCA_Busht (6); CK_NRB (7–8); TJ (9–10) |
| 4 | 4 | CKRS (6); cphfCA (7–8); derive (9); cphfCA (10) |
| 4 | 5 | SCA_Busht (6); cphfCA (7–8); scphfCA (9–10) |
| 4 | 6 | SCA_Busht (6–7); cphfCA (8–10) |
| 5 | 3 | columnExtension (7–8); CK_NRB (9–10); columnExtension (11); CK_doublingCA (12) |
| 5 | 4 | groupOrbit (7); Row-deletion post-optimizati (8–9); derive (10–11); scphfCA (12) |
| 5 | 5 | eigen (7); transversalDesign (8); scphfCA (9–12) |
| 5 | 6 | SCA_Busht (7); transversalDesign (8); cphfCA (9–12) |
| 7 | 3 | Row-deletion post-optimizati (9–10); CK_doublingCA (11–16) |
| 7 | 4 | eigen (9); cphfCA (10–16) |
| 7 | 5 | eigen (9); polynomial (10–16) |
| 7 | 6 | eigen (9); polynomial (10–16) |
| 8 | 3 | SCA_Busht (10); polynomial (11); groupOrbit (12–16); GPU frozen-core missing-tupl (17–18) |
| 8 | 4 | eigen (10); scphfCA (11–18) |
| 8 | 5 | eigen (10); polynomial (11–14); scphfCA (15–18) |
| 8 | 6 | eigen (10); polynomial (11–14); scphfCA (15–18) |
| 9 | 3 | eigen (11); Row-deletion post-optimizati (12); CK_doublingCA (13–20) |
| 9 | 4 | eigen (11); scphfCA (12–20) |
| 9 | 5 | eigen (11); polynomial (12–16); scphfCA (17–20) |
| 9 | 6 | eigen (11); polynomial (12–17); scphfCA (18–20) |
| 11 | 3 | eigen (13); SCA_Busht (14); CK_doublingCA (15–24) |
| 11 | 4 | eigen (13); SCA_Busht (14); scphfCA (15–24) |
| 11 | 5 | eigen (13); polynomial (14–24) |
| 11 | 6 | polynomial (13); scphfCA (14–22); cphfCA (23); scphfCA (24) |
| 13 | 3 | eigen (15); SCA_Busht (16–18); CK_doublingCA (19–28) |
| 13 | 4 | eigen (15); scphfCA (16–28) |
| 13 | 5 | eigen (15); polynomial (16–26); scphfCA (27–28) |
| 13 | 6 | augmentOA (15); scphfCA (16–23); cphfCA (24–25); scphfCA (26–28) |
| 16 | 3 | SCA_Busht (18); polynomial (19); SCA_Busht (20); CK_doublingCA (21–34) |
| 16 | 4 | SCA_Busht (18); eigen (19); polynomial (20–25); scphfCA (26–34) |
| 16 | 5 | SCA_Busht (18); polynomial (19–25); scphfCA (26–34) |
| 16 | 6 | SCA_Busht (18); scphfCA (19–23); cphfCA (24–25); scphfCA (26); cphfCA (27–28); scphfCA (29–34) |
| 17 | 3 | SCA_Busht (19–20); eigen (21); CK_doublingCA (22–36) |
| 17 | 4 | eigen (19); SCA_Busht (20); polynomial (21–26); scphfCA (27–36) |
| 17 | 5 | polynomial (19); SCA_Busht (20); scphfCA (21–36) |
| 17 | 6 | augmentOA (19); SCA_Busht (20); scphfCA (21–27); cphfCA (28–29); scphfCA (30–36) |
| 19 | 3 | eigen (21); SCA_Busht (22–24); CK_doublingCA (25–40) |
| 19 | 4 | eigen (21); scphfCA (22–28); polynomial (29–36); scphfCA (37–40) |
| 19 | 5 | polynomial (21); scphfCA (22–40) |
| 19 | 6 | augmentOA (21); scphfCA (22–30); cphfCA (31); scphfCA (32–40) |
| 23 | 3 | SCA_Busht (25–26); eigen (27); SCA_Busht (28); CK_doublingCA (29–48) |
| 23 | 4 | SCA_Busht (25–26); eigen (27); SCA_Busht (28); polynomial (29–42); scphfCA (43–48) |
| 23 | 5 | SCA_Busht (25–26); scphfCA (27–48) |
| 23 | 6 | SCA_Busht (25–26); scphfCA (27–32); cphfCA (33–36); scphfCA (37–48) |
| 25 | 3 | SCA_Busht (27–32); CK_doublingCA (33–52) |
| 25 | 4 | eigen (27); SCA_Busht (28); eigen (29); SCA_Busht (30); polynomial (31–36); scphfCA (37–52) |
| 25 | 5 | SCA_Busht (27–28); scphfCA (29–52) |
| 25 | 6 | SCA_Busht (27–28); scphfCA (29–34); cphfCA (35–37); scphfCA (38–52) |

### A2. Hebungsstrafe `N/q^t`

Je `(q, k)`: `N/q^t` aus der Tabelle (Belegart T) für `t = 3..6` und das Verhältnis zu `t = 3`. Hier nur `k = q+2`, `q+3`, `2q+2`; alle `k` in `zellen.csv`.

| q | k | t=3 | t=4 | t=5 | t=6 | t4/t3 | t5/t3 | t6/t3 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 | 6 | 1.000 | 1.328 | 1.000 | 1.000 | 1.328 | 1.000 | 1.000 |
| 4 | 7 | 1.375 | 1.500 | 1.375 | 1.000 | 1.091 | 1.000 | 0.727 |
| 4 | 10 | 1.562 | 1.938 | 1.750 | 1.938 | 1.240 | 1.120 | 1.240 |
| 5 | 7 | 1.320 | 1.320 | 1.360 | 1.000 | 1.000 | 1.030 | 0.758 |
| 5 | 8 | 1.320 | 1.600 | 1.600 | 1.600 | 1.212 | 1.212 | 1.212 |
| 5 | 12 | 1.800 | 1.960 | 1.800 | 1.960 | 1.089 | 1.000 | 1.089 |
| 7 | 9 | 1.370 | 1.388 | 1.388 | 1.388 | 1.013 | 1.013 | 1.013 |
| 7 | 10 | 1.391 | 1.857 | 1.857 | 1.857 | 1.335 | 1.335 | 1.335 |
| 7 | 16 | 1.857 | 1.980 | 1.980 | 1.980 | 1.066 | 1.066 | 1.066 |
| 8 | 10 | 1.000 | 1.422 | 1.422 | 1.422 | 1.422 | 1.422 | 1.422 |
| 8 | 11 | 1.586 | 1.875 | 1.875 | 1.875 | 1.182 | 1.182 | 1.182 |
| 8 | 18 | 1.873 | 1.984 | 2.000 | 2.984 | 1.059 | 1.068 | 1.593 |
| 9 | 11 | 1.333 | 1.333 | 1.333 | 1.333 | 1.000 | 1.000 | 1.000 |
| 9 | 12 | 1.626 | 1.889 | 1.889 | 1.889 | 1.162 | 1.162 | 1.162 |
| 9 | 20 | 1.889 | 1.988 | 2.000 | 3.000 | 1.052 | 1.059 | 1.588 |
| 11 | 13 | 1.405 | 1.405 | 1.405 | 1.496 | 1.000 | 1.000 | 1.065 |
| 11 | 14 | 1.562 | 1.881 | 1.909 | 1.992 | 1.204 | 1.222 | 1.275 |
| 11 | 24 | 1.909 | 1.992 | 1.992 | 3.818 | 1.043 | 1.043 | 2.000 |
| 13 | 15 | 1.408 | 1.408 | 1.408 | 1.917 | 1.000 | 1.000 | 1.361 |
| 13 | 16 | 1.744 | 1.923 | 1.923 | 2.000 | 1.103 | 1.103 | 1.146 |
| 13 | 28 | 1.923 | 2.000 | 2.000 | 3.846 | 1.040 | 1.040 | 2.000 |
| 16 | 18 | 1.000 | 1.274 | 1.354 | 1.439 | 1.274 | 1.354 | 1.439 |
| 16 | 19 | 1.557 | 1.737 | 1.938 | 2.000 | 1.116 | 1.245 | 1.285 |
| 16 | 34 | 1.938 | 2.000 | 2.000 | 3.937 | 1.032 | 1.032 | 2.032 |
| 17 | 19 | 1.380 | 1.426 | 1.498 | 1.938 | 1.033 | 1.086 | 1.405 |
| 17 | 20 | 1.381 | 1.560 | 1.744 | 1.949 | 1.129 | 1.262 | 1.411 |
| 17 | 36 | 1.941 | 2.000 | 2.000 | 3.941 | 1.030 | 1.030 | 2.030 |
| 19 | 21 | 1.421 | 1.421 | 1.499 | 1.945 | 1.000 | 1.055 | 1.368 |
| 19 | 22 | 1.724 | 1.947 | 1.997 | 2.000 | 1.130 | 1.159 | 1.160 |
| 19 | 40 | 1.947 | 2.000 | 2.000 | 3.947 | 1.027 | 1.027 | 2.027 |
| 23 | 25 | 1.283 | 1.396 | 1.517 | 1.649 | 1.088 | 1.182 | 1.285 |
| 23 | 26 | 1.283 | 1.396 | 1.517 | 1.649 | 1.088 | 1.182 | 1.285 |
| 23 | 48 | 1.957 | 2.000 | 2.000 | 3.998 | 1.022 | 1.022 | 2.043 |
| 25 | 27 | 1.259 | 1.266 | 1.469 | 1.587 | 1.005 | 1.167 | 1.260 |
| 25 | 28 | 1.259 | 1.360 | 1.469 | 1.587 | 1.080 | 1.167 | 1.260 |
| 25 | 52 | 1.960 | 2.000 | 2.000 | 3.998 | 1.020 | 1.020 | 2.040 |

Über alle `(q, k)`: t=4/t=3 Median 1.026, Spanne 1.000–1.422; t=5/t=3 Median 1.030, Spanne 1.000–1.422; t=6/t=3 Median 1.335, Spanne 0.727–2.043.

### A3. Modellwert unter der Tabelle (Phase-8-Rest, neu gezählt)

Modell (b): `k = q+2`: `|R| · q^(t-2)`; `k = q+3`: `m · q^(t-3)`; nur `t <= q`. Vergleich gegen `N` aus `ca_frame.csv` (Treppe). Belegart Modell Z, Tabelle T.

| q | t | k | Modell | Tabelle | Differenz | Tabelle eigen | fremde Tabelle | Herkunft Modell |
|---:|---:|---:|---:|---:|---:|---|---:|---|
| 7 | 4 | 10 | 4249 | 4459 | -210 | nein | 4459 | m=607 (data/phase9_m3/R3_q7_fullbg3_opt_paws_m607.txt) (Z) |
| 7 | 5 | 10 | 29743 | 31213 | -1470 | nein | 31213 | m=607 (data/phase9_m3/R3_q7_fullbg3_opt_paws_m607.txt) (Z) |
| 7 | 6 | 10 | 208201 | 218491 | -10290 | nein | 218491 | m=607 (data/phase9_m3/R3_q7_fullbg3_opt_paws_m607.txt) (Z) |
| 8 | 4 | 11 | 7312 | 7680 | -368 | nein | 7680 | m=914 (data/phase9_m3/R3_q8_fullbg3_opt_paws_m914.txt) (Z) |
| 8 | 5 | 11 | 58496 | 61440 | -2944 | nein | 61440 | m=914 (data/phase9_m3/R3_q8_fullbg3_opt_paws_m914.txt) (Z) |
| 8 | 6 | 11 | 467968 | 491520 | -23552 | nein | 491520 | m=914 (data/phase9_m3/R3_q8_fullbg3_opt_paws_m914.txt) (Z) |
| 9 | 4 | 12 | 11871 | 12393 | -522 | nein | 12393 | m=1319 (data/phase9_m3/R3_q9_fullbg3_opt_paws_m1319.txt) (Z) |
| 9 | 5 | 12 | 106839 | 111537 | -4698 | nein | 111537 | m=1319 (data/phase9_m3/R3_q9_fullbg3_opt_paws_m1319.txt) (Z) |
| 9 | 6 | 12 | 961551 | 1003833 | -42282 | nein | 1003833 | m=1319 (data/phase9_m3/R3_q9_fullbg3_opt_paws_m1319.txt) (Z) |
| 11 | 4 | 14 | 26587 | 27544 | -957 | nein | 27544 | m=2417 (data/phase9_m3/R3_q11_fullbg3_opt_paws_m2417.txt) (Z) |
| 11 | 5 | 14 | 292457 | 307461 | -15004 | nein | 307461 | m=2417 (data/phase9_m3/R3_q11_fullbg3_opt_paws_m2417.txt) (Z) |
| 11 | 6 | 13 | 2488970 | 2650021 | -161051 | nein | 2650021 | |R|=170 (data/phase8/R_q11_m170.txt) (Z) |
| 11 | 6 | 14 | 3217027 | 3528481 | -311454 | nein | 3528481 | m=2417 (data/phase9_m3/R3_q11_fullbg3_opt_paws_m2417.txt) (Z) |
| 13 | 4 | 16 | 52338 | 54925 | -2587 | nein | 54925 | m=4026 (data/phase9_m3/R3_q13_fullbg3_opt_paws_m4026.txt) (Z) |
| 13 | 5 | 16 | 680394 | 714025 | -33631 | nein | 714025 | m=4026 (data/phase9_m3/R3_q13_fullbg3_opt_paws_m4026.txt) (Z) |
| 13 | 6 | 15 | 6797518 | 9253764 | -2456246 | nein | 9253764 | |R|=238 (data/phase8/R_q13_m238.txt) (Z) |
| 13 | 6 | 16 | 8845122 | 9651421 | -806299 | nein | 9651421 | m=4026 (data/phase9_m3/R3_q13_fullbg3_opt_paws_m4026.txt) (Z) |
| 16 | 5 | 18 | 1359872 | 1419855 | -59983 | nein | 1419855 | |R|=332 (data/phase8_q16_hybrid/R_q16_v16_trace_m332.txt) (Z) |
| 16 | 6 | 18 | 21757952 | 24137567 | -2379615 | nein | 24137567 | |R|=332 (data/phase8_q16_hybrid/R_q16_v16_trace_m332.txt) (Z) |
| 17 | 5 | 19 | 2024156 | 2127329 | -103173 | nein | 2127329 | |R|=412 (data/phase8/R_q17_m412.txt) (Z) |
| 17 | 6 | 19 | 34410652 | 46771760 | -12361108 | nein | 46771760 | |R|=412 (data/phase8/R_q17_m412.txt) (Z) |
| 19 | 5 | 21 | 3518667 | 3710719 | -192052 | nein | 3710719 | |R|=513 (data/phase8/R_q19_m513.txt) (Z) |
| 19 | 6 | 21 | 66854673 | 91485342 | -24630669 | nein | 91485342 | |R|=513 (data/phase8/R_q19_m513.txt) (Z) |
| 23 | 5 | 25 | 9076582 | 9765621 | -689039 | nein | 9765621 | |R|=746 (data/phase8/R_q23_m746.txt) (Z) |
| 23 | 6 | 25 | 208761386 | 244140621 | -35379235 | nein | 244140621 | |R|=746 (data/phase8/R_q23_m746.txt) (Z) |
| 25 | 5 | 27 | 12359375 | 14348903 | -1989528 | nein | 14348903 | |R|=791 (data/phase8_baer_v3/R_q25_v25_baer3_m791.txt) (Z) |
| 25 | 6 | 27 | 308984375 | 387420485 | -78436110 | nein | 387420485 | |R|=791 (data/phase8_baer_v3/R_q25_v25_baer3_m791.txt) (Z) |

Modellzellen gesamt: 69; darunter: 27, gleich: 21, darüber: 21.
Gleich: (5,7,5) eigen, (4,9,7) eigen, (5,9,7) eigen, (6,9,7) eigen, (4,10,8) eigen, (5,10,8) eigen, (6,10,8) eigen, (3,11,9) eigen, (4,11,9) eigen, (5,11,9) eigen, (6,11,9) eigen, (3,13,11) eigen, (4,13,11) eigen, (5,13,11) eigen, (3,15,13) eigen, (4,15,13) eigen, (5,15,13) eigen, (4,19,17) eigen, (3,21,19) eigen, (4,21,19) eigen, (4,27,25) eigen.
Darüber: (3,6,4) +24, (4,6,4) +12, (4,7,4) +36, (3,7,5) +5, (3,8,5) +49, (4,7,5) +25, (4,8,5) +70, (5,8,5) +350, (3,9,7) +6, (3,10,7) +130, (3,10,8) +216, (3,11,8) +102, (3,12,9) +134, (3,14,11) +338, (3,16,13) +194, (3,18,16) +1216, (4,18,16) +1473, (3,19,17) +226, (3,25,23) +1546, (4,25,23) +4013, (3,27,25) +96.

### A4. Faustformel „wir gewinnen genau dann, wenn `(q'/q)^t > |R|/q^2`“

Nur `k = q+2`, `t <= q` (dort ist `|R|` definiert). `q'` = nächster Körper `>= k-1 = q+1`. Geprüft gegen drei Lesarten von „gewinnen“: (i) Modell `<` Tabelle (`ca_frame`, eigene Zellen sind dort schon drin, also höchstens Gleichstand), (i') Modell `<` fremde Tabelle (`ca_table` ohne Zeilen mit Gutschrift Jeserigk, ohne `derived.csv`), (ii) Modell `<` Fusionswert (a). Belegart: gerechnet aus Z, T, F.

| q | t | q' | (q'/q)^t | |R|/q^2 | Formel sagt | (i) <Tabelle | (i') <fremd | (ii) <Fusion | Tabelle | fremd | Modell | Fusion |
|---:|---:|---:|---:|---:|---|---|---|---|---:|---:|---:|---:|
| 4 | 3 | 5 | 1.953 | 1.375 | ja | nein ✗ | nein ✗ | ja | 64 | 64 | 88 | 123 |
| 4 | 4 | 5 | 2.441 | 1.375 | ja | nein ✗ | nein ✗ | ja | 340 | 340 | 352 | 623 |
| 5 | 3 | 7 | 2.744 | 1.360 | ja | nein ✗ | nein ✗ | ja | 165 | 165 | 170 | 339 |
| 5 | 4 | 7 | 3.842 | 1.360 | ja | nein ✗ | nein ✗ | ja | 825 | 825 | 850 | 2397 |
| 5 | 5 | 7 | 5.378 | 1.360 | ja | nein ✗ | ja | ja | 4250 | 4375 | 4250 | 16803 |
| 7 | 3 | 8 | 1.493 | 1.388 | ja | nein ✗ | nein ✗ | ja | 470 | 470 | 476 | 510 |
| 7 | 4 | 8 | 1.706 | 1.388 | ja | nein ✗ | ja | ja | 3332 | 3556 | 3332 | 4094 |
| 7 | 5 | 8 | 1.950 | 1.388 | ja | nein ✗ | ja | ja | 23324 | 25039 | 23324 | 32766 |
| 7 | 6 | 8 | 2.228 | 1.388 | ja | nein ✗ | ja | ja | 163268 | 175273 | 163268 | 262142 |
| 8 | 3 | 9 | 1.424 | 1.422 | ja | nein ✗ | nein ✗ | nein ✗ | 512 | 512 | 728 | 727 |
| 8 | 4 | 9 | 1.602 | 1.422 | ja | nein ✗ | ja | ja | 5824 | 6101 | 5824 | 6559 |
| 8 | 5 | 9 | 1.802 | 1.422 | ja | nein ✗ | ja | ja | 46592 | 49128 | 46592 | 59047 |
| 8 | 6 | 9 | 2.027 | 1.422 | ja | nein ✗ | ja | ja | 372736 | 393018 | 372736 | 531439 |
| 9 | 3 | 11 | 1.826 | 1.333 | ja | nein ✗ | ja | ja | 972 | 1089 | 972 | 1327 |
| 9 | 4 | 11 | 2.232 | 1.333 | ja | nein ✗ | ja | ja | 8748 | 9801 | 8748 | 14637 |
| 9 | 5 | 11 | 2.727 | 1.333 | ja | nein ✗ | ja | ja | 78732 | 88209 | 78732 | 161047 |
| 9 | 6 | 11 | 3.334 | 1.333 | ja | nein ✗ | ja | ja | 708588 | 793881 | 708588 | 1771557 |
| 11 | 3 | 13 | 1.651 | 1.405 | ja | nein ✗ | ja | ja | 1870 | 1991 | 1870 | 2193 |
| 11 | 4 | 13 | 1.951 | 1.405 | ja | nein ✗ | ja | ja | 20570 | 21901 | 20570 | 28557 |
| 11 | 5 | 13 | 2.305 | 1.405 | ja | nein ✗ | ja | ja | 226270 | 240911 | 226270 | 371289 |
| 11 | 6 | 13 | 2.725 | 1.405 | ja | ja | ja | ja | 2650021 | 2650021 | 2488970 | 4826805 |
| 13 | 3 | 16 | 1.864 | 1.408 | ja | nein ✗ | ja | ja | 3094 | 3289 | 3094 | 4090 |
| 13 | 4 | 16 | 2.295 | 1.408 | ja | nein ✗ | ja | ja | 40222 | 42757 | 40222 | 65530 |
| 13 | 5 | 16 | 2.824 | 1.408 | ja | nein ✗ | ja | ja | 522886 | 555841 | 522886 | 1048570 |
| 13 | 6 | 16 | 3.476 | 1.408 | ja | ja | ja | ja | 9253764 | 9253764 | 6797518 | 16777210 |
| 16 | 3 | 17 | 1.199 | 1.297 | nein | nein | nein | nein | 4096 | 4096 | 5312 | 4911 |
| 16 | 4 | 17 | 1.274 | 1.297 | nein | nein | nein | nein | 83519 | 83519 | 84992 | 83519 |
| 16 | 5 | 17 | 1.354 | 1.297 | ja | ja | ja | ja | 1419855 | 1419855 | 1359872 | 1419855 |
| 16 | 6 | 17 | 1.439 | 1.297 | ja | ja | ja | ja | 24137567 | 24137567 | 21757952 | 24137567 |
| 17 | 3 | 19 | 1.396 | 1.426 | nein | nein | nein | nein | 6778 | 6778 | 7004 | 6855 |
| 17 | 4 | 19 | 1.560 | 1.426 | ja | nein ✗ | ja | ja | 119068 | 125137 | 119068 | 130317 |
| 17 | 5 | 19 | 1.744 | 1.426 | ja | ja | ja | ja | 2127329 | 2127329 | 2024156 | 2476095 |
| 17 | 6 | 19 | 1.949 | 1.426 | ja | ja | ja | ja | 46771760 | 46771760 | 34410652 | 47045877 |
| 19 | 3 | 23 | 1.774 | 1.421 | ja | nein ✗ | ja | ja | 9747 | 10279 | 9747 | 12159 |
| 19 | 4 | 23 | 2.147 | 1.421 | ja | nein ✗ | ja | ja | 185193 | 195301 | 185193 | 279833 |
| 19 | 5 | 23 | 2.599 | 1.421 | ja | ja | ja | ja | 3710719 | 3710719 | 3518667 | 6436335 |
| 19 | 6 | 23 | 3.147 | 1.421 | ja | ja | ja | ja | 91485342 | 91485342 | 66854673 | 148035881 |
| 23 | 3 | 25 | 1.284 | 1.410 | nein | nein | nein | nein | 15612 | 15612 | 17158 | 15621 |
| 23 | 4 | 25 | 1.396 | 1.410 | nein | nein | nein | nein | 390621 | 390621 | 394634 | 390621 |
| 23 | 5 | 25 | 1.517 | 1.410 | ja | ja | ja | ja | 9765621 | 9765621 | 9076582 | 9765621 |
| 23 | 6 | 25 | 1.649 | 1.410 | ja | ja | ja | ja | 244140621 | 244140621 | 208761386 | 244140621 |
| 25 | 3 | 27 | 1.260 | 1.266 | nein | nein | nein | nein | 19679 | 19679 | 19775 | 19679 |
| 25 | 4 | 27 | 1.360 | 1.266 | ja | nein ✗ | ja | ja | 494375 | 531437 | 494375 | 531437 |
| 25 | 5 | 27 | 1.469 | 1.266 | ja | ja | ja | ja | 14348903 | 14348903 | 12359375 | 14348903 |
| 25 | 6 | 27 | 1.587 | 1.266 | ja | ja | ja | ja | 387420485 | 387420485 | 308984375 | 387420485 |

Ausnahmen Lesart (i): 27; (i'): 6; (ii): 1.

AUSNAHMEN_F=4,3;4,4;5,3;5,4;7,3;8,3
AUSNAHMEN_I=4,3;4,4;5,3;5,4;5,5;7,3;7,4;7,5;7,6;8,3;8,4;8,5;8,6;9,3;9,4;9,5;9,6;11,3;11,4;11,5;13,3;13,4;13,5;17,4;19,3;19,4;25,4
AUSNAHMEN_II=8,3

### Bai2026d je Zelle (Vergleichswert c)

Zellen, in denen die Bai-Zeile (mit Fusion auf `v = q`) unter der Tabelle läge, Belegart B gegen T:

(6,14,11) 3382071<3528481 [ell q=11], (6,15,11) 3382071<3528481 [ell q=11], (6,16,11) 3382071<3543111 [ell q=11], (6,17,11) 3382071<3543111 [ell q=11], (6,18,11) 3382071<3543111 [ell q=11], (6,19,11) 3528481<3543111 [g2 q=11], (6,20,11) 3528481<5300031 [g2 q=11], (6,21,11) 3528481<5300031 [g2 q=11], (6,22,11) 3528481<5313341 [g2 q=11], (6,23,11) 3528481<5314681 [g2 q=11], (6,24,11) 3528481<6764131 [g2 q=11], (6,16,13) 9282325<9651421 [ell q=13], (6,17,13) 9282325<9653605 [ell q=13], (6,18,13) 9282325<9653605 [ell q=13], (6,19,13) 9282325<9653605 [ell q=13], (6,20,13) 9282325<9653605 [ell q=13], (6,21,13) 9282325<9653605 [ell q=13], (6,22,13) 9625057<9653605 [g2 q=13], (6,23,13) 9625057<14480401 [g2 q=13], (6,24,13) 9625057<14480425 [g2 q=13], (6,25,13) 9625057<14480425 [g2 q=13], (6,26,13) 9625057<18564637 [g2 q=13], (6,19,16) 32505856<33554416 [ell q=16], (6,20,16) 32505856<33554416 [ell q=16], (6,21,16) 32505856<33554416 [ell q=16], (6,22,16) 32505856<33554416 [ell q=16], (6,23,16) 32505856<33554416 [ell q=16], (6,24,16) 32505856<33554431 [ell q=16], (6,25,16) 32505856<33554431 [ell q=16], (6,26,16) 46855279<48275119 [ell q=17], (6,27,16) 48191615<50331646 [g2 q=17], (6,28,16) 48191615<50331646 [g2 q=17], (6,29,16) 48191615<65011696 [g2 q=17], (6,30,16) 48191615<65011696 [g2 q=17], (6,31,16) 48191615<65011696 [g2 q=17], (6,32,16) 48191615<65011696 [g2 q=17], (5,21,17) 2756193<2839697 [ell q=17], (5,22,17) 2756193<2839697 [ell q=17], (5,23,17) 2756193<2839697 [ell q=17], (5,24,17) 2756193<2839697 [ell q=17], (5,25,17) 2756193<2839697 [ell q=17], (5,26,17) 2756193<2839697 [ell q=17], (5,27,17) 2834801<2839697 [g2 q=17], (5,28,17) 2834801<2839697 [g2 q=17], (5,29,17) 2834801<2839697 [g2 q=17], (5,30,17) 2834801<2839697 [g2 q=17], (5,31,17) 2834801<2839697 [g2 q=17], (5,32,17) 2834801<2839697 [g2 q=17], (6,20,17) 46855281<47045877 [ell q=17], (6,21,17) 46855281<48275121 [ell q=17], (6,22,17) 46855281<48275121 [ell q=17], (6,23,17) 46855281<48275121 [ell q=17], (6,24,17) 46855281<48275121 [ell q=17], (6,25,17) 46855281<48275121 [ell q=17], (6,26,17) 46855281<48275121 [ell q=17], (6,27,17) 48191617<72412673 [g2 q=17], (6,28,17) 48191617<72412705 [g2 q=17], (6,29,17) 48191617<72412705 [g2 q=17], (6,30,17) 48191617<93710545 [g2 q=17], (6,31,17) 48191617<93710545 [g2 q=17], (6,32,17) 48191617<93710545 [g2 q=17], (6,36,17) 93961437<95130385 [g2 q=19], (5,22,19) 4821877<4945339 [ell q=19], (5,23,19) 4821877<4952179 [ell q=19], (5,24,19) 4821877<4952179 [ell q=19], (5,25,19) 4821877<4952179 [ell q=19], (5,26,19) 4821877<4952179 [ell q=19], (5,27,19) 4821877<4952179 [ell q=19], (5,28,19) 4821877<4952179 [ell q=19], (5,29,19) 4945339<4952179 [g2 q=19], (5,30,19) 4945339<4952179 [g2 q=19], (5,31,19) 4945339<4952179 [g2 q=19], (5,32,19) 4945339<4952179 [g2 q=19], (5,33,19) 4945339<4952179 [g2 q=19], (5,34,19) 4945339<4952179 [g2 q=19], (5,35,19) 4945339<4952179 [g2 q=19], (5,36,19) 4945339<4952179 [g2 q=19], (6,22,19) 91615663<94091743 [ell q=19], (6,23,19) 91615663<94091743 [ell q=19], (6,24,19) 91615663<94091743 [ell q=19], (6,25,19) 91615663<94091743 [ell q=19], (6,26,19) 91615663<94091743 [ell q=19], (6,27,19) 91615663<94091743 [ell q=19], (6,28,19) 91615663<94091743 [ell q=19], (6,29,19) 93961441<94091743 [g2 q=19], (6,30,19) 93961441<94091743 [g2 q=19], (6,31,19) 93961441<141137641 [g2 q=19], (6,32,19) 93961441<183231307 [g2 q=19], (6,33,19) 93961441<183231307 [g2 q=19], (6,34,19) 93961441<183231307 [g2 q=19], (6,35,19) 93961441<183231307 [g2 q=19], (6,36,19) 93961441<183231307 [g2 q=19], (5,27,23) 12592845<12872663 [ell q=23], (5,28,23) 12592845<12872663 [ell q=23], (5,29,23) 12592845<12872663 [ell q=23], (5,30,23) 12592845<12872663 [ell q=23], (5,31,23) 12592845<12872663 [ell q=23], (5,32,23) 12592845<12872663 [ell q=23], (5,33,23) 12592845<12872663 [ell q=23], (5,34,23) 12860519<12872663 [g2 q=23], (5,35,23) 12860519<12872663 [g2 q=23], (5,36,23) 12860519<12872663 [g2 q=23], (5,37,23) 12860519<12872663 [g2 q=23], (5,38,23) 12860519<12872663 [g2 q=23], (5,39,23) 12860519<12872663 [g2 q=23], (5,40,23) 12860519<12872663 [g2 q=23], (5,41,23) 12860519<12872663 [g2 q=23], (5,42,23) 12860519<12872663 [g2 q=23], (6,27,23) 289635435<296071755 [ell q=23], (6,28,23) 289635435<296071755 [ell q=23], (6,29,23) 289635435<296071755 [ell q=23], (6,30,23) 289635435<296071755 [ell q=23], (6,31,23) 289635435<296071755 [ell q=23], (6,32,23) 289635435<296071755 [ell q=23], (6,33,23) 289635435<296071777 [ell q=23], (6,34,23) 295791937<444107665 [g2 q=23], (6,35,23) 295791937<488281245 [g2 q=23], (6,36,23) 295791937<488281245 [g2 q=23], (6,37,23) 295791937<579270847 [g2 q=23], (6,38,23) 295791937<579270847 [g2 q=23], (6,39,23) 295791937<579270847 [g2 q=23], (6,40,23) 295791937<579270847 [g2 q=23], (6,41,23) 295791937<579270847 [g2 q=23], (6,42,23) 295791937<585707167 [g2 q=23], (5,29,25) 19140625<19531225 [ell q=25], (5,30,25) 19140625<19531225 [ell q=25], (5,31,25) 19140625<19531225 [ell q=25], (5,32,25) 19140625<19531225 [ell q=25], (5,33,25) 19140625<19531225 [ell q=25], (5,34,25) 19140625<19531225 [ell q=25], (5,35,25) 19140625<19531225 [ell q=25], (5,36,25) 19140625<19531225 [ell q=25], (6,29,25) 478515625<488281225 [ell q=25], (6,30,25) 478515625<488281225 [ell q=25], (6,31,25) 478515625<488281225 [ell q=25], (6,32,25) 478515625<488281225 [ell q=25], (6,33,25) 478515625<488281225 [ell q=25], (6,34,25) 478515625<488281225 [ell q=25], (6,35,25) 478515625<488281249 [ell q=25], (6,36,25) 478515625<488281249 [ell q=25], (6,37,25) 717390625<947656249 [buendel (6,37,25)], (6,38,25) 760492067<957031225 [ell q=27]

Zellen mit Bai-Wert: 445; davon gleich Tabelle: 101.
