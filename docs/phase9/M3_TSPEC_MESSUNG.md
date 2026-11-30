# M3-TSPEC: Ist `tspec --t T` echt schwächer als `full-bg3`?

Datum 2026-11-30, Phase 9, Branch `claude/m3-tspec`, Basis `main @ 4e5a851`. Lauf-IDs `M3-TSPEC-ZAEHL` (Stufe 1), `M3-TSPEC-S2` (Stufe 2). Intern, keine Außenwirkung.
Hardware: Intel Xeon @ 2,10 GHz, 2 vCPU, `gcc -O3 -march=native -pthread`, Python 3.

## Ergebnis in drei Sätzen

1. Ja, an 7 von 9 gezählten Zellen `(q, T)`: dort ist `tspec` echt schwächer, bei Typ 1, Typ 2 oder beiden; Typ 0 und Typ 3 sind in beiden Modi gleich (je `q^3` Punkte). Bei `q = 13`, `T = 5, 6` gibt es keinen Unterschied.
2. Die Vorhersage für Typ 1 trifft in 9/9 Zellen. Typ 2 war nicht vorhergesagt und ist ebenfalls schwächer: bei `T = 4` für alle drei `q`, bei `T = 5, 6` für `q = 7, 11`.
3. Stufe 2 (`q = 7`, `T = 4`, Ziel `m = 600`): nach 20 min nicht gefunden. Das ist kein Befund über Existenz.

## Stufe 1: Zählung (keine Suche)

Skript [`scripts/m3_tspec/count_conditions.py`](../../scripts/m3_tspec/count_conditions.py) (SHA-256 `d8d4b28d…9993`). Es ruft `directions_and_normals()` und `check_m3()` aus [`scripts/phase9_m3_lift.py`](../../scripts/phase9_m3_lift.py) unverändert auf.

Was gezählt wird (aus der Spezifikation im Kopf von `phase9_m3_lift.py`): Typ 0 und Typ 3 sind `q^3` Punktbedingungen, unabhängig vom Modus. Typ 1 hat `3 · q · |D1|` Mengen (je Größe `q^2`), Typ 2 hat `3 · q^2 · |N2|` Mengen (je Größe `q`). Die Modi unterscheiden sich nur in `D1` (Paare `(e2(S), -e1(S))` für `(T-1)`-Teilmengen `S`) und `N2` (Paare `(e1(U), e1(U)^2 - e2(U))` für `(T-2)`-Teilmengen `U`). Die Tabelle nennt `|D1|` und `|N2|`; in jeder Zelle ist `D1(tspec) ⊆ D1(full)` und `N2(tspec) ⊆ N2(full)` (im Skript geprüft).

| `q` | `T` | Typ 0 t/f | Typ 1 `\|D1\|` t/f | Vorhersage Typ 1 | Typ 2 `\|N2\|` t/f | Typ 3 t/f | Mengen Typ 1 t/f | Mengen Typ 2 t/f | Unterschied |
|---:|---:|---|---|---|---|---|---|---|---|
| 7 | 4 | 343/343 | **28**/49 | 28 passt | **21**/49 | 343/343 | 588/1029 | 3087/7203 | Typ 1, 2 |
| 7 | 5 | 343/343 | **28**/49 | 28 passt | **28**/49 | 343/343 | 588/1029 | 4116/7203 | Typ 1, 2 |
| 7 | 6 | 343/343 | **21**/49 | 21 passt | **28**/49 | 343/343 | 441/1029 | 4116/7203 | Typ 1, 2 |
| 11 | 4 | 1331/1331 | **110**/121 | 110 passt | **55**/121 | 1331/1331 | 3630/3993 | 19965/43923 | Typ 1, 2 |
| 11 | 5 | 1331/1331 | **110**/121 | 110 passt | **110**/121 | 1331/1331 | 3630/3993 | 39930/43923 | Typ 1, 2 |
| 11 | 6 | 1331/1331 | 121/121 | 121 passt | **110**/121 | 1331/1331 | 3993/3993 | 39930/43923 | nur Typ 2 |
| 13 | 4 | 2197/2197 | 169/169 | 169 passt | **78**/169 | 2197/2197 | 6591/6591 | 39546/85683 | nur Typ 2 |
| 13 | 5 | 2197/2197 | 169/169 | 169 passt | 169/169 | 2197/2197 | 6591/6591 | 85683/85683 | keiner |
| 13 | 6 | 2197/2197 | 169/169 | 169 passt | 169/169 | 2197/2197 | 6591/6591 | 85683/85683 | keiner |

(t = `tspec --t T`, f = `full-bg3`.)

**Abweichung von der Vorhersage, je Typ:**
- Typ 0, Typ 3: kein Unterschied, wie vorhergesagt (implizit).
- Typ 1: 9/9 wie vorhergesagt.
- Typ 2: nicht vorhergesagt, Unterschied in 7 Zellen: `(7,4)` 21/49, `(7,5)` 28/49, `(7,6)` 28/49, `(11,4)` 55/121, `(11,5)` 110/121, `(11,6)` 110/121, `(13,4)` 78/169. Bei `(11, 6)` und `(13, 4)` ist Typ 2 der einzige Unterschied.

Bei `T = 4` ist `|N2| = C(q, 2)` in allen drei Fällen (21, 55, 78), also hier ist die Abbildung `{x, y} -> (x+y, x^2+xy+y^2)` injektiv; gezählt, nicht bewiesen.

**Zweite Implementierung:** Der C-Löser [`scripts/phase9_m3_search.c`](../../scripts/phase9_m3_search.c) (eigene `D1`/`N2`-Berechnung) gibt für dieselben 9 Zellen dieselben `|D1|`, `|N2|` aus (Aufruf mit `--init-file` der `opt_paws`-Liste, `--timeout 1`).

**Kontrollen (beide bestanden):**
- Positiv: `R3_q7_fullbg3_opt_paws_m607` gibt `total = 0` in `full-bg3` und in `tspec --t 4, 5, 6`.
- Negativ: `R3_q4_t4_tspec_m105` gibt `tspec --t 4` `total = 0`, `full-bg3` `total = 359` (Typ 0..3 = `0, 135, 224, 0`).

## Stufe 2: Suche `q = 7`, `tspec --t 4`

Ausgelöst, weil `(7, 4)` in Stufe 1 einen Unterschied zeigt. Löser `scripts/phase9_m3_search.c` (SHA-256 `cf8f0542…147f`, unverändert, nach `/tmp` kompiliert; Self-Test 8/8 PASS). Warmstart `--init-file data/phase9_m3/R3_q7_fullbg3_opt_paws_m607.txt` (SHA-256 `662191d6…080b`); der Löser streicht zu Beginn Zeilen mit geringster Alleinabdeckung bis `m = 600`. Startwert nach Streichung in allen Läufen: `init_unc = 7`, `by_type = (0,0,0,7)`.

Vorab-Prüfung: `N = 600 · 7 = 4200 < 4459` (Tabelle `(4, 10, 7)`, Wert aus dem Auftrag) und `< 4249` (eigenes `m = 607`). `m = 590` (`N = 4130`) wurde nicht begonnen, weil `m = 600` nicht erreicht wurde.

| Seed | Algorithmus, Parameter | Dauer | Durchsatz (`mv/s`) | `best_unc` | `by_type` |
|---|---|---:|---:|---:|---|
| 7601 | PAWS `--w03 2 --restart 3000` | 120,1 s | 66.349 | 7 | `(0,0,0,7)` |
| 7602 | wie 7601 | 120,0 s | 67.942 | 7 | `(0,0,0,7)` |
| 7603 | wie 7601 | 120,0 s | 67.387 | 6 | `(0,0,0,6)` |
| 7604 | wie 7601 | 120,0 s | 66.907 | 7 | `(0,0,0,7)` |
| 7605 | PAWS `--w03 4 --restart 100000` | 120,1 s | 61.152 | 7 | `(0,0,0,7)` |
| 7606 | PAWS `--w03 8 --restart 1000000` | 120,1 s | 61.414 | 7 | `(0,0,0,7)` |
| 7607 | SA (Standard) | 120,0 s | 1.606.120 | **3** | `(0,0,0,3)` |
| 7608 | PAWS `--w03 4 --tenure 8 --smooth 60 --restart 20000` | 120,1 s | 61.274 | 7 | `(0,0,0,7)` |
| 7609 | SA (Standard) | 120,0 s | 1.589.850 | 4 | `(0,0,0,4)` |
| 7610 | SA (Standard) | 120,0 s | 1.605.091 | 7 | `(0,0,0,7)` |

Alle Läufe `--threads 2`, Timeout 120 s (Löser-Obergrenze). Summe 20,0 min, kein Treffer. Belegart: **heuristische Suche erfolglos**, Budget 20 min bei `m = 600`; kein Befund über Existenz.

**Beobachtung (gemessen, 10 Läufe, nicht bewiesen):** Die verbleibenden Lücken liegen in allen Läufen nur bei Typ 3, also bei der Bedingung, die `tspec` nicht lockert. Die Lockerung von Typ 1 und Typ 2 hat in dieser Nachbarschaft der `m = 607`-Liste die Lücken nicht beseitigt. Dasselbe Stoppbild `(0,0,0,1)` meldet [`M3_46_27_IMPROVEMENT_REPORT.md`](M3_46_27_IMPROVEMENT_REPORT.md) §2.2 für `full-bg3` bei `m = 606`.

## Abweichungen

- In 3 von 10 Läufen SA statt PAWS (derselbe Löser, Schalter `--algo sa`).
- Löser ohne Checkpoint/Resume (`RULES.md` §4); Läufe je 120 s, Ergebnis je Lauf im Log.
- `verifiers/test_verifiers.py` nicht gelaufen: Das Binary `verifiers/ca_verify` fehlt in der frischen Kopie, Kompilieren in `verifiers/` wurde in dieser Umgebung verweigert. `sha256sum -c verifiers/SHA256SUMS` 3/3 OK, `git diff main -- verifiers/` leer. Kein Array erzeugt, daher keine Dual-Verifikation nötig.
- Logs der Suchläufe nur in `/tmp/m3t/`; die Schlusszeilen stehen in der Tabelle oben.

## Repro

```bash
python3 scripts/m3_tspec/count_conditions.py
gcc -O3 -march=native -pthread -o /tmp/m3s scripts/phase9_m3_search.c -lm
/tmp/m3s --q 7 --m 600 --mode tspec --t 4 \
  --init-file data/phase9_m3/R3_q7_fullbg3_opt_paws_m607.txt \
  --algo sa --timeout 120 --threads 2 --seed 7607
```
