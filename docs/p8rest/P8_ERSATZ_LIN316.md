# P8-ERSATZ-LIN316: `CA(1294336; 5, 18, 16)` aus der linearen Liste (`docs/p8rest/P8_ERSATZ_LIN316.md`)

- **Datum/Phase:** 01.12.2026, Phase-8-Rest, Ersatz für den Pilot (ca-tools #145, `m = 332`); **seit 22:45 MEZ in #145 (§5).** Lauf-ID `P8-ERSATZ-LIN316`. Claude (Opus), Branch `claude/p8-ersatz-lin316` auf `claude/lin2d-register` (#105, darin #103). Nichts nach außen; **nicht einreichen vor Antwort des Maintainers auf Justus' Kommentar in #145**.
- **Zielzelle:** `CA(1294336; 5, 18, 16)`, Lift `L_5(R)` der Liste [`R_q16_lin_m316.txt`](../../data/phase8_linear2d/R_q16_lin_m316.txt) (`N = 316 · 16^3`), 55.345.152 B (**52,78 MiB**). Tabelle `1419855` (Bush `GF(17)`, `ca-tools @ 460daa0`), Abstand 8,84 %; Pilot war 4,22 %. Vorprüfung: [`LIN2D_VORPRUEFUNG`](LIN2D_VORPRUEFUNG.md).
- **Modus:** keine Suche. Liste neu erzeugt, Lift, drei Prüfprogramme mit Negativkontrolle, Zip und Einreichungstexte vorbereitet.
- **Hardware:** Intel Xeon @ 2,10 GHz, 2 vCPU, 7 GB RAM, Python 3.13.18. Seed: keiner.
- **Programme:** [`scripts/p8pilot/run_verify_lin316.sh`](../../scripts/p8pilot/run_verify_lin316.sh); `ca_verify.c` SHA-256 `689441c9…`, `zaehler.c` `2e8b1cd7…`, `vi_shard.py` `c2692212…` (unverändert aus dem Pilot). Gates: `sha256sum -c verifiers/SHA256SUMS` 3/3, `git diff main -- verifiers/` leer.

## 1. Erzeugen

- Liste: `python3 scripts/pruefer/lineare_listen_2d.py OUT` → `R_q16_lin_m316.txt` SHA-256 `e4dee352…1165`, gleich `data/phase8_linear2d/SHA256SUMS` (ebenso `q = 4, 9, 25`).
- Array: `python3 phase7_lift.py --q 16 --reps R_q16_lin_m316.txt --check-m --t 5 --out CA_1294336_5_18_16.txt` (7,7 s; `M(R)`: 316 Zeilen, 0 Lücken) → SHA-256 **`fdccb49f04a7d3a615720bdc004e28d35245b918aec3e6c54222fb886ada3118`**, kanonisch, `1294336` Zeilen, **0 doppelte Zeilen** (`sort | uniq -d`).

## 2. Prüfen

NEG = letzte Zeile gestrichen, Aufruf mit `N - 1`.

| Programm | POS | NEG |
|---|---|---|
| `ca_verify` (2 Threads) | Exit `0`, 698 s, „all 8568 column sets fully cover all 1048576 tuples“ | Exit `1`, 686 s |
| `verify_independent.py` in 6 Teilen (`vi_shard.py … s 6`) | **alle 6 Teile Exit `0`**, je 1428 Mengen, 0 fehlend (2816, 2837, 1842, 1844, 1548, 1546 s; Teile 0–3 neben anderen Läufen) | Teil 0 von 8: Exit `1`, 974 von 1071 Mengen mit Lücke (1325 s) |
| `zaehler.c` | Exit `0`, 54 s, 0 fehlende Tupel | Exit `1`, 58 s, 7616 Spaltenmengen mit Lücke |

Die sechs Teile zerlegen `C(18, 5) = 8568` Mengen (`i ≡ s mod 6`, je 1428); jeder Teil gibt SHA-256 seiner Indexliste aus (Logs in der Sitzung). Nach `RULES.md` §3 „Große Arrays“ reicht `ca_verify` plus fremder Prüfer (`ca_count`); wie beim Pilot ist es hier eine andere Kombination, `ca_count` folgt bei ca-tools.

## 3. Ablage (Justus)

- Zip: `zip -X -9`, Mitglied `CA_1294336_5_18_16.txt` (Zeitstempel 2026-12-01 00:00 UTC), **13.877.339 B**, SHA-256 `8d13b238815ea4338a9439a2b9f948342b3e03cb5d7f4c98219727253c214e06`; Mitglied entpackt SHA gleich. Liegt in der Sitzung bei.
- Vorschlag: Release **`p8-pilot-lin316-2026-12`**, ein Anhang `CA_1294336_5_18_16.zip`, Dateiname unverändert. Danach `scripts/p8pilot/check_release.sh` analog (Wieder-Herunterladen ohne Anmeldung).

## 4. Einreichungstexte

[`submission_prep/ersatz_lin316/jeserigk-qplus2-t5-2026-12/`](submission_prep/ersatz_lin316/jeserigk-qplus2-t5-2026-12/): `external.csv`, `HOW.md` als Ersatz des Ordners in #145 (gleicher Slug), alle Links fest auf `452be3c` (#103). `builds_on` **ohne `new`** (Nachtrag 01.12. abends, Wunsch Maintainer in #145): `oa-bush1952;fuse-ckrs2010;polychrome-bai2026;pgl-s2026`; `HOW.md` behält den Satz zur hinreichenden Bedingung mit Link und sagt „no novelty is claimed“. Lokal mit `ca-tools @ 460daa0`: `check_submission.py --credit-offline` ohne Fehler, „No flags“, `method_review.py`: „no known method recognised“. Kein Fork-Branch, kein PR.

**Vor der Meldung offen:** Antwort in #145; Checkliste 2a–2e am Tag (2b offene ca-tools-PRs hier nicht gelesen, 2c Literatur zu `F_s`-linearen Listen); Release und Wieder-Herunterladen.

## Zeit

Erzeugen < 10 s. Prüfungen 19:01–20:45 UTC (1 h 44 min Wandzeit, ≈ 14.900 s CPU) auf 2 vCPU, bis zu 4 Prozesse gleichzeitig. Kein Durchsatz (keine Züge).

## Belegart

`ca_verify` POS 0 / NEG 1; `zaehler.c` POS 0 / NEG 1; `verify_independent` POS 0 in 6 Teilen über alle 8568 Mengen, NEG 1 auf einem Achtel. SHA-256 reproduziert.

## 5. Meldung (Nachtrag 01.12.2026, 22:45 MEZ)

- Maintainer in #145: auf die kürzere Fassung warten, zusammen mit der `builds_on`-Änderung pushen. Justus hatte den Ersatz angekündigt.
- 2a erneut: `ca-tools @ 26d8de811e29504801aa681c966da59b19d35be5` (Merge #147): `(5, 18, 16)` weiter `1419855`, Abstand 8,84 %, unter jedem gelesenen Wert. Commit in `HOW.md` und `external.csv` eingetragen.
- Release `p8-pilot-lin316-2026-12` (Justus, Ziel `main`, kein Entwurf), ein Anhang `CA_1294336_5_18_16.zip`, 13.877.339 B. [`check_release_lin316.sh`](../../scripts/p8pilot/check_release_lin316.sh) ohne Token mit `external_array.download` und `canonicalize_stream` von `ca-tools @ 26d8de8`: **N = 1294336, k = 18, SHA-256 `fdccb49f…3118` gleich, Exit 0 (27,4 s).**
- `check_submission.py --credit-offline` am Ordner: „No flags“.
- Fork-Branch `Justus42/ca-tools:claude/p8-pilot`: **`f7cba32`** (ersetzt `external.csv` und `HOW.md` im Ordner `jeserigk-qplus2-t5-2026-12`, ohne `new`), normaler Push auf `5ef6752`. #145 zeigt damit den Ersatz. Bis zum Prüfbericht keine weitere Meldung dieser Bauart.

## 6. Merge (Nachtrag 02.12.2026)

ca-tools #145 gemergt (`e90bdbe`, 01.12. 18:49 −06:00); Ordner gleich Fork `f7cba32`. PR-Beschreibung von Justus auf den Ersatz umgeschrieben (Text: [`PR_BODY.md`](submission_prep/ersatz_lin316/jeserigk-qplus2-t5-2026-12/PR_BODY.md)). Stand `ca-tools @ d7b41dc`: noch kein Tabelleneintrag; nach `submissions/README.md` prüft `certificate-check.yml` das Array nach dem Merge in Teilen, dann trägt der Tabellenlauf es als VERIFIED ein.
