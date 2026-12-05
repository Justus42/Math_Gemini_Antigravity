# Gegenlese RANG-ALLGEMEIN (`docs/fernziel/R3_RANG_GEGENLESE_CLAUDE.md`)

**Stand:** 05.12.2026, Claude (Opus), Prüfer; Entwickler ChatGPT. Bezug: [`R3_RANG_ALLGEMEIN.md`](R3_RANG_ALLGEMEIN.md), Auftrag [`AUFTRAG_RANG_ALLGEMEIN.md`](AUFTRAG_RANG_ALLGEMEIN.md). Kein Neuheitsanspruch; Neuheitsabgleich (Gemini Deep Research) läuft getrennt.

| Teil | Urteil | Belegart |
|---|---|---|
| RA1 Überdeckung, beliebige `T_i`, `D = t+2r−1` | trägt: `dim W < t` ⇒ ganze Fläche; sonst `dim V = 2r−1`; nicht injektiv ⇒ Kernsymbol; injektiv ⇒ `ker(⊕K² → V) ≠ 0`, jede Richtung von `K²` ist ein Symbol (`q = s+1`), Nullkomponenten frei, Relation nichttrivial. | B |
| RA1-max (`D' ≥ t+2r` verliert die Garantie) | trägt: `t` feste Richtungen plus `r` disjunkte Zweierblöcke bilden eine direkte Summe. | B |
| Randfälle `r = 1`, `t = 0`, `r = 2` = O4 | trägt. | B |
| RA2 Größe | trägt: Auswertung surjektiv, Spalten eines festen Wortes unabhängig gleichverteilt in `K^D`, Produktindex `D − n + 1 = r`. | B |
| RA3 `Δ ≤ q^t[(1+1/s)^r·s/(s−1) − 1]`, `Δ ≤ (r+1+O_r(1/q))q^{t−1}` gleichmäßig in `t` | trägt (Vereinigungsschranke, geometrische Reihe mit `n` Termen). | B |
| RA4 R2: `q = 2^h+1`, `Δ(q−1, q+2, q) ≤ (4+O(1/q))q^{q−2}` | trägt (`r = 3`). | B |
| RA5 R4: fester Abstand `j = q−t` ⇒ `(j+3+O_j(1/q))q^{t−1}`; `r = o(q)` ⇒ `(1+o(1))r·q^{t−1}`; `r ≍ q` ⇒ `Θ(q^t)`; R1 nutzlos (`≈ (e−1)q³`) | trägt; nur Aussagen über die Schranke, nicht über `Δ`. | B |
| §5 Tabellenvergleich, 0 von 30 unter der Tabelle | Stichprobe `q = 5, t = 4, k = 7`: `B = 1620` passt zu `q⁷/48 ≈ 1628` (Vereinigungsschranke). Nicht neu ausgeführt. | Rechnung (fremd) |

## Zusatz Claude (B nach Gegenlese ChatGPT, [`GEGENLESE_RANG_ZUSATZ_CHATGPT.md`](GEGENLESE_RANG_ZUSATZ_CHATGPT.md); Quantoren dort präzisiert)

**Ordnung für `k = t + r`.** Spaltenstreichen gibt `CAN(t, t+2, q) ≤ CAN(t, t+r, q)` für `r ≥ 2`. Mit der B2-Folgerung D2 mit D1 (`Δ(t, t+2, q) ≥ q^t(q−1)/(2q²−q+1)` für `t ≥ 2q−2`, B) und RA3a folgt für `q = s+1`, festes `r ≥ 2`, `t ≥ 2q−2`:

`q^t(q−1)/(2q²−q+1) ≤ Δ(t, t+r, q) ≤ (r+1+O_r(1/q))·q^{t−1}`,

also `Δ(t, t+r, q) = Θ(q^{t−1})` mit Konstanten zwischen etwa `1/2` und `r+1`. Bisher war die Ordnung nur für `r = 2` bestimmt (R3, „Ordnung“).

## Folgen für die Tafel

- R2: neue Zeile „Obergrenze, Rang“ (B); Lücke auf `q = 2^h+1`: Exponent `t−2` gegen `t−1`.
- R4: neue Zeile „Obergrenze, Rang“ (B).
- R3: neue Zeile „Ordnung, `k = t+r`“ (B nach Gegenlese ChatGPT, Wortlaut nach dessen Vorschlag).
- Kein Tabellengewinn, keine Meldung nach außen. Neuheit offen bis zum Gemini-Abgleich.
