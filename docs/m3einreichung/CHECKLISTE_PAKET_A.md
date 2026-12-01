# Checkliste 2a–2e für Paket A (`docs/m3einreichung/CHECKLISTE_PAKET_A.md`)

Stand 01.12.2026 (Vorbereitung). Paket: 13 Arrays, 77.998.308 B (74,38 MiB), ein Ordner (`submission_prep/pkgA/`: `claims.csv`, `HOW.md`, `SHA256SUMS`, Entwurf `PR_BODY.md`). Die Arrays selbst liegen nicht im Repo; sie werden am Tag der Einreichung mit den Befehlen aus `HOW.md` erzeugt.

| Punkt | Stand heute | am Tag der Einreichung |
|---|---|---|
| 2a Tabelle | `ca-tools @ cdd9d91`, alle 13 darunter ([`M3_VORPRUEFUNG.md`](M3_VORPRUEFUNG.md)) | neu holen, `m3_vorpruefung.py` neu laufen lassen, Commit in `PR_BODY.md` eintragen |
| 2b PRs und Issues | offene PRs #132, #136, #138–#141 gelesen; **Issues und PR-Kommentare nicht gelesen** (kein API-Zugriff) | neu, mit Zugriff auf Issues |
| 2c Literatur | [`LITERATUR_2C.md`](LITERATUR_2C.md) | unverändert, sofern keine neue Arbeit erscheint |
| 2d drittes Programm | **erledigt 01.12.:** `scripts/pruefer/zaehler.c` (SHA-256 `2e8b1cd7…4750`, wie Phase 8) auf allen 13: POS `rc=0`, NEG `rc=1` ([VERIFICATION_LOG](../../results/phase9_m3/VERIFICATION_LOG.md)) | — |
| 2e Neu-Erzeugen | heute: 12/12 `M_3` neu erzeugt, SHA-256 gleich den Protokollen; `7056` aus `results/` (SHA gleich `results/t4_nearbush/SHA256SUMS`); beide Verifier POS/NEG, Log in [`results/phase9_m3/VERIFICATION_LOG.md`](../../results/phase9_m3/VERIFICATION_LOG.md) | wiederholen (Pflicht am Tag) |
| Regel 3 Dominanz | geprüft; `(4, 11, 8)` durch `7056` ersetzt | neu prüfen |
| Regel 6 Form | ein Ordner; zwei Bauarten in einem Ordner sind zulässig (README verlangt je Einreichung ein `HOW.md`, keine Einschränkung auf eine Bauart; Vorbild: unser Paket 1 mit zwei Bauarten, gemergt) | Ordnername `jeserigk-qplus3-2026-12` (Entscheidung Justus) |
| Regel 7 | Paket A ist eine Meldung; Paket B und P8-Pilot betreffen andere Bauarten | — |

Entschieden (Justus, 01.12.): `builds_on` der `M_3`-Zeilen mit `polychrome-bai2026` (wie Pakete 1–3), in `HOW.md` der Satz zur Verallgemeinerung von zwei auf drei Zusatzspalten; `7056` ohne `new`. Mit PR #139 bei ca-tools prüft der Maintainer jede `new`-Zeile vor dem Merge.
