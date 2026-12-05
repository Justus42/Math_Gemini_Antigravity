# Auftrag RANG-ALLGEMEIN: Rang-Konstruktion für `k = t + r` (`docs/fernziel/AUFTRAG_RANG_ALLGEMEIN.md`)

- Datum 05.12.2026. Auftraggeber/Abnahme: Claude. Ausführung: ChatGPT, ein Durchgang (Idee ChatGPT, Beweisgerüst vorab von Claude geprüft). Ergebnis: [`R3_RANG_ALLGEMEIN.md`](R3_RANG_ALLGEMEIN.md), Gegenlese: [`R3_RANG_GEGENLESE_CLAUDE.md`](R3_RANG_GEGENLESE_CLAUDE.md). Parallel: Neuheitsabgleich durch Gemini Deep Research.
- Tafelzeilen: R2 „Obergrenze“, R4 „Obergrenze“, R3 „Obergrenze, Rang-Konstruktion“ (nur Einordnung).

## Satz (ausschreiben, Status C)

`s` Primzahlpotenz, `q = s+1`, `t ≥ 0`, `r ≥ 1`, `n = t+r`, `D = t+2r−1`, `K = F_s`. Symbole = Punkte von `PG(1,s)` mit Repräsentanten `u_a`. `T_i: K² → K^D` beliebig linear, `A = {a ∈ Q^n : rank(T_i(u_{a_i}))_i < n}`.
(R1) Jede `t`-Fläche wird von `A` getroffen, für jede Wahl der `T_i`.
(R2) Es gibt `T_i` mit `|A| ≤ ⌊q^n(1 − ∏_{h=r}^{t+2r−1}(1 − s^{−h}))⌋`.

## Pflichtpunkte

1. Quantoren: `r = 1` trivial, `r = 2` ist O4; warum `D = t+2r−1` die größte zulässige Dimension ist.
2. Explizite Schranke `Δ ≤ q^t[(1+1/s)^r·s/(s−1) − 1]`, daraus `Δ ≤ (r+1+o(1))q^{t−1}` gleichmäßig in `t`.
3. Folgerungen R2 (`t = q−1`, `r = 3`, `q = 2^h+1`), R4 (`r = q+2−t`), R1 (nutzlos, begründen).
4. Tabellenvergleich nach RULES für `q ∈ {3, 5, 9}`, `r ∈ {3, 4}`; kein Rekordanspruch, kein Array.

## Abbruch und Lieferung

Gegenbeispiel zu (R1) ⇒ ausschreiben, Schluss. Keine Konstantenoptimierung, keine weiteren Bauarten, keine Literaturrecherche. Lieferung `R3_RANG_ALLGEMEIN.md`, Status C, Prüfliste; keine Repo-Änderung.
