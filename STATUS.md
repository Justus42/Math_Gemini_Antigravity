# Projektstatus (`STATUS.md`)

Stand 2026-12-04. Höchstens 4.000 Zeichen: wer etwas einträgt, streicht Erledigtes. Ansätze mit Status und Grund: [`docs/ANSAETZE.md`](docs/ANSAETZE.md). Regeln: [`RULES.md`](RULES.md), Ablauf: [`AGENTS.md`](AGENTS.md), Dokumente: [`docs/INDEX.md`](docs/INDEX.md).

## Außen

Bei `chrispbsmolen/ca-tools` gemergt: [`#101`](https://github.com/chrispbsmolen/ca-tools/pull/101) Paket 1 (`1ca212f`), [`#111`](https://github.com/chrispbsmolen/ca-tools/pull/111) Paket 2 (`09dbc40`), [`#113`](https://github.com/chrispbsmolen/ca-tools/pull/113) Paket 3 (`b4bfc95`), [`#142`](https://github.com/chrispbsmolen/ca-tools/pull/142) Paket A `k = q + 3` (`b735083`; Sitjar fehlt dort), [`#145`](https://github.com/chrispbsmolen/ca-tools/pull/145) `CA(1294336; 5, 18, 16)` (Liste 316, `e90bdbe`, in Tabelle `@ b6af221`), `#150` LIN-2D-Paket (`6746b24`).

## Ziele

1. Phase 8: 30 Zellen gemergt. Rest: [`P8_REST_VORPRUEFUNG`](docs/p8rest/P8_REST_VORPRUEFUNG.md); Pilot in #145 ([`P8_PILOT`](docs/p8rest/P8_PILOT.md), [`P8_ERSATZ_LIN316`](docs/p8rest/P8_ERSATZ_LIN316.md)). Bauart `k = q + 2`: `builds_on` ohne `new` (RULES). **Neu `LIN-2D` (#103):** lineare Listen `q^2 + q s - s` (105, 316, 745); 11 Zellen `v = q` unter jedem Wert an `ca-tools @ 460daa0` (7 Datei, 3 extern, 1 SCREENED), [`LIN2D_VORPRUEFUNG`](docs/p8rest/LIN2D_VORPRUEFUNG.md). Alte Listen 332, 791, 762 nicht mehr einreichen. Duplikat-Korrektur geparkt.
2. Phase 9B (CPHF `t = 6`): **eingestellt** 30.11. wegen Bai2026d Tab. 3 (ANSAETZE: `CPHF-T6`).
3. `M_3(R_3)`, `k = q + 3`: Paket A gemergt (#142, 13/13). Offen: Paket B (`(6, 14, 11)`, `(6, 16, 13)`, über 50 MiB) nach dem Pilot; `P1`–`P11`.
4. Theorie: [THEOREMS](docs/THEOREMS.md) §0, [FELD](docs/FELD.md). Quadrate: `c = 1`, Lücke `O(q)` (C.2). `LIN2D-Q9-BRUEN`: `q = 4` Min 22, `q = 9` bis 104 `UNKNOWN` ([Lauf](docs/p8rest/LIN2D_Q9_EXAKT.md#nachtrag-lin2d-q9-bruen)). `M_3`: keine `c q^3` (`c > 1`); `m(13) >= 2964` (C.1). **`M3-Q3-M42-REST` (`full-bg3`):** `42 <= m_3(3) <= 43` (`M <= 41` DRAT + Py-Abgleich exakt; `M = 42`: `1402/1404` zu — `1401` DRAT, `1402` Äquiv., `1401`/`1403` (7 Teilfälle) offen; [Bericht](docs/phase9/M3_EXAKT_KLEIN.md)). Gegenlesen, Lean-Lift, Lit. offen. R1-Bauplan ganzzahlig (`q = 7`): Δ 252 > Tabelle 127, erfolglos ([Bericht](docs/fernziel/R1_BAUPLAN_TEST.md)).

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

- LIN-2D-Paket: ca-tools #150 gemergt (`6746b24`), Tabelleneintrag ausstehend ([`LIN2D_PAKET`](docs/p8rest/LIN2D_PAKET.md)). Danach LIN-2D-Zellen (7 Datei, 2 extern ohne Pilot), Paket B und übrige `P8-REST`-Kandidaten `v < q`, über welche Ablage?
- `main` auf „nur über Pull Requests“ stellen (seit 01.12. arbeitet auch Codex am Repo)?
- Welcher Vorschlag von Sol (`SOL-3`) nach der Untergrenze?

## Verweise

Sätze: [`docs/THEOREMS.md`](docs/THEOREMS.md). Literatur: [`docs/LITERATURE.md`](docs/LITERATURE.md). Listen: [`data/INDEX.csv`](data/INDEX.csv). Läufe: [`docs/RUN_LOG.md`](docs/RUN_LOG.md). Archiv bis 29.11.2026: [`docs/history/`](docs/history/README.md).
