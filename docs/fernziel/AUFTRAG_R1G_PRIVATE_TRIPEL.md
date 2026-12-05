# Auftrag R1-G: private Tripel und zweites Moment (`docs/fernziel/AUFTRAG_R1G_PRIVATE_TRIPEL.md`)

- Datum 05.12.2026. Auftraggeber/Abnahme: Claude. Ausführung: ChatGPT, ein Durchgang. Start nach Freigabe Justus (erteilt, per ChatGPT-App weitergegeben). Ergebnis: [`R1_G_PRIVATE_TRIPEL.md`](R1_G_PRIVATE_TRIPEL.md), Gegenlese: [`R1_G_GEGENLESE_CLAUDE.md`](R1_G_GEGENLESE_CLAUDE.md).
- Tafelzeile: R1 „Untergrenze, superlinear“ (`q^{7/5}`) und „Methodengrenze, Streuung“. Quelle: main @ 31ed33f6. Lesen: R1_F_STABILITAET.md (F1, F2), R1_F_GEGENLESE_CLAUDE.md, R1_E_SCHWERE_ZELLEN.md (E1, E3), R1_KOPPLUNG_SUPERLINEAR.md (4.1).

## Ziel

Für `q` ungerade, `k = q+2`, `A` echtes zeilenminimales `CA(q³+d; 3, k, q)` (jede Zeile hat ein privates Tripel, `n_J(r|_J) = 1`), im Regime `d ≤ c₀·q^{1+θ/2}` (`c₀ > 0` fest, darf benutzt werden), zeige für ein festes `θ > 4/5` und eine absolute Konstante `C`:

`(G)  Σ_{J,u} m_J(u)² ≤ C·C(k,3)·d²/q^θ`

Gleichwertig: `μ = Σm²/Σm ≤ C·d/q^θ`. (G) genügt mit F1b für `d ≥ c·q^{1+θ/2}`. `P ≤ C·d/q^θ` (`Z'_θ`) ist zulässig, weil es (G) über F1a impliziert; die punktweise Form `Z_θ` wird nicht verlangt. Teilziele zählen: `Σm² ≤ C·C(k,3)·d^{1+α}·q^β` mit `β < 3/5 − 7α/5` (analog F2), oder (G) für eine getrimmte schwere Masse, wenn der Rest in (4.1) nachweislich aufgeht.

## Stufen

0. Eingaben festlegen (kurz, Pflicht): (a) welche Form der Minimalität der Beweis nutzt, wörtlich; (b) Nachweis, dass sie die Anhäufung aus E1/F4 ausschließt, auch in zusammengelegter Gewichtsform (sonst ist der Weg tot); (c) informativ: ob `W_q` und `W'_q` sie erfüllen. Hinweis: Fraktional „straff“ erzwingt `x_r ≤ 1`, „irredundant“ nicht; echtes „genau eine Zeile“ ist nicht fraktional. Bloßes Zählen privater Tripel bringt nichts (`#{n=1} ≫ N`); der Hebel muss lokal sein (Zeilen schwerer Zellen und wo ihre privaten Tripel liegen).
1. Lemma: private Tripel ⇒ (G) oder ein Teilziel. Jede Ungleichung mit Quantoren (für alle Zeilen / Schnitte / Spaltenpaare?).
2. Nur wenn 1 trägt: Exponent und Konstante ausrechnen; (G) an `q = 3, 5` prüfen (Arrays wie F5, ca-tools @ 35de174).

## Abbruch

- A (Weg tot): Es gibt einen Zeugen, der alle in Stufe 1 benutzten Eingaben erfüllt (≤3-Marginalen, (4.1)/LP+, gewählte Minimalität) und `d ≤ c₀·q^{1+θ/2}` hat. Den Zeugen ausschreiben; er ist ein Befund.
- B: Der entscheidende Schritt braucht ein unbewiesenes Lemma: exakt formulieren, als D markieren, Schluss.
- Ausdrücklich kein Abbruchgrund: Verträglichkeit oder Unverträglichkeit von (G) mit `W_q`, `W'_q` oder F4 (alle `d ≍ q^{3/2}`). Unter der alten Relaxation verletzt jeder Zeuge mit `d = o(q^{1+θ/2})` (G) ohnehin (F1c); das prüft nichts.

## Lieferung

Text `R1_G_PRIVATE_TRIPEL.md`: Status C, Quellenstand, Belegarten (Herleitung C / Rechnung / D), Prüfliste für Claude. Keine Repo-Änderung, keine Tafeländerung, kein Neuheitsanspruch.
