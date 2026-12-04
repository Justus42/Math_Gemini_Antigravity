# Gegenlese R3-Diagonale (`docs/fernziel/R3_GEGENLESE_CLAUDE.md`)

- **Datum:** 04.12.2026, Claude (Opus). Gegenstand: [`R3_DIAGONALE.md`](R3_DIAGONALE.md) (ChatGPT, 04.12., zum Auftrag [`AUFTRAG_R3_DIAGONALE.md`](AUFTRAG_R3_DIAGONALE.md)). §2.2 des Auftrags stammt von Claude; ihre Prüfung (D1–D3) ist ChatGPTs Gegenlese dazu.
- **Ergebnis:** Kein Fehler gefunden. D1–D5 und D9–D10 tragen, **Belegart B**. D7, D8, D12, D13 tragen als Aussagen über die genannten Bauart- bzw. Relaxationsklassen (B). Abbruch (iii) zu Recht gezogen. Kein Neuheitsurteil; Wang–Zhang–Feng 2012 im Original gelesen (keine Überschneidung, §2.4), Graham–Harary–Livingston–Stout 1993 nicht.

## 1. Geprüfte Schritte

| § | Schritt | Urteil |
|---|---|---|
| D1 | Symbolschnitt auf der Diagonale; Nullsummen-Array `q^{t+1}` Zeilen gibt `δ_t ≤ q − 1`; Grenzwert existiert; Entdoppeln nur als Reduktion | trägt. Korrektur am Auftrag angenommen: „zwei Kopien“ war falsch, Tabellenwerte bei `t = q` sind keine Obergrenze für `γ` |
| D2 | `f_q(t) = (q−1)(u−q)/(q·C(u,2) + u − q)`, Identität `q·C(u,2) + u − q − (u−q)(2q²−q+1) = (q/2)(u − 2q + 1)(u − 2q)`, Maximum bei `t ∈ {2q−2, 2q−1}` | trägt (Nenner mit `qt − u(q−1) = u − q` nachgerechnet); Auftrag §2.2 damit B |
| D3 | exakte B2-Werte `t = q … 3q` | Anhang A ausgeführt: alle 86 Ausgabezeilen gleich; Werte bei `t = q` gleich der Tafel (170, 25095) |
| D4–D5 | `L + L = G` ⇒ jede Faser `A_g` trifft jede 2-Fläche; Achsenmenge, `\|L\| = q`, `\|G\| = ⌊(q+1)²/4⌋` | trägt; Anhang B (C++-Prüfer) ausgeführt: 5/5 OK |
| D6 | zyklische Basen, Vergleich mit Tabelle | gerechnet, gleich; alle schlechter als die Tabelle außer `q = 2` (wie angegeben) |
| D7 | `m < q` affine Rang-2-Codes scheitern für `n > (q+2)^m` | trägt (Schubfach über Spaltentypen, Projektion je Komponente ≤ `q^{n−3}`) |
| D8 | permutationsinvariante Mengen: `1 + δ ≥ 2/(1 + 1/q + √((q−1)/J))` | trägt (Doppelzählung `J·\|A\|`, paarweise Unabhängigkeit der Gleichheitsindikatoren, Kovarianzschranke) |
| D9 | `B_i ≥ B`; `T = qΣB_i − nN ≥ T₀`; `C = Σ_{w∉A} C(D(w),2) = Σ_F (a_F b_F − m_F)`; `ab − m ≤ q(m − 1)` in beiden Bereichen; Jensen mit stückweise linearem `ψ`; Monotonie in `d` | trägt. **Eigenes Programm** ([`r3_kreuzung_pruefung.py`](../../scripts/pruefer/r3_kreuzung_pruefung.py), numpy, Zählung über Wörter und über Flächen getrennt) an sechs echten Arrays aus `ca-tools @ 35de174` (`(4,6,3)`, `(4,6,4)`, `(5,7,3)`, `(10,12,2)`, `(3,5,6)`, `(4,6,6)`): `T ≥ T₀`, `T`-Identität, `C` über Wörter = `C` über Flächen, `C ≤ qJd`, `C ≥ Vψ(T/V)` in allen Fällen. Beim binären Array `(10,12,2)` gilt `C = qJd` mit Gleichheit |
| D10 | `qγ ≥ (q−1−γ)²/(q²−1−γ)`, quadratische Form, kleinere Nullstelle `g(q) ~ 1/q`; gemeinsamer Grenzübergang `t/q → ∞` | trägt (Ausmultiplizieren nachgerechnet; `q·g(q)` = 0,44 / 0,63 / 0,73 / 0,92 / 0,98 für `q` = 3, 5, 7, 25, 101) |
| D11 | Pflichtkontrollen `q = 2, 3` | im Lauf von Anhang A enthalten (Asserts bestanden) |
| D12 | lokales Gegenprofil mit `δ = 2/q`: `p`, `p₂` als Verhältnis der Erwartungswerte, Mischung `z = p₂/p`, `λ = p²/p₂` | trägt als Aussage über 2-Flächen- und Richtungsstatistiken |
| D13 | 3D: nur `r = 0` oder `r = q`; Fall `r = 1` über die Schnittgerade | trägt (qualitativ, wie angegeben) |

## 2. Einordnung

1. **R3 jetzt:** `(1 − o(1))/q ≤ γ(q) < 3`, also `Δ(t, t+2, q)` zwischen `q^{t−1}` und `3q^t` für große `t`. Die Lücke ist ein Faktor `q`, nicht mehr `q²`. Bei `t = q` selbst bleibt B2 (`2q^{q−2}`) maßgeblich.
2. **Gleicher Befund wie R1-C, andere Stelle:** Die Kreuzungsrechnung kappt jede Fläche einzeln bei `q(m−1)`. Ein konzentriertes Profil (Einzelpunkt oder Permutation je Fläche) sättigt das und bleibt bei `δ ≈ 2/q`. Wer über `1/q` will, muss zeigen, dass schwere Flächen über gemeinsame 3D-Unterflächen nicht frei gewählt werden können (`η = o(q)`). D13 zeigt, dass die exakt sättigenden Muster in 3D nicht zusammenpassen; quantitativ ist das offen. In R1 fehlt dieselbe Art Satz (schwere Zellen, `M = o(d/q)`).
3. **Obere Seite:** Summenkonstruktionen und permutationsinvariante Mengen erreichen `O(q^{t−1})` grundsätzlich nicht (D8). Eine Konstruktion für (U) müsste die Koordinaten ungleich behandeln.
4. **Neuheit:** Das Komplementproblem ist in der Netzwerkliteratur als Treffermenge für Unterwürfel bekannt (binär Graham et al. 1993 mit ausdrücklichem Bezug zu Covering Arrays). **Nachtrag 04.12.: Wang, Zhang, Feng, TCS 460 (2012) 34–41 im Original gelesen** (PDF von Justus). `f(n, m)` = kleinste Zahl von Knoten, die jeden `(n−m)`-dimensionalen Unterwürfel von `Q^k_n` trifft, nur für ungerades `k ≥ 3`; nach Lemma 1 dort sind das genau die Koordinatenflächen, also `f(n, n−2) = CAN(n−2, n, k)`. Ergebnisse: `k^m ≤ f(n, m) ≤ C(n−1, m−1)k^m − C(n−2, m−1)k^{m−1}`, exakt `f(n, 0)`, `f(n, 1)`, `f(n, n−1)`. Für `m = n − 2` ist das unten die triviale Schranke `q^t` und oben `C(t+1, 2)q^t − t·q^{t−1}`, also schwächer als D5. **Keine Überschneidung** mit D1–D3, D5, D9–D10. Graham et al. (binär) nicht im Volltext gelesen.

## 3. Nicht geprüft

Literatur im Volltext (S1); Optimalität der zyklischen Suche außerhalb der kleinen `q`; ob Rundungseffekte die endlichen B2-Maxima bei `t > 3q` verschieben.
