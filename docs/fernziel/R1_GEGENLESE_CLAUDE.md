# Gegenlese R1: lineare Untergrenze für `CAN(3, q+2, q)` (`docs/fernziel/R1_GEGENLESE_CLAUDE.md`)

- **Datum:** 03.12.2026, Claude (Opus). Gegenstand: [`R1_CKRS_UNGERADE_SEKANTEN.md`](R1_CKRS_UNGERADE_SEKANTEN.md) (ChatGPT, 03.12.), Aussagen (R1a) und (R1b). Entwickler ≠ Prüfer.
- **Ergebnis:** Kein Fehler gefunden. (R1a) und (R1b) gelten für jedes ungerade `q ≥ 3` und beliebige Covering Arrays. **Belegart B**, mit einer externen Stütze (Füredi 1989, Thm. 2.1), die CKRS 2010 an derselben Stelle benutzen; Füredis Beweis selbst nicht nachgelesen. Kein Neuheitsurteil (wartet auf die Literaturkarte).

## Geprüfte Schritte

| § | Schritt | Urteil |
|---|---|---|
| 2.1 | `n_σ ≥ q²` für jeden Symbolschnitt; `Σ(n_σ − q²) = d`; bei `d < 2q` ein Schnitt mit `q²` oder `q² + 1` Zeilen | trägt |
| 2.2 | Punkte `∞ ∪ I × V` (`q² + q + 1`), Blöcke `L_r` und `G_i` (Größe `q + 1`), alle Paare gedeckt; Fall 1: Paarzählung exakt, also symmetrisches 2-Design = projektive Ebene; Fall 2: Duplikat → Fall 1, sonst Füredi | trägt (Füredi als Literatur) |
| 2.2 | `G_i` müssen in der Ebene liegen (einziger Block mit `{∞, (i,a)}`), also stammen `q²` Geraden aus Zeilen; `E` ist `OA(q²; 2, q+1, q)` mit Index 1 | trägt |
| 3 | `|S| = q + 2` ungerade ⇒ jeder äußere Punkt auf ungerader Sekante; `o ≥ q`; `a₁ = Σ_{i≥3} i(i−2)aᵢ`; `i(i−2) + 1_{i ungerade} ≤ 4·C(i,3)` (Gleichheit bei `i = 3`); also `T ≥ ⌈q/4⌉`. Nur Inzidenzaxiome, keine Desargues-Annahme | trägt, nachgerechnet |
| 4.1 | Objekte `(J, u)`; `E` deckt je `J` genau `q²` verschiedene; fehlend `B·Q` | trägt |
| 4.2 | Geraden durch `∞` treffen `S_r` in genau 2 Punkten; kollineare Tripel ⇔ Übereinstimmung von `r` mit einer `E`-Zeile auf 3 Spalten; verschiedene Tripel ⇔ verschiedene `J` | trägt |
| 4.3 | `B·Q ≤ (Q + d)(B − L)` ⇒ `d ≥ ⌈QL/(B − L)⌉` bei `d < 2q`, sonst `d ≥ 2q` | trägt |
| 4.4, 5 | (R1a) = `(3q − 1)/2`; Tabellenwerte `q = 3 … 35` unabhängig nachgerechnet, gleich §5 | trägt |

**Probe:** Mit `L = 2` reproduziert dieselbe Zählung genau die CKRS-Werte (11 für `q = 7, 9`, 12 ab `q = 11`). Das stützt die Übertragung in §4.

## Zusatz (Belegart C, Entwickler Claude, Prüfung durch ChatGPT)

Existiert keine projektive Ebene der Ordnung `q`, so ist der Fall `d < 2q` unmöglich (§2.2 würde eine liefern), also `Δ_q ≥ 2q`. Nach Bruck–Ryser gilt das z. B. für `q = 21, 33` (`q ≡ 1 mod 4`, keine Summe zweier Quadrate): `Δ_21 ≥ 42` statt 35, `Δ_33 ≥ 66` statt 53.

## Hinweise

- Kleine Verschärfung ohne neues Argument: `L = max(⌈q/4⌉, 2)` für `q ≥ 5` (CKRS-Ovalschritt); ändert die Werte ab `q = 9` nicht.
- Füredi Thm. 2.1 sollte für eine Veröffentlichung im Original zitiert und der Wortlaut (Familie mit genau `n² + n + 2` Mengen) abgeglichen werden.
