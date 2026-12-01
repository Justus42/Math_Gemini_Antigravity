# Checkliste 2a–2e für Paket A (`docs/m3einreichung/CHECKLISTE_PAKET_A.md`)

Stand 01.12.2026, **abgehakt am Einreichungstag** (Fork-Branch `Justus42/ca-tools:jeserigk-qplus3-2026-12`, Commit `bf714585c0b314391158f6863583cba46c23897e`, Basis `cdd9d91`). Paket: 13 Arrays, 77.998.308 B (74,38 MiB), ein Ordner (`submission_prep/pkgA/`: `claims.csv`, `HOW.md`, `SHA256SUMS`, Entwurf `PR_BODY.md`). Die Arrays selbst liegen nicht im Repo; sie werden am Tag der Einreichung mit den Befehlen aus `HOW.md` erzeugt.

| Punkt | Stand heute | am Tag der Einreichung |
|---|---|---|
| 2a Tabelle | ✓ 01.12.: `ca-tools @ cdd9d91` (unverändert), offene PRs #132, #136, #138–#141 neu gelesen, `m3_vorpruefung.py` neu: alle 13 Vergleichswerte unverändert, keiner `<= N` | — |
| 2b PRs und Issues | ✓ 01.12.: PRs maschinell (2a); Issues laut Justus seit einer Woche unverändert | — |
| 2c Literatur | ✓ [`LITERATUR_2C.md`](LITERATUR_2C.md) | — |
| 2d drittes Programm | ✓ 01.12.: `scripts/pruefer/zaehler.c` (SHA-256 `2e8b1cd7…4750`, wie Phase 8) auf allen 13: POS `rc=0`, NEG `rc=1` ([VERIFICATION_LOG](../../results/phase9_m3/VERIFICATION_LOG.md)) | — |
| 2e Neu-Erzeugen | ✓ 01.12.: frisches Verzeichnis, Repo am Commit `6aa2d80` aus `HOW.md`; 12 `M_3` mit `phase9_m3_lift.py`, `7056` aus `gen_t4_q8_nearbush.py` (Start-SHA `cb222f48…` gleich) und `t4_postop` (Seed 5211, 76,8 s); **13/13 SHA-256 gleich** `results/phase9_m3/SHA256SUMS` bzw. `results/t4_nearbush/SHA256SUMS` | — |
| Regel 3 Dominanz | ✓ 01.12. geprüft; `(4, 11, 8)` durch `7056` ersetzt | neu prüfen |
| Regel 6 Form | ein Ordner; zwei Bauarten in einem Ordner sind zulässig (README verlangt je Einreichung ein `HOW.md`, keine Einschränkung auf eine Bauart; Vorbild: unser Paket 1 mit zwei Bauarten, gemergt) | ✓ Ordner `jeserigk-qplus3-2026-12` gebaut: 13 Arrays + `claims.csv` + `HOW.md`, größte Datei 23,16 MiB, zusammen 77.998.308 B (74,39 MiB) |
| Regel 7 | Paket A ist eine Meldung; Paket B und P8-Pilot betreffen andere Bauarten | — |

Entschieden (Justus, 01.12.): `builds_on` der `M_3`-Zeilen mit `polychrome-bai2026` (wie Pakete 1–3), in `HOW.md` der Satz zur Verallgemeinerung von zwei auf drei Zusatzspalten; `7056` ohne `new`. Mit PR #139 bei ca-tools prüft der Maintainer jede `new`-Zeile vor dem Merge.
