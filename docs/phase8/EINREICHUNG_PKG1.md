# Einreichung Paket 1 bei `ca-tools` (Pilot, Lauf `P8-PILOT-PKG1`)

- **Datum:** 2026-11-29. **Freigabe:** Justus, 29.11.2026, 11:45 MEZ, ausdrücklich nur für Paket 1.
- **Pull Request:** [`chrispbsmolen/ca-tools#101`](https://github.com/chrispbsmolen/ca-tools/pull/101), geöffnet von Justus über die GitHub-Oberfläche; Kopf `Justus42/ca-tools:jeserigk-phase8-pkg1-2026-11 @ e35c35aa3d42dc73a224841412d758686f2398b4` (`refs/pull/101/head` gleich, per `git ls-remote` geprüft), Basis `chrispbsmolen/ca-tools @ 2be5ad698b2d84eed71d9bd1839c5d32d7153664`. Ein Commit, fünf neue Dateien unter `submissions/jeserigk-phase8-pkg1-2026-11/`, sonst keine Änderung.
- **Inhalt:** `CA(672867; 4, 29, 24)`, `CA(691092; 4, 29, 25)`, `CA(1220608; 5, 18, 14)` (Tabelle am Commit `2be5ad6`: `707271`, `707273`, `1419851`); `claims.csv` und `HOW.md` aus `docs/phase8/submission_prep/pkg1/` (`main @ a02814b`); PR-Text aus `pkg1/PR_BODY.md` (Kontaktzeilen: `pr_contact.py` PASS).

## Tages-Check (Regel 2a/2b, Prüferchat, 29.11.2026 vormittags)

| Punkt | Ergebnis |
| --- | --- |
| 2a Tabelle | `ca-tools` HEAD `2be5ad6` (seit 05:56 UTC unverändert); `30/30` Zellen der Stammliste strikt kleiner (`ca_table.csv.gz` ohne `DISPUTED`/`FAILED_PENDING_RECHECK`, `ca_frame.csv`, `derived.csv`) |
| 2b offene PRs | höchste Nummer `#100`; Köpfe `#98`–`#100` neu gelesen, Claims gegen die 30 Zellen: `0` Kollisionen |
| 2b Issue `#85` | keine Kommentare ab 25.11.; sucht sechs Zellen `t = 5`, `v = 2`: kein Bezug |
| 2b Issue `#86` | **nicht gelesen** (Abruf dreimal per Rate-Limit gesperrt); Justus vor dem Öffnen des PR zur Durchsicht übergeben |
| 2d | `30/30` (siehe [`THIRD_CHECK_PHASE8.md`](THIRD_CHECK_PHASE8.md)) |
| 2e | drei Arrays mit `scripts/phase7_lift.py` aus `main @ a02814b` neu erzeugt; SHA-256 `3/3` gleich `pkg1/SHA256SUMS`; zusammen `150058976` Bytes (`143,11 MiB`) |

## Lokale Prüfung mit dem Werkzeug des Ziels

`tools/check_submission.py` von `ca-tools @ 2be5ad6` auf genau dem eingereichten Ordner, mit den Bedingungen der Prüfung beim Ziel (`--threads 2 --budget-minutes 15 --total-budget-minutes 300`), Maschine des Prüferchats (Linux x86-64, `ca_verify` lokal mit `cc -O3 -pthread` übersetzt):

| Datei | Ergebnis | `ca_verify` | konstante Zeilen | gesamt |
| --- | --- | ---: | ---: | ---: |
| `CA_672867_4_29_24.txt` | PASS, `verified`, `exceeds_table` (vorher `707271`) | `65,85 s` | `19,71 s` | `98,85 s` |
| `CA_691092_4_29_25.txt` | PASS, `verified`, `exceeds_table` (vorher `707273`) | `66,58 s` | `16,11 s` | `95,96 s` |
| `CA_1220608_5_18_14.txt` | PASS, `verified`, `exceeds_table` (vorher `1419851`) | `199,44 s` | `13,59 s` | `228,14 s` |

Gesamt `423,28 s`; Credit-Check ohne Flags; Ähnlichkeit: kein Treffer.

## Prüfung beim Ziel

Laut Justus (29.11.2026, 12:54 MEZ) sind alle Prüfungen am PR grün. Der Prüferchat hat keinen API-Zugriff auf `chrispbsmolen/ca-tools` und hat den Prüfbericht nicht selbst gesehen. Bis zum Prüfbericht und zur Reaktion des Maintainers keine weitere Meldung zur selben Bauart ([`RULES.md`](../../RULES.md), „Meldung nach außen“, Punkt 7); Pakete 2 und 3 bleiben gesperrt.
