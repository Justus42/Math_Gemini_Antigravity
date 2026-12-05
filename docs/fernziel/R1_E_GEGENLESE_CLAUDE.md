# Gegenlese R1-E „Schwere Zellen“ (`docs/fernziel/R1_E_GEGENLESE_CLAUDE.md`)

**Stand:** 05.12.2026, Claude (Opus), Prüfer; Entwickler ChatGPT. Bezug: [`R1_E_SCHWERE_ZELLEN.md`](R1_E_SCHWERE_ZELLEN.md). Kein Neuheitsanspruch.

## Ergebnis

| Teil | Urteil | Belegart |
|---|---|---|
| E1 (Anhäufung) | trägt. Jede für **alle** echten Arrays gültige obere Schranke an das rohe `M` ist gleichwertig zu `Δ = Ω(q²)`; Auftragsziel R1-E war so falsch quantifiziert (Fehler des Auftrags, Claude). Sinnvoll nur für zeilenminimale Arrays oder für eine getrimmte schwere Masse. | B |
| E3 (Reinheitslemma) | trägt, Zeile für Zeile nachgerechnet (s. u.). | B |
| E5 (`Ω_loc > 0` für alle ungeraden `q ≥ 3`) | trägt. | B |
| E2 (erweiterte Gegenzeugen) | plausibel; LP+-Erhalt nicht neu nachgerechnet. Aussage wird nicht gebraucht, E1 trägt allein. | C |
| E4, E6, E7 | E4 folgt aus E3. E6 nicht vollständig geprüft; Lücke von ChatGPT selbst als D markiert. | C/D |
| E8, E9 (Rechnungen) | nicht neu ausgeführt. | Rechnung (fremd) |

## Prüfnotizen E3

- `G = qI + 11ᵀ + e vvᵀ`: Replikation von `(i, a)` ist `n_i(a) + 1 = q + 1 + e·[a = b_i]` (Randsumme der Paarzahlen); Paare in derselben Gruppe und mit `∞` nur über Gruppenblöcke. Stimmt.
- `G₀⁻¹ = (I − J/(q+1)²)/q` wegen `q + p = (q+1)²`; `vᵀG₀⁻¹v = 1`, `x_sᵀG₀⁻¹v = (h_s − 1)/q`, `x_sᵀG₀⁻¹x_t = (ℓ_st − 1)/q`; Sherman–Morrison mit `c = e/(1+e)`. `K = I − XᵀG⁻¹X` ist der Projektor auf `ker X`. (E3.2) stimmt.
- Schritt 1: Zwei `h = 0`-Zeilen teilen höchstens einen Punkt (Paarzahl 1 außerhalb `S`); `ℓ = 0` verletzt Cauchy–Schwarz für PSD. Also gleiche Spalten von `K`.
- Schritt 2: `h = 1` ⇒ `K_uu = 0` ⇒ Spalte null ⇒ `ℓ = 1` zu allen Blöcken.
- Schritt 3: Durch gewöhnliches `z = (i, a)`, `a ≠ b_i`, gehen genau `q` Zeilen (`n_i(a) = q`); jedes `b_l` (`l ≠ i`) genau einmal mit `z`. Summe der `h` = `q`.
- Schritt 4: Gleiche `K`-Spalten ⇒ `ℓ_us` konstant über alle `h = 0`-Blöcke; ein von `s` disjunkter Block hat kein gewöhnliches Punkt (sonst Schritt 3), ist also `b`. Zählung `q(q+1)` treffende von `q² + q + e` anderen Blöcken: genau `e` Kopien.
- Schritt 5: ohne `h = 0`-Block ist jede Zeile mit `h ≥ 2` gleich `b`; Zelle `(b_i, b_l)` gibt genau `e + 1` Kopien.

## Prüfnotizen E5

- Diagonale Version: nichtkonstante Tripel haben ein ungleiches Paar, also `m_J = 0`; konstante `m_J(a,a,a) = m(a)`. Der Schnitt `j = a` erfüllt E3 mit `b = (a, …, a)`; E3 liefert `m(a)` Kopien des global konstanten Wortes. Entfernen trifft nur konstante Tripel: `OA(q³; 3, q+2, q)`, für ungerades `q` unmöglich (Hyperoval-Parität in der aus dem Schnitt gebauten projektiven Ebene; Argument geprüft).
- Permutationsversion: Randsummen geben Bijektionen der positiven Träger mit Gewichtserhalt; positives `m` erzwingt `π_il = π_jl ∘ π_ij` auf den Trägern; spaltenweise Umbenennung erhält die CA-Eigenschaft. Stimmt.
- **Reichweite:** E5 betrifft echte CAs (`m(a) ≥ 0`). Der allgemeinere starre Fall `𝒟(q, m)` mit `m(a) = −1` (Zeilen fehlen, R1-D) wird von E3 nicht erfasst (Schnitt mit `q² − 1` Zeilen) und bleibt für `q ≥ 7` offen.

## Folgen für die Tafel

- R1, Zeile „Grenzfall `Ω = 0`“: für echte CAs jetzt **alle ungeraden `q ≥ 3`**, B (Beweis ChatGPT, Gegenlese Claude). Exakte Überdeckung mit fehlenden Zeilen (`𝒟(q, m)`, `m(a) = −1`) ab `q = 7` weiter offen.
- R1, Untergrenze superlinear: unverändert (`q^{7/5}`).
- Neue Ansatzzeile R1-E, geparkt: fehlt ein quantitatives Stabilitätslemma (E6-Lücke) für zeilenminimale Arrays.
