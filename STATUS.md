# Projektstatus (`STATUS.md`)

Stand 2026-12-01 abends. Höchstens 4.000 Zeichen: wer etwas einträgt, streicht Erledigtes. Ansätze mit Status und Grund: [`docs/ANSAETZE.md`](docs/ANSAETZE.md). Regeln: [`RULES.md`](RULES.md), Ablauf: [`AGENTS.md`](AGENTS.md), Dokumente: [`docs/INDEX.md`](docs/INDEX.md).

## Außen

Bei `chrispbsmolen/ca-tools` gemergt: [`#101`](https://github.com/chrispbsmolen/ca-tools/pull/101) Paket 1 (29.11., `1ca212f`); am 30.11. gegen 01:12 MEZ (Angabe Justus, Merge-Commits gelesen) [`#111`](https://github.com/chrispbsmolen/ca-tools/pull/111) Paket 2 (`09dbc40`), [`#113`](https://github.com/chrispbsmolen/ca-tools/pull/113) Paket 3 (`b4bfc95`); am 01.12. [`#142`](https://github.com/chrispbsmolen/ca-tools/pull/142) Paket A `k = q + 3` (`b735083`, gelesen; Sitjar fehlt dort, Kommentar Justus). [`#145`](https://github.com/chrispbsmolen/ca-tools/pull/145) **gemergt** (02.12., 01:49 MEZ, `e90bdbe`): `CA(1294336; 5, 18, 16)` (Liste 316, ohne `new`, Release `p8-pilot-lin316-2026-12`). **In der Tabelle** (`@ b6af221`: `1294336`).

## Ziele

1. Phase 8: 30 Zellen gemergt. Rest: [`P8_REST_VORPRUEFUNG`](docs/p8rest/P8_REST_VORPRUEFUNG.md); Pilot in #145 ([`P8_PILOT`](docs/p8rest/P8_PILOT.md), [`P8_ERSATZ_LIN316`](docs/p8rest/P8_ERSATZ_LIN316.md)). Bauart `k = q + 2`: `builds_on` ohne `new` (RULES). **Neu `LIN-2D` (#103):** lineare Listen `q^2 + q s - s` (105, 316, 745); 11 Zellen `v = q` unter jedem Wert an `ca-tools @ 460daa0` (7 Datei, 3 extern, 1 SCREENED), [`LIN2D_VORPRUEFUNG`](docs/p8rest/LIN2D_VORPRUEFUNG.md). Alte Listen 332, 791, 762 nicht mehr einreichen. Duplikat-Korrektur geparkt.
2. Phase 9B (CPHF `t = 6`): **eingestellt** 30.11. wegen Bai2026d Tab. 3 (ANSAETZE: `CPHF-T6`).
3. `M_3(R_3)`, `k = q + 3`: Paket A gemergt (#142, 13/13). Offen: Paket B (`(6, 14, 11)`, `(6, 16, 13)`, über 50 MiB) nach dem Pilot; `P1`–`P11`.
4. Theorie: [`docs/THEOREMS.md`](docs/THEOREMS.md) §0, offene Fragen in [`docs/FELD.md`](docs/FELD.md). Quadrate: `c = 1`, Lücke `O(q)` (`BL-QUAD`, hängt an Satz C.2). `M_3`: Codex #101 gemergt (keine einheitliche `c q^3`-Schranke mit `c > 1`; `m(13) >= 2366`). Astra (Chat): `m_3(p) >= p · m_2(p)`, also `>= 2964` bei `p = 13` (hängt an Satz C.1, `L_C.1(13) = 228` nachgerechnet); PR von Codex steht aus. Sonntag (Fable): Gegenlesen, Liftsatz für Lean, Literaturantworten.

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

- LIN-2D-Paket gemeldet: [ca-tools #150](https://github.com/chrispbsmolen/ca-tools/pull/150) ([`LIN2D_PAKET`](docs/p8rest/LIN2D_PAKET.md)). Danach LIN-2D-Zellen (7 Datei, 2 extern ohne Pilot), Paket B und übrige `P8-REST`-Kandidaten `v < q`, über welche Ablage?
- `main` auf „nur über Pull Requests“ stellen (seit 01.12. arbeitet auch Codex am Repo)?
- Welcher Vorschlag von Sol (`SOL-3`) nach der Untergrenze?

## Verweise

Sätze: [`docs/THEOREMS.md`](docs/THEOREMS.md). Literatur: [`docs/LITERATURE.md`](docs/LITERATURE.md). Listen: [`data/INDEX.csv`](data/INDEX.csv). Läufe: [`docs/RUN_LOG.md`](docs/RUN_LOG.md). Archiv bis 29.11.2026: [`docs/history/`](docs/history/README.md).
