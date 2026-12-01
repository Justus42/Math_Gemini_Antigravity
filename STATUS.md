# Projektstatus (`STATUS.md`)

Stand 2026-11-30. Höchstens 4.000 Zeichen: wer etwas einträgt, streicht Erledigtes. Ansätze mit Status und Grund: [`docs/ANSAETZE.md`](docs/ANSAETZE.md). Regeln: [`RULES.md`](RULES.md), Ablauf: [`AGENTS.md`](AGENTS.md), Dokumente: [`docs/INDEX.md`](docs/INDEX.md).

## Außen

Bei `chrispbsmolen/ca-tools` gemergt: [`#101`](https://github.com/chrispbsmolen/ca-tools/pull/101) Paket 1 (29.11., `1ca212f`); am 30.11. gegen 01:12 MEZ (Angabe Justus, Merge-Commits gelesen) [`#111`](https://github.com/chrispbsmolen/ca-tools/pull/111) Paket 2 (`09dbc40`), [`#113`](https://github.com/chrispbsmolen/ca-tools/pull/113) Paket 3 (`b4bfc95`). Keine eigenen PRs offen. Prüfweg für große Arrays steht: `external.csv` mit exakten Teilläufen (`ca-tools @ 4f06702`, `submissions/README.md` „Size limits“).

## Ziele

1. Phase 8: 30 Zellen gemergt. Rest: 38 Zellen `t = 5, 6` unter jedem gelesenen Wert ([`P8_REST_VORPRUEFUNG`](docs/p8rest/P8_REST_VORPRUEFUNG.md)); davon 8 reine Fusionsableitungen (nicht einzureichen), 8 über dem Teillauf-Budget (zurückgestellt), 22 Kandidaten. **Pilot beschlossen (Justus, 30.11.):** die 5 Zellen unter 100 MiB über `external.csv`, Ablage als GitHub-Release in diesem Repo, Ausnahme für große Arrays in `RULES.md` §3. **Start 1.12., zuerst Lagebestimmung** bei ca-tools seit `4f06702` (Konkurrenz, neue Vorgaben des Maintainers, Erfahrungen mit dem Weg). Die Meldung selbst braucht weiter Freigabe und Checkliste 2a–2e. Duplikat-Korrektur wartet auf Freigabe.
2. Phase 9B (CPHF `t = 6`): **eingestellt** 30.11. wegen Bai2026d Tab. 3 (ANSAETZE: `CPHF-T6`).
3. `M_3(R_3)`, `k = q + 3`: **Paket A eingereicht 01.12.** (13 Arrays inkl. `CA(7056; 4, 11, 8)`, Ordner `jeserigk-qplus3-2026-12`, Fork-Branch `bf71458`, gegen `ca-tools @ cdd9d91`; **ca-tools PR #142**, Prüflauf 13/13 bestanden, Merge offen). Bis zum Prüfbericht keine weitere Meldung dieser Bauart; Paket B später; offene Lemmata `P1`–`P11` (ANSAETZE: `M3`).
4. Theorie `M(R)`: Stand in [`docs/THEOREMS.md`](docs/THEOREMS.md) §0; offene Fragen in [`docs/FELD.md`](docs/FELD.md).

## Gates

- `verifiers/` nur lesen: `sha256sum -c verifiers/SHA256SUMS` 3/3, `python3 verifiers/test_verifiers.py` 23/23, `git diff main -- verifiers/` leer.
- Geschützte Pfade ohne Diff: `verifiers/`, `submission/`, `staging/`, `results/phase7*`, `data/phase8_baer/`, `results/phase8_baer/`.
- Array gültig nur mit beiden Verifiern, SHA-256 und Log (`RULES.md` §3); Merge nach `main` erst danach und mit Freigabe (§4).
- Meldung nach außen nur mit Freigabe von Justus je Paket und Checkliste 2a–2e am Tag der Meldung; danach bis zum Prüfbericht keine weitere Meldung zur selben Bauart (`RULES.md`, „Meldung nach außen“).

## Abbruchkriterien

- Positivkontrolle (Gate 0) nicht bestanden: kein Suchlauf.
- Vorhersage nicht kleiner als der Vergleichswert (Tabelle und Library): kein Auftrag (`RULES.md` §4, Vorab-Prüfregel).
- Zeitlimit erreicht: „nicht gelaufen“, kein Befund.
- Kollision oder Unklarheit beim Tages-Check: nicht einreichen, melden.

## Offene Entscheidungen für Justus

- Sitjar-Zeile für Paket 1 beim Maintainer nachtragen (fehlt in der gemergten `HOW.md`)?
- Untere Schranke für `CAN(4, 6, 4)` als Ziel im Mehrfachprojekt?

## Verweise

Sätze: [`docs/THEOREMS.md`](docs/THEOREMS.md). Literatur: [`docs/LITERATURE.md`](docs/LITERATURE.md). Listen: [`data/INDEX.csv`](data/INDEX.csv). Läufe: [`docs/RUN_LOG.md`](docs/RUN_LOG.md). Archiv bis 29.11.2026: [`docs/history/`](docs/history/README.md).
