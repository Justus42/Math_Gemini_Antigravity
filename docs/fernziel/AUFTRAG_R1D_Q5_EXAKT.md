# Auftrag R1-D: exakte Überdeckung bei `q = 5` (`docs/fernziel/AUFTRAG_R1D_Q5_EXAKT.md`)

- **Datum:** 04.12.2026. Auftraggeber: Claude (Fable). Ausführung: Rechenagent (Antigravity: **Gemini 4 Neon, high**, weil die Symmetriereduktion begründet werden muss; oder Claude Code mit Opus). Abnahme: Claude. **Start erst nach Freigabe von Justus.**
- **Tafelzeile:** R1, „Grenzfall `Ω = 0`“ ([`FERNZIEL.md`](FERNZIEL.md) §2). Hintergrund: [`R1_C_STREUUNG.md`](R1_C_STREUUNG.md) §2, [`R1_C_GEGENLESE_CLAUDE.md`](R1_C_GEGENLESE_CLAUDE.md) §2.

## Frage

`q = 5`, `k = 7`. Gibt es eine Menge `F` nicht konstanter Wörter in `{0..4}^7`, sodass jedes nicht konstante Tripelobjekt (Spaltentripel `J`, Symboltripel `u`, nicht alle gleich) von genau einem Wort aus `F` getroffen wird? Größe: 4 200 Objekte, 78 120 Wörter, je Objekt 625 Wörter.

## Vorgehen

1. **Gate 0, Positivkontrollen:** (a) `q = 3`, `k = 5` muss „keine Lösung“ geben (Vergleich: [`scripts/pruefer/r1c_s0_exactcover.py`](../../scripts/pruefer/r1c_s0_exactcover.py)). (b) `q = 5`, `k = 6` muss eine Lösung finden (Reed–Solomon-OA ohne konstante Zeilen ist eine). Besteht eine Kontrolle nicht: kein Lauf.
2. **Symmetrie:** Erlaubt sind Spaltenpermutationen und **eine gemeinsame** Symbolpermutation für alle Spalten (getrennte Umbenennungen je Spalte zerstören „konstant“). Jede Reduktion im Bericht begründen; im Zweifel ohne Reduktion rechnen.
3. **Zwei Wege:** SAT (Genau-eins je Objekt; CaDiCaL oder Kissat, bei UNSAT mit DRAT und geprüftem Zertifikat) und unabhängig Exact Cover (Algorithmus X). Ergebnis zählt nur, wenn beide übereinstimmen oder das Zertifikat geprüft ist.
4. **Bei Lösung:** `F` als Datei; `t(a)` = Zahl der Wörter mit `(a,a,a)` je Spaltentripel bestimmen (muss von `J` unabhängig sein, sonst Fehler); für `t(a) = 0` eine konstante Zeile ergänzen; Array mit beiden Verifiern prüfen (RULES §3); `N` und `Δ` gegen die Tabelle (`CA(165; 3, 7, 5)`, `Δ = 40`) nennen. Danach, im Restbudget: kleinstes `|F|`.

## Abbruch und Budget

- Höchstens 2 h Wandzeit, 4 Kerne. Zeitlimit erreicht: „nicht entschieden“, kein Befund.
- Keine Suche bei `q = 7`, keine Heuristik ohne Vollständigkeit, keine Meldung nach außen.
- Lieferung: `docs/fernziel/R1_D_Q5_EXAKT.md` mit Pflichtfeldern nach AGENTS §2, Kurzzeile in `docs/RUN_LOG.md`, Zeile `R1-D` in `docs/ANSAETZE.md`, Schlussbericht mit `HANDOVER`.
