# P8-PILOT: `CA(1359872; 5, 18, 16)` über `external.csv` vorbereitet (`docs/p8rest/P8_PILOT.md`)

- **Datum/Phase:** 01.12.2026, Phase-8-Rest, Pilot (Entscheidung Justus 30.11.). Lauf-ID `P8-PILOT`. Claude (Opus), Branch `claude/p8-pilot` ab `main @ d6aeb4c`, vor dem PR auf `main @ c41c42e` gesetzt (Wunsch Justus). Nichts nach außen gemeldet; kein PR bei ca-tools.
- **Zielzelle:** `CA(1359872; 5, 18, 16)`, Lift `L_5(R)` der Liste `R_q16_v16_trace_m332.txt` (`m = 332`, `N = 332 · 16^3`), 58.195.968 B (55,50 MiB).
- **Modus:** keine Suche. Liste neu erzeugt, Lift, drei Prüfprogramme mit Negativkontrolle, Ablage vorbereitet.
- **Hardware:** Intel Xeon @ 2,10 GHz, 2 vCPU, 7 GB RAM. Seed: keiner (deterministisch).
- **Programme:** [`scripts/p8pilot/run_verify.sh`](../../scripts/p8pilot/run_verify.sh) (Prüfläufe), [`scripts/p8pilot/check_release.sh`](../../scripts/p8pilot/check_release.sh) (Schritt 4). Logs der Läufe: Tabelle unten (Rohdateien nur in der Sitzung).

## 1. Tagescheck 2a

- `chrispbsmolen/ca-tools` neu geholt (Anfang): `fa8aacc1112907b3e7ce9e8cda45083aa896a159` (2026-12-01T07:14:19−06:00, Merge PR #139 „New method review“). Neu seit `cdd9d91`: nur die fünf Commits von PR #139.
- `python3 scripts/pruefer/p8rest_vorpruefung.py PFAD/ca-tools` → [`zellen_fa8aacc.csv`](zellen_fa8aacc.csv): **byte-gleich** zu [`zellen_cdd9d91.csv`](zellen_cdd9d91.csv). `(5, 18, 16)`: kleinster Vergleichswert `1419855` (a, `ca_frame`; ebenso e, Bush `GF(17)` fusioniert), Bai2026c Kor. 3.8 `1572864`. Abstand `59983` Zeilen = **4,22 %**. Kein Stopp.
- **Vor dem PR erneut (≈ 15:10 MEZ): Tagescommit `5b033514c40862e9c13f50920c1d2e1327c23df5`** (2026-12-01T07:58:30−06:00), dazu gemergt #140 (Hashimoto), #136 (Gutschriften), #142 (unser Paket A), #141 (Bai CPHF), #138 (van Horn). → [`zellen_5b03351.csv`](zellen_5b03351.csv): 46 eingereichte Zeilen ohne Tabelleneintrag (b), vor allem `bai-xundi-2026-12-cphf`; **bei keiner der 38 Zellen ändert sich der kleinste Vergleichswert oder `unter_allen`.** `(5, 18, 16)`: b) `19140607` (aus `(5, 36, 25)` fusioniert), Minimum weiter `1419855`, 4,22 %. `external.csv`, `HOW.md`, `PR_BODY.md` nennen `5b03351`.

## 2. Neu-Erzeugen und Prüfen

- Liste: `python3 scripts/phase8_q16_trace_hybrid.py --out-dir /tmp/hyb` → `R_q16_v16_trace_m332.txt` SHA-256 `65317ce5…4e28`, gleich `data/phase8_q16_hybrid/SHA256SUMS`.
- Array: `python3 phase7_lift.py --q 16 --reps R_q16_v16_trace_m332.txt --check-m --t 5 --out CA_1359872_5_18_16.txt` (9,0 s; `M(R)`: 332 Zeilen, 0 Lücken) → SHA-256 **`78a54efeca901232b8147c79d7ac0cac65e2ff7d1ed7d003e31d23443fd03837`**, gleich [`P8_KORREKTUR`](../phase8/P8_KORREKTUR.md) Teil B. Datei ist bereits kanonisch (Symbole ab 0, ein Leerzeichen, LF).
- Gates: `sha256sum -c verifiers/SHA256SUMS` 3/3 OK, `git diff main -- verifiers/` leer; `test_verifiers.py` nicht gelaufen (braucht das Binary unter `verifiers/`). `ca_verify.c` SHA-256 `689441c9…54d1`, `zaehler.c` `2e8b1cd7…4750`, beide nach `/tmp` kompiliert (`gcc -O3 -march=native`).
- NEG = letzte Zeile gestrichen (`N - 1 = 1359871`), jeweils mit erwartetem `N - 1` aufgerufen, damit die Lücke und nicht die Zeilenzahl den Fehler gibt.

| Programm | Aufruf | POS | NEG |
|---|---|---|---|
| `ca_verify` (2 Threads) | `ca_verify FILE 5 16 2` | Exit `0`, 572,4 s, „all 8568 column sets fully cover all 1048576 tuples“ | Exit `1`, 544,5 s, fehlende Tupel gemeldet |
| `verify_independent.py`, ungeteilt | `… FILE 5 16 --expected-n N --expected-k 18` | **nicht fertig**: nach 2 h Wandzeit (Hintergrund-Zeitlimit der Sitzung) abgebrochen, rund 105 CPU-min | ebenso, rund 95 CPU-min |
| `verify_independent.py` in Teilen ([`vi_shard.py`](../../scripts/p8pilot/vi_shard.py)) | `vi_shard.py FILE 5 16 N 18 s S` | `S = 2`: Teil 0 Exit `0` (4284 Mengen, 6604 s), Teil 1 Exit `0` (4284 Mengen, 6581 s); zusammen 8568 = `C(18, 5)`, 0 fehlende Tupel | `S = 4`, nur Teil 0: Exit `1`, 1885 von 2142 Mengen mit Lücke (4155 s) |
| `zaehler.c` | `zaehler FILE 5 16 N 18` | Exit `0`, 95,9 s, 0 fehlende Tupel | Exit `1`, 94,9 s, 7644 Spaltenmengen mit Lücke |

**Abweichung `verify_independent`:** Die Schätzung „≈ 38 min“ aus `P8_KORREKTUR` war zu niedrig; der Verifier braucht hier rund 1,2 s je Spaltenmenge, also gut 2,5 h CPU für alle 8568. Der ungeteilte Lauf wurde deshalb nach 2 h abgebrochen. Danach lief derselbe Verifier in Teilen: `vi_shard.py` importiert `verifiers/verify_independent.py` unverändert, prüft das Format mit dessen `parse_and_validate_array` und lässt dessen `verify_coverage` nur über die Spaltenmengen mit Index `i ≡ s (mod S)` laufen (ersetzt im Modul nur `itertools.combinations` und `math.comb`). Die Teile zerlegen alle Mengen; jeder Teil gibt Anzahl und SHA-256 seiner Indexliste aus (`S = 2`: `e26b78e4…ea03` und `7798a09f…9feb`). **Brückentest** an `results/phase8_korr/CA_17120_3_27_20.txt` (`S = 3`): POS 3 × Exit 0 wie der ungeteilte Verifier; NEG (letzte Zeile gestrichen) 301 + 308 + 302 = 911 fehlende Tupel, gleich dem ungeteilten Lauf (911/2925). Die NEG-Probe am großen Array lief nur als ein Viertel (Teil 0 von 4), weil die volle NEG weitere 2,5 h CPU gebraucht hätte.

## 3. Ablage als GitHub-Release

- Zip: `zip -X -9`, Mitglied `CA_1359872_5_18_16.txt` (Zeitstempel 2026-12-01 00:00 UTC), 14.603.695 B, SHA-256 `01ad0e25c4e4dab57624f0ffa1e4454b26f0a5a57f5ba56c16828893ef18a235`.
- `POST /repos/Justus42/covering-arrays-theory/releases` → **HTTP 403** „Creating, editing, or deleting releases is not permitted for this session type.“ Lesen per REST geht (Admin-Rechte), Anlegen nicht. Zip an Justus übergeben; Upload macht Justus (Tag `p8-pilot-2026-12` auf `d6aeb4c`, Dateiname unverändert).
- **Nachtrag 01.12., 18:43 MEZ:** Justus hat den Release angelegt: https://github.com/Justus42/covering-arrays-theory/releases/tag/p8-pilot-2026-12 (Tag auf `d6aeb4c`, kein Entwurf), ein Anhang `CA_1359872_5_18_16.zip`, 14.603.695 B (gleich der übergebenen Zip).

## 4. Wieder-Herunterladen

- `scripts/p8pilot/check_release.sh PFAD/ca-tools` mit ca-tools `@ 5b03351`, ohne Token: `external_array.download(LOCATION)` und `canonicalize_stream(…, v = 16)`, dieselben Funktionen, die der Tabellen-Workflow nach dem Merge nutzt. **Ergebnis: N = 1359872, k = 18, SHA-256 `78a54efe…3837` gleich, Exit 0 (28,8 s).** Weiterleitung `github.com` → Asset-Host und Zip-Mitglied damit an unserem Anhang belegt.
- `--fetch LOCATION SHA256 OUT` taugt dafür nicht: es liest `v` aus `table/EXTERNAL.csv` und bricht ohne Eintrag ab („no EXTERNAL.csv entry“), nachdem der Download schon lief. Vor dem Upload gab derselbe Befehl Exit 1 (404).
- **Ersatzprobe am fremden Release** (`cli/cli` `v2.0.0`, `gh_2.0.0_windows_amd64.zip`) mit den Funktionen aus `external_array.py @ fa8aacc`: `github.com/…/releases/download/…` leitet per `302` auf **`release-assets.githubusercontent.com`** weiter (nicht in `ALLOWED_HOSTS`; die Liste prüft nur den Host der `location`, Zeile 146). Bereichsabfrage `bytes=0-0` gibt `206` mit `Content-Range`; `fetch_member_sparse` liest ein Zip-Mitglied (`True`). Belegart: Rechnung am fremden Asset, nicht an unserem.

## 5. Einreichungsordner

- [`submission_prep/jeserigk-qplus2-t5-2026-12/`](submission_prep/jeserigk-qplus2-t5-2026-12/): `external.csv`, `HOW.md`, Entwurf `PR_BODY.md`.
- `builds_on`: `oa-bush1952;fuse-ckrs2010;polychrome-bai2026;pgl-s2026;new https://github.com/Justus42/covering-arrays-theory/blob/d6aeb4c…/docs/PHASE7_T2_REDUCTION.md` (wie Paket 3 bei `q = 16`, `new` auf die Methodenbeschreibung, Aussage A in §3, an festem Commit). Alle vier IDs stehen in `table/references.csv @ fa8aacc`.
- Lokal mit ca-tools `@ fa8aacc` und `@ 5b03351`: `tools/check_submission.py … --credit-offline` ohne Fehler (nur Hinweis „new-link: confirm that this is Justus Jeserigk's own method“); `tools/method_review.py`: „no known method recognised; the maintainer checks the claim“.
- Fork: Branch **`claude/p8-pilot`** in `Justus42/ca-tools` ab `5b03351`, Commit `73c893f61633ddda5615cd7dcd59c42772d24dab`, ändert nur `submissions/jeserigk-qplus2-t5-2026-12/`. Kein PR.

## Zeit

Erzeugung 9 s (+ Liste < 1 s). Prüfläufe: `ca_verify` 1117 s, `zaehler` 191 s, `verify_independent` ungeteilt abgebrochen (≈ 200 CPU-min verworfen), geteilt 6604 + 6581 + 4155 s (3 Prozesse auf 2 vCPU). Wandzeit Prüfungen gesamt ≈ 3 h 55 min (13:21–17:13 UTC). Kein Durchsatz (keine Züge).

## Belegart

- `CA(1359872; 5, 18, 16)`: SHA-256 gleich Protokoll; `ca_verify` POS 0 / NEG 1; `verify_independent` POS 0 in zwei Teilen über alle Mengen (Teilung mit Brückentest belegt), NEG 1 auf einem Viertel; `zaehler.c` POS 0 / NEG 1. Nach `RULES.md` §3 „Große Arrays“ reicht `ca_verify` plus fremder Prüfer (`ca_count`, hier nicht gelaufen); die Prüfung hier ist eine andere Kombination (zwei eigene Prüfer, einer davon in Teilen), `ca_count` folgt bei ca-tools in der Nachprüfung auf `main`.
- Ablage (Release `p8-pilot-2026-12`) und Wieder-Herunterladen ohne Anmeldung: erledigt, kanonischer SHA-256 gleich.

## Nachtrag 01.12.2026, 18:47 MEZ: Checkliste abgeschlossen, Meldung freigegeben

2a an `ca-tools @ 12d1ecc` (Fable: `1419855` unverändert; hier nachgerechnet, [`zellen_12d1ecc.csv`](zellen_12d1ecc.csv), kein Minimum geändert). 2b durch Justus. 2c mit Verweis auf `P8_REST_VORPRUEFUNG` und `LAGE`; offen: Bais zweite Arbeit und Colbourn–Lanus nicht im Volltext. Fork-Branch neu auf `12d1ecc`: `5ef6752be6c8b9fb1fd6368387b4b292466e464a`; `check_submission.py` ohne Fehler. Freigabe Justus für die Meldung. [Checkliste](CHECKLISTE_P8_PILOT.md).

## Nachtrag 01.12.2026, abends: gemeldet als ca-tools #145

Gemeldet von Justus: [`chrispbsmolen/ca-tools#145`](https://github.com/chrispbsmolen/ca-tools/pull/145) (offen; Weg `external.csv`, Release `p8-pilot-2026-12`; wartet auf das Label `method-confirmed`). Angabe aus der Übergabe vom 01.12., 20:00; PR-Seite in dieser Sitzung nicht gelesen. Justus hat dort einen Kommentar zur kleineren Liste `m = 316` hinterlassen (Ersatz `CA(1294336; 5, 18, 16)`, eigener PR); bis zum Prüfbericht keine weitere Meldung dieser Bauart (`RULES.md`, „Meldung nach außen“ Nr. 7).

## Nachtrag 01.12.2026, 21:50 MEZ: `new` gestrichen

In #145 will der Maintainer `new` aus `builds_on` gestrichen haben (gleiche Methode wie `jeserigk-ckrs-coset-2026-11`, dort ohne Neuheitsanspruch); Justus hat zugestimmt und den Ersatz `m = 316` angekündigt. Beide Fassungen liegen bereit, jeweils ohne `new` und lokal mit `check_submission.py` „No flags“: nur `builds_on` geändert ([`submission_prep/jeserigk-qplus2-t5-2026-12/`](submission_prep/jeserigk-qplus2-t5-2026-12/)) oder Ersatz ([`submission_prep/ersatz_lin316/…`](submission_prep/ersatz_lin316/jeserigk-qplus2-t5-2026-12/), [`P8_ERSATZ_LIN316`](P8_ERSATZ_LIN316.md)). Fork-Branch `claude/p8-pilot` unverändert, bis der Maintainer sagt, welche er will.

## Nachtrag 01.12.2026, 22:45 MEZ: Ersatz in #145

Maintainer: auf die kürzere Fassung warten, zusammen mit der `builds_on`-Änderung pushen. Erledigt: Fork-Branch `claude/p8-pilot` @ `f7cba32` (Ersatz `CA(1294336; 5, 18, 16)`, ohne `new`), Release `p8-pilot-lin316-2026-12` (Justus). Einzelheiten: [`P8_ERSATZ_LIN316`](P8_ERSATZ_LIN316.md) §5. Der Release `p8-pilot-2026-12` (`m = 332`) bleibt stehen.
