# Ansatzregister (`docs/ANSAETZE.md`)

Eine Zeile je Ansatz. Status nur: offen, laeuft, geparkt, verworfen, erledigt. **verworfen** heißt: widerlegt, vollständig gerechnet oder dominiert. Eine Suche ohne Treffer ist **geparkt**, mit Budget im Grund; sie sagt nichts über Existenz. Belegart aus der Fundstelle übernommen, nicht hoch- oder herabgestuft; bei Widerspruch gilt die Fundstelle. Regel: [`RULES.md`](../RULES.md) §6. Stand 30.11.2026, `main` nach #90. Kürzel: **H-ST** = [`history/STATUS_bis_2026-11-29.md`](history/STATUS_bis_2026-11-29.md), **H-RL** = [`history/RUN_LOG_bis_2026-11-29.md`](history/RUN_LOG_bis_2026-11-29.md).

| ID | Ansatz | Status | Grund oder Stand | Belegart | Fundstelle | Wiederaufnahme wenn |
|---|---|---|---|---|---|---|
| ORBIT-23 | Heuristische Orbit-/Erweiterungssuche für `(3, 9, 5)` und `(3, 13, 6)` (Phasen 2–3). | geparkt | Kein Lauf ohne Lücken, Gate-2-Abbruch in 3C; nur Suche (Läufe bis 270 s). | heuristische Suche erfolglos | H-RL `2A-P1` bis `3C-1` | neue Bauart mit Vorhersage unter dem Vergleichswert |
| PGL-CCL | `PGL(2, q)` + binäre CCL-Startmatrizen, `t = 3`, `v = 10..20`. | erledigt | 13 Arrays (23 Zellen) bei ca-tools #88 gemergt. | dual-verifiziert, Bot 13/13 | [README](../README.md) §2; [LIT PGL_CCL](LITERATURE_CHECK_PGL_CCL.md) | — |
| T5-BIN | Binäre Suche `t = 5`, `v = 2` (Issue #85). | geparkt | Gate 0-3 FAIL nach 3 × 30 s; nur Suche. | heuristische Suche erfolglos | H-RL `P5A-G0-3` | neue Bauart mit Vorhersage unter dem Vergleichswert |
| NEARBUSH-T4 | `t = 4`, `k = q + 2`: freie Scheiben, Post-Op, geschlossene Bauart `q^4 + C(q,2) q^2`. | erledigt | Arrays in `results/t4_nearbush/`; durch Phase 7 und 8 an den Zellen unterboten. | dual-verifiziert | [T4_MINUS3Q2](T4_MINUS3Q2_ANALYSIS.md); H-ST | — |
| Q8-HIGHER-T | Freie-Scheiben-Mechanismus `q = 8` auf `t = 5, 6`. | verworfen | Vollständig durchgerechnet, `0` Treffer. | Rechnung, vollständig | [Q8_HIGHER_T](Q8_HIGHER_T_ANALYSIS.md) | — |
| ODD-Q-KQ3 | Near-Bush `k = q + 3` für ungerade `q = 7..13` (Option A). | verworfen | Untergrenzen über der Tabelle (`q = 7, 9, 11`), `q = 13` höchstens 0,96 % darunter. | Vorab-Rechnung | [T4_ODD_Q](T4_ODD_Q_NEAR_BUSH.md) §11 | — |
| GTQV | `CAN(t, q+2, v) <= q^t + C(v,2) q^(t-2)` (Phase 6A). | erledigt | Durch Bauart §14 (Phase 7) verbessert; 6 Arrays in ca-tools #91. | Argument + dual-verifiziert | [GENERAL_TQV_PROOF](GENERAL_TQV_PROOF.md) | — |
| LIFT-M(R) | Reduktion auf Stärke 2: `M(R)` und Lift `L_t(R)` (Aussage A), CP-SAT-Listen, Bauart §14 für `v < q`. | erledigt | 37 Arrays bei ca-tools #91 gemergt. | Argument (Sol gelesen) + dual-verifiziert | [PHASE7_T2_REDUCTION](PHASE7_T2_REDUCTION.md); [THEOREMS](THEOREMS.md) §1 | — |
| P8-KLASSEN | Klassen ohne volle Gerade, Rédei, Baer v3, Spur-Hybrid `q = 16`: 30 Zellen `<= 50 MiB`. | erledigt | Pakete 1–3 gemergt (#101, #111, #113); Tabelle `758e276` = unser `N` laut Notiz. | dual-verifiziert, Drittprüfung 30/30 | [EINREICHUNG_PKG1](phase8/EINREICHUNG_PKG1.md)–[3](phase8/EINREICHUNG_PKG3.md); Tabellenstand nur Übergabenotiz 30.11. | — |
| P8-REST | Phase-8-Rest: 12 Zellen `t = 5, 6`, `q >= 16`, plus Fusionsvarianten, über 50 MiB. | geparkt | Wartet auf Prüfweg für große Arrays (`ca_count`); Abstände bis 27 %. | Modellwert unter Tabelle (F gegen T) | [LANDKARTE](LANDKARTE.md) A3; Prüfweg nur Übergabenotiz 30.11. | Prüfweg bei ca-tools steht; vorher Özbudak–Potapov lesen, Status Aussage A prüfen |
| P8-5-18-16 | `CA(1359872; 5, 18, 16)` (Tabelle `1419855`), 55,50 MiB. | geparkt | Zählt zum Phase-8-Rest. | nur `ca_verify` Exit 0 | [P8_KORREKTUR](phase8/P8_KORREKTUR.md) Teil B | wie P8-REST |
| P8-KORR | Duplikate in Fusionszellen: Formel `(q - v) · e`, Korrektur der eingereichten Arrays. | geparkt | 30/30 = Formel, 16 Zellen kürzer; Korrektur bis zum Prüfweg für große Arrays. | gezählt; 7 dual-verifiziert, 9 nur `ca_verify` | [P8_KORREKTUR](phase8/P8_KORREKTUR.md); [REDUNDANZ_T3](REDUNDANZ_T3.md) | wie P8-REST, als ein Paket |
| RED-T3 | Zeilenstreichung `t = 3`, `v = q`. | verworfen | 0 einzeln streichbare Zeilen, `(3, 11, 9)` bleibt 972 (200/200 Läufe). | gezählt, Verifier Exit 0 | [REDUNDANZ_T3](REDUNDANZ_T3.md) | — |
| BAER-FENSTER | Fenster `[1, 7/4]` bei Quadraten über Ergänzung des Baer-Gerüsts. | verworfen | Kreislemma: v1/v2-Gerüst für `n >= 4` nicht ergänzbar; Ganz-Baer nur `q = 4`. | Rechnung + Argument (Fable gelesen) | [BAER_WINDOW](phase8/BAER_WINDOW_ANALYSE.md) §4 | neue Bauart außerhalb des Gerüsts |
| TH-QUAD | Schranken `M(R)` für `q = n^2`: Überschuss in `[1, 7/4] · q^(3/2)`. | erledigt | Satz C.2 und Satz B2 im Register; kein billiger nächster Schritt. | Argument, von Sol bzw. Fable gelesen | [THEOREMS](THEOREMS.md) §0, §1 | Idee für das Fenster (siehe FELD) |
| TH-PRIM | Schranken `M(R)` für Primzahlen: `|R|` in `[91/68, 7/5] · p^2`. | erledigt | Satz C.1, Aussage 1.4; Nachbau PR #77. | Argument, gelesen; Nachbau | [THEOREMS](THEOREMS.md) §0; [PRIMZAHL_NACHBAU](phase8/PRIMZAHL_NACHBAU.md) | wie TH-QUAD |
| Q4-MIN22 | `min |R| = 22` für `q = v = 4`. | erledigt | Nicht besser als Tabelle `(4, 6, 4) = 340` (Lift 352). | Argument + Aufzählung + Löser; DRAT nicht im Repo | [q4_min22/NOTIZ](phase8/q4_min22/NOTIZ.md) | — |
| P7-LISTE | Liste `p = 7` unter 68 (66–68). | geparkt | Tabu-Probe `m = 67` ohne Treffer. | heuristische Suche erfolglos | H-RL `P8-P7-TABU-PROBE`; Parken nur Übergabenotiz 29.11. | neuer Ansatz mit Vorhersage unter Tabelle |
| Q16-HYBRID | `q = 16` unter 315 / 332. | geparkt | Strukturscan: 3-Trace `>= 316`, 4-Trace `>= 336`; Tabu erfolglos. | Rechnung + Suche erfolglos | [SPRINT_BOUNDS_Q16](phase8/SPRINT_BOUNDS_Q16_LOG.md) | wie P7-LISTE |
| KERN-AUSBRUCH | Ausbruch aus dem Kern `K_t`, `q = 5, 7`. | geparkt | Alle 60-s- und 180-s-Läufe `TIMEOUT`; nur Suche, kein formeller Abbruch. | heuristische Suche erfolglos | [EXPLORE_KERNEL_Q27](phase9/EXPLORE_KERNEL_Q27_LOG.md) §1 | neue Bauart mit Vorhersage unter dem Vergleichswert |
| SPUR-Q27 | Kubisches Spur-Gitter `q = 27`. | erledigt | Listen `923`, `948`; in Phase 8 eingegangen. | Rechnung, `M(R)` 0 Lücken | [EXPLORE_KERNEL_Q27](phase9/EXPLORE_KERNEL_Q27_LOG.md) | — |
| M3 | `M_3(R_3)`, `k = q + 3`: 13 Zellen `<= 50 MiB` unter Tabelle. | offen | Nicht eingereicht; Bai Tab. 3 dominiert keine; Lemmata `P1`–`P11` offen. | dual-verifiziert; Konstruktion Argument mit offenen Lemmata | [THEOREMS](THEOREMS.md) §2, §3; [BAI_ABGLEICH](BAI2026D_TAB3_ABGLEICH.md) | — |
| M3-TSPEC | `M_3` im Modus `tspec` (nur festes `t`). | offen | Pilot `q = 5`, `t = 4` ohne Treffer (`best_unc = 25, 24`); Messung M3-TSPEC geplant, nicht gelaufen. | heuristische Suche erfolglos (Pilot) | [M3_3D_PILOT_LOG](phase9/M3_3D_PILOT_LOG.md); Messung nur Übergabenotiz 30.11. | — |
| M3-BAER | 3D-Baer-Zylinder in `M_3`. | verworfen | Stoppkriterium: `q = 9` bestes `1410` über `m_det = 1332`. | Rechnung | [M3_BAER_PILOT](phase9/M3_BAER_PILOT_REPORT.md) | — |
| M3-H2PLHH | LP-Wert `143/81` über Blöcke `H_2P_L_HH`. | verworfen | Aggregatlösung im zeilen-gekoppelten LP nicht zulässig, für die untersuchten Muster. | Rechnung (LP), Abbruchkriterium | [M3_H2PLHH](phase9/M3_H2PLHH_OBSTRUCTION_REPORT.md) | Zertifikat `P10` |
| CPHF-T6 | CPHF `t = 6`, `q = 11, 17`, einreichen. | verworfen | Eingestellt 30.11.: Bai2026d Tab. 3 (Genus 2) dominiert beide Arrays. | Primärquelle gelesen (v1) | [CPHF_T6_EINREICHUNG](phase9/CPHF_T6_EINREICHUNG.md) §10.5 | — |
| CPHF-SUCHE | Suchlinie CPHF `t = 6` (Büschel, Punktierung). | geparkt | Ziel durch Bai Tab. 3 entwertet. | Suche + Rechnung | [CPHF_T6_PENCIL_Q23](phase9/CPHF_T6_PENCIL_Q23_STRUCT.md); [STATUS](../STATUS.md) | Library-Abgleich zeigt eine Zelle unter Bai |
| OA-HYPEROVAL | Drei OAs `(3, 6, 4)`, `(3, 10, 8)`, `(3, 18, 16)` aus Hyperoval-Bauart einreichen (Issue #86). | geparkt | ca-tools zitiert sie nur. | Einschätzung | nur Übergabenotiz 29.11. | Freigabe Justus |
| CAN464-UG | Untere Schranke `CAN(4, 6, 4)` als Ziel im Mehrfachprojekt. | offen | Entscheidung Justus; Arbeit in anderem Repo. | — | [STATUS](../STATUS.md) Entscheidungen | — |
| AHX | `L_t(R)` ist für Primzahl `q` ein `A(H, X)` mit `r = t - 2`. | offen | Argument des alten Fensters, von keinem Dritten gelesen; OP-Urteil (3), Manuskript fehlt. | Argument, ungelesen | [LIT OZBUDAK_POTAPOV](LITERATURE_CHECK_OZBUDAK_POTAPOV.md) | vor P8-REST |
| RICHTUNG | Richtungsmengen (Fable): Aussage B für Primzahlpotenzen außer `q` gerade mit `t = 3, q - 1`. | offen | Argument ungelesen. | Einschätzung | nur Chat 30.11. | Text im Repo |
| HEBBAR | Warum `k = q + 3` ab `t = 4` rund 1,86 statt 1,39–1,74 kostet. | offen | Frage gestellt, nichts gerechnet. | Einschätzung | nur Übergabenotiz 30.11. | — |
| OHNE-SPIEL | Modell ohne Zeilenspielraum (gut 80 % der Tupel genau einmal getroffen). | offen | Zahl gemessen bei `t = 3`; Theorie fehlt. | gezählt (Zahl) | [REDUNDANZ_T3](REDUNDANZ_T3.md) §1; Frage nur Übergabenotiz 30.11. | — |
| LEAN-REPO | Formalisierung in Lean; eigenes Repo. | geparkt | — | — | nur Übergabenotiz 29.11. | Freigabe Justus |

## Nicht tun

- **CPHF-Suche `t = 6`:** Bai2026d Tab. 3 dominiert ([CPHF_T6 §10.5](phase9/CPHF_T6_EINREICHUNG.md)).
- **Rekordjagd per Suche:** Phasen 2–3, `KERN-AUSBRUCH`, `P7-LISTE`, `Q16-HYBRID` ohne Treffer; Gewinne kamen aus Bauarten.
- **Neue Ziele ohne Library-Abgleich:** Phase 9B scheiterte an einer veröffentlichten Tabelle, nicht an ca-tools ([`RULES.md`](../RULES.md) §4).
- **Zeilenstreichung bei `v = q`:** 0 streichbare Zeilen (`RED-T3`).
- **Baer-Gerüst v1/v2 für `n >= 4` ergänzen:** Kreislemma (`BAER-FENSTER`).
- **Freie Scheiben `q = 8` bei `t >= 5`:** 0 Treffer (`Q8-HIGHER-T`).
