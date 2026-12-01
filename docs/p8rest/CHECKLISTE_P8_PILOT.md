# Checkliste 2a–2e für den P8-Pilot (`docs/p8rest/CHECKLISTE_P8_PILOT.md`)

**Abgeschlossen 01.12.2026, Meldung freigegeben (Justus, 18:47 MEZ); gemeldet als [`ca-tools#145`](https://github.com/chrispbsmolen/ca-tools/pull/145).** Eine Zelle, `CA(1359872; 5, 18, 16)`, Weg `external.csv`, Ablage GitHub-Release `p8-pilot-2026-12` (Ausnahme `RULES.md` §3 „Große Arrays“). Ordner `submission_prep/jeserigk-qplus2-t5-2026-12/` (`external.csv`, `HOW.md`, Entwurf `PR_BODY.md`); Fork-Branch `Justus42/ca-tools:claude/p8-pilot`. Detail: [`P8_PILOT.md`](P8_PILOT.md).

| Punkt | Ergebnis (01.12.2026) |
|---|---|
| 2a Tabelle | **erledigt:** `ca-tools @ 12d1ecc4bc0bb6deabc7dfe62bf8945f67c4caaf` (2026-12-01T10:30:36−06:00): `(5, 18, 16)` Tabelle `1419855` unverändert (Angabe Fable; hier nachgerechnet mit `p8rest_vorpruefung.py` → [`zellen_12d1ecc.csv`](zellen_12d1ecc.csv): kein Minimum der 38 Zellen geändert, Abstand 4,22 %). Vorher `fa8aacc`, `5b03351` ebenso. |
| 2b PRs und Issues | **erledigt (Justus):** keine neuen Issues oder PRs zu dieser Zelle. |
| 2c Literatur | **erledigt mit Verweis:** [`P8_REST_VORPRUEFUNG`](P8_REST_VORPRUEFUNG.md) samt Nachtrag Zweitprüfer und [`LAGE_CA_TOOLS_2026-12-01`](LAGE_CA_TOOLS_2026-12-01.md). **Offene Lücke:** Bais zweite Arbeit und Colbourn–Lanus nicht im Volltext gelesen; Özbudak–Potapov-Manuskript nicht zugänglich. |
| 2d drittes Programm | **erledigt:** `zaehler.c` POS `rc=0`, NEG `rc=1`. |
| 2e Neu-Erzeugen | **erledigt am Tag:** Liste und Array neu erzeugt, SHA-256 gleich; `ca_verify` POS/NEG, `verify_independent` POS in 2 Teilen, NEG auf einem Viertel ([`P8_PILOT`](P8_PILOT.md) §2). |
| §3 Große Arrays | Liste `R` mit `phase7_lift.py --check-m` 0 Lücken; volles Array mit drei Prüfern; `ca_count` folgt bei ca-tools (Nachprüfung auf `main`, Schätzung `1 × 1,5 h`, 4 Threads, exakt). |
| Ablage | **erledigt:** Release [`p8-pilot-2026-12`](https://github.com/Justus42/covering-arrays-theory/releases/tag/p8-pilot-2026-12) (Upload Justus), ohne Anmeldung neu geladen, SHA-256 gleich. |
| Regel 3 Dominanz | keine eigene Datei mit `N <= 1359872` bei `k >= 18`, `v >= 16`, `t = 5`. |
| Regel 5 KI | `AI tools used: yes` in `HOW.md`. |
| Regel 7 | Bauart „Lift `q + 2`“ wie Pakete 1–3 (gemergt, Prüfberichte liegen vor); Paket A (#142) ist `q + 3`. Nach der Meldung: Link, Datum, Commit in `STATUS.md`; bis zum Prüfbericht keine weitere Meldung dieser Bauart (betrifft die übrigen Pilotzellen). |
| PR #139 | `new` wartet auf das Label `method-confirmed`; `method_review.py` lokal ohne Hinweis. |
| Form | Fork-Branch `Justus42/ca-tools:claude/p8-pilot` @ `5ef6752` (ab `12d1ecc`), nur `submissions/jeserigk-qplus2-t5-2026-12/` (`external.csv`, `HOW.md`); PR-Text [`PR_BODY.md`](submission_prep/jeserigk-qplus2-t5-2026-12/PR_BODY.md). |
