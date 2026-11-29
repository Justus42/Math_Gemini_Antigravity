# Projektstatus (`STATUS.md`)

Stand 2026-11-29, `main @ 5ea6a20`. Höchstens 4.000 Zeichen: wer etwas einträgt, streicht Erledigtes. Regeln: [`RULES.md`](RULES.md), Ablauf: [`AGENTS.md`](AGENTS.md).

## Offene PRs

- **Außen:** [`ca-tools#101`](https://github.com/chrispbsmolen/ca-tools/pull/101), Paket 1 (3 Arrays), eingereicht 29.11., Kopf `e35c35a`, Basis `2be5ad6`; Prüfung beim Ziel `3/3 PASS`, Maintainer ohne Reaktion (15:20 MEZ; [Detail](docs/phase8/EINREICHUNG_PKG1.md)).
- **Innen:** keiner.
- **Innen, ohne PR:** Branch `exp/baer-window-1-74` (Fenster `[1, 7/4]`, sauberer Stopp).

## Ziele

1. Paket 1 bis zum Merge bei ca-tools begleiten; Pakete 2 (5 Zellen) und 3 (22 Zellen) in `docs/phase8/submission_prep/` gesperrt.
2. Phase 9B, CPHF `t = 6` (`q = 11, k = 20`; `q = 17, k = 27`): auf `main` (PR #69 gemergt). Einreichung erst nach der ersten Reaktion des Maintainers auf #101 und mit Freigabe ([§5](docs/phase9/CPHF_T6_EINREICHUNG.md)).
3. `M_3(R_3)`, `k = q + 3`: 13 Zellen `<= 50 MiB` dual-verifiziert, nicht eingereicht; offene Lemmata `P1`–`P11`.
4. Theorie `M(R)`: Satz B2 (obere Schranke, Baer-v2) auf `main`; Fenster `[1, 7/4]`: sauberer Stopp, kein Satz.
5. `q = 4` exakt in `M(R)`: keine Liste mit `|R| <= 21`, Modell-Minimum `22` (**behauptet**; 32 Fälle, je DRAT von `drat-trim` bestätigt, Fallunterscheidung als Argument, nur vom Erzeuger gelesen; PR offen, Branch `claude/phase8-q4-minimum`, [Notiz](docs/phase8/q4_min22/NOTIZ.md)). `CA(336; 4, 6, 4)` aus dem Modell entfällt. Offen: Gegenlesen von Abschnitt 4 der Notiz durch einen unbeteiligten Chat.

## Gates

- `verifiers/` nur lesen: `sha256sum -c verifiers/SHA256SUMS` 3/3, `python3 verifiers/test_verifiers.py` 23/23, `git diff main -- verifiers/` leer.
- Geschützte Pfade ohne Diff: `verifiers/`, `submission/`, `staging/`, `results/phase7*`, `data/phase8_baer/`, `results/phase8_baer/`.
- Array gültig nur mit beiden Verifiern, SHA-256 und Log (`RULES.md` §3); Merge nach `main` erst danach und mit Freigabe (§4).
- Meldung nach außen nur mit Freigabe von Justus je Paket und Checkliste 2a–2e am Tag der Meldung; danach bis zum Prüfbericht keine weitere Meldung zur selben Bauart (`RULES.md`, „Meldung nach außen“).

## Abbruchkriterien

- Positivkontrolle (Gate 0) nicht bestanden: kein Suchlauf.
- Vorhersage nicht kleiner als die Tabelle: kein Auftrag (`RULES.md` §4, Vorab-Prüfregel).
- Zeitlimit erreicht: „nicht gelaufen“, kein Befund.
- Kollision oder Unklarheit beim Tages-Check: nicht einreichen, melden.

## Offene Entscheidungen für Justus

- Pakete 2 und 3: wann einreichen (Empfehlung: nach Reaktion des Maintainers auf #101)?
- `exp/baer-window-1-74` als PR öffnen? Vorher die Änderungen an `STATUS.md` und `docs/RUN_LOG.md` verwerfen, die Kurzzeile steht schon im Laufprotokoll.
- Issue `ca-tools#86` vor der nächsten Meldung lesen (am 29.11. nicht abrufbar).

## Verweise

Sätze: [`docs/THEOREMS.md`](docs/THEOREMS.md). Literatur: [`docs/LITERATURE.md`](docs/LITERATURE.md). Listen: [`data/INDEX.csv`](data/INDEX.csv). Läufe: [`docs/RUN_LOG.md`](docs/RUN_LOG.md). Archiv bis 29.11.2026: [`docs/history/`](docs/history/README.md).
