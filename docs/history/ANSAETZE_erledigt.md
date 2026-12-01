# Erledigte Ansätze (`docs/history/ANSAETZE_erledigt.md`)

Aus [`docs/ANSAETZE.md`](../ANSAETZE.md) ausgelagert, damit das Register unter seiner Längengrenze bleibt. Zeilen unverändert übernommen. Wer einen Ansatz dort auf „erledigt“ setzt, verschiebt die Zeile hierher und ergänzt die ID in der Liste am Ende der Tabelle.

Stand der ersten Auslagerung: 01.12.2026.

| ID | Ansatz | Status | Grund oder Stand | Belegart | Fundstelle | Wiederaufnahme wenn |
|---|---|---|---|---|---|---|
| PGL-CCL | `PGL(2, q)` + binäre CCL-Startmatrizen, `t = 3`, `v = 10..20`. | erledigt | 13 Arrays (23 Zellen) bei ca-tools #88 gemergt. | dual-verifiziert, Bot 13/13 | [README](../README.md) §2; [LIT PGL_CCL](../LITERATURE_CHECK_PGL_CCL.md) | — |
| GTQV | `CAN(t, q+2, v) <= q^t + C(v,2) q^(t-2)` (Phase 6A). | erledigt | Durch Bauart §14 (Phase 7) verbessert; 6 Arrays in ca-tools #91. | Argument + dual-verifiziert | [GENERAL_TQV_PROOF](../GENERAL_TQV_PROOF.md) | — |
| LIFT-M(R) | Reduktion auf Stärke 2: `M(R)` und Lift `L_t(R)` (Aussage A), CP-SAT-Listen, Bauart §14 für `v < q`. | erledigt | 37 Arrays bei ca-tools #91 gemergt. | Argument (Sol gelesen) + dual-verifiziert | [PHASE7_T2_REDUCTION](../PHASE7_T2_REDUCTION.md); [THEOREMS](../THEOREMS.md) §1 | — |
| P8-KLASSEN | Klassen ohne volle Gerade, Rédei, Baer v3, Spur-Hybrid `q = 16`: 30 Zellen `<= 50 MiB`. | erledigt | Pakete 1–3 gemergt (#101, #111, #113); Tabelle `758e276` = unser `N` laut Notiz. | dual-verifiziert, Drittprüfung 30/30 | [EINREICHUNG_PKG1](../phase8/EINREICHUNG_PKG1.md)–[3](../phase8/EINREICHUNG_PKG3.md); Tabellenstand nur Übergabenotiz 30.11. | — |
| TH-QUAD | Schranken `M(R)` für `q = n^2`: Überschuss in `[1, 7/4] · q^(3/2)`. | erledigt | Satz C.2 und Satz B2 im Register; kein billiger nächster Schritt. | Argument, von Sol bzw. Fable gelesen | [THEOREMS](../THEOREMS.md) §0, §1 | Idee für das Fenster (siehe FELD) |
| TH-PRIM | Schranken `M(R)` für Primzahlen: `|R|` in `[91/68, 7/5] · p^2`. | erledigt | Satz C.1, Aussage 1.4; Nachbau PR #77. | Argument, gelesen; Nachbau | [THEOREMS](../THEOREMS.md) §0; [PRIMZAHL_NACHBAU](../phase8/PRIMZAHL_NACHBAU.md) | wie TH-QUAD |
| Q4-MIN22 | `min |R| = 22` für `q = v = 4`. | erledigt | Nicht besser als Tabelle `(4, 6, 4) = 340` (Lift 352). | Argument + Aufzählung + Löser; DRAT nicht im Repo | [q4_min22/NOTIZ](../phase8/q4_min22/NOTIZ.md) | — |
| SPUR-Q27 | Kubisches Spur-Gitter `q = 27`. | erledigt | Listen `923`, `948`; in Phase 8 eingegangen. | Rechnung, `M(R)` 0 Lücken | [EXPLORE_KERNEL_Q27](../phase9/EXPLORE_KERNEL_Q27_LOG.md) | — |
| RICHTUNG | Richtungsmengen (Fable): Stärke `T` eines Lifts hängt nur an symmetrischen Funktionen der Auswertungsmengen; Aussage A und B für Primzahlpotenzen außer `q` gerade mit `T = 3, q - 1`. | erledigt | Von Sol gelesen (30.11.): trägt, zwei Stellen berichtigt; Summenlemma für alle `q` bewiesen. Für `k = q + 3` nur andere Schreibweise von M3 Satz 1. | Argument, einmal gelesen; kein formaler Beweis | [RICHTUNGSMENGEN](../RICHTUNGSMENGEN.md); [Sol](../openrouter/FELD_RICHTUNG_REVIEW_gpt-6.2-sol.md) | — |
| NEARBUSH-T4 | `t = 4`: freie Scheiben, Post-Op, geschlossene Bauart `q^4 + C(q,2) q^2`. | erledigt | Fünf Zellen durch Phase 7 und 8 unterboten; `CA(7056; 4, 11, 8)` am 01.12.2026 bei ca-tools gemergt (PR #142). | dual-verifiziert, Drittprüfung, vom Ziel bestätigt | [T4_MINUS3Q2](../T4_MINUS3Q2_ANALYSIS.md); [M3_VORPRUEFUNG](../m3einreichung/M3_VORPRUEFUNG.md) | — |
