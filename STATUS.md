# Projektstatus (`STATUS.md`)

Stand 2026-12-01. Höchstens 4.000 Zeichen: wer etwas einträgt, streicht Erledigtes. Ansätze mit Status und Grund: [`docs/ANSAETZE.md`](docs/ANSAETZE.md). Regeln: [`RULES.md`](RULES.md), Ablauf: [`AGENTS.md`](AGENTS.md), Dokumente: [`docs/INDEX.md`](docs/INDEX.md).

## Außen

Bei `chrispbsmolen/ca-tools` gemergt: [`#101`](https://github.com/chrispbsmolen/ca-tools/pull/101) Paket 1 (29.11., `1ca212f`); am 30.11. gegen 01:12 MEZ (Angabe Justus, Merge-Commits gelesen) [`#111`](https://github.com/chrispbsmolen/ca-tools/pull/111) Paket 2 (`09dbc40`), [`#113`](https://github.com/chrispbsmolen/ca-tools/pull/113) Paket 3 (`b4bfc95`); am 01.12. [`#142`](https://github.com/chrispbsmolen/ca-tools/pull/142) Paket A `k = q + 3` (`b735083`, gelesen; Tabelleneintrag steht aus). Keine eigenen PRs offen. Prüfweg für große Arrays steht: `external.csv` mit exakten Teilläufen (`ca-tools @ 4f06702`, `submissions/README.md` „Size limits“).

## Ziele

1. Phase 8: 30 Zellen gemergt. Rest: 38 Zellen `t = 5, 6` unter jedem gelesenen Wert ([`P8_REST_VORPRUEFUNG`](docs/p8rest/P8_REST_VORPRUEFUNG.md)); 8 reine Fusionsableitungen (nicht einzureichen), 8 über dem Teillauf-Budget (zurückgestellt), 22 Kandidaten. **Pilot mit einer Zelle, `CA(1359872; 5, 18, 16)`, vorbereitet (01.12., [`P8_PILOT`](docs/p8rest/P8_PILOT.md)):** 2a an `ca-tools` neu, drei Prüfer POS/NEG (`verify_independent` geteilt), Ordner `jeserigk-qplus2-t5-2026-12` (`external.csv`) auf Fork-Branch `claude/p8-pilot`. Release [`p8-pilot-2026-12`](https://github.com/Justus42/covering-arrays-theory/releases/tag/p8-pilot-2026-12) angelegt (Justus), Wieder-Herunterladen ohne Anmeldung: SHA gleich. Meldung nur mit Freigabe und [Checkliste](docs/p8rest/CHECKLISTE_P8_PILOT.md) 2a–2e. Duplikat-Korrektur geparkt.
2. Phase 9B (CPHF `t = 6`): **eingestellt** 30.11. wegen Bai2026d Tab. 3 (ANSAETZE: `CPHF-T6`).
3. `M_3(R_3)`, `k = q + 3`: **Paket A bei ca-tools gemergt (01.12., PR #142, Prüflauf 13/13):** 12 `M_3`-Zellen und `CA(7056; 4, 11, 8)`. Offen: Paket B (`(6, 14, 11)`, `(6, 16, 13)`, über 50 MiB) nach dem Pilot; Lemmata `P1`–`P11`.
4. Theorie: [`docs/THEOREMS.md`](docs/THEOREMS.md) §0, [`docs/RICHTUNGSMENGEN.md`](docs/RICHTUNGSMENGEN.md), offene Fragen in [`docs/FELD.md`](docs/FELD.md). In Arbeit bei Codex (noch kein PR): Untergrenze `(7/4) q^3` für `M_3` (`SOL-3`); Zwischenstand „Gegenbeispiel“ ungeprüft.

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

- Nach dem Pilot: Paket B und die übrigen 21 Kandidaten einreichen, über welche Ablage?
- `main` auf „nur über Pull Requests“ stellen (seit 01.12. arbeitet auch Codex am Repo)?
- Welcher Vorschlag von Sol (`SOL-3`) nach der Untergrenze?

## Verweise

Sätze: [`docs/THEOREMS.md`](docs/THEOREMS.md). Literatur: [`docs/LITERATURE.md`](docs/LITERATURE.md). Listen: [`data/INDEX.csv`](data/INDEX.csv). Läufe: [`docs/RUN_LOG.md`](docs/RUN_LOG.md). Archiv bis 29.11.2026: [`docs/history/`](docs/history/README.md).
