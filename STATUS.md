# Projektstatus (`STATUS.md`)

Stand 2026-11-29, `main @ 6a17720`. Höchstens 4.000 Zeichen: wer etwas einträgt, streicht Erledigtes. Regeln: [`RULES.md`](RULES.md), Ablauf: [`AGENTS.md`](AGENTS.md).

## Offene PRs

- **Außen:** [`ca-tools#101`](https://github.com/chrispbsmolen/ca-tools/pull/101), Paket 1 (3 Arrays), eingereicht 29.11., Kopf `e35c35a`, Basis `2be5ad6`; Prüfung beim Ziel `3/3 PASS`, Maintainer ohne Reaktion (17:20 MEZ; [Detail](docs/phase8/EINREICHUNG_PKG1.md)). Neu beim Ziel: #102–#104 (Özbudak, Potapov; 19 Zellen): keine gleiche Zelle und keine Dominanz gegenüber den 30 Paket-Zellen und Phase 9B.
- **Innen:** keiner.

## Ziele

1. Paket 1 bis zum Merge bei ca-tools begleiten; Pakete 2 (5 Zellen) und 3 (22 Zellen) in `docs/phase8/submission_prep/` gesperrt.
2. Phase 9B, CPHF `t = 6` (`q = 11, k = 20`; `q = 17, k = 27`): auf `main` (PR #69 gemergt). Einreichung erst nach der ersten Reaktion des Maintainers auf #101 und mit Freigabe ([§5](docs/phase9/CPHF_T6_EINREICHUNG.md)).
3. `M_3(R_3)`, `k = q + 3`: 13 Zellen `<= 50 MiB` dual-verifiziert, nicht eingereicht; offene Lemmata `P1`–`P11`.
4. Theorie `M(R)`: Satz B2 (obere Schranke, Baer-v2) auf `main`; Fenster `[1, 7/4]`: sauberer Stopp, kein Satz ([Bericht](docs/phase8/BAER_WINDOW_ANALYSE.md), PR #72).
5. `q = 4`, `v = 4` in `M(R)`: `min |R| = 22`, keine Liste mit `<= 21`. Nur Modell, nicht `CAN(4, 6, 4)` (Lift `352`, Tabelle `340`). Beleg: 32 Fälle (laut Erzeuger DRAT-bestätigt; vom Prüfer ohne Zertifikat nachgerechnet); Fallunterscheidung: Argument, von zweiter Fable-Instanz gelesen ([Notiz](docs/phase8/q4_min22/NOTIZ.md), [Register](docs/THEOREMS.md)).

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
- Manuskript Özbudak–Potapov (Vereinigungen von Nebenklassen, ca-tools #102–#104) vor der nächsten Meldung in die Literaturprüfung nehmen (Regel 2c).
- Issue `ca-tools#86` vor der nächsten Meldung lesen (am 29.11. nicht abrufbar).

## Verweise

Sätze: [`docs/THEOREMS.md`](docs/THEOREMS.md). Literatur: [`docs/LITERATURE.md`](docs/LITERATURE.md). Listen: [`data/INDEX.csv`](data/INDEX.csv). Läufe: [`docs/RUN_LOG.md`](docs/RUN_LOG.md). Archiv bis 29.11.2026: [`docs/history/`](docs/history/README.md).
