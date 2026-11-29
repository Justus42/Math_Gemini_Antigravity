# Projektstatus (`STATUS.md`)

Stand 2026-11-29, `main @ 5821cff`. Höchstens 4.000 Zeichen: wer etwas einträgt, streicht Erledigtes. Regeln: [`RULES.md`](RULES.md), Ablauf: [`AGENTS.md`](AGENTS.md).

## Offene PRs

- **Außen:** [`ca-tools#111`](https://github.com/chrispbsmolen/ca-tools/pull/111), Paket 2 (5 Arrays), eingereicht 29.11.2026 (ca. 19:40 MEZ), Kopf `3d6e3da`, Basis `f5af2d9`; Bot-Prüfung PASS (Angabe Justus), Merge offen ([Detail](docs/phase8/EINREICHUNG_PKG2.md)). Paket 1: [`ca-tools#101`](https://github.com/chrispbsmolen/ca-tools/pull/101) am 29.11. gemergt (`1ca212f`).
- **Innen:** Branch `claude/phase8-pkg3-fork` (Paket 3: `HOW.md` nennt #112, Vermerk Fork-Zweig; [Detail](docs/phase8/EINREICHUNG_PKG3.md)).

## Ziele

1. Paket 3 (22 Zellen) einreichen: Fork-Zweig `Justus42/ca-tools:jeserigk-phase8-pkg3-2026-11 @ 24dcfba` (Basis `f5af2d9`, `check_submission` 22/22 PASS); PR öffnet Justus. Danach Link, Datum, Commit hier und im Laufprotokoll.
2. Phase 9B, CPHF `t = 6` (`q = 11, k = 20`; `q = 17, k = 27`): auf `main`; Bedingung „Reaktion auf #101“ erfüllt. Einreichung mit Freigabe, nach Paket 2 ([§5](docs/phase9/CPHF_T6_EINREICHUNG.md)).
3. `M_3(R_3)`, `k = q + 3`: 13 Zellen `<= 50 MiB` dual-verifiziert, nicht eingereicht; offene Lemmata `P1`–`P11`.
4. Theorie `M(R)`: beide Satzpaare im Register ([§0](docs/THEOREMS.md)): Quadrate Überschuss in `[1, 7/4] · q^(3/2)`, Primzahlen `|R|` in `[91/68, 7/5] · p^2`; Primzahl-Bauart unabhängig nachgebaut (PR #77). Fenster `[1, 7/4]`: sauberer Stopp ([Bericht](docs/phase8/BAER_WINDOW_ANALYSE.md)).
5. `q = 4`, `v = 4` in `M(R)`: `min |R| = 22` (nur Modell; Lift `352`, Tabelle `(4, 6, 4) = 340`); Belegart im [Register](docs/THEOREMS.md).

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

- PR zu Paket 3 öffnen (Justus); ändert sich der ca-tools-HEAD vorher, 2a/2b neu.
- Sitjar-Zeile für Paket 1 beim Maintainer nachtragen (fehlt in der gemergten `HOW.md`)?
- Regel „neue Aussage und Registerzeile im selben PR“ in `RULES.md` aufnehmen?
- Untere Schranke für `CAN(4, 6, 4)` als Ziel im Mehrfachprojekt (Überschlag `264`, von niemandem gelesen)?

## Verweise

Sätze: [`docs/THEOREMS.md`](docs/THEOREMS.md). Literatur: [`docs/LITERATURE.md`](docs/LITERATURE.md). Listen: [`data/INDEX.csv`](data/INDEX.csv). Läufe: [`docs/RUN_LOG.md`](docs/RUN_LOG.md). Archiv bis 29.11.2026: [`docs/history/`](docs/history/README.md).
