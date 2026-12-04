# Gegenlese R3-OBEN: projektive Rang-Konstruktion (`docs/fernziel/R3_OBEN_GEGENLESE_CLAUDE.md`)

- **Datum:** 04.12.2026, Claude (Opus). Gegenstand: [`R3_OBEN.md`](R3_OBEN.md) (ChatGPT, 04.12., zum Auftrag [`AUFTRAG_R3_OBEN.md`](AUFTRAG_R3_OBEN.md)).
- **Ergebnis:** Kein Fehler gefunden. **O4a, O4b, O5, O6 tragen, Belegart B.** Damit gilt für `q = s + 1`, `s` Primzahlpotenz: `(121/120 − o(1))/q ≤ γ(q) ≤ (3s+1)/(s(s−1))`, also `γ(q) = Θ(1/q)`. O1–O3 tragen; die S1-Werte bei `q = 4, 5` ab `n = 11` bzw. `7` sind nur zulässige Obergrenzen. Kein Neuheitsurteil.

## 1. Geprüfte Schritte

| § | Schritt | Urteil |
|---|---|---|
| O1 | Invariante Mengen = Vereinigungen ganzer Typen; Trefferbedingung über `c' + e_a + e_b`; Gewicht `n!/∏c_i!`; `q = 2` | trägt; Auftrag §2.1 damit B |
| O2 | D8 auf Blöcken `S_b`, `b → ∞`; Zufall mit Ausbesserung | trägt |
| O4a | `dim W < n − 2`: Rang < n. `dim W = n − 2`: Quotient `V` hat Dimension `(n+1) − (n−2) = 3`. Nicht injektives `T̄_i`: Kernrichtung ist ein Symbol (alle `s + 1` Punkte von `PG(1, s)` sind Symbole), Rang ≤ `n − 1`. Beide injektiv: zwei Ebenen in einem 3-dim. Raum schneiden sich; die Urbilder sind Symbole; Rang ≤ `n − 1` | **trägt**. Keine Annahme an die `T_i`, an die Lage der freien Stellen oder an Injektivität |
| O4b | Für festes Wort sind `v_i = T_i(u_{a_i})` unabhängig gleichverteilt in `K^{n+1}` (Unabhängigkeit nur über `i`); `P(unabhängig) = ∏_{r=0}^{n−1}(1 − s^{r−n−1}) = ∏_{h=2}^{n+1}(1 − s^{−h})`; Erwartungswert und Existenz | **trägt** |
| O5 | `1 − ∏(1 − x_h) ≤ Σ x_h`, `Σ_{h≥2} s^{−h} = 1/(s(s−1))`, `(s+1)²/(s(s−1)) − 1 = (3s+1)/(s(s−1))`; `γ(8) ≤ 11/21 < 7/9` | trägt |
| O6 | surjektive Zuordnung von `q ≥ s+1` Symbolen auf `PG(1, s)`: Überdeckung bleibt, Verteilung je Wort bleibt; `γ(q) ≤ q²/(s(s−1)) − 1`; mit dem Primzahlsatz `γ(q) → 0` für alle `q` | trägt |
| 4.2 | Rang-Arrays `(3,5,8)` `N = 680`, `(4,6,8)` `N = 5916` | `rank.py` und C++-Prüfer ausgeführt: gleiche `N`, gleiche SHA-256, alle Flächen getroffen |
| — | **eigenes Programm** ([`r3_rang_konstruktion_pruefung.py`](../../scripts/pruefer/r3_rang_konstruktion_pruefung.py)): O4a für `s = 2, 3, 5`, `n = 3–5`, 280 Wahlen der `T_i`, darunter Nullabbildungen, Rang-1-Abbildungen und `n` gleiche Abbildungen | 0 Fehler; Mittel von `\|A\|` bei zufälligen `T_i` nahe am O4b-Wert |

Nicht geprüft: Anhang B (Typenzeugen bei `q ≥ 3`) nicht neu gerechnet; Gruppenprobe (Anhang E); Tabellenabgleich der 65 Paare (Anhang D).

## 2. Einordnung

1. **R3 für große `t`:** Auf `q = s + 1` ist die Ordnung von `Δ(t, t+2, q)` für `t → ∞` jetzt `q^{t−1}`, bis auf einen Faktor von etwa 3. Für alle `q` gilt `γ(q) → 0`. Offen: Leitkonstante (zwischen `121/120` und `3`), `O(1/q)` für `q`, die nicht `s + 1` sind, und die Ordnung bei `t = q` (unten B2: `q^{q−2}`).
2. **Zusatz Claude (C, ungelesen):** Mit dem Satz von Baker–Harman–Pintz (2001; Primzahl in `[x − x^{0,525}, x]` für große `x`) gibt O6 `γ(q) = O(q^{−0,475})` für **alle** `q`, nicht nur `γ(q) → 0`.
3. **Folge für die Untergrenzen:** Jede künftige Untergrenze `γ(q) ≫ 1/q` ist für `q = s + 1` jetzt ausgeschlossen. Die K3D-Frage nach `λ = o(q)` ist damit dort beantwortet: nein.
4. **Neuheit:** Die Methode stammt nach Angabe des Berichts aus Ellis–Ivan–Leader (BLMS 2024, binär). Ob die `q`-äre Fassung schon bekannt ist, ist offen; vor jeder Nennung nach außen prüfen (Gemini-Abgleich, Aussage A6).
