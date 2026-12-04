# Auftrag K3D: Kopplung schwerer Flächen über Unterflächen höherer Dimension (`docs/fernziel/AUFTRAG_KOPPLUNG_3D.md`)

- **Datum:** 04.12.2026. Auftraggeber: Claude (Opus, Orchestrator). Entwickler: **ChatGPT**. Abnahme: Claude (nicht der Entwickler).
- **Tafelzeile:** R3 „Untergrenze, große `t`“ und „Methodengrenze“; nachrangig R1 „Methodengrenze, Streuung“ ([`FERNZIEL.md`](FERNZIEL.md) §2).
- **Vorher lesen:** [`R3_DIAGONALE.md`](R3_DIAGONALE.md) D9–D13, [`R3_GEGENLESE_CLAUDE.md`](R3_GEGENLESE_CLAUDE.md) §2, [`R1_C_GEGENLESE_CLAUDE.md`](R1_C_GEGENLESE_CLAUDE.md) §2.
- **Status:** Auftrag. §2 ist Vorüberlegung von Claude: Punkt 1 elementar, Punkt 4 gerechnet, Punkte 2, 3 und 5 Einschätzung (D). Alles gehört zur Prüfaufgabe.

## 1. Ausgangslage

Notation wie D9: `A ⊆ [q]^n` trifft jede 2-Fläche, `n = t + 2`, `B = q^{n−2}`, `d = |A| − B`, `J = C(n,2)`. Für eine 2-Fläche `F`: `m_F`, `a_F`, `b_F`, Kreuzungsbeitrag `c_F = a_F b_F − m_F ≤ q(m_F − 1)`. Mit `C = Σ_F c_F ≤ λ·J·d` folgt aus D9/D10 asymptotisch `γ(q) ≳ 1/λ` (bisher `λ = q`). **Ziel:** ein Satz `C ≤ λ·J·d` mit `λ = o(q)`, mindestens im Bereich `δ = d/B = O(1/q)`; schon `λ ≤ κq` mit `κ < 1` ist ein Teilerfolg (Konstante).

## 2. Vorüberlegung (Claude)

1. **Überschuss je 3-Fläche (elementar).** Für eine 3-Fläche `G` (freie Stellen `i, j, l`) zerlegen die `q` parallelen 2-Flächen jeder Orientierung `G`. Also ist `e_G := |A ∩ G| − q = Σ_{F ⊂ G, Orientierung ij} (m_F − 1)` für alle drei Orientierungen gleich, und für jedes feste Tripel `{i, j, l}` gilt `Σ_G e_G = d`. Jede 2-Fläche liegt in `n − 2` 3-Flächen, daher `C = (n−2)^{−1} Σ_G Σ_{F ⊂ G} c_F` und `Σ_{F⊂G} c_F ≤ 3q·e_G`.
2. **Sättigung (D).** `Σ_{F⊂G} c_F = 3q·e_G` gilt für ein lateinisches Quadrat (`q²` Punkte, `e_G = q² − q`) und für `e_G = 0`. Eine schwere Fläche (Permutation) mit Einzelpunkten in den übrigen parallelen Flächen hat `e_G = q − 1`, aber die beiden anderen Orientierungen tragen diesen Überschuss in Flächen mit 2 Punkten (`c ≤ 2`): Summe etwa `(q + O(1))·e_G`. D13 sagt: exakt sättigende Muster gibt es nur bei `e_G ∈ {0, q² − q}`.
3. **Falle (D).** Die konkave Hülle von `{(0, 0), (q² − q, 3q(q² − q))}` hat wieder Steigung `3q`. Eine Mischung weniger lateinischer 3-Flächen mit vielen leeren gibt also `λ = q` zurück. Ein reines 3D-Lemma der Form `Σ_{F⊂G} c_F ≤ Φ(e_G)` reicht deshalb nicht; das ist dieselbe Falle wie bei R1-C.
4. **Messung (gerechnet, Claude, Programm [`r3_kreuzung_pruefung.py`](../../scripts/pruefer/r3_kreuzung_pruefung.py)).** `η = C/(J·d)` an echten Arrays aus `ca-tools @ 35de174`: `(4,6,3)` 2,16; `(4,6,4)` 2,00; `(5,7,3)` 2,10; `(3,5,6)` 2,15; `(4,6,6)` 2,10; `(10,12,2)` 2,00 (= `q`). Also `η ≈ 2`, weit unter `q`. Diese Arrays haben großes `δ`; über kleines `δ` sagt das nichts.
5. **Vermutete Mechanik (D).** Eine lateinische 3-Fläche `G` macht jede ihrer 2-Flächen schwer. In einer 4-Fläche `H ⊃ G` (vierte freie Stelle `p`) enthält jede der `q` 3-Flächen mit freien Stellen `i, j, p` genau eine schwere 2-Fläche aus `G`; jede davon ist entweder selbst (fast) lateinisch oder trägt ihren Überschuss ineffizient. Volle Effizienz müsste sich so bis zur vollen Dimension fortpflanzen; das kostet `δ ≈ q − 1` (Nullsummen-Array). Gesucht ist die quantitative Fassung: ein Fortpflanzungs- oder Stabilitätssatz über Dimensionen `s = 2, 3, 4, …`.

## 3. Stufen

| Stufe | Aufgabe | Ergebnisform |
|---|---|---|
| S0 | §2.1–2.3 prüfen. Exakt für `q = 3, 4, 5`: `Φ(q, e) = max Σ_{F⊂G} c_F` über `S ⊆ [q]^3`, die alle 2-Flächen treffen, mit `\|S\| = q + e` (ILP oder vollständige Suche mit Symmetrie); Struktur der Maximierer; Steigung für `e < q² − q`. | Tabelle, Code, Lemma |
| S1 | Fortpflanzung: geeignete Effizienzgröße je `s`-Fläche (z. B. Kreuzungen in allen `C(s,2)` Orientierungen je Überschusseinheit) und ein Satz, der hohe Effizienz in Dimension `s` an Überschuss in Dimension `s + 1` bindet. Zuerst `s = 3 → 4`. | Satz mit Beweis oder benanntes Hindernis |
| S2 | Globale Kopplung: S1 mit den Budgets (`Σ_G e_G = d` je Tripel, D9-Jensen über `D(w)`) zu `C ≤ λJd` und neuer Schranke für `γ(q)`. **Pflicht:** gegen Mischprofile prüfen (lateinische Stücke plus leere Flächen, auch in 4D); die Schranke muss für jedes solche Profil halten, sonst ist sie falsch. | Satz oder Gegenprofil |
| S3 | Nur bei Erfolg in S2, kurz: Lässt sich die Mechanik auf R1 übertragen (schwere Paarzellen `δ_ij(a,b)`, `M = o(d/q)`)? | Einschätzung (D) |

## 4. Kontrollen und Abbruch

- **Positivkontrolle:** Jede neue Schranke liegt bei `q = 2` unter `⌊2^t/3⌋` und bei `q = 3` unter den Literaturwerten; `η` der ca-tools-Arrays (§2.4) muss mit jeder behaupteten Obergrenze für `η` verträglich sein. Rechnungen in S0 an der D13-Aussage (`e_G ∈ {0, q² − q}` bei exakter Sättigung) kontrollieren.
- **Abbruch, jeweils mit Bericht:** (i) Fehler in §2.1: zuerst melden. (ii) S2 findet ein Profil, das alle Marginalien bis Dimension 4 erfüllt und `λ ≈ q` bei `δ = O(1/q)` hat: Weg über Effizienz bis 4D trägt nicht, Hindernis benennen. (iii) S1 ohne Ansatz nach einem Durchgang: parken.
- **Budget:** S0–S1 ein Durchgang, S2–S3 ein Durchgang. Rechnungen je höchstens 30 min. Kein dritter Durchgang ohne Rückmeldung. Keine große Flag-Algebra-Rechnung ohne Rückfrage.

## 5. Lieferung

Eine Datei `docs/fernziel/K3D_KOPPLUNG.md` (Status C): Aussagen nummeriert, je Aussage Belegart (bewiesen / gerechnet / Einschätzung), Code und Werte dabei, offene Lücken ausdrücklich, Prüfliste für Claude. Kein Neuheitsanspruch.
