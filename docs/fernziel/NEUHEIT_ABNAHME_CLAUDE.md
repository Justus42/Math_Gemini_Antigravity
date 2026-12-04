# Abnahme Neuheitsabgleich (Gemini Deep Research, 04.12.2026) (`docs/fernziel/NEUHEIT_ABNAHME_CLAUDE.md`)

- **Gegenstand:** [`GEMINI_NEUHEIT_2026-12-04.pdf`](GEMINI_NEUHEIT_2026-12-04.pdf) zum Auftrag [`AUFTRAG_GEMINI_NEUHEIT.md`](AUFTRAG_GEMINI_NEUHEIT.md), Aussagen A1–A5. A6 (Rang-Konstruktion) war nicht enthalten.
- **Prüfung Claude:** CKRS 2010 im Original abgerufen (Rostocker PDF): Thm. 8.1, Gl. (8), Gl. (17). Übrige Quellen nicht nachgelesen.

| Aussage | Gemini | Claude | Folge |
|---|---|---|---|
| A1 (`Δ ≥ (3q−1)/2`) | teilweise bekannt | **bestätigt.** CKRS Thm. 8.1 hat dasselbe Gerüst: Symbol mit Häufigkeit `q²` oder `q²+1`, Füredi, Tripelzählung in Nicht-Ebenen-Zeilen; dort werden je Zeile 1 (Bose, kein Hyperoval) bzw. 2 (Oval-Vervollständigung) schon überdeckte Tripel garantiert. Neu ist nur `L = ⌈q/4⌉` statt 2. Der Zusatz „`Δ ≥ 2q` ohne projektive Ebene“ folgt aus Gl. (17) mit dem Symbolschnitt | Tafel: als Verschärfung von CKRS Thm. 8.1 führen |
| A2 (`q^{7/5}`) | nicht gefunden | keine Einwände | Neuheit wahrscheinlich |
| A3 (`(1−o(1)) q^{t−2}`) | nicht gefunden | keine Einwände | wahrscheinlich |
| A4 (B2, `CAN(5,7,5) ≥ 3295`) | nicht gefunden | keine Einwände | wahrscheinlich |
| A5 (`γ(q)`) | teilweise bekannt | Grenzwert und `γ ≤ q−1` sind elementar (CKRS Gl. (8) bzw. Nullsummen-Array); `γ(2) = 1/3` klassisch. Unklar: Li–Hao 2022 (`q = 3`) | vor Nennung Li–Hao im Original lesen |

**Offen:** Li–Hao, *The vertex Turán density in 3-ary n-cubes*, DAM 311 (2022) 129–141 (A5, `q = 3`); Balister–Bollobás–Füredi–Thompson 2014 und Ball–Csajbók 2020 (ob ein Lemma wie `L ≥ ⌈q/4⌉` dort steht); A6 eigener Abgleich (Ellis–Ivan–Leader 2024 und Nachfolger, polychromatische Färbungen).
