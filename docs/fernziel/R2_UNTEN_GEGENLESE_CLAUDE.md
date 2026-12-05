# Gegenlese R2-UNTEN (`docs/fernziel/R2_UNTEN_GEGENLESE_CLAUDE.md`)

**Stand:** 05.12.2026, Claude (Opus), Prüfer; Entwickler ChatGPT. Bezug: [`R2_UNTEN.md`](R2_UNTEN.md). Kein Neuheitsanspruch.

| Teil | Urteil | Belegart |
|---|---|---|
| (P) `q^t(q³−V) − Vx ≤ |W| ≤ kq³x + 2q·ΣH_i` | trägt: `|W| ≥ q^k − VN`, jedes `w ∈ W` trägt ≥ 1 zu `Σ_i |b_i(p_i w) − 1|` bei, `q` Urbilder je Knoten, `D_i = q²x + 2H_i` (R2-K (3.1), B). | B |
| (P0)–(P2) `x = o(q^{t−1})` ⇒ `H̄ ≥ (1/2 − o(1))q^{t+1}` | trägt (Normierung, `k = q+2`). | B |
| Gleichwertigkeit (L-klein) ⇔ (Z) | trägt, ist aber **tautologisch** (s. u.). | B |
| Abbruch B | formal auftragsgemäß. | — |

## Fehler im Auftrag (Claude)

Die Pflichtprobe „Ist das Zwischenlemma im Regime `x = o(Ziel)` gleichwertig zur Zielschranke?“ schlägt bei **jedem** hinreichenden Lemma an: Die Richtung Lemma ⇒ Ziel ist der Zweck des Lemmas, die Richtung Ziel ⇒ Lemma ist im Regime leer wahr. Sie trennt also keine aussichtslosen von aussichtsreichen Wegen. Dasselbe gilt rückblickend für die Folgerung in [`R1_G_GEGENLESE_CLAUDE.md`](R1_G_GEGENLESE_CLAUDE.md): F1c allein zeigt schon, dass jedes hypothetische kleine Array `(G)` verletzt; die Gleichwertigkeit im Regime ist kein Befund.

**Richtige Probe:** das Lemma **ohne** Regimeeinschränkung (global) formulieren und an tatsächlich existierenden Arrays oder an unbedingt konstruierbaren Umformungen testen. Ein Lemma, das global an echten Arrays scheitert, ist tot; eines, das dort hält, ist ein echtes Zwischenziel.

## Was davon übrig bleibt

- **R1-G, global (B nach Gegenlese ChatGPT, [`GEGENLESE_R1G_GLOBAL_CHATGPT.md`](GEGENLESE_R1G_GLOBAL_CHATGPT.md)):** G4 lässt sich auf echte Arrays mit `d = O(q²)` anwenden, etwa die Fusion-Arrays für `q = 2^h − 1` (`Δ ≤ 3q² + 3q`, B): `v ≍ q^{2/3} = o(q)`, `2d/N → 0`. Das ergibt unbedingt zeilenminimale Arrays mit `Σm'² ≥ (1/4 − o(1))T d'²`, während globales (G) `O(T d'²/q^θ)` verlangt. Globales (G) ist also für zeilenminimale Arrays **unbedingt falsch**; der Parkstatus von R1-G bleibt richtig, jetzt mit tragfähiger Begründung.
- **R2, global (D):** (L-global) `H_i ≤ C q² x` für alle R2-Arrays ist nicht geprüft. Es ist stärker als (Z) und an echten Arrays testbar (`q = 3`: `CA(11; 2, 5, 3)`; `q = 5`: `CA(825; 4, 7, 5)`). Gleichwertig nach (P) ist die `x`-freie Form `H̄ ≤ (1/2 − ε)q^{t+1}`. Eine Aussage über eine einzelne Punktierung kann nicht genügen, weil es für Primzahlpotenzen `q` perfekte Hamming-Codes der Länge `q + 1` gibt; nötig ist die Kopplung der `k` Punktierungen über die Paritätsbedingung.

## Folgen für die Tafel

- R2 „Methodengrenze, Parität“: Zusatz `H̄ ≥ (1/2 − o(1))q^{t+1}` im Kleinregime (B); offen nur eine globale Lochschranke (D).
- R1 „Methodengrenze, Streuung“: Begründung präzisiert (globales (G) unbedingt falsch, C).
- Ansatzzeile R2-UNTEN, geparkt.
