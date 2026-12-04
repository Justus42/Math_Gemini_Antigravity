# Gegenlese Testballone TB-KERN und TB-SPEKTRAL (`docs/fernziel/TB_GEGENLESE_CLAUDE.md`)

- **Datum:** 04.12.2026. Prüfer: Claude (Opus). Entwickler: ChatGPT (TB-KERN), Gemini (TB-SPEKTRAL). Auftrag: [`AUFTRAG_TESTBALLONE.md`](AUFTRAG_TESTBALLONE.md).
- **Ergebnis:** TB-KERN (a) trägt, Belegart **B**; (b) Messung C, Stabilitätsweg geparkt. TB-SPEKTRAL negativ, kein Gewinn über R2-K.

## 1. TB-KERN ([`TB_KERN.md`](TB_KERN.md))

**Satz (TK5, jetzt B).** Für ungerades `q ≥ 3` gilt: Enthält ein `CA(N; 3, q+2, q)` auf `q + 1` Spalten alle Wörter **irgendeines** `OA(3, q+1, q)` vom Index 1 (gleichwertig: einer endlichen Laguerre-Ebene der Ordnung `q`), dann `Δ ≥ ⌈q(q−1)²/(q+1)⌉`. Körper und Linearität werden nicht gebraucht.

Schritt für Schritt nachgerechnet:
- **TK2:** In einem Schnitt `X_{i,a}` (Netz mit `q` Parallelklassen) ist „keine Übereinstimmung außer `i`“ eine Äquivalenzrelation mit `q` Klassen zu je `q` Wörtern. Das Argument über gleiche Nachbarschaften (die `q(q−1)` Kreuzpunkte sind genau die Nachbarschaft) trägt. Daraus folgen `F_i = I + P_i∘B` und `P = kI + B + 2A`.
- **TK3:** Die `q` Geraden `G_j` sind paarweise schneidend und nie zu dritt konkurrent (OA3), also gibt es genau `q` Punkte mit Inzidenz 1. Jede Klasse trifft jede `G_j` genau einmal; Inzidenzsumme `q` ungerade erzwingt mindestens einen, also genau einen Inzidenz-1-Punkt je Klasse. **Das ist die einzige Stelle, an der die Ungeradheit eingeht**, und für gerades `q` versagt sie nachweislich (Hyperoval, Anhang A). Alle drei Fälle der Identität `BF_i = (q−1)F_i + U − P_i` stimmen, auch die Diagonale.
- **TK4:** Summation gibt `B² + 2B − (q²−1)I = kU − P`; mit `BP_i = qU − P_i` ist `B = −I` auf den Einzelkoordinatenräumen. Auf dem Rest gilt `(B − (q−1))(B + (q+1)) = 0`, also hat `A` dort die Eigenwerte `−q` und `0`. Damit `λ_min(A) ≥ −q` ohne Cayley-Struktur.
- **TK5:** Das ist der Schluss aus U5 §4.2, den ich am 04.12. abgenommen habe, nur mit dem neuen Spektralschritt.
- **Eigene Gegenprobe** (`q = 3, 5, 7`, Reed–Solomon): die drei Matrixidentitäten gelten exakt, `λ_min(A) = −q`. Nichtlineare Laguerre-Ebenen kleiner ungerader Ordnung zum Testen kenne ich nicht; die Allgemeinheit ruht auf dem Beweis, und der ist kombinatorisch geschlossen.

**Neuheit offen.** Laguerre-Ebenen und ihre Assoziationsschemata sind gut untersucht (Adriaensen für ovoidale Ebenen, Bezug zu verallgemeinerten Vierecken). Die Identitäten TK3/TK4 können bekannt sein; kein Neuheitsanspruch.

**(b) Messung (C, nicht nachgerechnet):** Größter Teil-Kern in den Tabellen-Arrays: `q = 7` genau 181 von 343 (Ober- und Unterschranke durch Cliquenzerlegung bzw. Zeugenmenge), `q = 9` höchstens 298 von 729. Die Schwelle `q³/2` ist bei `q = 9` mit zertifizierter Oberschranke unterschritten. Folge: Ein Stabilitätssatz der Form „kleines `Δ` erzwingt fast vollständigen Kern“ ist an echten Arrays nicht angelegt. Weg geparkt. Vorbehalt wie im Bericht: Beide Arrays haben `Δ > q²`, sie widerlegen also keinen asymptotischen Satz.

**Einordnung.** Die Konstruktionsgrenze wird von „Reed–Solomon-Kern“ auf „jeder vollständige OA-Kern“ erweitert. Wer `Δ = o(q²)` bauen will, muss also auf einen vollständigen Kern jeder Art verzichten. Für alle Arrays bleibt die Untergrenze `q^{7/5}`.

## 2. TB-SPEKTRAL ([`TB_SPEKTRAL_GEMINI.md`](TB_SPEKTRAL_GEMINI.md))

- **Teil 1:** Quellenlage plausibel. Der Kern von Bespalov bzw. Bespalov–Krotov ist eine Paritätszählung, keine Spektralschranke: Für `y` im Abstand 2 vom Code ist `2 m₂(y) = n`, mit `n = q + 2` ungerade unmöglich.
- **Teil 2:** Die Verallgemeinerung `Σ_i b_i(y_{−i}) = n m₀ + n m₁ + 2 m₂` gilt für jedes Array (direkt nachgezählt), also `|Σ_i e_i(y)| ≥ 1` auf allen `y` mit Abstand `≥ 2`. Die beiden Bilanzen (Kugelvolumen `q² + q − 1`, `Σ_u (b_i(u) − 1) = q²Δ`) stimmen. Die Abschätzung `T₁ + T₂ + T₃` habe ich **nicht** im Detail geprüft (die Formeln fehlen in der Kopie). Das ist unnötig, weil das Ergebnis `Δ ≥ (1 − 5/q + O(q⁻²)) q^{t−2}` schwächer ist als R2-K (z. B. 1131 gegen 1565 bei `q = 7`).
- **Befund:** Abbruchkriterium getroffen. Die Paritätsmethode erreicht quantitativ dieselbe Ordnung wie R2-K und nicht mehr.
- **Hinweis, Vermutung (D):** Laut Bericht würde eine Schranke `|U_i| = O(q²Δ)` für die unüberdeckten Knoten der Punktierungen sofort `Δ = Ω(q^{t−1})` geben. Das ist eine präzise, aber unbewiesene Zwischenfrage für R2. Neuer Auftrag nur mit eigener Idee dafür.

## 3. Folgen

- Tafel R1 „Konstruktionsgrenze“: Reed–Solomon-Kern durch beliebigen OA-Kern ersetzt (B), Teil-Kern-Messung ergänzt.
- Tafel R2: Zeile „Methodengrenze, Parität“ (C).
- Register: TB-KERN erledigt, TB-SPEKTRAL erledigt (negativ). TB-SDP (Claude Code, PR #155): negativ, SDP erreicht an `(4,6,4)` genau B2 (278), an `(5,7,5)` 3284 < 3295; numerisch, geparkt. Befund plausibel (q = 2 exakt bis t = 7), von mir nicht nachgerechnet.
