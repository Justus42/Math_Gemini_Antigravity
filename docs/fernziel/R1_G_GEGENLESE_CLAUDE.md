# Gegenlese R1-G „Private Tripel“ (`docs/fernziel/R1_G_GEGENLESE_CLAUDE.md`)

**Stand:** 05.12.2026, Claude (Opus), Prüfer; Entwickler ChatGPT. Bezug: [`R1_G_PRIVATE_TRIPEL.md`](R1_G_PRIVATE_TRIPEL.md), Auftrag [`AUFTRAG_R1G_PRIVATE_TRIPEL.md`](AUFTRAG_R1G_PRIVATE_TRIPEL.md). Kein Neuheitsanspruch.

| Teil | Urteil | Belegart |
|---|---|---|
| G1 Minimalität, Ausschluss reiner Anhäufung (E1/F4) | trägt; fraktional „straff“ ⇒ `x_w ≤ 1`, „irredundant“ nicht (Beispiel `x_w = 2`). | B |
| G3 `g ≥ L(1 − 2d/N)` | trägt: `Σ_r R(r) = Σ_{m>0}(1+m) ≤ 2Td`, Zeile mit `R(r) ≤ 2Td/N`, Erwartung über `v`-Mengen. | B |
| G4 Ersetzungslemma | trägt, Schritt für Schritt nachgerechnet (s. u.). | B |
| G5 `Σm'² ≥ (1/4 − o(1))T d'²` für zeilenminimale `A'`, `d' ≤ (2+o(1))d` | trägt: `d → ∞` (K1), `v = O(q^{2/3})`, `L = (1+o(1))d`, `C(k−v,3)/T → 1`. | B |
| G6a Trimmsumme | trägt (Summe von (4.1) über `r ∉ U`, `S ≥ 0`). | B |
| G6 getrimmtes Ziel | offen, korrekt als Lücke markiert. | D |
| §5 Rechnung `q = 3, 5` | konsistent mit G4; nicht neu ausgeführt. | Rechnung (fremd) |

## Prüfnotizen G4

- Überdeckung: Für jedes `J` gibt es `I ⊇ J∩V`, `|I| = 3` (`|J∩V| ≤ 3 ≤ v`); dann `w^I|_J = r|_J`.
- Privat: `w^{I'}|_I = r|_I` genau dann, wenn `I ⊆ I'`, also `I' = I`; alte Zeilen decken `r|_I` nicht (war privat für `r`). Ein privates `w^I` kann mit keinem alten Wort übereinstimmen.
- `v ≥ 4`: `V∖I ≠ ∅`, also `w^I ≠ r` und paarweise verschieden. Minimierung erhält private Tripel.
- Schwere Zellen: die `g` Zeugen stimmen außerhalb `V` mit `r` überein; `k − v ≥ 3` nötig. `d' ≥ g − 1`, `d' ≤ d + L − 1`.

## Folgerung

- **Das Ziel (G) ist kein Zwischenschritt.** Im Regime `d ≤ c₀q^{1+θ/2}` ist (G), ebenso `Z'_θ` und `Z_θ` (wegen `P' ≥ μ'`), für zeilenminimale Arrays bis auf die Konstante (`c₀` gegen `c₀/3`) gleichwertig zur Untergrenze `Δ > c·q^{1+θ/2}` selbst: (G) ⇒ Schranke über F1c; Schranke ⇒ (G) leer. Zeilenminimalität erzwingt keine Streuung, sie lässt sich durch Ersetzen statt Anhängen umgehen. Das hebt E1 eine Stufe höher.
- **Fehler im Auftrag (Claude):** In der Vorprüfung zu R1-G und in der Gegenlese R1-F stand, `Z_θ` sei mit einer Minimalitätseingabe ein legitimes Ziel zwischen `7/5` und `3/2`. Das ist durch G4/G5 widerlegt. Die Quantoren und das Gate des Auftrags waren richtig; ChatGPT hat korrekt nach B abgebrochen.
- **Offen bleiben (beide C/D):** (a) die getrimmte Form G6; G4 verletzt sie nicht (`U` = Ersatzzeilen), auch nicht bei mehrfacher Ersetzung, solange die Ersatzzeilen zusammen `o(N)` sind (Einschätzung Claude, C). (b) Kardinalitätsoptimale statt zeilenminimaler Arrays: G4 erhöht `N`, trifft also CAN-optimale Arrays nicht; dafür bräuchte es ein quantitatives Austauschlemma (D).
- **Empfehlung:** Momentenweg über `P`/`μ` parken. Neuer Auftrag nur mit einer Beweisidee für G6 oder ein Austauschlemma, die nicht wieder im Regime zur Schranke selbst gleichwertig ist (Pflichtprobe im Auftrag).

## Folgen für die Tafel

- R1, „Methodengrenze, Streuung“: Satz zu `P = O(d/q^θ)` um die Gleichwertigkeit ergänzt (B).
- Untergrenze unverändert `q^{7/5}`.
- Ansatzzeile R1-G neu, geparkt.

**Nachtrag 05.12.:** Die „Gleichwertigkeit im Regime“ oben ist tautologisch (gilt für jedes hinreichende Lemma, s. [`R2_UNTEN_GEGENLESE_CLAUDE.md`](R2_UNTEN_GEGENLESE_CLAUDE.md)). Tragfähig ist: G4 auf echte Arrays mit `d = O(q²)` (Fusion, `q = 2^h−1`) widerlegt globales (G) für zeilenminimale Arrays unbedingt (B nach Gegenlese ChatGPT, [`GEGENLESE_R1G_GLOBAL_CHATGPT.md`](GEGENLESE_R1G_GLOBAL_CHATGPT.md)).
