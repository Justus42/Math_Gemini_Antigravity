# Projektstatus (`STATUS.md`)

Stand 2026-11-30, `main @ 39789da`. Höchstens 4.000 Zeichen: wer etwas einträgt, streicht Erledigtes. Regeln: [`RULES.md`](RULES.md), Ablauf: [`AGENTS.md`](AGENTS.md).

## Offene PRs

- **Außen:** keine eigenen offen. Bei `chrispbsmolen/ca-tools` gemergt: [`#101`](https://github.com/chrispbsmolen/ca-tools/pull/101) Paket 1 (29.11., `1ca212f`); am 30.11. gegen 01:12 MEZ (Angabe Justus, Merge-Commits gelesen) [`#111`](https://github.com/chrispbsmolen/ca-tools/pull/111) Paket 2 (`09dbc40`), [`#113`](https://github.com/chrispbsmolen/ca-tools/pull/113) Paket 3 (`b4bfc95`). ca-tools HEAD am 30.11.: `7f522b4`.
- **Innen:** PR zu Branch `claude/phase9b-how-zeile18` (Phase 9B: `HOW.md` Zeilen 3, 18, §10.3–10.4).

## Ziele

1. Phase 9B, CPHF `t = 6` (`q = 11, k = 20`; `q = 17, k = 27`): frei, Einreichung mit Freigabe von Justus. Am Einreichungstag verkürzter Ablauf a, b, d, e, f ([§5 Punkt 5](docs/phase9/CPHF_T6_EINREICHUNG.md); `consistency.py` entfällt, Entscheidung Justus 30.11.). **Gesperrt:** Regel 2c unvollständig (Bai paper B Thm. 9.1/Tab. 4, Bai2026d Thm. 5.2 nicht im Original gelesen; Zenodo-Abruf ohne Freigabe), [§10.4](docs/phase9/CPHF_T6_EINREICHUNG.md). Prüfung an ca-tools `7f522b4`: d PASS; Tabelle 5300031 / 72412673 > N.
2. `M_3(R_3)`, `k = q + 3`: 13 Zellen `<= 50 MiB` dual-verifiziert, nicht eingereicht; offene Lemmata `P1`–`P11`.
3. Theorie `M(R)`: beide Satzpaare im Register ([§0](docs/THEOREMS.md)): Quadrate Überschuss in `[1, 7/4] · q^(3/2)`, Primzahlen `|R|` in `[91/68, 7/5] · p^2`; Primzahl-Bauart unabhängig nachgebaut (PR #77). Fenster `[1, 7/4]`: sauberer Stopp ([Bericht](docs/phase8/BAER_WINDOW_ANALYSE.md)).
4. `q = 4`, `v = 4` in `M(R)`: `min |R| = 22` (nur Modell; Lift `352`, Tabelle `(4, 6, 4) = 340`); Belegart im [Register](docs/THEOREMS.md).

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

- Sitjar-Zeile für Paket 1 beim Maintainer nachtragen (fehlt in der gemergten `HOW.md`)?
- Regel „neue Aussage und Registerzeile im selben PR“ in `RULES.md` aufnehmen?
- Untere Schranke für `CAN(4, 6, 4)` als Ziel im Mehrfachprojekt?

## Verweise

Sätze: [`docs/THEOREMS.md`](docs/THEOREMS.md). Literatur: [`docs/LITERATURE.md`](docs/LITERATURE.md). Listen: [`data/INDEX.csv`](data/INDEX.csv). Läufe: [`docs/RUN_LOG.md`](docs/RUN_LOG.md). Archiv bis 29.11.2026: [`docs/history/`](docs/history/README.md).
