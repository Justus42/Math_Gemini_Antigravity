# Gegenlese R1-OBEN (`docs/fernziel/R1_OBEN_GEGENLESE_CLAUDE.md`)

- **Datum:** 04.12.2026, Claude (Opus). Gegenstand: [`R1_OBEN.md`](R1_OBEN.md) (ChatGPT, zum Auftrag [`AUFTRAG_R1_OBEN.md`](AUFTRAG_R1_OBEN.md)).
- **Ergebnis:** Kein Fehler gefunden. U1, U2a, U2b, U5, U6 tragen, **Belegart B** (Klassensätze). Ziel `o(q²)` nicht erreicht; Abbruch (iii) zu Recht. Rollouts (Anhang A/B) nicht neu ausgeführt; sie sind für die Sätze nicht nötig.

## Geprüft

| § | Schritt | Urteil |
|---|---|---|
| U1 | Rangregel „spannen `F_s^m` nicht auf“ gibt Stärke `m − 1` für jede Wahl; `P = 1 − ∏_{j<m}(1 − s^{j−k})`; bei `m = 4`, `k = q+2`: `E N/q³ → e` | trägt. Korrektur an Auftrag §2.1 (Faktor `s − 1` zu viel) angenommen; die Einschätzung `≈ e·q³` bleibt |
| U2a | Hyperoval-OA über `F_Q`, `Q = 2^h`, eine Spalte gestrichen, Fusion `Q → q = Q − 1`: `Δ ≤ 3q² + 3q` | trägt (Standardbauart, kein Neuheitsanspruch) |
| U2b | reine Fusion plus Streichen: höchstens 2 Quellzeilen streichbar für `k > 12` (drei streichbare Zeilen hätten in `≥ k − 6` Spalten paarweise Übereinstimmungen, OA-Zeilen stimmen in `≤ 2` Spalten überein) | trägt |
| U5a | Cayley-Graph auf `F_q³` (Wörter, die in genau zwei Kegelschnitt-Spalten übereinstimmen), Eigenwerte `λ_y = q·s_y − J`, `s_y` = Sekanten durch `[y]`; `q` ungerade: höchstens 2 Tangenten, also `λ ≥ −q` | trägt |
| U5 | gleichfarbige Kanten `E ≥ q³(q−1)²/4` (Spektralschranke + Cauchy–Schwarz); `E ≤ (q/2)·H` wegen `m ≤ q` je Kernfaser; `J·d ≥ H`; also `d ≥ q(q−1)²/(q+1)` | **trägt** (alle Schritte nachgerechnet, auch `D = (q³ − q)/2`) |
| U6 | Zusatzspalte über linearen Quotienten `F_q³ → F_q²`: Fall I (Kern = Sekantenrichtung) `d ≥ q²(q−1)`; Fall II: `h_{ij,a} = q(q − p_ℓ(S_a))`, `d ≥ q·Σ_a h_a`, Paarzählung über die `q + 1` Richtungen, Jensen mit konvexem `F`: `d ≥ (1+o(1)) q^{5/2}` | **trägt** |

## Einordnung

1. **Ergebnis negativ, aber scharf:** Wer einen vollständigen Reed–Solomon-Kern auf `q + 1` Spalten behält, braucht bei ungeradem `q` mindestens `(1 − o(1)) q²` Zusatzzeilen, egal wie die neue Spalte und die Korrekturzeilen aussehen; bei linearer 2D-Faktorisierung sogar `q^{5/2}` (das ist die LIN-2D-Ordnung). Ein Bau mit `Δ = o(q²)` muss mindestens `(1 − o(1)) q²` Kernwörter ersetzen.
2. **R1 jetzt:** unten `q^{7/5}` (B), Relaxationsgrenze `q^{3/2}`; oben `Θ(q²)` mit Konstante 3 entlang `q = 2^h − 1` (Fusion), Tabelle `5q²`–`7q²`. Die naheliegenden strukturierten Bauten sind ausgeschöpft.
3. **Empfehlung:** R1-OBEN parken. Nächster Ansatz nur mit neuer Idee (z. B. Kern aus einem nichtlinearen MDS-Code oder ein Bau ohne OA-Kern).
