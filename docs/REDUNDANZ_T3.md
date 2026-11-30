# Redundanzmessung `t = 3` (`docs/REDUNDANZ_T3.md`)

- **Datum/Phase:** 30.11.2026, Auftrag B (Messung, kein Rekordversuch, nichts nach außen). Lauf-ID `RED-T3`.
- **Basis:** `main @ 228ca5e`, Branch `claude/redundanz-t3`.
- **Programme (eigen, nur `numpy`):** [`scripts/redundanz/redundanz_t3.py`](../scripts/redundanz/redundanz_t3.py) (Schritt 1, 3), [`scripts/redundanz/redundanz_greedy.py`](../scripts/redundanz/redundanz_greedy.py) (Schritt 2)., [`scripts/redundanz/diag_972.py`](../scripts/redundanz/diag_972.py) (freie Einträge, Blockstruktur `(3, 11, 9)`).
- **Hardware:** Cloud-Sitzung, 2 Kerne Intel Xeon 2,30 GHz, Python 3.13, numpy 2.5.3, 1 Thread.
- **Gates:** `sha256sum -c verifiers/SHA256SUMS` 3/3, `test_verifiers.py` 23/23, `git diff main -- verifiers/` leer. Geschützte Pfade ohne Diff.
- **Rohdaten:** [`redundanz/measure_t3.json`](redundanz/measure_t3.json) (volle Histogramme), [`redundanz/greedy_972_runs.json`](redundanz/greedy_972_runs.json).

## Arrays

Die 9 Phase-8-Zellen `t = 3` (Pakete bei `ca-tools`) mit dem `cmd` aus `docs/phase8/submission_prep/pkg*/claims.csv` neu erzeugt (`scripts/phase7_lift.py`). **SHA-256 9/9 gleich** `pkg*/SHA256SUMS`. Zeile `i` gehört zum Repräsentanten `R[i // q]`; Zeile `i mod q` ist der Koeffizient `a_0` (Zeilenordnung von `lift()`).

## 1. Trefferzahlen je Spaltentripel

„einmal“: Anteil der `(Tripel, Tupel)`-Paare, die genau eine Zeile trifft. „streichbar“: Zeilen, deren Tupel alle mindestens zweimal vorkommen (einzeln streichbar). Belegart: gezählt, alle Paare (`unc = 0` in allen 9).

| Zelle `(t, k, v)` | `N` | einmal | Mittel | max. Treffer | eindeutige Tupel je Zeile (min / Median) | einzeln streichbar | identische Zeilen |
|---|---:|---:|---:|---:|---|---:|---:|
| `(3, 11, 9)` | 972 | 84,8 % | 1,333 | 5 | 9 / 120 | **0** | 0 |
| `(3, 13, 11)` | 1870 | 81,2 % | 1,405 | 8 | 10 / 220 | **0** | 0 |
| `(3, 15, 13)` | 3094 | 83,3 % | 1,408 | 10 | 48 / 370 | **0** | 0 |
| `(3, 21, 19)` | 9747 | 87,3 % | 1,421 | 14 | 46 / 1122 | **0** | 0 |
| `(3, 27, 20)` | 17125 | 80,9 % | 2,141 | 276 | 0 / 1132 | 6 | 5 |
| `(3, 27, 21)` | 17250 | 82,2 % | 1,863 | 151 | 0 / 1263 | 5 | 4 |
| `(3, 27, 22)` | 17700 | 83,0 % | 1,662 | 79 | 0 / 1567 | 4 | 3 |
| `(3, 27, 23)` | 18325 | 83,7 % | 1,506 | 33 | 0 / 1687 | 3 | 2 |
| `(3, 27, 24)` | 19050 | 83,6 % | 1,378 | 18 | 0 / 2065 | 4 | 2 |

**Befund `v = q` (4 Zellen):** keine Zeile einzeln streichbar. Gut 80 % aller Tupel hängen an genau einer Zeile.

**Befund `v < q` (5 Zellen, `q = 25`):** Die einzeln streichbaren Zeilen sind exakte Duplikate. Ursache: Ein Repräsentant mit `c = d = 0` ergibt konstante Auswertungsspalten `P(x) = a_0`; die Abbildung `pi` (`z >= v` → `0`) macht die Zeilen `a_0 = 0` und `a_0 = v..24` gleich. Je solchem Repräsentanten `q − v` Duplikate (`v = 20..23`: `R[0]`; `v = 24`: `R[0] = (0,0,22,22)` und `R[1] = (0,0,23,23)`).
Duplikate entfernt (Befehl `awk '!s[$0]++'`), mit **beiden** Verifiern gezählt (Exit 0, 0), nur in `/tmp`, **nicht abgelegt, nicht eingereicht**:

| Zelle | eingereicht `N` | ohne Duplikate `N` | SHA-256 (ohne Duplikate) |
|---|---:|---:|---|
| `(3, 27, 20)` | 17125 | **17120** | `aa29f2e54c76b4a1fcd725f968994766124398cc44861978642b1727e4cd5498` |
| `(3, 27, 21)` | 17250 | **17246** | `06557b80a371d923f502a4587516a4edc81ff07f973f35f103d039bb37c1c473` |
| `(3, 27, 22)` | 17700 | **17697** | `c9e3afc6da2a3951d20ffb836f3289280449d603f0d24cdcf2f4fc33dcd65dbf` |
| `(3, 27, 23)` | 18325 | **18323** | `cf543ee2d3a161535d5cf479f666726fe315e2d18f2b9f204f5824b4430b38cc` |
| `(3, 27, 24)` | 19050 | **19048** | `144735e5c93d2a2a7f59f53904c427611c24ffdbb9311fb00b85bee01ef7fa01` |

Die eingereichten Arrays bleiben gültig; sie tragen 2–5 überzählige Zeilen. Die Zeilenzahl der Bauart ist damit `m·q − (q − v)·#{R mit c = d = 0}`, nicht `m·q` (Belegart: gezählt für diese 5 Zellen; die Formel ist Argument).

## 2. Gierige Streichung `(3, 11, 9)`

- **Phase A**, 100 Läufe, Seeds `20261130..20261229`: **100/100 `N = 972`**. Zwangsläufig: Ohne einzeln streichbare Zeile ist die erste Streichung unmöglich, und Streichungen senken Zählungen nur.
- **Phase B** (freie Einträge neu belegen, dann streichen, wiederholen), 100 Läufe, Seeds `20262130..20262229`: **100/100 `N = 972`, 0 Umbelegungen.**
- Ursache: Das ganze Array hat nur **9 freie Einträge** (Eintrag, dessen sämtliche 45 Tupel noch einmal vorkommen): Spalte `b` der 9 Zeilen von `R[2] = (0,0,8,8)`. Bei jeder Zeile ist höchstens die Hälfte ihrer eindeutigen Tupel über eine einzelne Umbelegung eines freien Eintrags erreichbar (ohne Rücksicht auf Konflikte gezählt), bei keiner alle.
- Zeitbudget 30 min CPU, verbraucht **32 s** (Ende durch Stillstand, nicht durch Zeitlimit). Durchsatz entfällt (keine Züge).
- Gezählt mit `verifiers/`: Ergebnis byte-gleich zum Ausgangsarray (SHA `a62790bb…303d85`); `ca_verify … 3 9` Exit 0, `verify_independent.py --expected-n 972 --expected-k 11 … 3 9` Exit 0.
- **Belegart:** Heuristische Streichung erfolglos; Ursache: keine Redundanz auf Einzelzeilen- und Einzeleintragsebene. Kein `N < 972`.

## 3. Struktur

- `(3, 11, 9)`: keine Zeile gestrichen, also nichts zuzuordnen. Die Redundanz sitzt blockweise: Die Zahl der eindeutigen Tupel je Zeile ist innerhalb jedes der 108 Repräsentanten-Blöcke (9 Zeilen) gleich (gezählt, 108/108). Kleinste Werte: `R[0] = (0,0,6,8)` mit 9 je Zeile (konstante Auswertungsspalten, eindeutig nur `(a_0, 6, 8)` auf den 9 Tripeln `(x, a, b)`), dann `R[2] = (0,0,8,8)` mit 32, dann Blöcke mit 41–48. Streichen ginge nur als ganzer Block `R[0]` (81 Tupel auf andere Blöcke umzulegen), nicht über verstreute Zeilen.
- `v < q`: Die streichbaren Zeilen liegen alle in Blöcken mit `c = d = 0` (`R[0]`, bei `v = 24` auch `R[1]`), Zeilen `a_0 ∈ {0, v..24}`. Ganze Blöcke fallen nicht weg; je Block bleibt eine der identischen Zeilen.

## Nicht gemacht

- Schritt 2 nur für `(3, 11, 9)` (Auftrag). Für `v < q` ist nur die Duplikat-Entfernung gezählt, keine gierige Streichung darüber hinaus.
- Keine Ablage der Duplikat-freien Arrays unter `results/` oder `data/` (keine Einreichungsabsicht, Gates §2a–e nicht gelaufen).
