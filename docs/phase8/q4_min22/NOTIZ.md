# Modell-Minimum für `q = 4`: keine Liste mit höchstens 21 Vertretern

- **Stand:** 29.11.2026, Branch `claude/phase8-q4-minimum` ab `main @ b433ee7`. Erzeugt von Claude (Fable 5.2) in einem Chat außerhalb des Projekts, auf Auftrag von Justus.
- **Aussage:** Im Modell `M(R)` mit `q = 4`, `v = 4`, `k = 6` gibt es keine Vertreterliste `R` mit `|R| <= 21`. Zusammen mit der Liste `data/phase8_baer_v2/R_q4_v4_r1_m22.txt` ist das Modell-Minimum damit `22`.
- **Status:** behauptet. **Belegart:** Rechnung mit Zertifikat (32 DRAT-Beweise, alle von `drat-trim` bestätigt), dazu ein Argument (Fallunterscheidung, Abschnitt 4) und eine vollständige Aufzählung (Hilfssatz, Abschnitt 3). Niemand außer dem Erzeuger hat Argument und Programme gelesen.
- **Keine Außenwirkung.** Kein Neuheitsanspruch, keine Literaturprüfung. Die Aussage betrifft nur das Modell, nicht `CAN(t, 6, 4)`.
- **Folge für die Tabelle:** Das Modell kann `(4, 6, 4)` nicht unter `22 * 16 = 352` drücken. Der Tabellenwert `340` bleibt für diese Bauart außer Reichweite.

## 1. Definition (aus `scripts/phase7_lift.py`)

Ein Vertreter ist ein Tupel `(c, d, a, b)` aus `GF(4)^4`. `M(R)` hat je Vertreter eine Zeile mit den Spalten `c + al*d` für `al = 0, 1, 2, 3`, dann `a`, dann `b`. Die Liste ist gültig, wenn `M(R)` ein `CA(|R|; 2, 6, 4)` ist. `GF(4)` hat die Elemente `0, 1, 2, 3` mit Addition als XOR und `2*2 = 3`, `2*3 = 1`, `3*3 = 2`; das ist dieselbe Beschriftung wie in `GeneralGF`.

Doppelte Vertreter helfen nie. Gesucht ist also eine Menge von höchstens 21 der 256 Tupel.

## 2. Kodierung und Eichung

`src/enc.py` schreibt eine CNF-Formel: eine Variable je Tupel, je Spaltenpaar und Symbolpaar eine Klausel (240 Klauseln, direkt aus der Definition erzeugt), dazu „höchstens `m` Variablen wahr“ als Zähler nach Sinz (2005).

| Kontrolle | Ergebnis |
|---|---|
| Liste mit 22 aus `data/phase8_baer_v2/`, geprüft mit `src/check_list.py` und mit `scripts/phase7_lift.py --check-m` | beide `0` Lücken |
| dieselbe Liste ohne die letzte Zeile | `10` Lücken, Exit `1` |
| `q = 3`, `m = 12` | lösbar, gefundene Liste hat `0` Lücken |
| `q = 3`, `m = 11` | unlösbar, DRAT von `drat-trim` bestätigt |
| Zähler: `n = 8`, `k = 1..8` vollständig; `n = 256`, `k = 21` an 120 Zufallsbelegungen (`src/test_card.py`) | `0` Abweichungen |
| Liste mit 22 als feste Belegung in der Formel für `m = 22` und für `m = 21` | lösbar und unlösbar |

## 3. Hilfssatz (vollständige Aufzählung)

Eine Punktmenge von `AG(2, 4)` heißt hier blockierend, wenn sie jede der 16 Geraden `c + al*d = u` trifft. Waagerechte sind die vier Geraden `d = const`.

**Hilfssatz.** Jede blockierende Menge hat mindestens 4 Punkte. Jede blockierende Menge mit höchstens 5 Punkten enthält eine volle Waagerechte.

Beleg: `src/lemma_block.py` und, getrennt geschrieben mit anderer Körperarithmetik, `src/lemma_block2.py` zählen alle Teilmengen bis Größe 5 durch. Ergebnis beider: 4 blockierende Mengen der Größe 4, 48 der Größe 5, keine davon ohne volle Waagerechte.

## 4. Fallunterscheidung (Argument)

Sei `R` gültig mit `|R| <= 21`. Für ein Symbol `s` sei `n_s` die Zahl der Vertreter mit `a = s` und `A_s` die Menge ihrer Punkte `(c, d)`.

1. `A_s` ist blockierend: Die Spaltenpaare (`al`, `a`) verlangen zu jedem `u` einen Vertreter mit `c + al*d = u` und `a = s`. Also `n_s >= |A_s| >= 4`.
2. Die zwei kleinsten der vier Zahlen `n_s` sind höchstens 5. Wäre die zweitkleinste mindestens 6, dann wäre die Summe mindestens `4 + 6 + 6 + 6 = 22`.
3. Nach dem Hilfssatz enthalten die zugehörigen `A_s` je eine volle Waagerechte.
4. Dasselbe gilt für `b`.
5. Drei Arten von Umformungen führen gültige Listen in gültige Listen gleicher Größe über:
   - Umbenennen der Symbole in `a`,
   - Umbenennen der Symbole in `b`,
   - `d -> kappa*d + rho` mit `kappa != 0`. Die neue Spalte `al` ist die alte Spalte `al*kappa`, verschoben um die Konstante `al*rho`. Das ist eine Vertauschung von Spalten und eine Umbenennung von Symbolen je Spalte.
6. Mit diesen Umformungen erreicht man: Die `a`-Symbole `0` und `1` haben je höchstens 5 Vertreter. Symbol `0` belegt jeden Punkt der Waagerechten `d = 0`, Symbol `1` jeden Punkt von `d = X` mit `X = 0` (gleiche Waagerechte) oder `X = 1` (verschiedene). Die `b`-Symbole `0` und `1` haben je höchstens 5 Vertreter und belegen jeden Punkt von `d = E` und `d = F`, mit `E, F` beliebig aus `0..3`.

Das sind `2 * 4 * 4 = 32` Fälle `aX_bEF`. Jede gültige Liste mit höchstens 21 Vertretern erfüllt nach Umformung die Formel eines dieser Fälle. Sind alle 32 Formeln unlösbar, gibt es keine solche Liste. Weitere Symmetrien werden nicht benutzt.

`src/cases.py` schreibt je Fall die Formel aus Abschnitt 2 für `m = 21`, vier Zähler „höchstens 5“ und 16 Klauseln für die vollen Waagerechten.

| Kontrolle der Fallunterscheidung | Ergebnis |
|---|---|
| Fall-Formeln gegen eine getrennt geschriebene direkte Auswertung, 400 Zufallslisten, Schranken 22 bis 24 (`src/semantic_test.py`) | `0` Abweichungen, 77 erfüllende Listen dabei |
| Umformungen aus Punkt 5 an 2000 Zufallsfällen (`src/symmetry_test.py`) | gültig bleibt gültig, ungültig bleibt ungültig |
| Dieselben 32 Fälle mit Schranke 22 statt 21 (Positivkontrolle) | 29 Fälle lösbar, jede gefundene Liste hat `0` Lücken |

## 5. Ergebnis

Alle 32 Fälle sind unlösbar. Jeder DRAT-Beweis ist von `drat-trim` mit `s VERIFIED` bestätigt. Einzelwerte in `RESULTS.txt`, Prüfsummen der 32 Formeln in `SHA256SUMS.cnf`.

- Löserzeit zusammen 285 s, Prüfzeit 398 s, auf 2 Kernen in knapp 6 Minuten. Der längste Fall braucht 33 s.
- Zwei vollständige Läufe; Formeln und DRAT-Dateien sind in beiden bytegleich.
- DRAT-Dateien zusammen 732 MB, nicht im Repo.
- Negativkontrolle für `drat-trim`: ein gekürzter Beweis und ein Beweis gegen die falsche Formel geben `s NOT VERIFIED`.

Programme: CaDiCaL `rel-2.1.3` (Commit `f13d74439a5b5c963ac5b02d05ce93a8098018b8`, `arminbiere/cadical`), `drat-trim` (Commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`, `marijnheule/drat-trim`), Python 3.13.

## 6. Was nicht trug

- Die Formel ohne Fallunterscheidung blieb nach 14 Minuten unentschieden (zwei Läufe, einer mit festem Vertreter `(0,0,0,0)`).
- Die 32 Fälle ohne die vier Zähler „höchstens 5“: ein Probefall blieb nach 300 s unentschieden.
- Aufteilung nach Vielfachheiten je Punkt (15504 Fälle): Probefälle brauchten bis über 120 s, verworfen.
- CP-SAT (OR-tools 9.15) findet bei `m = 22` sofort eine Liste, entscheidet aber schon `q = 3`, `m = 11` nicht in 60 s. Für diese Frage nicht benutzt.

## 7. Grenzen

- Die Zertifikate belegen nur, dass die 32 Formeln unlösbar sind. Dass diese Formeln die Frage abdecken, hängt an Abschnitt 4 und am Kodierer. Beides ist getestet, aber nur vom Erzeuger gelesen.
- Die Fallunterscheidung benutzt die Schranke 21. Für andere Schranken oder andere `q` gilt sie nicht ohne neue Rechnung.
- Abweichung vom Auftrag: Die erste Auswertung des Hauptlaufs las `s VERIFIED` wegen eines Wagenrücklaufs in der Ausgabe von `drat-trim` als „nicht bestätigt“. Das Skript wurde berichtigt und der ganze Lauf wiederholt.
- Verbrauch: rund 40 Minuten Löserzeit, vorab festgelegt waren 60.

## 8. Nachrechnen

```bash
cd docs/phase8/q4_min22/src
export CAD=<Pfad>/cadical DT=<Pfad>/drat-trim
python3 lemma_block.py && python3 lemma_block2.py
python3 test_card.py $CAD && python3 semantic_test.py $CAD 400 && python3 symmetry_test.py
W=$(mktemp -d) && python3 cases.py $W
(cd $W && sha256sum -c <Repo>/docs/phase8/q4_min22/SHA256SUMS.cnf)
ls $W/*.cnf | xargs -n1 basename | sed 's/.cnf//' | xargs -P 2 -I{} ./run_case.sh $W {}
sort $W/RESULTS.txt | awk '{print $1, $2, $6}'     # 32 Zeilen mit cadical_rc=20 und drattrim_verified=1
```

## 9. Gegenprobe durch den Prüfer (Lauf `P8-Q4-GEGENPROBE`)

Nachtrag vom 29.11.2026, Claude (Fable 5.2) im CA-Chat, zweite Instanz desselben Modells wie der Erzeuger, also kein unbeteiligtes Modell im Sinne von Regel 2d.

- **Abschnitt 4 gelesen:** trägt. Geprüft sind die Zählung (`4 + 6 + 6 + 6 = 22 > 21`) und die Normierung (die Abbildungen `d -> kappa*d + rho` bringen jedes Paar verschiedener Waagerechter auf `(0, 1)`; danach bleibt für die b-Seite keine Freiheit, also 16 Kombinationen). Belegart: gelesenes Argument, nicht formal.
- **Abschnitt 3 wiederholt:** `lemma_block.py` und `lemma_block2.py` geben hier dieselben Zahlen (4, 48, keine ohne volle Waagerechte). Der zweite Teil folgt auch aus der Bruen-Schranke `q + sqrt(q) = 6` in Notiz 4 §1.
- **Eigene Rechnung:** `scripts/pruefer/q4_indep.py`, ohne Code aus `src/`. Zielfrage `|R| <= 21` für `CA(.; 2, 6, 4)` im Modell. Modus: SAT, Definition aus `scripts/phase7_lift.py`, Zähler als Totalizer (python-sat 1.9.dev25), 32 Fälle wie in Abschnitt 4. Kein Seed. Hardware: 2 Kerne, Linux x86-64. Kein Zeitlimit gesetzt; Durchsatz entfällt.

| Lauf | Ergebnis | Laufzeit |
|---|---|---|
| Schranke 21, CaDiCaL 1.9.5 | 32/32 `UNSAT` | `50 s` |
| Schranke 21, Glucose 4 | 32/32 `UNSAT` | `140 s` |
| Schranke 22, CaDiCaL 1.9.5 | 29 `SAT`, 3 `UNSAT` (`a0_b11`, `a0_b22`, `a0_b33`); alle 29 Listen `0` Lücken nach `uncovered_pairs` | `3 s` |

- **Belegart:** Löseraussage ohne Zertifikat. Die DRAT-Dateien aus Abschnitt 5 hat der Prüfer nicht gesehen und `drat-trim` nicht laufen lassen. Die Eichung `q = 3` hat er nicht wiederholt.
