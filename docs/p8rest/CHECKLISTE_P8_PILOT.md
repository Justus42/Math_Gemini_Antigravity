# Checkliste 2a–2e für den P8-Pilot (`docs/p8rest/CHECKLISTE_P8_PILOT.md`)

Stand 01.12.2026 (Vorbereitung). Eine Zelle, `CA(1359872; 5, 18, 16)`, Weg `external.csv`, Ablage GitHub-Release `p8-pilot-2026-12` (Ausnahme `RULES.md` §3 „Große Arrays“). Ordner `submission_prep/jeserigk-qplus2-t5-2026-12/` (`external.csv`, `HOW.md`, Entwurf `PR_BODY.md`); Fork-Branch `Justus42/ca-tools:claude/p8-pilot`. Detail: [`P8_PILOT.md`](P8_PILOT.md).

| Punkt | Stand heute | am Tag der Meldung |
|---|---|---|
| 2a Tabelle | `ca-tools @ 5b03351` (15:10 MEZ), `(5, 18, 16)` 4,22 % unter dem kleinsten Wert `1419855`; kein Minimum der 38 Zellen geändert | neu holen, `p8rest_vorpruefung.py` neu, Commit in `PR_BODY.md` und `HOW.md` eintragen |
| 2b PRs und Issues | nicht gelaufen (heute nur Merge-Titel seit `cdd9d91` gelesen: #136, #138–#142) | offene PRs und Issues lesen |
| 2c Literatur | Lesestand wie [`P8_REST_VORPRUEFUNG`](P8_REST_VORPRUEFUNG.md) (Özbudak–Potapov-Manuskript ungelesen) | Prüfvermerk für diese Zelle schreiben |
| 2d drittes Programm | **erledigt 01.12.:** `zaehler.c` POS `rc=0`, NEG `rc=1` | — |
| 2e Neu-Erzeugen | **heute:** Liste und Array neu erzeugt, SHA-256 gleich; `ca_verify` POS/NEG, `verify_independent` POS in 2 Teilen, NEG auf einem Viertel ([`P8_PILOT`](P8_PILOT.md) §2) | wiederholen (Pflicht am Tag) |
| §3 Große Arrays | Liste `R` mit `phase7_lift.py --check-m` 0 Lücken; volles Array mit `ca_verify`, `verify_independent` und `zaehler.c` (strenger als §3 Nr. 3, `ca_count` nicht gelaufen) | Vermerk: exakt in Teilläufen bei ca-tools (Schätzung `1 × 1,5 h`, 4 Threads) |
| Ablage | **offen:** Release nicht angelegt (Sitzung darf keine Releases anlegen, HTTP 403); Upload durch Justus | — |
| Schritt 4 Weiterleitung | **offen:** `scripts/p8pilot/check_release.sh` nach dem Upload; Ersatzprobe am fremden Release bestanden | — |
| Regel 3 Dominanz | keine eigene Datei mit `N <= 1359872` bei `k >= 18`, `v >= 16`, `t = 5` (Zellliste) | neu prüfen |
| Regel 5 KI | `AI tools used: yes` in `HOW.md` | — |
| Regel 7 | eigene Bauart „Lift `q + 2`“ wie Pakete 1–3 (Prüfberichte dort liegen vor, gemergt); Paket A ist eine andere Bauart (`q + 3`) | — |
| PR #139 | `new` wartet auf das Label `method-confirmed`; `method_review.py` lokal ohne Hinweis | — |
