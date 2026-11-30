# P8-REST-Vorprüfung: Phase-8-Rest gegen jeden bekannten Wert (`docs/p8rest/P8_REST_VORPRUEFUNG.md`)

- **Stand:** 30.11.2026, Claude (Opus), Branch `claude/p8-rest-vorpruefung` ab `main @ cb22114`. Nur lesen, zählen, vergleichen; kein Array erzeugt, nichts nach außen.
- **Tagescommit `ca-tools`:** `4f06702caaeaf17bf00b98d3b9f224806b979759` (2026-11-30T15:37:28Z), flacher Klon, nur gelesen. Offene PRs (`refs/pull/*/merge`): nur `#123` (Gutschrift-Korrektur; ändert keine `(t, v, k, N)`).
- **Skript:** [`scripts/pruefer/p8rest_vorpruefung.py`](../../scripts/pruefer/p8rest_vorpruefung.py) (SHA-256 `767be6e4…a753`). Rohdaten: [`zellen.csv`](zellen.csv) (`d0211f88…3fac`), Bai-Ablage-Auszug [`bai_records_t56.csv`](bai_records_t56.csv) (`72e45f01…1e46`).
- **Zellmenge:** jede eigene Liste `M(R)` (beste je `(q, v)` aus `data/INDEX.csv`), Lift `t = 3..6`, `k = q + 2`, dazu Fusion (CKRS10 Lemma 3.1, `-2` Zeilen je Symbol) auf jedes `v <= min(v_Liste, 25)`. Behalten: `N` unter der Tabelle a). Das sind **38 Zellen**, alle `t = 5, 6`, alle über 50 MiB: die **12 Rest-Zellen** aus LANDKARTE A3 (Gruppe `12`, darin `(5, 18, 16)`) und **26 Fusionsvarianten** (Gruppe `F`). Keine Zelle `t <= 4` und keine `<= 50 MiB` liegt neu unter der Tabelle.

## Ergebnis

1. **Alle 38 Zellen liegen unter jedem gelesenen Vergleichswert a)–e).** Abstand zum kleinsten 0,28 % bis 16,45 %.
2. **Vorschlag nach Justus' Regel: keine Zelle „ja“, alle 38 „offen“.** Grund ist in jeder Zelle derselbe: drei Quellen aus d) sind ungelesen (Özbudak–Potapov-Manuskript nicht zugänglich; „Tang“ nicht identifiziert, siehe Quellenliste). Gibt es diese Werte nicht oder reichen sie nicht an `t = 5, 6`, `v >= 10`, `k >= 13` heran, werden alle 38 zu „ja“.
3. **Knappe Zellen** (unter 1 % zum kleinsten Wert, durch Nachoptimierung anderer leicht einzuholen): `(5, 25, 20)` 0,28 % und `(6, 25, 20)` 0,28 % gegen Bai Thm. 8.2(a), `(5, 19, 16)` 0,37 % gegen die Tabelle, `(6, 15, 12)` 0,83 % gegen Bai.
4. **Positivkontrolle bestanden:** `(5, 18, 16)`: `N = 1359872`, **55,50 MiB** (`58195968` B), Tabelle **`1419855`** am Tagescommit, gleich dem Wert an `0ec0695`. Größenformel zusätzlich an allen 30 Phase-8-Dateien (`pareto_le50MiB_b689967.csv`) byte-genau: 30/30.
5. **Weg bei ca-tools:** 28 Zellen über `external.csv` mit Teilläufen (exakter Check), 10 `t = 6`-Zellen (`(6, 25, 20..23)`, `(6, 27, 20..25)`) über dem Teillauf-Budget (würden nur SCREENED). Keine Zelle passt als Datei oder „extern direkt“.

## Quellen und Lesestand

| Quelle | gelesen | Belegart |
|---|---|---|
| a) `table/ca_frame.csv`, `ca_table.csv.gz`, `derived.csv` @ `4f06702` | vollständig, maschinell | T |
| b) `submissions/*/{claims,external,constructions,certificates}.csv` ohne Zeile in `ca_table`: 12 Zeilen (8 Bai `deposit-t5t6`, 4 Özbudak–Potapov `external`); Ordner mit `NOT_APPLIED.md`: `bai-xundi-2026-11-deposit-t5t6`, `ozbudak-potapov-2026-11-external`, `sitjar-v19-2026-11-exact`; PR `#123` | vollständig, maschinell | T |
| c) Bai-Ablage `zenodo.23787055`: Dateiliste (17 Dateien, u. a. `arrays_t5.zip`, `arrays_t5b.zip`, `arrays_t6.zip`) und `records.csv`, Zeilen `t = 5, 6` (68 + 67) | über WebFetch, Auszug durch ein Hilfsmodell, **nicht byte-geprüft**; Zeilenzahlen stimmen mit dessen Zählung überein, Stichproben gleich Bai2026c Tab. 3/4 und `external.csv` | Datensatz, Auszug |
| c) Bai2026c (Polychrom, `v1`, alphaXiv): Tab. 3, Tab. 4, Kor. 3.8, Kor. 5.3 | Tabellen und Sätze gelesen | Primärquelle (unbegutachtet) |
| c) Bai2026-Singer `v2` (alphaXiv): Tab. 1 (Thm. 6.2, `2q^5 - q - 2j`), §6 (`t = 6`, Sherwood-CPHF, `2q^6 - q`) | gelesen | Primärquelle (unbegutachtet) |
| c) Bai2026d Tab. 3 (elliptisch, Genus 2, Büschel) | Formeln aus [`BAI2026D_TAB3_ABGLEICH.md`](../BAI2026D_TAB3_ABGLEICH.md) (Fable abgelesen) | B |
| c) Bai2026-Singer `v1` (`zenodo.23787053`, 237 Einträge) | nicht gelesen; die Einträge stehen laut Bai2026c §10 im Ledger (`records.csv`, 301) | sekundär |
| c) Inhalte von `arrays_t5*.zip`, `arrays_t6.zip` | nicht gelesen (nur Dateiliste) | — |
| d) Sitjar v1.4 (alphaXiv): Tab. 1 `t = 5, 6` | gelesen (`v <= 12`) | Primärquelle |
| d) Smolen, Cyclic CPHF (`zenodo.23848283`, v3) | Record-Seite: Arrays nur `v = 3..9`; PDF nicht gelesen | Record-Seite |
| d) Özbudak–Potapov | Ordner gelesen (`t = 5, 6` nur `k <= 8`); **Manuskript nicht zugänglich** | ungelesen |
| d) Kukuiev | Ordner gelesen (`t <= 4`); keine Arbeit gefunden | Ordner |
| d) Tang | **in `ca-tools` (Ordner, `references.csv`, `HOW.md`) und per Websuche nicht gefunden** | nicht identifiziert |
| e) Bush `OA(q'^t; t, q'+1, q')` mit Fusion; Ableitung `floor(N/v)` aus `t = 6` (a, b); eigene Zellen inkl. `M_3` (RULES „Meldung nach außen“ Nr. 3) | gerechnet | F |

Vergleichsregel für jede Quelle: ein Wert `N'` bei `(t, k', v')` mit `k' >= k`, `v' >= v` gibt `N' - 2(v' - v)` (Treppe plus Fusion). Werte, die bei ihrem Erscheinen nicht unter der Tabelle lagen, kann keine spätere Tabelle unterbieten; deshalb reichen bei Bai die Rekordlisten.

## Tabelle

Gruppe `12` = Rest-Zelle aus LANDKARTE A3, `F` = Fusionsvariante. „Bauart“: Lift der Liste mit diesem `v` oder Fusion aus der Liste mit größerem `v`. Größe: genau aus der Ziffernzahl (Lift der Liste, Symbole `>= v` auf `0`); bei Fusionszeilen obere Schranke (die `2(v_L - v)` gestrichenen Zeilen nicht abgezogen). „Weg“ nach `submissions/README.md` @ `4f06702` mit dem nachgeschriebenen Kostenmodell (siehe unten). Vorschlag „offen“ wegen der ungelesenen Quellen aus d).

| Zelle `(t, k, v)` | Gr. | `N` | Bauart | kleinster Vergleich | Quelle | Tabelle a) | Abstand % | MiB | `N·C(k,t)` | Weg | Vorschlag |
|---|---|---:|---|---:|---|---:|---:|---:|---:|---|---|
| `(5, 18, 15)` | F | 1290240 | L_t(R) | 1419853 | a: Tabelle frame (5,18,15) 1419853 | 1419853 | 9.13 | 51.35 | 1.11e+10 | ext. Teill. (ca_verify, 1 × 1.1 h, 4 Thr.) | offen |
| `(5, 18, 16)` | 12 | 1359872 | L_t(R) | 1419855 | a: Tabelle frame (5,18,16) 1419855 | 1419855 | 4.22 | 55.50 | 1.17e+10 | ext. Teill. (ca_verify, 1 × 1.5 h, 4 Thr.) | offen |
| `(5, 19, 16)` | F | 2024154 | v=17, Fusion -2*1 | 2031616 | a: Tabelle frame (5,25,16) 2031616 | 2031616 | 0.37 | 86.11 | 2.35e+10 | ext. Teill. (ca_verify, 1 × 2.8 h, 4 Thr.) | offen |
| `(5, 19, 17)` | 12 | 2024156 | L_t(R) | 2127329 | a: Tabelle frame (5,19,17) 2127329 | 2127329 | 4.85 | 88.23 | 2.35e+10 | ext. Teill. (ca_verify, 1 × 3.6 h, 4 Thr.) | offen |
| `(5, 21, 18)` | F | 3518665 | v=19, Fusion -2*1 | 3580380 | a: Tabelle frame (5,21,18) 3580380 | 3580380 | 1.72 | 170.32 | 7.16e+10 | ext. Teill. (ca_verify, 4 × 4.4 h, 4 Thr.) | offen |
| `(5, 21, 19)` | 12 | 3518667 | L_t(R) | 3710719 | a: Tabelle frame (5,21,19) 3710719 | 3710719 | 5.18 | 173.97 | 7.16e+10 | ext. Teill. (ca_verify, 5 × 4.9 h, 4 Thr.) | offen |
| `(5, 25, 20)` | F | 8784570 | v=22, Fusion -2*2 | 8808854 | b: bai-xundi-2026-11-deposit-t5t6/external.csv (5,25,20) 8808854 | 9765615 | 0.28 | 509.72 | 4.67e+11 | ext. Teill. (ca_count, 1 × 0.3 h, 4 Thr.) | offen |
| `(5, 25, 21)` | F | 8784572 | v=22, Fusion -2*1 | 9088709 | b: bai-xundi-2026-11-deposit-t5t6/external.csv (5,25,21) 9088709 | 9765617 | 3.35 | 518.74 | 4.67e+11 | ext. Teill. (ca_count, 1 × 0.3 h, 4 Thr.) | offen |
| `(5, 25, 22)` | F | 8784574 | L_t(R) | 9368568 | b: bai-xundi-2026-11-deposit-t5t6/external.csv (5,25,22) 9368568 | 9765619 | 6.23 | 527.76 | 4.67e+11 | ext. Teill. (ca_count, 1 × 0.3 h, 4 Thr.) | offen |
| `(5, 25, 23)` | 12 | 9076582 | L_t(R) | 9648431 | c: Bai-Ablage (5,25,23) 9648431 | 9765621 | 5.93 | 554.36 | 4.82e+11 | ext. Teill. (ca_count, 1 × 0.3 h, 4 Thr.) | offen |
| `(5, 27, 20)` | F | 10703125 | L_t(R) | 12592839 | c: Bai2026d ell. q=23 (5,33,23) 12592845 -2*3 | 12872657 | 15.01 | 663.40 | 8.64e+11 | ext. Teill. (ca_count, 1 × 0.6 h, 4 Thr.) | offen |
| `(5, 27, 21)` | F | 10781250 | L_t(R) | 12592841 | c: Bai2026d ell. q=23 (5,33,23) 12592845 -2*2 | 12872659 | 14.39 | 678.61 | 8.70e+11 | ext. Teill. (ca_count, 1 × 0.6 h, 4 Thr.) | offen |
| `(5, 27, 22)` | F | 11062500 | L_t(R) | 12592843 | c: Bai2026d ell. q=23 (5,33,23) 12592845 -2*1 | 12872661 | 12.15 | 707.55 | 8.93e+11 | ext. Teill. (ca_count, 1 × 0.6 h, 4 Thr.) | offen |
| `(5, 27, 23)` | F | 11453125 | L_t(R) | 12592845 | c: Bai2026d ell. q=23 (5,33,23) 12592845 | 12872663 | 9.05 | 743.88 | 9.25e+11 | ext. Teill. (ca_count, 1 × 0.6 h, 4 Thr.) | offen |
| `(5, 27, 24)` | F | 11906250 | L_t(R) | 14249976 | b: bai-xundi-2026-11-deposit-t5t6/external.csv (5,27,24) 14249976 | 14348901 | 16.45 | 785.05 | 9.61e+11 | ext. Teill. (ca_count, 1 × 0.7 h, 4 Thr.) | offen |
| `(5, 27, 25)` | 12 | 12359375 | L_t(R) | 14348903 | a: Tabelle frame (5,28,25) 14348903 | 14348903 | 13.87 | 827.03 | 9.98e+11 | ext. Teill. (ca_count, 1 × 0.7 h, 4 Thr.) | offen |
| `(5, 29, 24)` | F | 18167409 | L_t(R) | 19140623 | c: Bai-Ablage (5,36,24) 19140623 | 19531223 | 5.08 | 1268.41 | 2.16e+12 | ext. Teill. (ca_count, 1 × 1.5 h, 4 Thr.) | offen |
| `(5, 29, 25)` | F | 18659484 | L_t(R) | 19140625 | c: Bai-Ablage (5,36,25) 19140625 | 19531225 | 2.51 | 1321.12 | 2.22e+12 | ext. Teill. (ca_count, 1 × 1.5 h, 4 Thr.) | offen |
| `(6, 13, 10)` | F | 2298637 | L_t(R) | 2483623 | a: Tabelle frame (6,13,10) 2483623 | 2483623 | 7.45 | 57.00 | 3.94e+09 | ext. Teill. (ca_verify, 1 × 1.3 h, 4 Thr.) | offen |
| `(6, 13, 11)` | 12 | 2488970 | L_t(R) | 2650021 | a: Tabelle frame (6,13,11) 2650021 | 2650021 | 6.08 | 64.45 | 4.27e+09 | ext. Teill. (ca_verify, 1 × 4.4 h, 2 Thr.) | offen |
| `(6, 15, 12)` | F | 6797516 | v=13, Fusion -2*1 | 6854628 | c: Bai-Ablage (6,15,12) 6854628 | 8225568 | 0.83 | 209.13 | 3.40e+10 | ext. Teill. (ca_count, 1 × 0.0 h, 4 Thr.) | offen |
| `(6, 15, 13)` | 12 | 6797518 | L_t(R) | 7225933 | c: Bai-Ablage (6,15,13) 7225933 | 9253764 | 5.93 | 216.57 | 3.40e+10 | ext. Teill. (ca_count, 1 × 0.0 h, 4 Thr.) | offen |
| `(6, 18, 14)` | F | 19529728 | L_t(R) | 23068644 | c: Bai-Ablage (6,18,14) 23068644 | 24137563 | 15.34 | 755.19 | 3.63e+11 | ext. Teill. (ca_count, 1 × 0.3 h, 4 Thr.) | offen |
| `(6, 18, 15)` | F | 20643840 | L_t(R) | 24117232 | c: Bai-Ablage (6,18,15) 24117232 | 24137565 | 14.40 | 821.56 | 3.83e+11 | ext. Teill. (ca_count, 1 × 0.3 h, 4 Thr.) | offen |
| `(6, 18, 16)` | 12 | 21757952 | L_t(R) | 24137567 | a: Tabelle frame (6,18,16) 24137567 | 24137567 | 9.86 | 888.00 | 4.04e+11 | ext. Teill. (ca_count, 1 × 0.3 h, 4 Thr.) | offen |
| `(6, 19, 17)` | 12 | 34410652 | L_t(R) | 36164593 | c: Bai-Ablage (6,19,17) 36164593 | 46771760 | 4.85 | 1499.92 | 9.34e+11 | ext. Teill. (ca_count, 1 × 0.7 h, 4 Thr.) | offen |
| `(6, 21, 18)` | F | 66854671 | v=19, Fusion -2*1 | 68027544 | c: Bai-Ablage (6,21,18) 68027544 | 84448008 | 1.72 | 3236.10 | 3.63e+12 | ext. Teill. (ca_count, 1 × 2.5 h, 4 Thr.) | offen |
| `(6, 21, 19)` | 12 | 66854673 | L_t(R) | 70503661 | c: Bai-Ablage (6,21,19) 70503661 | 91485342 | 5.18 | 3305.45 | 3.63e+12 | ext. Teill. (ca_count, 1 × 2.5 h, 4 Thr.) | offen |
| `(6, 25, 20)` | F | 202045198 | v=22, Fusion -2*2 | 202604830 | c: Bai-Ablage (6,25,20) 202604830 | 244140615 | 0.28 | 11723.65 | 3.58e+13 | über Budget | offen |
| `(6, 25, 21)` | F | 202045200 | v=22, Fusion -2*1 | 209041187 | c: Bai-Ablage (6,25,21) 209041187 | 244140617 | 3.35 | 11931.01 | 3.58e+13 | über Budget | offen |
| `(6, 25, 22)` | F | 202045202 | L_t(R) | 215477548 | c: Bai-Ablage (6,25,22) 215477548 | 244140619 | 6.23 | 12138.37 | 3.58e+13 | über Budget | offen |
| `(6, 25, 23)` | 12 | 208761386 | L_t(R) | 221913913 | c: Bai-Ablage (6,25,23) 221913913 | 244140621 | 5.93 | 12750.32 | 3.70e+13 | über Budget | offen |
| `(6, 27, 20)` | F | 267578125 | L_t(R) | 289635429 | c: Bai-Ablage (6,33,20) 289635429 | 296071749 | 7.62 | 16584.99 | 7.92e+13 | über Budget | offen |
| `(6, 27, 21)` | F | 269531250 | L_t(R) | 289635431 | c: Bai-Ablage (6,33,21) 289635431 | 296071751 | 6.94 | 16965.34 | 7.98e+13 | über Budget | offen |
| `(6, 27, 22)` | F | 276562500 | L_t(R) | 289635433 | c: Bai-Ablage (6,33,22) 289635433 | 296071753 | 4.51 | 17688.80 | 8.19e+13 | über Budget | offen |
| `(6, 27, 23)` | F | 286328125 | L_t(R) | 289635435 | c: Bai-Ablage (6,33,23) 289635435 | 296071755 | 1.14 | 18597.02 | 8.48e+13 | über Budget | offen |
| `(6, 27, 24)` | F | 297656250 | L_t(R) | 356249976 | c: Bai-Ablage (6,27,24) 356249976 | 387420483 | 16.45 | 19626.32 | 8.81e+13 | über Budget | offen |
| `(6, 27, 25)` | 12 | 308984375 | L_t(R) | 366015625 | c: Bai-Ablage (6,27,25) 366015625 | 387420485 | 15.58 | 20675.73 | 9.15e+13 | über Budget | offen |
## Weg bei ca-tools und Kostenmodell

- Grenzen (`submissions/README.md` „Size limits“ @ `4f06702`): Datei höchstens 50 MiB, Einreichung höchstens 200 MiB. Größere Arrays bleiben in einer öffentlichen Ablage auf `zenodo.org` oder `github.com` und werden in `external.csv` genannt (`t,v,k,N,location,sha256,…`, `sha256` der kanonischen Form). Nach dem Merge prüft `tools/external_array.py` voll, wenn die Vorhersage höchstens 40 % von 15 min auf 2 Threads beträgt und `ca_verify` auf einem Thread in 14 GB passt; sonst exakt in höchstens 20 Teilläufen zu 5 h auf 4 Threads (`ca_verify`, bei Speichermangel `ca_count`); darüber nur SCREENED.
- Das Skript rechnet diese Entscheidung mit einer eigenen Nachschrift der Formeln aus `tools/check_submission.py` und `tools/check_upgrades.py` @ `4f06702`. Die ca-tools-Programme selbst durften in dieser Umgebung nicht ausgeführt werden. **Eichung an zwei Aussagen der ca-tools-Berichte:** `CA(12687420; 5, 27, 20)` braucht 15,2 GB auf einem Thread (Bericht: 15,2 GB), `CA(2756193; 5, 26, 17)` 7 Teilläufe (Bericht: 7). Belegart der Wegspalte: Schätzung nach diesem Modell.
- **Risiko `t = 6`, `N ~ 10^8`:** Die Özbudak–Potapov-Arrays `CA(102102525; 6, 8, 21)` und `CA(14428125; 6, 8, 15)` scheiterten bei ca-tools mit „ca_verify stopped (return code 2); exact count not run: C(8,6)·N above 400000000“ (`NOT_APPLIED.md`, Stand `6e43245`). Ursache nicht geprüft. Unsere 10 Zellen „über Budget“ haben `N = 2,0`–`3,1 · 10^8`.
- **Fusionszellen:** ca-tools nimmt „fusing a symbol“ auch als Konstruktionszertifikat (`constructions.csv`), wenn das Ausgangsarray schon in der Tabelle steht. Von den 26 `F`-Zellen sind 8 Fusionen aus der Liste mit größerem `v` (`(5, 19, 16)`, `(5, 21, 18)`, `(5, 25, 20/21)`, `(6, 15, 12)`, `(6, 21, 18)`, `(6, 25, 20/21)`); für sie wäre das ein zweiter Weg nach dem Eintrag der Ausgangszelle. Die übrigen 18 sind eigene Lifts von Listen mit `v < q` (`data/phase7`, `phase8`, `phase8_baer_v3`, `phase8_q16_hybrid`, `phase9_explore`).

## Vorschlag: Ausnahme zu `RULES.md` §3 für große Arrays (nur Text, `RULES.md` unverändert)

> **Große Arrays (über 50 MiB als Klartext).** Für ein Covering Array, das als Lift `L_t(R)` einer Liste `R` (oder deren Fusion) entsteht und über 50 MiB groß ist, gilt statt §3 Punkte 2–3:
> 1. Die Liste `R` ist mit zwei getrennt geschriebenen Programmen gegen `M(R)` geprüft (0 Lücken), mit Negativkontrolle; Liste und SHA-256 liegen unter `data/`.
> 2. `./verifiers/ca_verify` läuft auf dem vollen Array mit Exit 0 (lokal oder in GitHub Actions); eine Negativkontrolle (letzte Zeile gestrichen) gibt Exit 1. Reicht die Zeit nicht für einen Lauf, wird mit `SHARD/NSHARDS` geteilt und mit `ca-tools` `tools/ca_shard_merge.py` gezeigt, dass jede `t`-Menge genau einmal geprüft wurde.
> 3. Als zweiter, fremder Prüfer gilt `ca_count` aus `ca-tools` (Commit und SHA-256 der Quelle genannt) auf dem vollen Array; `verify_independent.py` entfällt. Läuft keiner der beiden vollständig, ist das Array „nicht geprüft“ und wird nicht gemeldet.
> 4. Ablage: Array (gezippt) in einer öffentlichen Ablage nach Ort unten, SHA-256 der kanonischen Form und Logs im Einreichungsvermerk; das Array selbst nicht unter `results/`.
> 5. Der Vermerk nennt für jedes Array, ob es durch die Teilläufe von ca-tools exakt geprüft wird oder nur SCREENED eingeht.

## Mögliche Ablageorte

| Ort | Grenze | erlaubt bei ca-tools | Bemerkung |
|---|---|---|---|
| Zenodo-Record | 50 GB je Record, 100 Dateien (Angabe aus Erinnerung, **ungeprüft**) | ja (`zenodo.org`) | DOI, unveränderlich je Version; ca-tools liest auch `zip::Mitglied` |
| GitHub-Release-Anhang | 2 GiB je Datei (Angabe aus Erinnerung, **ungeprüft**) | ja (`github.com`) | reicht gezippt vermutlich für die 30 Zellen „Teilläufe“; die größten `t = 6`-Zellen (bis 20,2 GiB Text) nur, wenn das Zip unter 2 GiB bleibt (nicht gemessen) |
| Repo-Datei (`git`) | 100 MiB hart, Warnung ab 50 MiB (ca-tools README) | `location` muss Datei-URL sein | ungeeignet |
| Git LFS | Kontingent je Konto | unklar | nicht empfohlen |

Vor einer Ablage sind die Grenzen bei Zenodo und GitHub nachzulesen; der Platz auf dem Runner (Download plus Entpacken bis 20 GiB) ist nicht geprüft.

## Belegart

- Zellen, `N`, Größe, Aufwand: gezählt bzw. gerechnet aus den Listen in `data/` (Größe: Formel, 30/30 byte-gleich mit gemessenen Dateien).
- Vergleichswerte: T (a, b), Datensatz-Auszug und Primärquellen (c, d) wie in der Quellenliste, F (e).
- Weg: Schätzung nach nachgeschriebenem Kostenmodell, an zwei ca-tools-Berichten geeicht.
- Keine Aussage über Neuheit; nur „kleiner als `ca-tools @ 4f06702` und die gelesenen Quellen“.

## Nachtrag Zweitprüfer (Claude Fable, 30.11.2026)

Gelesen: `chrispbsmolen/ca-tools @ 4f06702` (`submissions/README.md`, drei Özbudak–Potapov-Ordner), `zellen.csv` dieses Berichts. Keine Rechnung außer den Proben in Punkt 4.

1. **„Tang“ ist kein Autor einer Arbeit, sondern ein Fehler im Auftrag.** Gemeint war das ca-tools-Konto `tianqitang1` mit vier gemergten PRs (#107–#110: `sat-extension-23-34`, `quaternary-split`, `fusion-gf13`, `fusion-gf19`). Gemergte Einreichungen stehen in der Tabelle, Quelle a) deckt sie. Belegart: Commit-Titel gelesen, Ordner nicht geöffnet.
2. **Özbudak–Potapov.** `ozbudak-potapov-2026-11-external/HOW.md` sagt, die übrigen Arrays derselben Arbeit lägen in `ozbudak-potapov-2026-11` (vierzehn Arrays) und `ozbudak-potapov-phf-2026-11` (ein Zertifikat). Alle dort genannten Arrays haben entweder `v = 6` mit `k <= 20` oder `v >= 12` mit `k <= 8`; das Zertifikat ist `t = 3`. Unsere Zellen haben `v >= 10` und `k >= 13`; dominieren könnte nur ein Array mit `k' >= k` und `v' >= v`. Keines der eingereichten erfüllt das. Belegart: Einreichungstext und Dateinamen gelesen; **das Manuskript ist ungelesen**, eine Formel darin über die eingereichten Arrays hinaus bleibt nicht ausgeschlossen.
3. **Acht der 38 Zellen sind reine Fusionsableitungen** (`bauart` mit „Fusion -2*n“): `(5,19,16)`, `(5,21,18)`, `(5,25,20)`, `(5,25,21)`, `(6,15,12)`, `(6,21,18)`, `(6,25,20)`, `(6,25,21)`. ca-tools trägt eine Größe, die aus einer Tabellenzeile durch Fusion folgt und kein eigenes Array hat, nicht als Zeile ein, sondern leitet sie selbst ab (`submissions/README.md`, Einleitung). Diese acht sind also nicht einzureichen. Darunter sind alle vier Zellen mit Abstand unter 1 %.
4. **Probe am Bai-Auszug** (weil `records.csv` nur über ein Hilfsmodell gelesen wurde): Für Primzahlen `q` und `k = q + 2` folgen die Werte der Formel `(3 q^t - q^(t-2)) / 2`. Nachgerechnet für `(5,19,17)`, `(5,21,19)`, `(5,25,23)`, `(6,13,11)`, `(6,15,13)`, `(6,19,17)`, `(6,21,19)`: 7 von 7 gleich. Der Auszug ist dort in sich stimmig; die übrigen Zeilen sind damit nicht geprüft.
5. **Vorgeschlagene Menge:** 22 Zellen mit eigener Liste und exaktem Weg (`t = 5`: 14, `t = 6`: 8). Zurückgestellt: die 8 Zellen mit eigener Liste über dem Teillauf-Budget (`(6,25,22)`, `(6,25,23)`, `(6,27,20..25)`), weil SCREENED nicht als Bestwert zählt. Bei den Zellen mit `v < q` vor dem Erzeugen die `(q - v) · e` Duplikatzeilen entfernen ([`P8_KORREKTUR`](../phase8/P8_KORREKTUR.md)), `N` sinkt entsprechend.
6. **Pilot:** die fünf Zellen unter 100 MiB, `(5,18,15)`, `(5,18,16)`, `(5,19,17)`, `(6,13,10)`, `(6,13,11)` (Abstände 4,2 bis 9,1 %), um den Weg `external.csv` einmal im Kleinen zu durchlaufen.

Entscheidung bei Justus: Freigabe, Ausnahme zu `RULES.md` §3, Ablageort.
