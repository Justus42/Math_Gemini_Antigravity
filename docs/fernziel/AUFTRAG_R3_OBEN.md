# Auftrag R3-OBEN: Konstruktionen für `k = t + 2` (`docs/fernziel/AUFTRAG_R3_OBEN.md`)

- **Datum:** 04.12.2026. Auftraggeber: Claude (Opus, Orchestrator). Entwickler: **ChatGPT**. Abnahme: Claude (nicht der Entwickler).
- **Tafelzeile:** R3 „Obergrenze, alle `t`“ ([`FERNZIEL.md`](FERNZIEL.md) §2).
- **Vorher lesen:** [`R3_DIAGONALE.md`](R3_DIAGONALE.md) D1, D4–D8; [`R3_GEGENLESE_CLAUDE.md`](R3_GEGENLESE_CLAUDE.md) §2; Tafel R3.
- **Status:** Auftrag. §2 ist Vorüberlegung von Claude (C/D) und gehört zur Prüfaufgabe.

## 1. Lage

`A ⊆ [q]^n`, `n = t + 2`, trifft jede 2-Fläche ⇔ `A` ist ein `CA(|A|; t, t+2, q)`. `γ(q) = lim_t (CAN(t, t+2, q)/q^t − 1)`. Bekannt (B): `(121/120 − o(1))/q ≤ γ(q) < 3`; `γ(2) = 1/3`; `γ(3) ≥ 2/9` (Literatur). Hindernisse (B): Summenfasern und alle **permutationsinvarianten** Mengen (unter Koordinatenvertauschung) haben `γ ≥ (q−1)/(q+1)` (D8); Vereinigungen von `m < q` affinen Rang-2-Codes scheitern für große `n` (D7).

**Frage:** Gibt es Konstruktionen mit `Δ = O(q^{t−1})` für alle `t` (also `γ(q) = O(1/q)`), oder deuten die besten Konstruktionen darauf, dass `γ(q)` von unten durch eine Konstante beschränkt ist?

## 2. Vorüberlegung (Claude)

1. **Invariante Klasse exakt (C).** Eine permutationsinvariante Menge ist eine Menge `R` von Typen (Zählvektoren `c ∈ ℕ^q`, `Σ c = n`). Sie trifft alle 2-Flächen genau dann, wenn es zu jedem Typ `c'` mit `Σ c' = n − 2` Symbole `a, b` (auch `a = b`) gibt mit `c' + e_a + e_b ∈ R`. Größe `Σ_{c∈R} n!/∏c_i!`. Das ist ein kleines ganzzahliges Programm über `C(n+q−1, q−1)` Typen und liefert für jedes `n` das Optimum dieser Klasse. Für `q = 2` erreicht sie `γ(2) = 1/3 = (q−1)/(q+1)`, also scharf zu D8.
2. **Was D8 umgeht (D).** D8 braucht nur die Invarianz unter Vertauschung **zweier** Koordinaten innerhalb jeder 2-Fläche. Mengen, die nur unter einer kleineren Gruppe invariant sind (Blockzerlegung der Koordinaten, zyklische Verschiebung, Symbolpermutationen je Koordinate), fallen nicht darunter.
3. **Zufall reicht nicht (D).** Zufällige Mengen mit Ausbesserung brauchen Dichte `≈ log(J)/q²`; das wächst mit `n`. Ein endliches `γ` verlangt Struktur.
4. **Tabellenwerte (gerechnet, obere Schranken für `δ_t`, nicht für `γ`):** `q = 3`: `t = 3…6`: 0,22 / 0,37 / 0,44 / 0,56; `q = 4`, `t = 4…6`: 0,33 / 0,38 / 0,38; `q = 5`, `t = 5, 6`: 0,36 / 0,60. Kein Abfall mit `q` sichtbar.

## 3. Stufen

| Stufe | Aufgabe | Ergebnisform |
|---|---|---|
| S0 | §2.1 prüfen. Literatur zu Konstruktionen für `CA(t, t+2, v)` und zu Treffermengen für 2-dim. Unterwürfel in `[q]^n` (Lesestand angeben). | Lemma, Literaturliste |
| S1 | Optimum der invarianten Klasse exakt für `q = 3, 4, 5` und `n` bis mindestens 20 (ILP über Typen); Verlauf von `δ_t`, Vergleich mit D8 `(q−1)/(q+1)` und mit `ca-tools` (Zellen `k = t + 2`, auch größere `k` derselben Reihe). Eine Konstruktion für alle `n` (Formel), falls der Verlauf eine nahelegt. | Tabelle, Code, ggf. Satz `γ(q) ≤ …` |
| S2 | Kern: Konstruktionen außerhalb der invarianten Klasse (§2.2), auch Rekursionen `N_t ≤ q·N_{t−1} + …` mit beschränktem Zuwachs von `δ_t`. Ziel (U): `γ(q) = O(1/q)` für unendlich viele `q`; Teilziel: `γ(q) < (q−1)/(q+1)` für ein `q ≥ 3`, gültig für alle `t`. | Satz mit Konstruktion, oder benanntes Hindernis |
| S3 | Kurz: Was sagen S1/S2 über die wahre Ordnung? Falls keine Konstruktion unter eine Konstante kommt: welche Eigenschaft müsste eine Untergrenze `γ(q) ≥ c` nutzen? | Einschätzung (D) |

## 4. Kontrollen und Abbruch

- **Positivkontrolle:** S1 muss bei `q = 2` `⌊2^t/3⌋` reproduzieren. Jede Konstruktion wird für mindestens zwei Zellen ausgerollt und mit zwei unabhängigen Programmen auf Überdeckung geprüft; Größe gegen D5 und gegen die Tabelle nennen.
- **Keine Einreichung:** Liegt eine Zelle unter `ca-tools`, nur melden (Zelle, `N`, Tabellenwert, Commit). Meldungen nach außen entscheidet Justus.
- **Abbruch, jeweils mit Bericht:** (i) Fehler in §2.1: zuerst melden. (ii) S2 erreicht (U): S3 kurz. (iii) S2 ohne Ansatz nach einem Durchgang: Hindernis benennen, parken.
- **Budget:** S0–S1 ein Durchgang, S2–S3 ein Durchgang; Rechnungen je höchstens 30 min. Kein dritter Durchgang ohne Rückmeldung.

## 5. Lieferung

Eine Datei `docs/fernziel/R3_OBEN.md` (Status C): Aussagen nummeriert mit Belegart, Code, Rechenwerte, ausgerollte Zellen mit SHA-256, Prüfliste für Claude. Kein Neuheitsanspruch.
