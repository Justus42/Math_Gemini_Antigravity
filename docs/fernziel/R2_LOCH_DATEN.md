# R2-LOCH-DATEN – Unüberdeckte Knoten an echten R2-Arrays

**Datum:** 05.12.2026 · **Ausführung:** ChatGPT · **Auftraggeber / Abnahme:** Claude · **Status: Rechnung** (zur unabhängigen Nachrechnung). Keine neue Herleitung, keine Selbstabnahme, kein Neuheitsanspruch.

## 0. Ergebnis

Neun Originalinstanzen (drei Tabellenarrays, sechs zufällige Rangarrays) und ihre neun zeilenminimalen Reduktionen vollständig ausgewertet, einschließlich q=7. Alle 18 CA-Überdeckungsprüfungen, alle K1-, K2- und K3-Kontrollen sowie alle neun Endprüfungen der Zeilenminimalität bestanden. Die drei Tabellenarrays blieben unverändert.

**Befund an diesen Instanzen:** Der größte beobachtete Wert von `max_i H_i/(q²x)` ist exakt **8/25** (q=5, Tabellenarray). Die globale Lochschranke ist damit an diesen Instanzen sogar mit C=8/25 verträglich. Für die Tabellenarrays ist die normierte mittlere Lochzahl jeweils kleiner als 1/2; für sämtliche drei Rangarrays bei q=5 (vor und nach Reduktion) dagegen größer als 1/2. Das betrifft nur diese Daten, keine asymptotische Aussage. Kein Gegenbeispiel zur globalen O-Schranke, keine Verbesserung der Untergrenze R2-K.

## 1. Quellenstand und Eingabedaten

Nur lesend: `Justus42/covering-arrays-theory`, `main @ 6d989bd3992bf6a9f80fcfb42e7e41197d0a547c` ([Merge PR #164](https://github.com/Justus42/covering-arrays-theory/commit/6d989bd3992bf6a9f80fcfb42e7e41197d0a547c)). Gelesen: [R2_UNTEN.md §§1–2](https://github.com/Justus42/covering-arrays-theory/blob/6d989bd3992bf6a9f80fcfb42e7e41197d0a547c/docs/fernziel/R2_UNTEN.md), [R2_UNTEN_GEGENLESE_CLAUDE.md](https://github.com/Justus42/covering-arrays-theory/blob/6d989bd3992bf6a9f80fcfb42e7e41197d0a547c/docs/fernziel/R2_UNTEN_GEGENLESE_CLAUDE.md), [R2_R3_KOPPLUNG.md §3](https://github.com/Justus42/covering-arrays-theory/blob/6d989bd3992bf6a9f80fcfb42e7e41197d0a547c/docs/fernziel/R2_R3_KOPPLUNG.md), [R3_RANG_ALLGEMEIN.md §1](https://github.com/Justus42/covering-arrays-theory/blob/6d989bd3992bf6a9f80fcfb42e7e41197d0a547c/docs/fernziel/R3_RANG_ALLGEMEIN.md). R2-K und P0 werden als B übernommen; die globale Lochschranke bleibt D. Bezug: FERNZIEL, R2 „Methodengrenze, Parität“.

Tabellenstand: `chrispbsmolen/ca-tools`, `main @ 648d1b549f406eba7fdf156a134da61ff0313f7a` ([Commit](https://github.com/chrispbsmolen/ca-tools/commit/648d1b549f406eba7fdf156a134da61ff0313f7a)); [ca_table.csv](https://github.com/chrispbsmolen/ca-tools/blob/648d1b549f406eba7fdf156a134da61ff0313f7a/table/ca_table.csv).

| q | Datei in `table/arrays/` | Git-Blob-SHA (40 Hexzeichen) | SHA-256 der unkomprimierten Datei (mit Zeilenenden) |
|---:|---|---|---|
| 3 | [CA_11_2_5_3_c33e3aff.txt](https://github.com/chrispbsmolen/ca-tools/blob/648d1b549f406eba7fdf156a134da61ff0313f7a/table/arrays/CA_11_2_5_3_c33e3aff.txt) | `269953ca87af639db5ddd6ff19c1e452a7b860c4` | `c33e3affe9fb0e86bb845caac2760b9e701c604dc6458ae8310ca9a2ac278d3d` |
| 5 | [CA_825_4_7_5.txt](https://github.com/chrispbsmolen/ca-tools/blob/648d1b549f406eba7fdf156a134da61ff0313f7a/table/arrays/CA_825_4_7_5.txt) | `34cf9080a7be1b7a30a64851c34608ed43b246f6` | `2f777b7b07a1d6fcc1a7e85c79cadc2c2aaf2ec3aa550c6ee451e099beaed745` |
| 7 | [CA_163268_6_9_7.txt.gz](https://github.com/chrispbsmolen/ca-tools/blob/648d1b549f406eba7fdf156a134da61ff0313f7a/table/arrays/CA_163268_6_9_7.txt.gz) | `a2a31e8323d2c38573df20f3712e00e205935469` (gzip-Blob) | `3b6030f0ce6afe9c80a2fd86fa8f55e4de923610daafb579e904e65715f1c12e` |

q=3: Smolens gespeichertes SAT-Array mit N=11 (VERIFIED S8); die andere N=11-Zeile S6 hat laut CSV keine gespeicherte Arraydatei mehr. q=5: Sitjar (VERIFIED S7, PR #4). q=7: Jeserigk/CKRS-Coset-Lift (VERIFIED S7, PR #91), der beste gespeicherte Wert N=163268. Tabellenwerte sind Obergrenzen, nicht pauschal Optimalitätsbelege.

**Übertragung:** Die Rechenumgebung hat keinen direkten GitHub-Netzzugang. Die Dateien wurden am fixierten Commit über den GitHub-Connector gelesen (q=7 als base64-gzip, im Tool-Isolat entpackt). Für q=5 und q=7 wurde die vorhandene Reihenfolge in eine kompakte affine Blockdarstellung übertragen; die Gleichheit jeder einzelnen Zeile mit der Connector-Ausgabe wurde geprüft. Die im Python-Code enthaltene Darstellung rekonstruiert sämtliche Originalbytes einschließlich LF-Zeilenenden, und die SHA-256-Prüfung gegen `array_sha256` der Tabellenzeilen bestand für alle drei Dateien. Die angegebenen Git-Blob-SHAs stammen aus GitHub (q=7 bezieht sich auf den komprimierten Blob, nicht den entpackten Inhalt). Keine neue Konstruktion anstelle eines Tabellenarrays.

## 2. Rechenverfahren

Parameter und Bezeichnungen wie im Auftrag: `t=q−1`, `k=q+2`, `m=q+1`, `x=N−q^t`, `V=q²+q−1`. Symbole 0 bis q−1. Für jede Punktierung werden alle projizierten Radius-1-Kugeln durch exakte Änderung einer Koordinate aufgebaut, wobei jede ursprüngliche Zeile einzeln gezählt wird; gleiche Punktierungen gehen mit Multiplizität ein. `D_i` wird unabhängig aus dem gesamten Belegungsvektor berechnet. Für W wird die boolesche volle Radius-1-Vereinigung separat aufgebaut. Die Paritätskontrolle enumeriert anschließend jeden Knoten in W und summiert die tatsächlich gespeicherten punktierten Belegungswerte; keine Ableitung der Parität aus einer Identität im Programm.

- CA-Prüfung: alle `binom(k,t)` Projektionen, je `q^t` mögliche Tupel, ganzzahlige Häufigkeiten.
- Reduktion: in Originalreihenfolge jede Zeile genau einmal auf Entbehrlichkeit prüfen und ggf. löschen. Nachher vollständige Neuprüfung der Überdeckung und für jede verbleibende Zeile mindestens ein privates Stärke-t-Tupel. Zeilenminimal bedeutet nicht kardinalitätsoptimal.
- Rangarrays: r=3, D=t+5=q+4, unabhängige gleichverteilte Matrixeinträge in GF(2) bzw. GF(4), letztere dargestellt mit `z²+z+1`. Für jedes q die drei festen Seeds `2026120501`, `2026120502`, `2026120503` (von mir gewählt, ohne Selektion). Symbole `(1,a)` für a=0,…,s−1 sowie `(0,1)` als letztes Symbol. Enumeration sämtlicher q^k Wörter in lexikographischer Ordnung; exakte Gauß-Elimination über dem jeweiligen Körper. Keine Auswahl nach günstigem Ergebnis, auch degenerierte Matrizen zugelassen.
- K1: Rest `D_i−q²x−2H_i` für jede Spalte.
- K2: `|W|≥q^k−VN`, sowie Zahl gerader Werte von `Σ_i(b_i(p_i(w))−1)` für w in W.
- K3: `P0 = [q^t(q³−V)−Vx]/(2qk)−q²x/2`, Prüfung `H̄−P0≥0`. P0 wird nicht bei null abgeschnitten (also auch bei negativen Werten).

Integer-Rechnung mit NumPy/Numba für Belegungsvektoren, Python-int und Fraction für Endwerte. Keine Gleitkommarechnung in den Resultaten. Alle Instanzen unter dem 10-min-Limit. Python 3.13.5, NumPy 2.3.5, Numba 0.65.1.

## 3. Resultate (exakt)

T = Tabellenarray; R1/R2/R3 = Rangarrays mit Seeds 2026120501/02/03 (nicht zu verwechseln mit den Tafelbezeichnungen); O = Original, M = zeilenminimal reduziert. Spaltenindizes 1 bis k in unveränderter Eingabereihenfolge. Alle Brüche vollständig gekürzt. Detaillierte Kontrollen separat in §4.

| q | Instanz | Fassung | N | x | H_i (in Spaltenreihenfolge) | H̄ | max H_i | H̄/q^(t+1) | max H_i/(q²x) |
|---:|---|---|---:|---:|---|---:|---:|---:|---:|
| 3 | T | O | 11 | 2 | 4, 4, 4, 4, 4 | 4 | 4 | 4/27 | 2/9 |
| 3 | T | M | 11 | 2 | 4, 4, 4, 4, 4 | 4 | 4 | 4/27 | 2/9 |
| 5 | T | O | 825 | 200 | 1400, 1500, 1400, 1600, 1500, 1400, 1400 | 10200/7 | 1600 | 408/875 | 8/25 |
| 5 | T | M | 825 | 200 | 1400, 1500, 1400, 1600, 1500, 1400, 1400 | 10200/7 | 1600 | 408/875 | 8/25 |
| 7 | T | O | 163268 | 45619 | 405769, 400967, 396165, 408170, 412972, 398566, 403368, 67228, 86436 | 2979641/9 | 412972 | 1241/3087 | 172/931 |
| 7 | T | M | 163268 | 45619 | 405769, 400967, 396165, 408170, 412972, 398566, 403368, 67228, 86436 | 2979641/9 | 412972 | 1241/3087 | 172/931 |
| 3 | R1 | O | 29 | 20 | 6, 4, 4, 4, 4 | 22/5 | 6 | 22/135 | 1/30 |
| 3 | R1 | M | 20 | 11 | 6, 4, 4, 4, 4 | 22/5 | 6 | 22/135 | 2/33 |
| 3 | R2 | O | 53 | 44 | 4, 0, 4, 4, 0 | 12/5 | 4 | 4/45 | 1/99 |
| 3 | R2 | M | 24 | 15 | 4, 4, 4, 4, 4 | 4 | 4 | 4/27 | 4/135 |
| 3 | R3 | O | 37 | 28 | 4, 4, 4, 4, 4 | 4 | 4 | 4/27 | 1/63 |
| 3 | R3 | M | 24 | 15 | 4, 4, 4, 4, 4 | 4 | 4 | 4/27 | 4/135 |
| 5 | R1 | O | 1585 | 960 | 2476, 2540, 2568, 2460, 2456, 2676, 2568 | 17744/7 | 2676 | 17744/21875 | 223/2000 |
| 5 | R1 | M | 1553 | 928 | 2476, 2540, 2568, 2460, 2456, 2676, 2568 | 17744/7 | 2676 | 17744/21875 | 669/5800 |
| 5 | R2 | O | 1389 | 764 | 2664, 2700, 2684, 2696, 2644, 2704, 2628 | 18720/7 | 2704 | 3744/4375 | 676/4775 |
| 5 | R2 | M | 1378 | 753 | 2664, 2700, 2684, 2696, 2644, 2704, 2628 | 18720/7 | 2704 | 3744/4375 | 2704/18825 |
| 5 | R3 | O | 2009 | 1384 | 2660, 2376, 2576, 2392, 2292, 2236, 2328 | 16860/7 | 2660 | 3372/4375 | 133/1730 |
| 5 | R3 | M | 1827 | 1202 | 2660, 2376, 2576, 2392, 2292, 2236, 2328 | 16860/7 | 2660 | 3372/4375 | 266/3005 |

## 4. Kontrolltabellen (exakt)

### 4.1 K1 und Minimalität

Jede CA-Prüfung ergab null fehlende Stärke-t-Tupel. `privat` zählt Zeilen, die mindestens ein privates Stärke-t-Tupel besitzen. In allen M-Fassungen ist `privat=N`. Der K1-Restvektor hat in sämtlichen Zeilen ausschließlich Nullen (je k Einträge, auch in der Rohausgabe einzeln angegeben).

| q | Instanz | Fassung | privat | D_i (in Spaltenreihenfolge) | K1: Anzahl Nichtnullreste |
|---:|---|---|---:|---|---:|
| 3 | T | O | 11 | 26, 26, 26, 26, 26 | 0 |
| 3 | T | M | 11 | 26, 26, 26, 26, 26 | 0 |
| 5 | T | O | 825 | 7800, 8000, 7800, 8200, 8000, 7800, 7800 | 0 |
| 5 | T | M | 825 | 7800, 8000, 7800, 8200, 8000, 7800, 7800 | 0 |
| 7 | T | O | 163268 | 3046869, 3037265, 3027661, 3051671, 3061275, 3032463, 3042067, 2369787, 2408203 | 0 |
| 7 | T | M | 163268 | 3046869, 3037265, 3027661, 3051671, 3061275, 3032463, 3042067, 2369787, 2408203 | 0 |
| 3 | R1 | O | 18 | 192, 188, 188, 188, 188 | 0 |
| 3 | R1 | M | 20 | 111, 107, 107, 107, 107 | 0 |
| 3 | R2 | O | 14 | 404, 396, 404, 404, 396 | 0 |
| 3 | R2 | M | 24 | 143, 143, 143, 143, 143 | 0 |
| 3 | R3 | O | 20 | 260, 260, 260, 260, 260 | 0 |
| 3 | R3 | M | 24 | 143, 143, 143, 143, 143 | 0 |
| 5 | R1 | O | 1551 | 28952, 29080, 29136, 28920, 28912, 29352, 29136 | 0 |
| 5 | R1 | M | 1553 | 28152, 28280, 28336, 28120, 28112, 28552, 28336 | 0 |
| 5 | R2 | O | 1378 | 24428, 24500, 24468, 24492, 24388, 24508, 24356 | 0 |
| 5 | R2 | M | 1378 | 24153, 24225, 24193, 24217, 24113, 24233, 24081 | 0 |
| 5 | R3 | O | 1808 | 39920, 39352, 39752, 39384, 39184, 39072, 39256 | 0 |
| 5 | R3 | M | 1827 | 35370, 34802, 35202, 34834, 34634, 34522, 34706 | 0 |

### 4.2 K2 und K3

K2 umfasst sowohl den Vergleich mit der Vereinigungsschranke als auch die vollständige punktweise Paritätsprüfung auf W. K3 gibt den tatsächlich ausgerechneten P0-Wert und die Differenz zur gemessenen mittleren Lochzahl an. Negative Untergrenzen werden unverändert protokolliert.

| q | Instanz | Fassung | `abs(W)` | q^k−VN | K2: Paritätsverstöße | P0 | H̄−P0 |
|---:|---|---|---:|---:|---:|---:|---:|
| 3 | T | O | 122 | 122 | 0 | -74/15 | 134/15 |
| 3 | T | M | 122 | 122 | 0 | -74/15 | 134/15 |
| 5 | T | O | 54200 | 54200 | 0 | -12080/7 | 22280/7 |
| 5 | T | M | 54200 | 54200 | 0 | -12080/7 | 22280/7 |
| 7 | T | O | 31537135 | 31373867 | 0 | -7817999/9 | 10797640/9 |
| 7 | T | M | 31537135 | 31373867 | 0 | -7817999/9 | 10797640/9 |
| 3 | R1 | O | 66 | -76 | 0 | -1388/15 | 1454/15 |
| 3 | R1 | M | 90 | 23 | 0 | -731/15 | 797/15 |
| 3 | R2 | O | 40 | -340 | 0 | -628/3 | 3176/15 |
| 3 | R2 | M | 89 | -21 | 0 | -341/5 | 361/5 |
| 3 | R3 | O | 56 | -164 | 0 | -1972/15 | 2032/15 |
| 3 | R3 | M | 76 | -21 | 0 | -341/5 | 361/5 |
| 5 | R1 | O | 48448 | 32160 | 0 | -80784/7 | 98528/7 |
| 5 | R1 | M | 48604 | 33088 | 0 | -389456/35 | 478176/35 |
| 5 | R2 | O | 50724 | 37844 | 0 | -315328/35 | 408928/35 |
| 5 | R2 | M | 50780 | 38163 | 0 | -310356/35 | 57708/5 |
| 5 | R3 | O | 45964 | 19864 | 0 | -595568/35 | 97124/5 |
| 5 | R3 | M | 46925 | 25142 | 0 | -513304/35 | 85372/5 |

## 5. Einordnung – ausschließlich Rechnung / D

- An allen 18 Auswertungen gilt `max_i H_i/(q²x)≤8/25`. Die drei Tabellenquotienten sind `2/9`, `8/25`, `172/931`. Die globale Lochschranke ist damit an diesen Instanzen plausibel, aber eine universelle Konstante ist nicht nachgewiesen. Die Daten liefern keinen asymptotischen Test und keine Aussage über q außerhalb der untersuchten Werte.
- Die Tabelle liefert `H̄/q^(t+1)=4/27, 408/875, 1241/3087` (q=3,5,7). Dagegen bei q=5 in den drei Ranginstanzen `17744/21875, 3744/4375, 3372/4375`, jeweils größer als 1/2 und nach Reduktion unverändert. Damit scheitert die **unbeschränkte, x-freie** Behauptung `H̄≤(1/2−ε)q^(t+1)` an diesen q=5-Instanzen. Dies widerlegt weder eine erst für große q formulierte Aussage noch die auf das Kleinregime eingeschränkte Fassung, und insbesondere nicht `H_i≤Cq²x`. Keine asymptotische Gleichwertigkeit wird aus den Daten behauptet.
- Die Überschüsse der Tabellenarrays, normiert durch `q^(t−1)`, sind `2/3`, `8/5`, `45619/16807`. Die Rangarrays haben größere Überschüsse. Alle P0-Werte sind negativ; K3 ist hier eine bestandene Konsistenzkontrolle, aber keine scharfe positive Lochuntergrenze. Die Kleinregime-Untergrenze 1/2 kann nicht aus diesen drei q-Werten getestet werden.
- q=7: stark ungleiche Punktierungen. Die letzten zwei Lochzahlen `67228, 86436` sind erheblich kleiner als die ersten sieben (zwischen `396165` und `412972`). Der Mittelwert allein verbirgt diese Differenz.
- Alle drei Tabellenarrays sind bereits zeilenminimal. Alle sechs Zufallsarrays lassen sich verkleinern; bei fünf bleibt der ganze H_i-Vektor unverändert, bei q=3/Seed 2026120502 steigt er von `(4,0,4,4,0)` auf `(4,4,4,4,4)`. Die Reduktion vermindert x, erhöht in sämtlichen sechs Fällen den Quotienten max H_i/(q²x), überschreitet aber in keinem Fall den Tabellenmaximalwert 8/25.

**Tafel:** R2-K unverändert B; globaler Kandidat weiterhin D. Nur Messbefund zur Zeile „Methodengrenze, Parität“ ergänzbar (Belegart Rechnung), keine neue Untergrenze.

## 6. Prüfliste für Claude

1. Gepinnte Arraydateien/Blob-SHAs und drei entpackte SHA-256 vergleichen; insbesondere q=7 ist das N=163268-Array und nicht das ältere N=175273-Array.
2. Reproduktion aller Originalbytes aus kompakten Eingabedaten und feste Reihenfolge der greedy-Reduktion prüfen. Für jedes reduzierte Array volle Überdeckung und private Tupel jeder Zeile nachzählen.
3. GF(4)-Multiplikation und Gauß-Elimination überprüfen, alle sechs Matrix- und Array-Hashes reproduzieren (Rohausgabe §8). Keine Seed-Auswahl nach Ergebnis.
4. Radius-1-Belegungen mit Multiplizität; alle K1-Reste, vollständige Enumeration von W und K2-Paritätsverstöße unabhängig nachrechnen; exakte P0-Formel und Brüche prüfen.
5. Status ausschließlich Rechnung. Keine Schlussfolgerung zur Asymptotik, keine Gleichsetzung von Zeilenminimalität und Optimalität. Globale Lochschranke bleibt offen; x-freie Beobachtung nur an den konkreten Instanzen.

## 7. Vollständiger ausgeführter Python-Code

Der erste Lauf mit unbeschleunigter Python-Gauß-Elimination wurde am Gesamtausführungslimit (120 s) unterbrochen; die bis dahin vollständigen Resultate einschließlich q=7 waren kontrolliert. Der nachstehende optimierte Code reproduzierte die vier bereits berechneten Rangarray-Hashes und sämtliche bis dahin vorliegenden Kennzahlen. Der optimierte Gesamtlauf erreichte das kürzere Werkzeuglimit (45 s) nach Ausgabe des letzten RANK-Hash-Headers, vor der letzten Messzeile. Die letzte Instanz wurde daher mit denselben Funktionen separat abgeschlossen (`from calc import rank_array, run; run(rank_array(5,2026120503),5,'rank-2026120503'); print('ALL CHECKS PASSED',flush=True)`). Der identische RANK-Header wurde byteweise verglichen und nur einmal übernommen; §8 ist die so zusammengesetzte tatsächliche stdout-Ausgabe. Keine Instanz wurde ausgelassen; alle Einzelinstanzen lagen deutlich unter 10 Minuten. Die Wiederholungen dienten nur der technischen Ausführung, kein zweiter Forschungsdurchgang. Ein ununterbrochener Aufruf `python calc.py` mit ausreichendem Zeitlimit liefert dieselben Zeilen. Keine Repository-Änderung und keine Ablage unter results/.

```python
import hashlib
import itertools as it
import random
from fractions import Fraction
import numpy as np
from numba import njit

# Exact, order-preserving compact representations of the source arrays.
TABLES = {
    3: ('00000 02121 00112 01202 11011 12102 10220 22022 21120 22210 20201', '', 'c33e3affe9fb0e86bb845caac2760b9e701c604dc6458ae8310ca9a2ac278d3d'),
    5: ('2421133 1333204 3304140 4243444 4440123 0114104 2243003 2342200 1031404 1234143 3034024 1204111 0431314 4333114 4224124 4440441 3222033 0232331 2410222 0103301 4302003 2211131 4101431 1214023 1321344 1320420 2412140 1223000 0300411 0320202 0243402 0340101 1031233', '2300204 0110033', '2f777b7b07a1d6fcc1a7e85c79cadc2c2aaf2ec3aa550c6ee451e099beaed745'),
    7: ('000000000 014523631 021346553 035162402 042615365 056431214 056431225 056431232 056431243 063254146 012442120 026265021 033011655 040534502 054350466 061103315 061103334 061103343 005626236 024114260 031630121 045453051 052206603 066022562 003545415 003545423 003545434 003545442 010361316 036556322 036556340 043302241 050125150 064641006 001464662 015210514 015210532 015210545 015210563 022033426 041221410 055044311 062560254 006313102 013136064 020652615 020652633 020652644 034405526 053663530 060416421 004232352 011055204 025501162 032324012 032324024 032324035 032324043 046140626 065335620 002151501 016604452 023420305 030243261 044066113 044066135 044066144 051512056', '011616600 014224100 012345600 111111100', '3b6030f0ce6afe9c80a2fd86fa8f55e4de923610daafb579e904e65715f1c12e'),
}

def digits(words):
    return np.array([list(map(int,w)) for w in words.split()], dtype=np.int64)

def raw_bytes(A):
    return ''.join(' '.join(map(str,row))+'\n' for row in A.tolist()).encode('ascii')

def table(q):
    shifts,bases,sha = TABLES[q]
    S=digits(shifts)
    if bases:
        B=digits(bases)
        coef=np.array([v[::-1] for v in it.product(range(q),repeat=len(B))],dtype=np.int64)
        A=((S[:,None,:]+(coef@B)[None,:,:])%q).reshape(-1,q+2)
    else:
        A=S
    data=raw_bytes(A)
    h=hashlib.sha256(data).hexdigest()
    print('SOURCE',q,'N',len(A),'raw_sha256',h,flush=True)
    assert h==sha, ('source SHA mismatch',q,h,sha)
    return A

def mul(a,b,s):
    # GF(2) or GF(4) = GF(2)[z]/(z^2+z+1), binary representation.
    v=0
    while b:
        if b&1: v^=a
        b>>=1; a<<=1
        if a&s: a^=(3 if s==2 else 7)
    return v

@njit
def rank_words(images, mult, q):
    k, _, D = images.shape
    good=np.zeros(q**k,dtype=np.bool_)
    for index in range(q**k):
        n=index
        M=np.empty((k,D),dtype=np.int64)
        for i in range(k-1,-1,-1):
            M[i,:]=images[i,n%q,:]
            n//=q
        rank=0
        for j in range(D):
            p=rank
            while p<k and M[p,j]==0: p+=1
            if p==k: continue
            for h in range(j,D):
                tmp=M[rank,h]; M[rank,h]=M[p,h]; M[p,h]=tmp
            v=M[rank,j]
            inv=1
            while mult[v,inv]!=1: inv+=1
            for h in range(j,D): M[rank,h]=mult[inv,M[rank,h]]
            for i in range(rank+1,k):
                v=M[i,j]
                if v:
                    for h in range(j,D): M[i,h]^=mult[v,M[rank,h]]
            rank+=1
            if rank==k: break
        good[index]=rank<k
    return good

def rank_array(q,seed):
    s=q-1; k=q+2; D=q+4
    rng=random.Random(seed)
    T=[([rng.randrange(s) for _ in range(D)], [rng.randrange(s) for _ in range(D)]) for _ in range(k)]
    images=[[tuple(a^mul(j,b,s) for a,b in zip(u,v)) for j in range(s)]+[tuple(v)] for u,v in T]
    mult=np.array([[mul(a,b,s) for b in range(s)] for a in range(s)],dtype=np.int64)
    mask=rank_words(np.array(images,dtype=np.int64),mult,q)
    rows=[word for word, good in zip(it.product(range(q),repeat=k),mask) if good]
    A=np.array(rows,dtype=np.int64)
    print('RANK',q,seed,'matrix_sha256',hashlib.sha256(repr(T).encode()).hexdigest(),'array_sha256',hashlib.sha256(raw_bytes(A)).hexdigest(),flush=True)
    return A

def encode(A,q):
    return A @ (q**np.arange(A.shape[1]-1,-1,-1,dtype=np.int64))

def orientations(q):
    return list(it.combinations(range(q+2),q-1))

def projection_codes(A,q):
    return np.array([encode(A[:,J],q) for J in orientations(q)],dtype=np.int32)

def verify(A,q):
    assert A.ndim==2 and A.shape[1]==q+2 and np.all((0<=A)&(A<q))
    codes=projection_codes(A,q)
    counts=np.array([np.bincount(c,minlength=q**(q-1)) for c in codes],dtype=np.int32)
    missing=int(np.count_nonzero(counts==0))
    if missing: raise AssertionError(('CA coverage',q,len(A),missing))
    private=np.any(np.array([counts[j,c]==1 for j,c in enumerate(codes)]),axis=0)
    return codes,counts,int(np.count_nonzero(private))

@njit
def greedy(codes,counts):
    keep=np.ones(codes.shape[1],dtype=np.bool_)
    for r in range(codes.shape[1]):
        removable=True
        for j in range(codes.shape[0]):
            if counts[j,codes[j,r]]==1:
                removable=False; break
        if removable:
            keep[r]=False
            for j in range(codes.shape[0]): counts[j,codes[j,r]]-=1
    return keep

def balls(A,q, multiplicity):
    n=A.shape[1]; a=encode(A,q)
    if multiplicity:
        out=np.zeros(q**n,dtype=np.int32)
        np.add.at(out,a,1)
    else:
        out=np.zeros(q**n,dtype=np.bool_);out[a]=True
    for j in range(n):
        p=q**(n-j-1)
        for v in range(q):
            ix=A[:,j]!=v
            b=a[ix]+(v-A[ix,j])*p
            if multiplicity: np.add.at(out,b,1)
            else: out[b]=True
    return out

def metrics(A,q,name,stage,private):
    k=q+2;t=q-1;m=q+1;N=len(A);x=N-q**t;V=q*q+q-1
    H=[];D=[];B=[]
    for i in range(k):
        counts=balls(np.delete(A,i,axis=1),q,True)
        H.append(int(np.count_nonzero(counts==0)))
        D.append(int(np.abs(counts-1).sum(dtype=np.int64)))
        B.append(counts)
    k1=[d-q*q*x-2*h for d,h in zip(D,H)]
    if any(k1): raise AssertionError(('K1',q,name,stage,k1))
    full=balls(A,q,False);W=int(np.count_nonzero(~full));lower=q**k-V*N
    violations=0
    # Enumerate ALL full words outside the full radius-1 union, chunkwise.
    for lo in range(0,q**k,500000):
        hi=min(lo+500000,q**k)
        w=np.flatnonzero(~full[lo:hi]).astype(np.int64)+lo
        total=np.zeros(len(w),dtype=np.int64)
        for i in range(k):
            p=q**(k-i-1)
            v=(w//(p*q))*p+w%p
            total+=B[i][v]-1
        violations+=int(np.count_nonzero(total%2==0))
    if W<lower or violations: raise AssertionError(('K2',q,name,stage,W,lower,violations))
    mean=Fraction(sum(H),k);p0=Fraction(q**t*(q**3-V)-V*x,2*q*k)-Fraction(q*q*x,2)
    if mean<p0: raise AssertionError(('K3',q,name,stage,mean,p0))
    print('|'.join(map(str,[q,name,stage,N,x,private,','.join(map(str,H)),mean,max(H),mean/q**(t+1),Fraction(max(H),q*q*x) if x else 'undefined',','.join(map(str,D)),','.join(map(str,k1)),W,lower,violations,p0,mean-p0])),flush=True)

def run(A,q,name):
    codes,counts,private=verify(A,q)
    metrics(A,q,name,'original',private)
    keep=greedy(codes,counts);R=A[keep]
    del codes,counts
    _,_,private2=verify(R,q)
    assert private2==len(R),('minimality',q,name,private2,len(R))
    metrics(R,q,name,'reduced',private2)

if __name__=='__main__':
    print('q|instance|stage|N|x|private_rows|H_i|Hmean|maxH|Hmean/q^(t+1)|maxH/(q^2*x)|D_i|K1_residuals|W|q^k-VN|K2_parity_violations|P0|Hmean-P0',flush=True)
    for q in (3,5,7): run(table(q),q,'table')
    for q in (3,5):
        for seed in (2026120501,2026120502,2026120503): run(rank_array(q,seed),q,f'rank-{seed}')
    print('ALL CHECKS PASSED',flush=True)
```

## 8. Rohausgabe (UTF-8, LF, abschließendes LF)

SHA-256 der zusammengesetzten vollständigen Rohausgabe (ohne Markdown-Zaun): `858289fde2897c83c33ab010546ceb81c9eed6cb7f6d79e9d966b62353e030ad`.

```text
q|instance|stage|N|x|private_rows|H_i|Hmean|maxH|Hmean/q^(t+1)|maxH/(q^2*x)|D_i|K1_residuals|W|q^k-VN|K2_parity_violations|P0|Hmean-P0
SOURCE 3 N 11 raw_sha256 c33e3affe9fb0e86bb845caac2760b9e701c604dc6458ae8310ca9a2ac278d3d
3|table|original|11|2|11|4,4,4,4,4|4|4|4/27|2/9|26,26,26,26,26|0,0,0,0,0|122|122|0|-74/15|134/15
3|table|reduced|11|2|11|4,4,4,4,4|4|4|4/27|2/9|26,26,26,26,26|0,0,0,0,0|122|122|0|-74/15|134/15
SOURCE 5 N 825 raw_sha256 2f777b7b07a1d6fcc1a7e85c79cadc2c2aaf2ec3aa550c6ee451e099beaed745
5|table|original|825|200|825|1400,1500,1400,1600,1500,1400,1400|10200/7|1600|408/875|8/25|7800,8000,7800,8200,8000,7800,7800|0,0,0,0,0,0,0|54200|54200|0|-12080/7|22280/7
5|table|reduced|825|200|825|1400,1500,1400,1600,1500,1400,1400|10200/7|1600|408/875|8/25|7800,8000,7800,8200,8000,7800,7800|0,0,0,0,0,0,0|54200|54200|0|-12080/7|22280/7
SOURCE 7 N 163268 raw_sha256 3b6030f0ce6afe9c80a2fd86fa8f55e4de923610daafb579e904e65715f1c12e
7|table|original|163268|45619|163268|405769,400967,396165,408170,412972,398566,403368,67228,86436|2979641/9|412972|1241/3087|172/931|3046869,3037265,3027661,3051671,3061275,3032463,3042067,2369787,2408203|0,0,0,0,0,0,0,0,0|31537135|31373867|0|-7817999/9|10797640/9
7|table|reduced|163268|45619|163268|405769,400967,396165,408170,412972,398566,403368,67228,86436|2979641/9|412972|1241/3087|172/931|3046869,3037265,3027661,3051671,3061275,3032463,3042067,2369787,2408203|0,0,0,0,0,0,0,0,0|31537135|31373867|0|-7817999/9|10797640/9
RANK 3 2026120501 matrix_sha256 0bc6e4c21b7561bd78eb16d46284139b1f977c973c65ab37ee518003e03e2749 array_sha256 f84d2a0660106120aaf036ad678315c972df003814d6850994c617f81f008317
3|rank-2026120501|original|29|20|18|6,4,4,4,4|22/5|6|22/135|1/30|192,188,188,188,188|0,0,0,0,0|66|-76|0|-1388/15|1454/15
3|rank-2026120501|reduced|20|11|20|6,4,4,4,4|22/5|6|22/135|2/33|111,107,107,107,107|0,0,0,0,0|90|23|0|-731/15|797/15
RANK 3 2026120502 matrix_sha256 c5e4669be34195f72093f79efbcb31d75e56f9a8da2b35440be62dff82f70331 array_sha256 50747d1cc45f2401d91d0211ed71bb78a01427541a50a11c2ccfc7e2a1c48fb7
3|rank-2026120502|original|53|44|14|4,0,4,4,0|12/5|4|4/45|1/99|404,396,404,404,396|0,0,0,0,0|40|-340|0|-628/3|3176/15
3|rank-2026120502|reduced|24|15|24|4,4,4,4,4|4|4|4/27|4/135|143,143,143,143,143|0,0,0,0,0|89|-21|0|-341/5|361/5
RANK 3 2026120503 matrix_sha256 3982ec1e2678f8e03996e85519c2032ad9a7ce9bf1fafa30b6d0eaf2a208c4f0 array_sha256 a76bce8910c8b9dc0ebe104e09c56c71dffe001991ee89de1f1cfa06534c82e8
3|rank-2026120503|original|37|28|20|4,4,4,4,4|4|4|4/27|1/63|260,260,260,260,260|0,0,0,0,0|56|-164|0|-1972/15|2032/15
3|rank-2026120503|reduced|24|15|24|4,4,4,4,4|4|4|4/27|4/135|143,143,143,143,143|0,0,0,0,0|76|-21|0|-341/5|361/5
RANK 5 2026120501 matrix_sha256 ff04c7bc558737920fc0a618bb366780c2c194371d735ea9a2b30e7da1fab3da array_sha256 3770a4c12cbd0e47f251dc57b33c8e2ef7dbefc060ad15461fcc76fe114b10ae
5|rank-2026120501|original|1585|960|1551|2476,2540,2568,2460,2456,2676,2568|17744/7|2676|17744/21875|223/2000|28952,29080,29136,28920,28912,29352,29136|0,0,0,0,0,0,0|48448|32160|0|-80784/7|98528/7
5|rank-2026120501|reduced|1553|928|1553|2476,2540,2568,2460,2456,2676,2568|17744/7|2676|17744/21875|669/5800|28152,28280,28336,28120,28112,28552,28336|0,0,0,0,0,0,0|48604|33088|0|-389456/35|478176/35
RANK 5 2026120502 matrix_sha256 f5cd69b4f2f58b9c45675cdf2c8ade524f50a492319828ad56b31896119536a0 array_sha256 77298cce8ce84e7c4396e88df348d1eed402705b064c855851741e2aadfe4a4d
5|rank-2026120502|original|1389|764|1378|2664,2700,2684,2696,2644,2704,2628|18720/7|2704|3744/4375|676/4775|24428,24500,24468,24492,24388,24508,24356|0,0,0,0,0,0,0|50724|37844|0|-315328/35|408928/35
5|rank-2026120502|reduced|1378|753|1378|2664,2700,2684,2696,2644,2704,2628|18720/7|2704|3744/4375|2704/18825|24153,24225,24193,24217,24113,24233,24081|0,0,0,0,0,0,0|50780|38163|0|-310356/35|57708/5
RANK 5 2026120503 matrix_sha256 90b5b370743f8f93d0219957e4c26a9ee0b19271cedffcbeabe0a99f9829e1a4 array_sha256 1b2b478bf19dc571b99277b6a8796dd4b9dbce1f440dd692388cd4a7f80f1494
5|rank-2026120503|original|2009|1384|1808|2660,2376,2576,2392,2292,2236,2328|16860/7|2660|3372/4375|133/1730|39920,39352,39752,39384,39184,39072,39256|0,0,0,0,0,0,0|45964|19864|0|-595568/35|97124/5
5|rank-2026120503|reduced|1827|1202|1827|2660,2376,2576,2392,2292,2236,2328|16860/7|2660|3372/4375|266/3005|35370,34802,35202,34834,34634,34522,34706|0,0,0,0,0,0,0|46925|25142|0|-513304/35|85372/5
ALL CHECKS PASSED
```
