# Übergabe Prüfer-/Orchestrator-Chat, 03.12.2026 mittags

Für das nächste Claude-Fenster (Opus bis Sonntag 06.12., dann Fable). Zuerst lesen: `AGENTS.md`, `STATUS.md`, `docs/ANSAETZE.md`, `RULES.md`, bei Theorie `docs/FELD.md`. Diese Datei ergänzt sie nur um Arbeitsweise und offene Fäden.

## 1. Rolle und Regeln (Justus)

- Du, Deutsch, kurz (Handy), sparsam mit Kapazität.
- Nur Branch plus PR, Justus mergt. Vor jedem Push prüfen, ob der PR des Branches noch offen ist.
- `chrispbsmolen/ca-tools` nur lesen, einreichen tut Justus. Nichts nach außen ohne Freigabe.
- `verifiers/` und geschützte Pfade nicht anfassen.
- Einreichungen sind **pausiert** (Justus, 02.12.). Theorie hat Vorrang.
- Bauart `k = q + 2`, Coset-Lift: `builds_on` ohne `new` (`RULES.md` Nr. 6).
- Helfer:
  - Codex ist für `matmul-rank-n2m` reserviert.
  - GPT 6.2 Astra nur per Batch über die Gemini Bridge (`ask_openrouter`, `batch: true`).
  - Gemini-App-Prompts in Teilschritten mit OK, außer bei Deep Research.
  - **Antigravity-Aufträge immer mit Modellempfehlung und Reasoning-Stufe.** Faustregel: Gemini 4 Neon, wenn Beweisschritte oder Reduktionen selbst begründet werden müssen (high, bei neuen Argumenten xhigh). Hydrogen (high), wenn ein fertiges Verfahren nur abgearbeitet wird.
- Technik:
  - `gh` GraphQL ist gesperrt. PRs über REST anlegen: `gh api repos/Justus42/covering-arrays-theory/pulls -f title=… -f head=… -f base=main -f body=…`.
  - Die ca-tools-PRs sind über die API nicht lesbar (403). Stattdessen: `git ls-remote upstream 'refs/pull/*/head'` und `git fetch upstream pull/N/head:prN`, im Klon `/home/claude/ca-tools` (Remote `upstream`).

## 2. Stand 03.12.

**ca-tools:**
- Gemergt und in der Tabelle: #145 (Ersatz `CA(1294336; 5, 18, 16)`) und #150 (7 LIN-2D-Zellen, Tabelle `017bc01`).
- Neu seit 02.12.: #151 und #153 (`v = 3`, keine Konkurrenz) sowie #152 (Checkliste, Regel 6 „zurückgezogene Arrays“). Unsere Praxis entspricht dem schon.

**Theorie:**

| Thema | Stand | Belegart / offen |
|---|---|---|
| LIN-2D | bewiesen (Codex, #111) | gelesen |
| C.2-Gleichheit `N(q) = q² + qs − s` | Astra: s ≥ 32 ([Lesevermerk](extern/ASTRA_C2_LESEVERMERK.md)); Dots: s ≥ 16 ([Gegenlese](extern/DOTS_LIN2D_GEGENLESE_2026-12-03.md), #122) | Skript reproduziert, Herleitungen **nicht** gegengelesen |
| `q = 9` | `104 ≤ N(9) ≤ 105` (Dots, 103 ausgeschlossen) | wie oben; 104 offen |
| `m₃(3)` (M3, full-bg3) | `42 ≤ m₃(3) ≤ 43`; M = 42: 1.397/1.404 Bahnen DRAT-UNSAT, 7 Teil-B-Bahnen mit 49 Teilfällen offen (#123, [§6](phase9/M3_EXAKT_KLEIN.md)) | Reduktionen §2, §6.2 und Vollständigkeit `enum_cubes_q3.cpp` (M = 41, 42) nicht gegengelesen |
| LIN-3D | verworfen; Modusvergleich korrigiert (#121) | — |
| Geometrie-Einordnung | Deep Research: Problem in der Literatur nicht gefunden; Ball–Blokhuis 1996 als Werkzeug ([DR](extern/DR_GEOMETRIE_2026-12-02.md)) | Fundstellen nicht nachgelesen |

**Modusfalle M3:** `R3_q4_t4_tspec_m105.txt` gilt nur in `tspec --t 4`, in full-bg3 hat sie 359 Lücken. Bei `q = 9` ist `R3_q9_fullbg3_opt_paws_m1319.txt` in full-bg3 gültig (nachgerechnet 03.12.).

## 3. Laufend

- **Antigravity `M3-Q3-M42-REST`** (Neon, high):
  - Schritt 1: Resume der 49 Teilfälle mit `sub-timeout 1200 s`, 2 h, parallel `enum_cubes_q3.py` für M = 41 ohne Zeitlimit.
  - Schritt 2 nur bei Restfällen: Vorschlag zur Symmetriebrechung über den Stabilisator der Teil-B-Würfel, schriftlich begründet, dann auf OK warten.
  - Erwartung: `m₃(3) = 43`.
  - Beim Prüfen darauf achten: welche Fassung (vor/nach den Typ-S-Schranken) welche Bahnen bewiesen hat, ob alle CSV-Zeilen `s VERIFIED` tragen und ob die Begründung neuer Zusatzklauseln im Bericht steht.

## 4. Sonntag (Fable)

1. Gegenlese A–E. Die Übergabe vom 01.12. war eine Chatnachricht von Justus und liegt nicht im Repo. Die Aufgaben und ihr Stand:
   - **A** Register nachziehen (ANSAETZE LIN-2D, P8-REST, THEOREMS, FELD BL-QUAD, STATUS): erledigt (Claude Opus); gegenlesen, ob die Belegarten stimmen.
   - **B** Ersatz-Pilot `CA(1294336; 5, 18, 16)` aus `R_q16_lin_m316`, drei Prüfer, Release: erledigt, ca-tools #145 gemergt ([P8_ERSATZ_LIN316](p8rest/P8_ERSATZ_LIN316.md)).
   - **C** Vorprüfung der Zellen `k = q + 2` für `q = 9, 16, 25` und `t = 3..6` samt `v < q`, Literatur, builds_on/HOW: erledigt ([LIN2D_VORPRUEFUNG](p8rest/LIN2D_VORPRUEFUNG.md)); 7 Datei-Zellen über ca-tools #150 in der Tabelle.
   - **D** Prüft full-bg3 die Normalen `(0, *, *)`? Nein: `directions_and_normals` liefert in full-bg3 nur `(1, α, β)`, also `q²` Normalen, nicht `(0, 1, β)` und `(0, 0, 1)` (`scripts/phase9_m3_lift.py`, Zeile 115 ff.). Die gelifteten Arrays sind davon unberührt, denn sie sind unabhängig voll geprüft. Offen ist nur, ob die Modellbedingung zum Liftsatz für M₃ passt (analog zu Aussage A); das gehört zu Punkt 4.
   - **E** Codex' Astra-PR und `L_C.1(13) = 228`: gelesen, Wert gerechnet ([ANSAETZE](ANSAETZE.md) SOL-3, [M3_UNTERGRENZE_codex](extern/M3_UNTERGRENZE_codex.md) §6).
2. Astra C.2 §§2–5 und Dots' Ergänzung (Kernlemma, (6), (7), (10), Tests 2 und 3 bei q = 9). Ball–Blokhuis für 3 ≤ s < 16 prüfen.
3. `M3_EXAKT_KLEIN` §2 und §6.2 (H1, Typ-S-Schranken, `S_3`-Lex, §2.5(3) bei M = 42), Stichprobe in `enum_cubes_q3.cpp`.
4. Liftsatz für Lean formulieren.
5. q+3-Lücke: 3D-Dichotomie (volle Ebene gegen schwere Klasse), im Stil von Astra.

## 5. Kandidaten danach (Justus entscheidet)

- `q = 9`, N = 104: exakter SAT-Test im 2D-Modell mit DRAT (Antigravity, Neon xhigh), sobald M3 durch ist.
- Einreichungen wieder aufnehmen, wenn die Theorie steht: externe LIN-2D-Zellen `(6, 18, 16)`, `(5, 27, 25)`, Paket B M3 (`(6, 14, 11)`, `(6, 16, 13)`), restliche `v < q`-Zellen. Vorher mit Tabelle und Bai abgleichen.
- Kontakt nach außen (Expertenmeinung, MathOverflow) nur nach Fables Gegenlese und mit Freigabe.
