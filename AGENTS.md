# Agent & Orchestrator Protocol (`AGENTS.md`)

Verbindliche Arbeitsregeln für alle Agenten und Suchläufe in diesem Repository.

## 1. Pflicht vor jeder Aktion
1. Lies zuerst [`STATUS.md`](STATUS.md) (Ziele, Gates, Abbruchkriterien, offene Entscheidungen), [`docs/ANSAETZE.md`](docs/ANSAETZE.md) (was läuft, was offen, was warum beendet ist) und [`RULES.md`](RULES.md) (Governance, Dual-Verifikation, Branch-Workflow). Bei Theorie- und Ideenarbeit zusätzlich [`docs/FELD.md`](docs/FELD.md) lesen. Übersicht der Dokumente: [`docs/INDEX.md`](docs/INDEX.md). [`docs/history/`](docs/history/README.md) (Stand bis 29.11.2026) nur bei Bedarf lesen.
2. `verifiers/` ist **strikt READ-ONLY**. Führe vor jeder Ergebnisabnahme `sha256sum -c verifiers/SHA256SUMS` und `git diff main -- verifiers/` (muss leer sein) aus.
3. Keine direkten Such-Commits auf `main`; arbeite auf einem dedizierten Feature-Branch. Keine externen Crates in `solvers/ca3_search` (`std`-only).

## 2. Pflicht nach jedem Suchlauf
Trage jeden abgeschlossenen Lauf **verbindlich** in [`docs/RUN_LOG.md`](docs/RUN_LOG.md) ein und aktualisiere [`STATUS.md`](STATUS.md) vor dem Commit (Ergebnisse niemals nur in `/tmp` belassen):
- **Kurzzeile** im Laufprotokoll, höchstens 300 Zeichen: `Datum | Lauf-ID | Ziel | Ergebnis | Belegart | Detaildokument`.
- **Detaildokument** (im Repo, verlinkt) mit allen Pflichtfeldern: Datum/Phase, Lauf-ID, Zielzelle `CA(N; t, k, v)`, Modus/Algorithmus, zentrale Parameter & Seed, Hardware (CPU/Threads), Zeitbudget/Laufzeit, Durchsatz (`moves/sec`), Bestwert (`unc` / Orbits), und **Belegart** (z. B. Dual-verifizierter Treffer, Positivkontrolle, oder Heuristische Suche erfolglos + konkrete Ursache).
- `STATUS.md` höchstens **4.000 Zeichen**, nur aktueller Stand: wer etwas einträgt, streicht Erledigtes.
- Verifizierte Kandidaten (`unc == 0`) erst nach bestandener Dual-Verifikation (`./verifiers/ca_verify` + `verify_independent.py`) samt SHA-256 und Log in `results/` ablegen.

## 3. Schlussbericht (`HANDOVER`-Block)
Form und Pflichtfelder: [`RULES.md`](RULES.md) §5.
