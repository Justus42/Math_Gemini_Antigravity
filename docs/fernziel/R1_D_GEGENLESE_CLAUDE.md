# Gegenlese R1-D: exakte Überdeckung `q = 5`, `k = 7` (`docs/fernziel/R1_D_GEGENLESE_CLAUDE.md`)

- **Datum:** 04.12.2026, Claude (Opus, Orchestrator). Gegenstand: [`R1_D_Q5_EXAKT.md`](R1_D_Q5_EXAKT.md) (Claude Code, PR #142).
- **Ergebnis:** Das Kodierungsargument (§3) trägt. Zusammen mit dem geprüften DRAT-Zertifikat des monolithischen Laufs: **`q = 5`: keine exakte Überdeckung, Belegart B.** Kein Neuheitsurteil.

## Geprüft

| Punkt | Urteil |
|---|---|
| §3, Lösung ⇒ Belegung: (A) mindestens/höchstens eins, (B) beide Richtungen und „höchstens eins“ | trägt. Für „höchstens eins“ wird gebraucht, dass jedes nicht konstante `v` mit `\|K\| ≥ 3` ein nicht konstantes Tripelobjekt enthält (zwei Stellen mit verschiedenen Werten plus eine beliebige dritte); das gilt |
| §3, Belegung ⇒ Lösung: Induktion über `\|K\|` von 7 abwärts gibt `z(K, v)` ⇔ „ein Wort aus `F` hat `v` auf `K`“; zwei verschiedene Wörter mit `u` auf `J` unterscheiden sich in einem `c ∉ J` und verletzen (A) | trägt |
| Kodierer [`r1d_sat_encode_hier.py`](../../scripts/r1d/r1d_sat_encode_hier.py) gegen §3 | Klauseln (A), (B) wie beschrieben; Wortvariablen nur für nicht konstante Wörter |
| Reproduktion | CNF für `q = 5`, `k = 7` neu erzeugt: SHA-256 `a4da5ab1…a51ce830`, gleich dem Bericht (274 680 Variablen, 5 072 480 Klauseln) |
| Kontrolle `q = 3`, `k = 4` | eigene Zählung (unabhängiges Programm): 27 Lösungen, gleich dem Bericht |

Nicht geprüft: CaDiCaL- und drat-trim-Läufe nicht wiederholt (Laufzeit ≈ 70 min); verlassen auf `s VERIFIED` aus dem Bericht. Fallteilung §2 nicht gegengelesen (für das Ergebnis nicht nötig).

## Einordnung

Für `q = 3` und `q = 5` hat kein `CA(N; 3, q+2, q)` den ganzen Paarüberschuss auf einer Permutation. Der fraktionale Zeuge aus R1 ist damit in seinem Kern für die beiden kleinsten Fälle ganzzahlig nicht realisierbar. Ein allgemeiner Beweis für ungerade `q` fehlt; `q = 7` (`k = 9`) wäre rechnerisch deutlich größer.
