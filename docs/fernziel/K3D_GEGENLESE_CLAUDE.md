# Gegenlese K3D: Kopplung über 3D-Unterflächen (`docs/fernziel/K3D_GEGENLESE_CLAUDE.md`)

- **Datum:** 04.12.2026, Claude (Opus). Gegenstand: [`K3D_KOPPLUNG.md`](K3D_KOPPLUNG.md) (ChatGPT, 04.12., zum Auftrag [`AUFTRAG_KOPPLUNG_3D.md`](AUFTRAG_KOPPLUNG_3D.md)).
- **Ergebnis:** Kein Fehler gefunden. (L1), (L2), (L3), (K3D-1), (K3D-fin), (K3D-2), (K3D-3) tragen, **Belegart B** (für `q ≥ 3`). Die S0-Werte sind gerechnet: Zeugen und ganzzahlige Gradprofil-Schranken geprüft; die mit „MILP-Optimum“ markierten Werte bleiben Solver-Befunde ohne Zertifikat. Die Korrektur an Auftrag §2.2 ist richtig. Kein Neuheitsurteil.

## 1. Geprüfte Schritte

| § | Schritt | Urteil |
|---|---|---|
| 1 | `e_G` gleich in allen Orientierungen, `Σ_G e_G = d`, `Σ_G C_G = (n−2)C`; Gegenbeispiel zu §2.2 (`C_G = (2q+2)e`); D13 nur für `q ≥ 3`, Gegenbeispiel `q = 2` | trägt; Gegenbeispiel für `q = 7` nachgerechnet (96 = 96) |
| 2 | Φ-Tabelle `q = 3, 4, 5`; Gradprofil-Programm | Zeugen: alle 41 nachgezählt (Kontrollprogramm B1). `check_degrees` für alle 41 Instanzen ausgeführt: Ausgabe gleich der Spalte „Grad-Obergrenze“; alle als „Gradprofil (exakt)“ markierten Werte damit geschlossen. Die übrigen 12 Werte (`q = 3, M = 5`; `q = 4, M = 7–9`; `q = 5, M = 8–14, 16`) stützen sich auf HiGHS ohne Zertifikat |
| 3.2 | `f_v = (q+1)m_v − q − a_v b_v`, `Σ f_v = L_G`; offene Verbindungen mit Mitte `v` ≤ `a_v b_v − m_v`; drei punktweise Abschätzungen | trägt (alle drei Fälle nachgerechnet, auch `(m−1)(q−m)`-Zerlegung und `ab ≤ m(a+b)/2`) |
| 3.3 | (3.3) über Hoch-Niedrig-Kanten; Fälle I–V und ihre Vollständigkeit; Konstanten 97, 104, 17, 61; `Σ_v B_v = 2 Σ_Kanten (ℓ − 1)` in Fall V; `q = 3` über D13 und Ganzzahligkeit | trägt |
| 3.4 | (L3): `e_{H_a} ≥ m_{F_a} − 1`, `W ≥ e_G − L_G/(q+1)`, Abzug reicher Kinder ≤ `2e_H/q`, `Σ L_{H_a} ≤ L_H` | trägt; für das Hauptergebnis nicht benötigt |
| 4.1 | `Σ_G O_G = Σ_{w∉A} C(D,2)(n − D)` (je Richtungstripel genau eine 3-Fläche durch `w`); (K3D-1) | trägt |
| 4.2 | `E[X(n−X)] = n(n−1)(p − u)`, gewichtetes Cauchy–Schwarz, `p₀ ≤ p ≤ p_max`, `u ≤ qδ/v`, `p − u ≥ a`, Fall `p = 1`; (K3D-fin) | trägt |
| 4.3 | Grenzübergang, `v(1 − p₀) = q(q − 1)`, (K3D-2), liminf `121/120` | trägt; Zahlen §5.3 im Kontrolllauf gleich (z. B. `q = 3, t = 12`: 62226; `q = 1001`: 1,0063) |
| 5.1 | Mischprofile 3D/4D: `r = 0` erzwingt `D ∈ {0, 1, n}`, also `p − u ≤ 1/n`; die Mischung braucht `p − u ≈ 1/q` | trägt; 4D-Zählungen im Kontrolllauf gleich |
| 5.2 | echte Arrays | **eigenes Programm** ([`k3d_offene_kreuzungen.py`](../../scripts/pruefer/k3d_offene_kreuzungen.py)): `C`, `O`, `L` für alle sechs Arrays gleich; (K3D-1) hält für alle `q ≥ 3`; beim binären Array `L = 0`, `O > 0`, wie angegeben |

## 2. Einordnung

1. **Gewinn:** nur in der Konstante. `γ(q) ≥ (121/120 − o(1))/q` statt `(1 − o(1))/q`; endlich etwas besser als D9 ab `q = 3, t ≥ 7`. Der Abstand zur Obergrenze bleibt ein Faktor der Ordnung `q`.
2. **Was bewiesen ist, ist mehr als die Zahl:** Exakt sättigende Mischungen (diagonal plus lateinisch) sind in großer Dimension quantitativ ausgeschlossen, weil sie keine offenen Kreuzungen haben, die Richtungsstatistik aber welche erzwingt. Offen sind Profile mit Effizienz `cq`, `c < 1`, aus nicht sättigenden Stücken.
3. **R1:** kein direkter Transfer (Bericht §6, D); einverstanden.
4. **Empfehlung:** K3D parken. Weitere Konstantenjagd lohnt nicht; ein Ordnungsgewinn braucht ein neues Strukturargument für nicht sättigende Stücke.
