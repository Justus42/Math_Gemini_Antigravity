# LIN2D-Q9-EXAKT: Gibt es bei `q = 9` eine Liste unter 105? (`docs/p8rest/LIN2D_Q9_EXAKT.md`)

- **Datum/Phase:** 02.12.2026, 07:00–08:15 UTC, Phase-8-Rest. Lauf-ID `LIN2D-Q9-EXAKT`. Freigabe Justus (02.12., 08:18 MEZ). Claude (Opus), Branch `claude/lin2d-q9-exakt`.
- **Ziel:** `min |R|` im Modell `M(R)`, `q = v = 9`, `k = 11` (Liste `105` aus `LIN-2D`, Untergrenze Satz C.2: `99`, informell). Lift wäre `CA(|R| · 9^(t-2); t, 11, 9)`.
- **Modus:** CP-SAT (OR-Tools 9.15), [`scripts/p8lin/m2_exakt.py`](../../scripts/p8lin/m2_exakt.py): 6561 Binärvariablen `x(c, d, a, b)`, Bedingungen Typ 0, 1, 2 als Klauseln; Symmetriebrechung abschaltbar (Klassengrößen absteigend, `(0, 0, 0, 0)` in `R`). Keine Schranke aus Satz C.2 im Modell.
- **Hardware:** Intel Xeon @ 2,10 GHz, 2 vCPU, 2 Worker. Seed: Vorgabe von CP-SAT.
- **Abbruch:** Zeitgrenze je Lauf; Gesamtbudget 1 h.

| Lauf | Einstellung | Zeit | Ergebnis | Schranke |
|---|---|---|---|---|
| Kontrolle `q = 4`, min | mit Symmetriebrechung | 300 s | **22** gefunden (= bekanntes Minimum) | 1 |
| Kontrolle `q = 4`, `<= 21` | mit Symmetriebrechung | 240 s | UNKNOWN (bekannt: unmöglich) | 0 |
| `q = 9`, min, Hinweis Liste 105 | mit Symmetriebrechung | 1500 s | 108 | 1 |
| `q = 9`, min, Hinweis Liste 105 (LNS um die Liste) | ohne Symmetriebrechung | 1200 s | **105**, keine kleinere gefunden | 0 |

## Ergebnis

**Erfolglos, unentschieden.** Keine Liste unter 105 gefunden; Optimalität nicht belegt. Ursache: Die Formulierung hat keine brauchbare untere Schranke (LP-Wert `q^2`, Solver-Schranke 0–1); schon bei `q = 4` beweist sie `>= 22` in 4 min nicht (dort war eine Fallunterscheidung mit Hilfssatz zu blockierenden Mengen nötig, THEOREMS „Wert `q = 4`“). Die Symmetriebrechung verträgt sich nicht mit dem Hinweis (Lauf 3 landet bei 108).

Bewertung für die Einreichung: kein Hinweis auf eine kleinere Liste aus 20 min Nachbarschaftssuche um die lineare Liste; das ist schwacher Beleg. Ein Beweis von `min = 105` bräuchte die Struktur der Klassen (blockierende Mengen für `q` Richtungen in `AG(2, 9)`), nicht rohe Suche.

## Belegart

Heuristische Suche erfolglos (Ursache oben); Positivkontrolle `q = 4`: Minimum gefunden, Unmöglichkeit nicht gezeigt.

## Nachtrag LIN2D-Q9-BRUEN

### Gültigkeit der Zusatzbedingungen

Sei $q=s^2$ und $C$ der Träger einer Symbolklasse in einer der beiden Zusatzspalten, also die Menge ihrer verschiedenen Koeffizientenpunkte $(c,d)$. Typ 1 verlangt, dass $C$ jede nichtwaagerechte Gerade trifft. Sei $P_\infty$ der Fernpunkt der Waagerechten. In der projektiven Ebene trifft $C\cup\{P_\infty\}$ damit auch jede Waagerechte und die Ferngerade. Wenn $C$ keine volle Waagerechte enthält, gibt es zwei Fälle.

- Enthält $C$ eine volle nichtwaagerechte Gerade, muss es auch deren $q-1$ affine Parallelen treffen. Also gilt $|C|\ge 2q-1\ge q+s$.
- Andernfalls enthält $C\cup\{P_\infty\}$ keine projektive Gerade. Die Bruen-Schranke für nichttriviale projektive blockierende Mengen ergibt $|C|+1\ge q+s+1$. [Notiz 4, §1](../phase8/NOTIZ_4_UNTERGRENZEN_C1_C2.md#1-rahmen-und-vorarbeit)

In jeder Symbolklasse gilt somit $|C|\ge q+s(1-f)$, wobei $f=1$ genau dann gilt, wenn $C$ eine volle Waagerechte enthält. Für $f=1$ folgt die Schranke schon aus den $q$ Punkten dieser Geraden. Das gilt für jede gültige Liste.

Im CP-SAT-Modell ist die Punktvariable das Oder der Tupelvariablen am Punkt mit dem betreffenden Symbol. Eine Geradenvariable ist das Und der $q$ Punktvariablen dieser Waagerechten. Die Klassenvariable $f$ ist das Oder ihrer Geradenvariablen. Damit beschreiben die Hilfsvariablen den tatsächlichen Träger, auch wenn am selben Punkt mehrere Tupel den Klassenwert tragen. Typ 1 verwendet mit `--bruen` dieselben Punktvariablen.

Für eine feste Zusatzspalte bilden ihre $q$ Klassen eine Partition der Vertreter. Jede Klasse hat mindestens so viele Vertreter wie Trägerpunkte. Bei $H$ Klassen mit voller Waagerechten folgt durch Summieren $|R|\ge q(q+s)-sH$. Unter der Vorgabe $|R|\le M$ ist daher $H\ge q-\lfloor (M-q^2)/s\rfloor$. Das Modell verwendet beide Ungleichungen für jede Zusatzspalte. Bei $q=4$, $M=21$ und bei $q=9$, $M=104$ fordert die letzte Ungleichung jeweils mindestens zwei Klassen mit voller Waagerechten je Zusatzspalte.

Die bestehende Symmetriebrechung kann mit `SYM=0` abgeschaltet werden. Mit `SYM=1` lassen sich die Symbole beider Zusatzspalten unabhängig nach Vertreterzahl sortieren. Typ 2 liefert einen Vertreter für das danach mit $(0,0)$ bezeichnete Symbolpaar. Eine Translation der Koeffizientenpunkte bringt diesen Vertreter nach $(c,d)=(0,0)$ und verschiebt auf jeder Richtung nur die Geradenwerte. Jede gültige Liste lässt sich so bei gleicher Größe in eine Liste gemäß der Symmetriebrechung überführen.

Die Tupelvariablen modellieren eine Menge. Identische Vertreter einer Multimenge kann man streichen, da Typ 0, 1 und 2 jeweils nur die Existenz eines Zeugen verlangen. Eine Liste mit höchstens $M$ Vertretern liefert damit immer eine als Menge kodierbare Liste mit höchstens $M$ Vertretern.

`--cnf-cardinality` kodiert eine vorhandene Obergrenze $M$ zusätzlich durch einen binären Totalizer. Eine Zählervariable zur Schwelle $i$ wird erzwungen, sobald mindestens $i$ Tupelvariablen in ihrem Teilbaum gesetzt sind. Beim Zusammenführen erzwingen die Klauseln aus den Schwellen $i$ und $j$ der beiden Kinder die Schwelle $i+j$ des Elternknotens. Die Schwelle null gilt stets, und Schwellen oberhalb von $M+1$ sind entbehrlich. Induktiv muss jede tatsächlich erreichte Schwelle bis $M+1$ gesetzt sein. Umgekehrt erfüllt die Belegung mit genau den erreichten Schwellen alle Klauseln. Das Verbot der Wurzelschwelle $M+1$ kodiert daher genau die Obergrenze.

### Fallzerlegung für die Kontrolle bei q = 4

Für $|R|\le21$ gibt es in jeder Zusatzspalte mindestens zwei Klassen mit höchstens fünf Vertretern. Andernfalls zählen drei Klassen je mindestens sechs Vertreter, und die vierte Klasse zählt nach Typ 2 mindestens vier, zusammen also mindestens $22$. Die ausgewählten Klassen haben höchstens fünf verschiedene Punkte. Nach der Bruen-Folgerung enthalten sie volle Waagerechte.

Die ausgewählten Klassen können unabhängig in beiden Spalten mit $0$ und $1$ bezeichnet werden. Eine affine Umbenennung der Höhen $d\mapsto\kappa d+\rho$ mit $\kappa\ne0$ schickt die beiden ausgewählten $a$-Waagerechten auf das geordnete Paar $(0,X)$ mit $X\in\{0,1\}$. Dabei wird $c+\alpha d$ zu $c+(\alpha\kappa)d+\alpha\rho$. Die Richtungen werden permutiert und die Geradenwerte je Richtung verschoben. Typ 0 und 2 bleiben ebenfalls erhalten. Die beiden ausgewählten $b$-Waagerechten liegen danach auf Höhen $E,F\in\{0,1,2,3\}$. Damit ist jede gültige Liste mit höchstens 21 Vertretern bis zu diesen Umbenennungen in mindestens einem der 32 Fälle `aX_bEF` enthalten. Die Fallformeln begrenzen die vier Klassengrößen auf fünf und fordern die vier zugehörigen Waagerechten. Die gewöhnliche Symmetriebrechung ist dabei abgeschaltet. [Wert q = 4, §4](../phase8/q4_min22/NOTIZ.md#4-fallunterscheidung-argument)

### Kontrollen und Laufparameter

- **Lauf:** `LIN2D-Q9-BRUEN`, Codex, Phase-8-Rest, 02.12.2026, Branch `codex/lin2d-q9-bruen` ab `main @ 7eddce7`.
- **Ziel:** Machbarkeit im Modell $M(R)$ mit $q=v=9$, $k=11$ und $|R|\le104$. Die Stufe $t=2$ entspricht der Testzelle $\mathrm{CA}(104;2,11,9)$ in diesem Modell.
- **Umgebung:** Linux x86-64, AMD EPYC 9V45, CPU-Quote zwei Kerne, Python 3.12, OR-Tools `9.15.6755`, Zufallsseed CP-SAT-Standard `1`. Die Läufe unten verwenden keinen Listenhinweis. Durchsatzangabe in `moves/sec` entfällt bei CP-SAT.
- **Schalter:** Ohne `--bruen` bleibt die Grundformulierung ohne die Bruen-Bedingung verfügbar. `--cnf-cardinality` ist separat abschaltbar. `LINEARIZATION=0` setzt den CP-SAT-Parameter `linearization_level` auf null.

| Kontrolle bei $q=4$ | Einstellung | Lösezeit | Status |
| --- | --- | ---: | --- |
| Minimum | Bruen, `SYM=1`, 2 Worker, Standardlinearisierung | 20,0 s | `FEASIBLE`, 22 Vertreter, Optimierungsschranke 16 |
| `le:21` | Bruen, `SYM=1`, 2 Worker, Standardlinearisierung | 240,0 s | `UNKNOWN` |
| `le:21`, die drei Probefälle `a0_b00`, `a1_b01`, `a1_b23` | Bruen, `SYM=0`, 1 Worker, Standardlinearisierung | je 20,0 s | 3/3 `UNKNOWN` |
| dieselben drei Probefälle | Bruen, Totalizer, `SYM=0`, 1 Worker, `LINEARIZATION=0` | 0,2 / 14,9 / 1,9 s | 3/3 `INFEASIBLE` |
| `le:21` | Bruen, Totalizer, `SYM=1`, 1 Worker, `LINEARIZATION=0` | 180,0 s | `UNKNOWN` |
| `le:21`, Vergleich | ohne Bruen, Totalizer, `SYM=1`, 1 Worker, `LINEARIZATION=0` | 180,0 s | `UNKNOWN` |
| `le:21`, alle 32 Fälle | Bruen, Totalizer, `SYM=0`, 1 Worker, `LINEARIZATION=0` | zusammen 50,6 s, Maximum 10,4 s | 32/32 `INFEASIBLE` |

Die 22er-Liste hat im Modellcheck null Lücken. Ihr Lift bei $t=2$ bestand `ca_verify` und `verify_independent.py` (je Exit 0). SHA-256 der Vertreterliste `ed3446fd212816b2c4f7348e4a98c5c4ff1002f3d81f24fb8b8a3b650c2afbde`, des Lifts `fbd58d5953448a22ee9592d4173ce2a037200ea612ac5a556b7507fa97eaf1d8`. Die 32 Fallstatus zusammen mit der Fallabdeckung entscheiden `le:21`. Die gefundene Liste mit 22 Vertretern belegt damit das Minimum im Kontrollfall. **Belegart:** Zeuge mit zwei Verifiern sowie CP-SAT-Status für alle Fallformeln ohne separates Unlösbarkeitszertifikat.

Die direkten 180-s-Kontrollen endeten bei beiden Schalterstellungen mit `UNKNOWN`. Beim Lauf ohne Bruen lief der Test für $q=9$ bereits parallel. Die Kontrollentscheidung gelang mit Fallzerlegung, Totalizer und `LINEARIZATION=0`. Der Totalizer wurde zusätzlich ohne die native Summenungleichung geprüft. Alle 768 Belegungen für bis zu sechs Variablen und alle Grenzen lieferten den erwarteten Machbarkeitsstatus.

`BestObjectiveBound()` liefert beim Optimierungslauf eine Schranke für die Zielfunktion. Die `0` in der Ausgabe der reinen Machbarkeitsläufe ist der Standardwert ohne Zielfunktion.

### Hauptlauf bei q = 9

`le:104`, `--bruen`, `--cnf-cardinality`, `SYM=1`, zwei Worker, `LINEARIZATION=0`, kein Listenhinweis. Start 02.12.2026 um 11:54:01 MEZ. Das Solverlimit beträgt 2690 s und das äußere Zeitlimit 2696 s mit bis zu drei Sekunden für das Beenden. Modellfingerabdruck vor Presolve `0x9db9b8c4d608cc00`, mit 6.561 Tupelvariablen und 59.110 booleschen Variablen insgesamt.

**Ergebnis:** `UNKNOWN` am Zeitlimit, 02.12.2026 um 12:38:54 MEZ. CP-SAT meldete 2690,04 s Lösezeit, 6.809.128 Verzweigungen und 511.294 Konflikte. Die Gesamtzeit inklusive Modellaufbau betrug 2692,926 s (44 min 52,926 s). Das Portfolio verwendete den Subsolver `default_lp` und meldete 1.259.597 LP-Iterationen. Die Lösungsablage blieb leer, und die Zusammenfassung meldete `best_bound: NA`. Die Existenz einer Liste mit höchstens 104 Vertretern bleibt offen.

**Belegart:** `UNKNOWN` für die dokumentierte Formel. Die Belege für die Nebenbedingungen stehen oben. Bei einem `INFEASIBLE`-Status würde die Folgerung auf $M(R)$ von diesen Belegen abhängen. Das Gegenlesen durch Claude steht aus.

**Budget:** Erstlauf und Gesamtzeit für $q=9$ jeweils 2692,926 s, Reproduktion 0 s. Die Kontrollläufe bei $q=4$ sind separat ausgewiesen. Die Fallprotokolle der Kontrolle sind einzeln wiederverwendbar. Der CP-SAT-Suchzustand des Hauptlaufs wurde nicht als Checkpoint gespeichert.

SHA-256 von `scripts/p8lin/m2_exakt.py` beim Hauptlauf `46909e6d10e3c790e102dc01f11ef8604242b0ba14259d000ffbe124d55fa3da`.

### Reproduktion

Vom Repository-Stamm mit `ortools==9.15.6755`. Beim Wiederholen mit demselben `LIN2D_LOG_DIR` startet die Schleife nur die noch fehlenden Kontrollfälle.

```sh
set -e
logs=${LIN2D_LOG_DIR:-$(mktemp -d)}
mkdir -p "$logs"
OUT="$logs/q4-m22.txt" SYM=1 WORKERS=2 python3 scripts/p8lin/m2_exakt.py 4 min 20 --bruen
python3 scripts/phase7_lift.py --q 4 --reps "$logs/q4-m22.txt" --check-m
for x in 0 1; do
  for e in 0 1 2 3; do
    for f in 0 1 2 3; do
      log="$logs/a${x}_b${e}${f}.log"
      if [ -f "$log" ] && grep -q 'status=INFEASIBLE' "$log"; then continue; fi
      SYM=0 WORKERS=1 LINEARIZATION=0 python3 scripts/p8lin/m2_exakt.py \
        4 le:21 40 --bruen --cnf-cardinality --q4-case "$x" "$e" "$f" > "$log"
    done
  done
done
test "$(grep -l 'status=INFEASIBLE' "$logs"/a*.log | wc -l)" -eq 32

timeout --signal=INT --kill-after=3s 2696s \
  env SYM=1 WORKERS=2 LINEARIZATION=0 LOG=1 OUT="$logs/q9-witness.txt" \
  python3 -u scripts/p8lin/m2_exakt.py 9 le:104 2690 --bruen --cnf-cardinality
```
