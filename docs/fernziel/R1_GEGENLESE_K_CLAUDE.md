# Gegenlese R1-Kopplung K1–K3 und Methodengrenze (`docs/fernziel/R1_GEGENLESE_K_CLAUDE.md`)

- **Datum:** 03.12.2026, Claude (Opus). Gegenstand: [`R1_KOPPLUNG_SUPERLINEAR.md`](R1_KOPPLUNG_SUPERLINEAR.md) (ChatGPT, §§2–8) und ChatGPTs Nachtrag „fraktionale Gegenkonstruktion“ (03.12., Chat, Status C). Entwickler ≠ Prüfer.
- **Ergebnis:** Kein Fehler gefunden. K1, K2, K3 tragen; **Belegart B**. Die fraktionale Gegenkonstruktion trägt als Aussage über die Relaxation; **Belegart B**, exakt nachgerechnet für konkrete `q`. Kein Neuheitsurteil.

## 1. Geprüfte Schritte

| § | Schritt | Urteil |
|---|---|---|
| 2 | Budgets (2.1), Marginalien (2.2), `m_J ≤ min e_i`, `m_J ≤ min δ_ij`, `m_J ≤ d`; `H(r) = Σ_{s≠r} C(a(r,s),3)`; `N·S̄ ≤ k(q²d + d²)`, `N·R̄ ≤ 2·C(k,3)·d` | trägt |
| 3.1 | `ρ(i,a) = q + 1 + δ_ji(σ,a)`, `Σ_{p'≠p} b(p,p') = qη(p)` | trägt |
| 3.3 | schlechte äußere Punkte `≤ Σ_{p∉X}Σ_{x∈X} b = qD − 2E`; `q·o ≥ q² − 1 − qD + 2E` | trägt |
| 3.4 | `Σ h·a_h = (q+2)(q+1) + D`, `Σ h(h−1)a_h = (q+2)(q+1) + 2E` ⇒ `a₁ = Σ_{h≥3} h(h−2)a_h + D − 2E`; (P) | trägt (Vorzeichen geprüft) |
| 3.5–4 | `Σ_{σ≠r_j} T_σ = Σ_{s: s_j≠r_j} C(a(r,s),3) ≤ H(r)`; `Σ_σ δ_ji(σ, r_i) = e_i(r_i)`; (4.1) | trägt |
| 5 | `m_J ≤ (e_i e_j e_ℓ)^{1/3}`, Hölder (3, 3/2), `Σ e_i e_j e_ℓ ≤ S³/6`; Mittelung mit `mean(1/S) ≥ 1/mean(S)` und Konkavität; Konstante `(27/32)^{1/5}`; K1-fin-Tabelle nachgerechnet (gleich §8.1) | trägt |
| 6.1 | (W): Hölder (3/2, 3), `tr W³ = 6Σ√(w w w)`, `tr W² = 2P_w`, `Σλ³ ≤ (Σλ²)^{3/2}`; Dreiecke `≤ (2h)^{3/2}/6` | trägt |
| 6.2–6.3 | `N·P̄ ≤ C(k,2)(qd + d²)`; Markov-Menge `G`, Jensen für `x^{−1/3}`, `f^{4/3}`; Konstante `(27/16)^{1/7}` | trägt |
| 7.1 | `H = Σ min(m,b) + Σ (m−b)_+`; großer Teil nur auf Dreiecken des Graphen `{δ_ij(r) > b}`, Summand `≤ d` | trägt |
| 7.2 | `(q+δ)min(δ,b) ≤ (q+b)δ`, `(q+δ)1_{δ>b} ≤ (1 + q/b)δ` | trägt |
| 7.3–7.4 | drei Markov-Mengen (`1 − 3ε`), `L`; `b = q^{21/20}`, `ε = q^{−1/100}`; Fehlerterme `q^{141/100}`, `q^{193/100}` = `o(q²)`; `C_b ~ d/(2q)`; `d⁵ ≥ (9/4 − o(1)) q⁷`; Widerspruchsargument für den liminf | trägt |

Hinweis zu §4: Die dort genannte Nebenfolgerung „kein solches CA mit `d = 0`“ ist für ungerades `q` richtig, aber bekannt (Nichtexistenz eines `(q+2)`-Bogens).

## 2. Methodengrenze: fraktionale Gegenkonstruktion (Nachtrag ChatGPT)

Setze `m = ⌈4√q⌉`, `d = qm`, Überschüsse nur auf gleichen Symbolen: `e_i(a) = m`, `δ_ij(a,a) = m`, `m_J(a,a,a) = m`, sonst 0. Zeilentyp: ein Symbol an `L` Stellen, übrige Stellen paarweise verschieden; Lage, Symbol und Rest gleichverteilt. Dann `S = km`, `P = m·C(L,2)`, `R = C(L,3)`, `H = m·C(L,3)`.

Geprüft:

- Konsistenz: `Σ_c n_J(a,b,c) = n_ij(a,b)` (`q + m` bzw. `q`), `Σ_b n_ij = q² + m`, `N = q³ + qm`.
- Wegen Symbol- und Spaltensymmetrie sind alle Projektionen auf ≤ 3 Spalten genau dann exakt, wenn `E[(L)₂] = (k)₂(q+m)/(q²+m)` und `E[(L)₃] = (k)₃(1+m)/(q²+m)` gelten; die Muster „zwei gleich“ und „alle verschieden“ folgen aus den Randsummen.
- Exakt gelöst (rationale Arithmetik) mit `L ∈ {⌊¾√q⌋, 2⌊√q⌋, 12⌊√q⌋}`: alle drei Gewichte positiv, und `H ≥ A_q − S/2` auf jedem Zeilentyp, für `q = 151, 1001, 10001, 100001`.

**Folgerung (B):** Aus (4.1) zusammen mit allen Ein-, Zwei- und Dreispalten-Projektionsbedingungen (und Nichtnegativität) folgt keine Schranke jenseits von `d ≈ 4q^{3/2}`. Die Methode K1–K3 reicht also höchstens bis Exponent `3/2`; K3 (`7/5`) liegt knapp darunter. Für mehr muss Information genutzt werden, die (4.1) verliert: die lokale Parität (P) je Schnitt (sie nutzt Ganzzahligkeit, die fraktional verloren geht), Ganzzahligkeit der Zeilen, oder Projektionen auf ≥ 4 Spalten.

## 3. Nicht geprüft

Optimalität der Exponenten innerhalb der Relaxation (zwischen `7/5` und `3/2`); Neuheit; ChatGPTs Regressionstests (§8.2) nicht neu ausgeführt.

## 4. Nachtrag 04.12.: lokale Parität an der Methodengrenze

Gegenstand: [`R1_LOKALE_PARITAET_GRENZE.md`](R1_LOKALE_PARITAET_GRENZE.md) (ChatGPT, 03.12.). **Ergebnis: kein Fehler gefunden, Belegart B** (als Aussage über die Relaxation §5.1 dort).

Geprüft: Gewichte `128/135, 1/20, 1/540` und `E X⁴ = 79/2`; `π_q = E[(L)₄] / ((k−3)·E[(L)₃]) ~ (79/8) q^{−1/2}`; `D = m·n_σ` und `E = m·C(n_σ,2)` (Paarüberschuss in `X` ist `m_{\{j,i,ℓ\}}(σ, r_i, r_ℓ)`); (LP+) aus `4T ≥ q − 1/q − 2D + (2 + 2/q)E`; jedes echte CA erfüllt die Relaxation (Zählmaß der anderen Zeilen); Maßzeuge mit Masse `m`; Grenzwerte `9/8` und `79/16`. Kontrollcode ausgeführt, Werte gleich §6 (bis `q = 1 000 001`).

Wichtig ist §4.2: Die wörtliche fraktionale Zählung verletzt `Σ_σ T ≤ H(r)` um den Faktor `Θ(q)`. Ein fraktionales Array kann eine Zeile nicht als Vertreter ihrer eigenen Tripel abziehen. Darin steckt genau die Information, die ein ganzzahliges Array mehr hat.

**Folgerung:** Auch die einzelnen Paritätsungleichungen (mit `E`-Term) überwinden die Grenze `3/2` nicht, solange die Vergleichszeilen je Tripel getrennt modelliert werden. Weiter kommt nur, wer die gemeinsame Realisierung der Vergleichszeilen über verschiedene Tripel (Projektionen auf ≥ 4 Spalten) oder die Ganzzahligkeit wirklich nutzt.
