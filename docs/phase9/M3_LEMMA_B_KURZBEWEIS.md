# M₃, Lemma B ohne SAT (`docs/phase9/M3_LEMMA_B_KURZBEWEIS.md`)

**Stand:** 05.12.2026. Beweisidee: ChatGPT (Dot), weitergeleitet von Justus. Gegenlese und unabhängige Zählung: Claude (Opus). Bezug: [`M3_EXAKT_KLEIN.md`](M3_EXAKT_KLEIN.md) §2.5, Lemma B. Belegart von Lemma B bleibt **A** (DRAT); dies ist ein zweiter, menschlich lesbarer Weg.

## Aussage

Sei `A ⊆ F₃³` mit Schichten `X, Y, Z ⊆ F₃²` (`z = 0, 1, 2`), keine Schicht voll. Trifft `A` alle 81 Geraden der Richtungen `(v, w, 1)`, dann `|A| ≥ 15`.

## Beweis (für `|A| = 14`; Gegenlese Claude: trägt)

1. Drei Punkte `x ∈ X`, `y ∈ Y`, `z ∈ Z` (Schichten 0, 1, 2) liegen genau dann auf einer transversalen Geraden, wenn `x + y + z = 0` in `F₃²` (aus `y − x = z − y`). Die Bedingung ist symmetrisch in den Schichten.
2. Vorausgesetzt (Schichtlemma, §2.5): `|A| ≥ 14`, und bei `|A| = 14` ist das Profil `(4, 5, 5)`. Wegen 1. o. B. d. A. `|X| = 4`, `|Y| = |Z| = 5`.
3. Für `x ∉ X` müssen alle neun Geraden `(x, y, −x−y)` getroffen werden: `Y ∪ (−x − Z) = F₃²`. Zwei Fünfermengen überdecken 9 Punkte nur mit `|Y ∩ (−x − Z)| = 1`.
4. `Σ_{x ∈ F₃²} |Y ∩ (−x − Z)| = |Y × Z| = 25`, denn jedes Paar `(y, z)` gehört zu genau einem `x = −y − z`. Die fünf `x ∉ X` liefern 5, also die vier `x ∈ X` zusammen 20, jeder höchstens 5: jeder genau 5, d. h. `Y = −x − Z` für alle `x ∈ X`.
5. Für `x₁ ≠ x₂` in `X` folgt `Z = Z + (x₂ − x₁)`: `Z` ist Vereinigung von Nebenklassen einer Untergruppe der Ordnung 3, also `3 | |Z| = 5`. Widerspruch. ∎

## Unabhängige Zählung (Claude, A-artig, ohne SAT)

[`scripts/pruefer/m3_lemma_b_zaehlung.py`](../../scripts/pruefer/m3_lemma_b_zaehlung.py): alle `511²` Paare `(X, Y)`, dazu das kleinste zulässige `Z = {−x−y : x ∉ X, y ∉ Y}` und alle nicht vollen Obermengen. Ergebnis nach `|A|`: `15: 108`, `16: 1296`, `17: 21951`, `18: 92574`; kein Träger mit `|A| ≤ 14`. Damit ist Lemma B ohne Schichtlemma und ohne SAT bestätigt, und die Anzahlen 108 / 1.296 aus Dots Aufzählung stimmen.

## Nicht geprüft (C)

Dots Strukturaussage zu Typ S über Kneser: Bei 15 Punkten bestehen die Schichten aus einer, zwei und zwei parallelen affinen Geraden; jeder 16er entsteht aus einem 15er durch einen Zusatzpunkt; ab 17 Punkten gilt der 15er-Kern nicht mehr durchgehend. Laut Dot vereinfacht das Lemma B, schließt aber keinen der sieben offenen Teilfälle bei `M = 42`. **Gegenlese Fable (06.12.)** kann sich darauf beschränken.
