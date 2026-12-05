# Fernziel: Überschuss jenseits der OA-Grenze (`docs/fernziel/FERNZIEL.md`)

- **Stand:** 05.12.2026 (R1-G eingetragen), Gerüst 04.12. (Claude). Gemeinsame Anzeigetafel aller Agenten. Werte nur mit Quelle und Belegart.
- **Ablage:** Theorie, Tafel und Aufträge hier in `docs/fernziel/`. Lean-Beweise bleiben in `Justus42/open-conjecture-targets` (`ziele/can-464/lean/`, CI dort); hier nur verlinkt.

## 1. Die Frage

Für `k` jenseits der Länge, bei der ein orthogonales Array mit Index 1 (gleichwertig: ein MDS-Code, auch nichtlinear) existieren kann, sei

`Δ(t, k, q) := CAN(t, k, q) − q^t`.

**Fernfrage:** Welche Größenordnung hat `Δ` unmittelbar jenseits dieser Grenze, vor allem bei `k = q + 2`, und welche Strukturen erzwingen den Überschuss?

Bezug nach außen: MDS-Vermutung und nichtlineare MDS-Codes (Codierungstheorie), Bögen, Hyperovale und Sekanten in projektiven Ebenen (endliche Geometrie), allgemeine Untergrenzen für Covering Arrays (CKRS 2010 und Nachfolger).

Ergebnisse in unseren eingeschränkten Modellen (`M(R)`, `M_3`) zählen hier nur, wenn sie eine Schranke für **beliebige** Arrays liefern oder eine Obergrenze konstruieren.

## 2. Anzeigetafel

Belegarten: **A** maschinell (Verifier, DRAT, Lean), **B** bewiesen und gegengelesen, **C** behauptet / ungelesen, **D** Einschätzung. Tabellenwerte: `ca-tools @ ddf07b6` (02.12.2026).

### R1: `t = 3`, `k = q + 2`, `q` ungerade (endliche Geometrie)

| | Aussage | Beleg | Quelle |
|---|---|---|---|
| Untergrenze, bekannt | `Δ ≥ c(q)`, konstant (12 für `q ≥ 11`; 11 für `q = 7, 9`) | B (Literatur) | CKRS 2010 Thm. 8.1; ca-tools R15 |
| Untergrenze, neu | `Δ ≥ D(q) = min{2q, ⌈q²(q−1)L / (C(q+1,3) − L)⌉}`, `L = ⌈q/4⌉`, also `Δ ≥ (3q−1)/2 = Ω(q)`; z. B. 17 (q=9), 23 (13), 41 (25) | **B** (ChatGPT, Gegenlese Claude 03.12.); **Verschärfung von CKRS Thm. 8.1** (gleiches Gerüst mit Füredi, dort `L ≤ 2`); Zusatz `Δ ≥ 2q` ohne Ebene folgt aus CKRS Gl. (17) ([Abnahme](NEUHEIT_ABNAHME_CLAUDE.md)) | [`R1_CKRS_UNGERADE_SEKANTEN.md`](R1_CKRS_UNGERADE_SEKANTEN.md), [`R1_GEGENLESE_CLAUDE.md`](R1_GEGENLESE_CLAUDE.md) |
| Untergrenze, Zusatz | ohne projektive Ebene der Ordnung `q`: `Δ ≥ 2q` (z. B. `q = 21, 33` nach Bruck–Ryser) | B (Claude, Gegenlese ChatGPT 03.12.) | [`R1_GEGENLESE_CLAUDE.md`](R1_GEGENLESE_CLAUDE.md), [`R1_KOPPLUNG_SUPERLINEAR.md`](R1_KOPPLUNG_SUPERLINEAR.md) §1 |
| Untergrenze, superlinear | K1: `Δ ≥ (0,966 − o(1)) q^{6/5}`; K2: `q^{9/7}`; K3: `Δ ≥ ((9/4)^{1/5} − o(1)) q^{7/5}`; ohne projektive Ebene, ohne Füredi | **B** (ChatGPT 03.12., Gegenlese Claude 03.12.) | [`R1_KOPPLUNG_SUPERLINEAR.md`](R1_KOPPLUNG_SUPERLINEAR.md), [`R1_GEGENLESE_K_CLAUDE.md`](R1_GEGENLESE_K_CLAUDE.md) |
| Methodengrenze | (4.1) + alle Projektionen auf ≤ 3 Spalten lassen fraktional `d ≈ 4q^{3/2}` zu; auch mit allen lokalen Paritätsungleichungen (P/LP+) je Schnitt, solange Vergleichszeilen je Tripel getrennt modelliert werden: die Methode kommt nicht über Exponent `3/2` | B (ChatGPT, Gegenlese Claude, exakt nachgerechnet) | [`R1_GEGENLESE_K_CLAUDE.md`](R1_GEGENLESE_K_CLAUDE.md) §2, §4; [`R1_LOKALE_PARITAET_GRENZE.md`](R1_LOKALE_PARITAET_GRENZE.md) |
| Methodengrenze, Streuung | Breite Streuung der Masse hilft nicht: Zeugen mit `d ≈ 12q^{3/2}` und Halbmasse-Streubreite `w ≥ q/4` (fraktional) bzw. `w ≥ (2/9)√q` (ganzzahlige Projektionen auf ≤ 3 Spalten, LP+). Für echte Arrays: `d·P ≥ (3/2 − o(1))q²` mit `P ≤ M = max δ_ij(a,b)` (gewichtetes Mittel der Schnittmaxima, R1-F F1c, B), `d = o(q²)`; Im Regime `d = o(q²)` würde `P = O(d/q^θ)` (oder schwächer `Σm² = O(Td²/q^θ)`) für festes `θ > 4/5` mehr als `7/5` liefern. Ohne Regimeeinschränkung sind beide für alle zeilenminimalen Arrays schon für jedes feste `θ > 0` **unbedingt falsch**: G3/G4 auf echten Fusion-Arrays `q = 2^h−1`, `d = 3q²+3q`, ergeben zeilenminimale Gegenzeugen mit `d' ≤ (2+o(1))d` und `Σm'² ≥ (1/4−o(1))T d'²`. Die eingeschränkten Formen sind damit nicht widerlegt; die Gleichwertigkeit im `o`-Regime allein ist kein Gegenbefund. Offen: getrimmte Form G6 (D) und Kardinalitätsoptimalität | B (ChatGPT 04.12./05.12., Gegenlese Claude; globaler Gegenbefund Claude 05.12., Gegenlese ChatGPT) | [`R1_C_STREUUNG.md`](R1_C_STREUUNG.md) §4, [`R1_C_GEGENLESE_CLAUDE.md`](R1_C_GEGENLESE_CLAUDE.md), [`R1_F_STABILITAET.md`](R1_F_STABILITAET.md) F1, [`R1_F_GEGENLESE_CLAUDE.md`](R1_F_GEGENLESE_CLAUDE.md), [`R1_G_PRIVATE_TRIPEL.md`](R1_G_PRIVATE_TRIPEL.md), [`R1_G_GEGENLESE_CLAUDE.md`](R1_G_GEGENLESE_CLAUDE.md), [`GEGENLESE_R1G_GLOBAL_CHATGPT.md`](GEGENLESE_R1G_GLOBAL_CHATGPT.md), [`R1_OBEN.md`](R1_OBEN.md) U2a |
| Grenzfall `Ω = 0` | **alle ungeraden `q ≥ 3`:** kein `CA(N; 3, q + 2, q)`, gleich welches `N`, hat den ganzen Paarüberschuss auf einer Permutation (je Spaltenpaar beliebig). Beweis über Projektor im Inzidenzraum eines Symbolschnitts plus Hyperoval-Parität (E3, E5). `q = 3, 5` zusätzlich: schon die exakte Überdeckung der nicht konstanten Tripel ist unmöglich, auch mit fehlenden Zeilen; dieser Fall ab `q = 7` offen | alle ungeraden `q`: **B** (ChatGPT 05.12., Gegenlese Claude); `q = 3, 5` (fehlende Zeilen): B (Enumeration bzw. DRAT) | [`R1_E_SCHWERE_ZELLEN.md`](R1_E_SCHWERE_ZELLEN.md) E3/E5, [`R1_E_GEGENLESE_CLAUDE.md`](R1_E_GEGENLESE_CLAUDE.md); [`R1_D_Q5_EXAKT.md`](R1_D_Q5_EXAKT.md), [`R1_D_GEGENLESE_CLAUDE.md`](R1_D_GEGENLESE_CLAUDE.md) |
| Messung | Tabellen-Arrays `q = 3, 5, 7, 9`: 50 %, 75 %, 78,1 %, 86,4 % des Paarüberschusses außerhalb der besten Permutation je Spaltenpaar | B (gerechnet, nachgerechnet) | [`R1_C_STREUUNG.md`](R1_C_STREUUNG.md) §3 |
| Obergrenze, Tabelle | `Δ`: 127 (q=7), 216 (9), 897 (13), 3445 (23), 3000 (25), also etwa `5q²` bis `7q²` | A (Tabelle) | `ca_frame.csv` |
| Obergrenze, Quadrate | `Δ ≤ q^{5/2} − q^{3/2}` (LIN-2D, Lift `t = 3`) | B | [`LIN2D_BEWEIS_codex.md`](../extern/LIN2D_BEWEIS_codex.md) |
| Obergrenze, Fusion | `q = 2^h − 1`: `Δ ≤ 3q² + 3q` (Hyperoval-OA, Fusion); reine Fusion plus Streichen kommt für `k > 12` (auf der Fusionsfolge `h ≥ 4`) nicht unter `(q+1)³ − 2` | B (Standardbauart; Grenze ChatGPT 04.12., Gegenlese Claude) | [`R1_OBEN.md`](R1_OBEN.md) U2a/U2b |
| Konstruktionsgrenze | Vollständiger OA-Kern auf `q + 1` Spalten, beliebig (Reed–Solomon oder nichtlinear, d. h. jede Laguerre-Ebene ungerader Ordnung; TB-KERN, B), beliebige Zusatzspalte und Korrekturzeilen: `Δ ≥ q(q−1)²/(q+1)`; Zusatzspalte über linearen 2D-Quotienten: `Δ ≥ (1+o(1)) q^{5/2}`. `Δ = o(q²)` braucht einen Bau ohne fast vollständigen RS-Kern | B (Klassensätze) | [`R1_OBEN.md`](R1_OBEN.md) U5/U6, [`R1_OBEN_GEGENLESE_CLAUDE.md`](R1_OBEN_GEGENLESE_CLAUDE.md) |
| Messung, Kern | Größter Teil-Kern (Teil-OA auf `q + 1` Spalten) in Tabellen-Arrays: 181/343 (`q = 7`), ≤ 298/729 (`q = 9`); Stabilitätsweg „kleines `Δ` ⇒ fast voller Kern“ geparkt | C (ChatGPT 04.12.) | [`TB_KERN.md`](TB_KERN.md) TK6 |

**Lücke:** `Ω(q^{7/5})` (B; Methode reicht höchstens bis `q^{3/2}`), gegen `O(q²)` (unendlich viele `q`) bis `O(q^{2,525})` nach oben.

### R2: `t = q − 1`, `k = q + 2`, `q` ungerade (erweiterte perfekte Codes)

| | Aussage | Beleg | Quelle |
|---|---|---|---|
| Nichtexistenz OA | `Δ ≥ 1` (auch nichtlinear); vorher q = 5 (Kounias–Petros 1975), q = 5, 7 (Kokkala–Krotov–Östergård 2015) | B (Literatur) | Bespalov 2022 |
| Untergrenze B3 | `Δ ≳ q^{t/2} / √3` (Faktor 0,58–0,60 für q = 5…49); 15 (q=5), 203 (q=7) | **A** (Lean) | `open-conjecture-targets/ziele/can-464/lean/Can464/B3*.lean` |
| Untergrenze R2-K | `(V + kq⁴)x − kq²(q+1)π_q(x) ≥ q^t(q³ − V)`, `V = q² + q − 1`; also `Δ ≥ (1 − o(1)) q^{t−2}`; 15 (q=5), **1565** (q=7) | **B** (ChatGPT 04.12., Gegenlese Claude) | [`R2_R3_KOPPLUNG.md`](R2_R3_KOPPLUNG.md), [`R2_GEGENLESE_CLAUDE.md`](R2_GEGENLESE_CLAUDE.md) |
| Methodengrenze, Parität | Bespalovs Paritätsschritt (`2m₂ = n`) quantitativ: `Δ ≥ (1 − 5/q + O(q⁻²)) q^{t−2}`, nicht besser als R2-K. Wären die unüberdeckten Knoten der Punktierungen nur `O(q²Δ)`, folgte `Ω(q^{t−1})` (offen). R2-UNTEN (05.12.): Paritätsbilanz erzwingt bei `x = o(q^{t−1})` schon `H̄ ≥ (1/2−o(1))q^{t+1}` (B); weiter nur mit globaler Lochschranke `H_i ≤ Cq²x` bzw. `H̄ ≤ (1/2−ε)q^{t+1}` über die Kopplung der Punktierungen (D); an den echten Arrays `q = 3, 5, 7` gilt `max H_i/(q²x) ≤ 8/25` (Rechnung, doppelt: [`R2_LOCH_DATEN.md`](R2_LOCH_DATEN.md), [`R2_LOCH_GEGENLESE_CLAUDE.md`](R2_LOCH_GEGENLESE_CLAUDE.md)) | C (Gemini 04.12.) | [`TB_SPEKTRAL_GEMINI.md`](TB_SPEKTRAL_GEMINI.md), [`TB_GEGENLESE_CLAUDE.md`](TB_GEGENLESE_CLAUDE.md) §2, [`R2_UNTEN.md`](R2_UNTEN.md), [`R2_UNTEN_GEGENLESE_CLAUDE.md`](R2_UNTEN_GEGENLESE_CLAUDE.md) |
| Obergrenze, Tabelle | 200 (q=5), 45619 (q=7) | A (Tabelle) | `ca_frame.csv` |
| Obergrenze, Quadrate | `Δ ≤ q^{t − 1/2}` (LIN-2D-Lift) | B | wie oben |
| Obergrenze, Rang | `q = 2^h + 1`: `Δ ≤ (4 + O(1/q)) q^{q−2}` (Rang-Konstruktion `k = t + r`, `r = 3`); Tabellenwerte `q ≤ 9` nicht unterboten | B (ChatGPT 05.12., Gegenlese Claude); Kern RA1/RA2 **A** (Lean, open-conjecture-targets #62, [Abnahme](R3_RANG_LEAN_ABNAHME_CLAUDE.md)); Neuheit: nicht gefunden (Gemini 05.12., 39 Quellen, Vorbehalte) | [`R3_RANG_ALLGEMEIN.md`](R3_RANG_ALLGEMEIN.md), [`R3_RANG_GEGENLESE_CLAUDE.md`](R3_RANG_GEGENLESE_CLAUDE.md) RA4 |

**Lücke:** Exponent `t − 2` (B) gegen `t − 1` (`q = 2^h + 1`, Rang), `t − 1/2` (Quadrate) bzw. `t` (allgemein).

### R3: `t ≥ q`, `k = t + 2` (jenseits der Bush-Schranke)

| | Aussage | Beleg | Quelle |
|---|---|---|---|
| Untergrenze, Literatur | `Δ ≥ q^{t−q}` (Bush + Symbolschnitt); q = 2 exakt `⌊2^t/3⌋`; q = 3: `Δ ≥ (2/9)·3^t` | B (Literatur) | Literaturkarte |
| Untergrenze B2 | allgemeine Ungleichung; bei `t = q`: `Δ ≥ (2 − o(1)) q^{q−2}` | **A** (Lean; Asymptotik: Rechnung Claude, bestätigt ChatGPT) | `lean/Can464/Challenge.lean`, `Solution.lean` |
| Untergrenze, große `t` | Symbolschnitt: `Δ/q^t` auf der Diagonale nicht fallend, Grenzwert `γ(q)`. B2 bei `t₀ ∈ {2q−2, 2q−1}`: `Δ ≥ q^t (q−1)/(2q²−q+1)` für `t ≥ 2q − 2`. Kreuzungen besetzter Geraden: `γ(q) ≥ g(q) = (1 − o(1))/q` (z. B. `q·g` = 0,63 bei q=5, 0,92 bei q=25) | B (Claude/ChatGPT, Gegenlese Claude 04.12.) | [`R3_DIAGONALE.md`](R3_DIAGONALE.md) D1–D3, D9–D10; [`R3_GEGENLESE_CLAUDE.md`](R3_GEGENLESE_CLAUDE.md) |
| Untergrenze, Kopplung 3D | Offene Kreuzungen: `Σ_{w∉A} C(D,2)(n−D) ≤ 120(n−2)(qJd − C)` (`q ≥ 3`); daraus `γ(q) ≥ (121/120 − o(1))/q` und endlich etwas besser als D9 (z. B. `q = 3, t = 12`: 62226 statt 61916) | B (ChatGPT 04.12., Gegenlese Claude) | [`K3D_KOPPLUNG.md`](K3D_KOPPLUNG.md), [`K3D_GEGENLESE_CLAUDE.md`](K3D_GEGENLESE_CLAUDE.md) |
| Obergrenze, alle `t` | `CAN(t, t+2, q) ≤ ⌊q^{t+2}/⌊(q+1)²/4⌋⌋`, also `γ(q) < 3` (Summenfasern über Achsenmenge, jedes `q`). Permutationsinvariante Mengen haben `γ ≥ (q−1)/(q+1)` | B | [`R3_DIAGONALE.md`](R3_DIAGONALE.md) D5, D8 |
| Obergrenze, Rang-Konstruktion | `q = s + 1`, `s` Primzahlpotenz: `CAN(t, t+2, q) ≤ ⌊q^{t+2}(1 − ∏_{h=2}^{t+3}(1 − s^{−h}))⌋`, also `γ(q) ≤ (3s+1)/(s(s−1)) = (3 + o(1))/q`. Für alle `q`: `γ(q) → 0` | B (ChatGPT 04.12., Gegenlese Claude) | [`R3_OBEN.md`](R3_OBEN.md) O4–O6, [`R3_OBEN_GEGENLESE_CLAUDE.md`](R3_OBEN_GEGENLESE_CLAUDE.md) |
| **Ordnung** | Auf `q = s + 1`: `γ(q) = Θ(1/q)`, Konstante zwischen `121/120` und `3`; also `Δ(t, t+2, q) = Θ(q^{t−1})` für große `t` | B | K3D + O4 |
| Ordnung, `k = t + r` | `q = s+1`, `s` Primzahlpotenz, `r ≥ 2` fest, `t ≥ 2q−2`: `q^t(q−1)/(2q²−q+1) ≤ Δ(t,t+r,q) ≤ (r+1+O_r(1/q))q^{t−1}`; also `Θ_r(q^{t−1})` für `q → ∞` auf dieser Alphabetfolge, gleichmäßig in `t ≥ 2q−2` (Schrankenlücke `2(r+1)+O_r(1/q)`) | B (Claude 05.12., Gegenlese ChatGPT) | [`R3_DIAGONALE.md`](R3_DIAGONALE.md) D1/D2; [`R3_RANG_ALLGEMEIN.md`](R3_RANG_ALLGEMEIN.md) RA3/RA3a; [`R3_RANG_GEGENLESE_CLAUDE.md`](R3_RANG_GEGENLESE_CLAUDE.md) Zusatz; [`GEGENLESE_RANG_ZUSATZ_CHATGPT.md`](GEGENLESE_RANG_ZUSATZ_CHATGPT.md) |
| Methodengrenze | Kreuzungsrechnung allein: lokales Profil mit `δ = 2/q` erfüllt alle 2-Flächen- und Richtungsstatistiken; exakt sättigende Mischungen (diagonal plus lateinisch) sind in großer Dimension quantitativ ausgeschlossen (K3D); offen bleiben nicht sättigende Profile mit Effizienz `cq`, `c < 1` | B | [`R3_DIAGONALE.md`](R3_DIAGONALE.md) D12–D13, [`K3D_KOPPLUNG.md`](K3D_KOPPLUNG.md) §5.1 |
| Obergrenze, Tabelle | 84 (`(4,6,4)`), 1125 (`(5,7,5)`) | A (Tabelle) | `ca_frame.csv` |
| Befund | Summieren aller B2-Schnittungleichungen bringt nichts; die R2-Punktierungsparität greift in R3 nicht (Kugelbelegung im Mittel ≈ q statt 1) | C (ChatGPT, Einschätzung) | [`R2_R3_KOPPLUNG.md`](R2_R3_KOPPLUNG.md) §5 |
| Methodengrenze SDP | 3-Punkt-SDP nach Gijswijt–Polak, auf 2-Flächen übertragen (Momente bis Tripel, Flächen-Lokalisierung, Kugel-Hüllschnitte): `(4,6,4)` 278 (= B2), `(5,7,5)` 3284 (< 3295); `q = 2` exakt bis `t = 7`; `(3,5,3)` 31, `(4,6,3)` 96 (unter Literatur) | C, numerisch (TB-SDP, Negativbefund) | [`TB_SDP.md`](TB_SDP.md) |

### R4: `3 ≤ t ≤ q`, `k = q + 2`, allgemein

| | Aussage | Beleg | Quelle |
|---|---|---|---|
| Untergrenze | für `t ≥ 4` keine Schranke `q^t + c` mit `c > 1`; für `q ≥ 9` ungerade und `4 ≤ t ≤ q − 2` nicht einmal `Δ ≥ 1` (nichtlineare MDS-Vermutung offen) | B (Literatur) | [`LITERATURE_CHECK_CAN_QPLUS2.md`](../LITERATURE_CHECK_CAN_QPLUS2.md), Literaturkarte |
| Obergrenze, Quadrate | `Δ ≤ q^{t−1/2}` | B | LIN-2D |
| Obergrenze, Primzahlen | Lift: `Δ ≈ (m₂(p)/p² − 1) q^t`, `m₂(p)/p² ≤ 17/12` explizit | B | `THEOREMS.md` §1 |
| Obergrenze, Rang | `q = s + 1`: `CAN(t, t+r, q) ≤ ⌊q^{t+r}(1 − ∏_{h=r}^{t+2r−1}(1 − s^{−h}))⌋`; bei festem Abstand `j = q − t`: `Δ ≤ (j+3+O_j(1/q)) q^{t−1}`; `r ≍ q` nur `Θ(q^t)` | B (ChatGPT 05.12., Gegenlese Claude); Kern RA1/RA2 **A** (Lean, open-conjecture-targets #62, [Abnahme](R3_RANG_LEAN_ABNAHME_CLAUDE.md)); Neuheit: nicht gefunden (Gemini 05.12., 39 Quellen, Vorbehalte) | [`R3_RANG_ALLGEMEIN.md`](R3_RANG_ALLGEMEIN.md), [`R3_RANG_GEGENLESE_CLAUDE.md`](R3_RANG_GEGENLESE_CLAUDE.md) RA2–RA5 |

## 3. Offene Teilfragen (rückwärts vom Fernziel)

1. **R1:** `Ω(q)` gegengelesen (03.12.); Verschärfung von CKRS Thm. 8.1 (Neuheitsabgleich 04.12.). Offen: Zusatz ohne Ebene (C); über `2q` hinaus braucht es eine Strukturaussage für 2-Überdeckungen mit `q² + q + 1 + d` Geraden (`d ≥ 2`).
2. **R1:** `Ω(q^{7/5})` gegengelesen. Lokale Parität allein reicht nicht (04.12.). Weiter nur mit gemeinsamer Realisierung der Vergleichszeilen (Projektionen auf ≥ 4 Spalten) oder Ganzzahligkeit. Zwischen `7/5` und `3/2` ist die Relaxation selbst nicht ausgereizt.
3. **R1-OBEN (04.12., geparkt):** `o(q²)` nicht erreicht; RS-Kern-Bauten brauchen `≥ (1−o(1)) q²` (U5), lineare Quotienten `q^{5/2}` (U6). Neuer Ansatz nur ohne OA-Kern.
   **R3 große `t` (04.12.):** Auf `q = s + 1` gelöst bis auf die Konstante (`Θ(q^{t−1})`, B). Offen: Konstante, `O(1/q)` für übrige `q` (Zusatz Claude, C: `O(q^{−0,475})` über Primzahllücken), Ordnung bei `t = q`. Neuheitsabgleich: [`AUFTRAG_GEMINI_NEUHEIT.md`](AUFTRAG_GEMINI_NEUHEIT.md) (A6 ergänzt).
   **K3D (04.12., geparkt):** Kopplung über 3D-Unterflächen gibt nur die Konstante `121/120`; Ordnungsgewinn bräuchte ein Strukturargument für nicht sättigende Stücke. Echte Arrays: `η ≈ 2`.
   **R3 (04.12., geparkt):** `(1 − o(1))/q ≤ γ(q) < 3` (B). Über `1/q` braucht es einen Satz, dass schwere Flächen über gemeinsame 3D-Unterflächen gekoppelt sind (`η = o(q)`); dieselbe Art Satz fehlt in R1 (schwere Zellen). Obere Seite: nur nicht permutationsinvariante Bauarten können `O(q^{t−1})` erreichen. Neuheit: Wang–Zhang–Feng 2012 (`q`-äre Unterwürfel-Treffermengen) gelesen, dort nur triviale Untergrenze `q^t`; weitere Literatur offen.
   **R2/R3:** R2 gelöst bis Exponent `t − 2` (Punktierungsparität + B2-Lochschranke). R3 offen: braucht eine andere Kopplung. Zusatzdiagonale `k = q + t − 1`: `Δ ≥ q^{t−3}·Δ(3, q+2, q)`, also Ordnung `q^{t−8/5}` (B).
4. **R4:** Überhaupt eine wachsende Untergrenze für `t ≥ 4`?
5. **R1, Bauplan ganzzahlig (04.12.):** Fraktionale Gegenkonstruktion über RS-OA + Zusatzzeilen bei `q = 7` nicht angenähert: bestes Δ = 252 (Tabelle 127). Grund: Lücken auf `a ≠ b` lassen sich nicht bündeln (höchstens 3 je Zeile, exakt für einen Rahmen). Heuristische Suche erfolglos, [`R1_BAUPLAN_TEST.md`](R1_BAUPLAN_TEST.md).
6. **R1-(c), Streuung (04.12., geparkt):** Streubreite der Masse (`Ω`, `w`) bricht die Methodengrenze nicht (Gegenzeugen, B). **R1-E (05.12., geparkt):** `Ω_loc > 0` für alle ungeraden `q` (B); eine obere Schranke an das rohe `M` für alle Arrays ist gleichwertig zu `Ω(q²)` (Anhäufung), also nur für zeilenminimale Arrays oder getrimmte schwere Masse sinnvoll; fehlt ein quantitatives Stabilitätslemma. Offen bleiben (a) der starre Grenzfall `𝒟(q, m)` mit fehlenden Zeilen für `q ≥ 7`, zweischneidig: Existenz mit kleinem `Σ m(a)` wäre eine Obergrenze, Nichtexistenz eine Strukturaussage; Auftrag [`AUFTRAG_R1D_Q5_EXAKT.md`](AUFTRAG_R1D_Q5_EXAKT.md), nicht gestartet; (b) ein ganzzahliger Satz über schwere Zellen (`M = o(d/q)` gäbe mehr als `3/2`). **R1-F/G (05.12., geparkt):** `d·P ≥ (3/2)q²` (B); Streuungsziele (`P`, `Σm²`) für zeilenminimale Arrays sind im Regime gleichwertig zur Schranke (Ersetzungslemma, B). Weiter nur mit getrimmtem Moment (G6) oder Austauschlemma für kardinalitätsoptimale Arrays.
7. **Obergrenzen:** Ist `Θ(q²)` bei `t = 3` (Primzahlen) bzw. `q^{t−1/2}` (Quadrate) der wahre Exponent oder ein Artefakt der Lift-Bauart?

## 4. Wer arbeitet woran

| Linie | Agent | Abnahme durch |
|---|---|---|
| Literaturkarte zu `Δ` | Gemini Deep Research | Claude |
| R1, geometrische Untergrenzen `t = 3` | ChatGPT | Claude (nicht der Entwickler) |
| R2/R3, B2/B3, Neuheit | Claude | ChatGPT |
| Formalisierung belastbarer Sätze | Codex (Lean) | CI in `open-conjecture-targets` |
| Rechnen, Altaufträge | Antigravity | Claude |

## 5. Regeln

- Jeder Auftrag nennt die Zeile der Tafel, die er bewegen soll, und ein Abbruchkriterium. Tabellenrekorde allein sind kein Ziel; vorbereitete Altaufträge dürfen ohne Claude-Kapazität abgeschlossen werden.
- Wer eine Aussage entwickelt, nimmt sie nicht ab.
- Werte in der Tafel nur mit Belegart; „C“ wird erst nach Gegenlese „B“.
- Neuheit erst nach Literaturkarte behaupten.

## 6. Literatur zur Abgrenzung

Literaturkarte: [`LITERATURKARTE_GEMINI_2026-12-03.pdf`](LITERATURKARTE_GEMINI_2026-12-03.pdf) (Gemini Deep Research, 03.12.; Lesestände dort je Quelle). Kernbefunde, noch nicht von uns im Original geprüft:

- R1: seit CKRS 2010 keine mit `q` wachsende Untergrenze (Tabelle: 12). Bedingt (Ebene desarguessch) folgt aus Ball–Csajbók 2019/20 `Δ ≥ 2q`; die Füredi-Schwelle kappt jede Schranke dieses Rahmens bei `2q`.
- R2: nur `Δ ≥ 1` bekannt; keine quantitative Fassung von Bespalov/Vorob'ev.
- R3: nur `Δ ≥ q^{t−q}` für `q ≥ 4`; kein exakter Wert für `CAN(4, 6, 4)`.
- Fehler der Karte: Sie hält `o(S) = ω(1)` für nicht-desarguessche Ebenen für unbekannt; die Paritätszählung (R1, §3.1) gibt `o(S) ≥ q` elementar in jeder Ebene.
- Unsicher: Vorob'ev Thm. 1 (Klammerung), Marosi 2026, IRSI-Einträge, Bai 2026 (unbegutachtet).

Danach wären R1b, B2 und B3 in ihren Bereichen jeweils die ersten über eine Konstante hinausgehenden Untergrenzen. Neuheit vor einer Veröffentlichung im Original prüfen (CKRS, Füredi, Martin 1967, Bespalov, Kounias–Petros). Stand 04.12. (Gemini Deep Research, [Abnahme](NEUHEIT_ABNAHME_CLAUDE.md)): A2–A4 nicht gefunden; A1 ist Verschärfung von CKRS Thm. 8.1; A5: Grundlagen bekannt, quantitative Schranken nicht gefunden (Li–Hao 2022 im Original gelesen, keine Überschneidung); A6 (Rang-Konstruktion): nicht gefunden, nächstverwandt Ellis–Ivan–Leader 2024 und CPHFs; Summenfasern D4–D6 gegen Tang–Chen 1984 noch prüfen.

Weitere Quellen: Bush 1952; Ball 2012; Ball–Csajbók 2019; Gijswijt–Polak 2025/26.

CKRS 2010 (Thm. 8.1); Bush 1952; Kounias–Petros 1975; Bespalov 2020/2022; Ball 2012 (MDS-Vermutung, Primzahlen); Ball–Csajbók 2019; Gijswijt–Polak 2025/26 (SDP, Covering Codes).
