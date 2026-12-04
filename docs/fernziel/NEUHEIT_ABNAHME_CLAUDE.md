# Abnahme Neuheitsabgleich (Gemini Deep Research, 04.12.2026) (`docs/fernziel/NEUHEIT_ABNAHME_CLAUDE.md`)

- **Gegenstand:** [`GEMINI_NEUHEIT_2026-12-04.pdf`](GEMINI_NEUHEIT_2026-12-04.pdf) zum Auftrag [`AUFTRAG_GEMINI_NEUHEIT.md`](AUFTRAG_GEMINI_NEUHEIT.md), Aussagen A1–A5. A6 (Rang-Konstruktion) war nicht enthalten.
- **Prüfung Claude:** CKRS 2010 im Original abgerufen (Rostocker PDF): Thm. 8.1, Gl. (8), Gl. (17). Übrige Quellen nicht nachgelesen.

| Aussage | Gemini | Claude | Folge |
|---|---|---|---|
| A1 (`Δ ≥ (3q−1)/2`) | teilweise bekannt | **bestätigt.** CKRS Thm. 8.1 hat dasselbe Gerüst: Symbol mit Häufigkeit `q²` oder `q²+1`, Füredi, Tripelzählung in Nicht-Ebenen-Zeilen; dort werden je Zeile 1 (Bose, kein Hyperoval) bzw. 2 (Oval-Vervollständigung) schon überdeckte Tripel garantiert. Neu ist nur `L = ⌈q/4⌉` statt 2. Der Zusatz „`Δ ≥ 2q` ohne projektive Ebene“ folgt aus Gl. (17) mit dem Symbolschnitt | Tafel: als Verschärfung von CKRS Thm. 8.1 führen |
| A2 (`q^{7/5}`) | nicht gefunden | keine Einwände | Neuheit wahrscheinlich |
| A3 (`(1−o(1)) q^{t−2}`) | nicht gefunden | keine Einwände | wahrscheinlich |
| A4 (B2, `CAN(5,7,5) ≥ 3295`) | nicht gefunden | keine Einwände | wahrscheinlich |
| A5 (`γ(q)`) | teilweise bekannt | Grenzwert und `γ ≤ q−1` sind elementar (CKRS Gl. (8) bzw. Nullsummen-Array); `γ(2) = 1/3` klassisch. **Li–Hao 2022 im Original gelesen (PDF von Justus):** dort Thm. 1 (`λ(F_1), λ(F_2), λ(F_3)` und Vereinigungen in `Q^3_n`, Muster aus 2–4 Punkten eines binären 3-Würfels), Thm. 2 (Schranken für `μ(d, k)`, die Schwelle, ab der die Dichte null ist), Thm. 3 (`D_i`), Thm. 4 (`G_d`). Die Dichte für die verbotene **volle** 2-dim. Fläche (`λ(F_{2,9,3})` in ihrer Notation, `= 1 − (1+γ(3))/9`) wird nicht bestimmt; keine Schranke für `γ(q)` | keine Überschneidung; Neuheit der quantitativen Schranken wahrscheinlich |
| A6 (Rang-Konstruktion, R3-OBEN) | nicht gefunden ([Bericht](GEMINI_NEUHEIT_A6_2026-12-04.pdf), zweite Deep-Research-Anfrage) | Einordnung plausibel. Nächstverwandt: Ellis–Ivan–Leader 2024 (je Koordinate ein Vektor, `PG(1, q)` erst im Quotienten, nur binär) und Covering Perfect Hash Families (lineare Unabhängigkeit von Spalten; für `k = t + 2` wächst die Zeilenzahl mit `log t`). Die Nachfolger von Ellis–Ivan–Leader (laut Bericht rund 40 Zitate) bleiben binär oder in Unterraumverbänden. Gemini kannte Li–Hao nur als Abstract; wir haben es gelesen, keine Überschneidung | Neuheit wahrscheinlich |
| Summenfasern D4/D5 (`γ < 3`) | — | **Neuer Hinweis:** Die Summe der Koordinaten modulo `2q − 1` gibt `CAN(t, t+2, q) ≤ ⌊q^{t+2}/(2q−1)⌋`; der Binärfall gehört laut Lawrence et al. (2011) zu einem allgemeineren Ergebnis von **Tang–Chen 1984** (IBM J. Res. Dev. 28, 212–219). Unsere zyklischen Basen (D6) und die Achsenmenge (D5, besser ab `q ≥ 6`) könnten dort ganz oder teilweise stehen | Tang–Chen im Original lesen, bevor D4–D6 als neu gelten |

**Offen:** Tang–Chen 1984 (D4–D6); Balister–Bollobás–Füredi–Thompson 2014 und Ball–Csajbók 2020 (ob ein Lemma wie `L ≥ ⌈q/4⌉` dort steht); A6 eigener Abgleich (Ellis–Ivan–Leader 2024 und Nachfolger, polychromatische Färbungen).
