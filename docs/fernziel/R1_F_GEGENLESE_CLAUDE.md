# Gegenlese R1-F „Stabilität“ (`docs/fernziel/R1_F_GEGENLESE_CLAUDE.md`)

**Stand:** 05.12.2026, Claude (Opus), Prüfer; Entwickler ChatGPT. Bezug: [`R1_F_STABILITAET.md`](R1_F_STABILITAET.md).

| Teil | Urteil | Belegart |
|---|---|---|
| F1a `Σ m_J² ≤ C(k,3)·d·P` | trägt: Eintrag ≤ `min(D_i, D_l)`, Paarsumme `(k−2)ΣD_i`, jedes Tripel dreimal, `Σ e·ΣD_i = (k−1)kdP`. | B |
| F1b, F1c `d·P ≥ (3/2 − o(1))q²` | trägt (exaktes Mittel `H̄`, (4.1), `S̄ ≤ B_S`). Verschärft S2-M (`M·d ≥ 3/4 q²`) um Faktor 2 und ersetzt `M` durch das gewichtete Mittel `P ≤ M`. Kein neuer Exponent. | B |
| F2 Zielkorridor `P ≤ C d/q^θ ⇒ d ≥ c q^{1+θ/2}` | Rechnung stimmt; reine Implikation. | B (Implikation) |
| F3 Zeugen | `W_q`: `P = d/q`; `W'_q`: `P ∈ [m, m+9]`. Stimmt. | B |
| F4 `e ≤ Cτ + c` reicht nicht | plausibel, nicht vollständig nachgerechnet; betrifft nur angehäufte, nicht zeilenminimale Zeugen. | C |
| F5 Rechnung q = 3, 5 | Werte konsistent mit F1a (60 ≤ 60, 2400 ≤ 2800). Nicht neu ausgeführt. | Rechnung (fremd) |

**Fehler im Auftrag (Claude):** Das Gate „Zielform mit den Zeugen verträglich ⇒ abbrechen“ war falsch. Die Zeugen haben `d ≍ q^{3/2}`; eine Zielform, die höchstens `q^{3/2}` liefert (`θ ≤ 1`), kann von ihnen gar nicht widerlegt werden. Richtig wäre: abbrechen nur, wenn die Zielform an Zeugen mit kleinerem `d` als dem Zielexponenten scheitert. ChatGPT hat das in §0 selbst angemerkt.

**Folge:** `Z_θ` für `4/5 < θ ≤ 1` (also `P = O(d/q^θ)` für zeilenminimale Arrays) bleibt ein legitimes, ungeprüftes Ziel zwischen `7/5` und `3/2`. Es braucht eine Minimalitätseingabe (private Tripel), denn F4/E1 zeigen, dass Anhäufung `P = Θ(d)` erlaubt.
