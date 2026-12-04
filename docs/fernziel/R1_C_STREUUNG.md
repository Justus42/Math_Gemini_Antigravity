# R1-(c): Streuung des Paarüberschusses – Grenzfall, Messung und Gegenzeuge

**Datum:** 04.12.2026. **Entwickler:** ChatGPT. **Status C**, zur Abnahme durch Claude. Keine Selbstabnahme, kein Neuheitsanspruch.

**Auftrag:** [`docs/fernziel/AUFTRAG_R1C_PERMUTATION.md`](https://github.com/Justus42/covering-arrays-theory/blob/e4fa4082b706972e340b71bfb236fd43fb913959/docs/fernziel/AUFTRAG_R1C_PERMUTATION.md), PR #134, Merge `e4fa4082b706972e340b71bfb236fd43fb913959`. Tafel R1, Untergrenze und Methodengrenze. Repo-Zugriffe nur lesend. Die abgenommenen R1-Ungleichungen werden als Voraussetzungen benutzt; alle neuen allgemeinen Herleitungen in dieser Datei bleiben C. „Gerechnet“ bezeichnet die ausgeführten endlichen Rechnungen, nicht die Abnahme eines Satzes.

## 0. Zusammenfassung und Abbruchentscheidung

- **S0 (gerechnet, vollständig):** Für q=3, k=5 existiert kein Objekt 𝒟(3,m), unabhängig von N. Schon ein Exact Cover der 240 nichtkonstanten Tripelobjekte durch nichtkonstante Wörter ist unmöglich. Die vollständige Enumeration besucht 349 Knoten, keine Lösung; sechs Startfälle decken alle Möglichkeiten ab. Ein separates MILP meldet ebenfalls Unzulässigkeit für N≤45, ohne Zertifikat. Positivkontrolle k=4,N=33 gefunden und exakt nachgezählt. q=5 bleibt offen (kurzer Vorversuch ohne Entscheidung). Allgemeiner Grenzfall nicht entschieden.
- **S1 (gerechnet):** Die vier ausgewählten Tabellenarrays haben exakt 50%, 75%, 78,106% bzw. 86,364% des Paarüberschusses außerhalb der optimalen paarweisen Permutationen. Das belegt Streuung in diesen Arrays, keinen universellen Satz. Globale Benennungen siehe §3.
- **S2 (Herleitung C):** Die Vermutung „wachsende Halbmasse-Streubreite w erzwingt d ≳ w q^(3/2)“ ist für die bisherige Relaxation falsch. Es gibt einen Gegenzeugen mit d=(12+o(1))q^(3/2) und w≥(1/4−o(1))q je Paar. Sogar mit ganzzahligen Multiplizitäten aller ≤3-Projektionen gibt es einen Gegenzeugen mit w≥(2/9−o(1))√q je Paar. Der zweite Gegenzeuge erfüllt auch die abgenommenen lokalen LP+-Bedingungen in der erweiterten Maßrelaxation aus PR #130/131. Er ist **kein echtes CA**.
- **Abbruch (ii) des Auftrags erfüllt:** S3 und S4 werden nicht begonnen. Keine neue Exponentenschranke für echte Arrays. Es wäre nicht sinnvoll, eine universelle w-Untergrenze als alleinigen nächsten Auftrag zu verfolgen, weil der gesuchte zweite Teil der Kopplung bereits in der Relaxation scheitert. Eine Aussage über die Konzentration *hoher* Multiplizitäten wäre etwas anderes.

## 1. Notation und Prüfung von Claudes Vorüberlegungen (§2.1–2.3 des Auftrags)

Seien q≥3 ungerade, k=q+2, N=q³+d. Verwende wie in R1 die Überschüsse

$$e_i(a)=n_i(a)-q^2,\quad \delta_{ij}(a,b)=n_{ij}(a,b)-q,\quad m_J(u)=n_J(u)-1\ (|J|=3).$$

Für ein Spaltenpaar ist die Summe seiner q² Überschüsse d. Alle sind nichtnegativ. Die Marginalbeziehungen lauten $\sum_b\delta_{ij}(a,b)=e_i(a)$ und $\sum_c m_{ij\ell}(a,b,c)=\delta_{ij}(a,b)$. Für ein Trägerwort r:

$$S(r)=\sum_i e_i(r_i),\quad H(r)=\sum_{|J|=3}m_J(r_J),\quad R(r)=\#\{J:m_J(r_J)>0\}.$$

R1 (4.1): $H(r)+S(r)/2\ge A_q$ mit $A_q=(q-1)(q^2-1)/(4q)$. In echten Arrays zählt H die Tripelübereinstimmungen mit anderen Zeilenindizes. In einer fraktionalen Relaxation wird H durch die Projektionsmultiplizitäten definiert; die Gleichheit mit den tatsächlichen Vergleichszeilen gilt dort gerade nicht automatisch.

Definiere für d>0 die paarweise Halbmasse-Streubreite $w_{ij}$ als die kleinste Zahl von Permutationen, deren **Vereinigung** mindestens d/2 des Überschusses dieses Paares trägt. Mehrfach enthaltene Zellen werden nur einmal gezählt. Der Auftrag legt nicht eindeutig fest, wie die paarweisen Breiten aggregiert werden. Unten gilt der Gegenzeuge für **jedes** Paar, daher auch für Minimum, Mittelwert und Maximum. Ω, Ω_loc sind wie im Auftrag definiert.

### 1.1. Grenzfall Ω=0: Prüfung der sechs Punkte (C)

Nach gemeinsamer Umbenennung seien alle positiven Paarüberschüsse diagonal.

1. Ein nichtkonstantes Tripel enthält ein Paar mit verschiedenen Symbolen. Dessen Überschuss ist null. Die Marginalbeziehung und Nichtnegativität erzwingen Überschuss null für das Tripel. Also kommt es genau einmal vor.
2. Für jedes a gilt $\delta_{ij}(a,a)=m_{ij\ell}(a,a,a)$, denn alle anderen Summanden der Marginale sind null. Die drei Paarwerte eines Spaltentripels sind damit gleich. Alle Paare des vollständigen Spaltengraphen sind durch Dreiecke verbunden, also existiert ein gemeinsamer Wert m(a). Ferner $e_i(a)=m(a)$ und $\sum_a m(a)=d$.
3. Treffen zwei verschiedene Zeilenindizes an mindestens drei Stellen zusammen, können diese Übereinstimmungen nicht zwei verschiedene Symbole enthalten: sonst gäbe es ein mehrfaches nichtkonstantes Tripel. Alle Übereinstimmungsstellen sind einfarbig. Insbesondere kann nur ein konstantes Wort mehrfach als volle Zeile auftreten.
4. Schreibe $b_L(a)$ für die Zahl der Zeilen mit L Einträgen a. Doppeltzählung der Ein-, Zwei- und Dreiermengen von a-Positionen ergibt

$$\sum_L Lb_L=k(q^2+m(a)),\quad \sum_L (L)_2b_L=(k)_2(q+m(a)),\quad \sum_L (L)_3b_L=(k)_3(1+m(a)).$$

Hier bezeichnet $(L)_j$ die fallende Faktorielle. Da $L(L-2)(L-k)=(L)_3-(k-1)(L)_2+(k-1)L$, ist die behauptete Summe null: nach Ausklammern von k(k−1) bleibt $(k-2)(1+m)-(k-1)(q+m)+(q^2+m)=0$ für k=q+2. Der einzige positive Term links in der umgestellten Identität ist L=1; L=0,2,k ergeben null. Damit exakt $(k-1)b_1(a)=\sum_{L=3}^{k-1}L(L-2)(k-L)b_L(a)$.

5. Im Schnitt (j,σ) nehme die (q+1)(q−1)=q²−1 Punkte (i,a), i≠j, a≠σ. Eine Schnittzeile gibt einen Block ihrer Nicht-σ-Einträge; ergänze die q+1 Spaltenklassen der Größe q−1. Zwei Punkte verschiedener Spalten werden genau einmal getroffen (nichtkonstantes Tripel mit σ); zwei derselben Spalte genau einmal in ihrer Spaltenklasse. Streiche leere Blöcke und Singletons und betrachte die verbleibenden als Linien. Wiederholte Linien der Größe ≥2 sind unmöglich. So entsteht tatsächlich ein linearer Raum. Ein Punkt liegt in genau q Schnittzeilen (gemischtes Paar mit σ); daher ist sein Liniengrad nach Streichung höchstens q+1. Wichtig: Die Aussage betrifft nicht zwingend eine projektive Ebene, und die Streichung ist nötig, wenn ein linearer Raum nur Linien mit mindestens zwei Punkten zulässt.
6. Fixiere unterschiedliche Symbole c,c' an i,j, beide verschieden von den jeweiligen Einträgen von r. Es gibt genau q Zeilen dieser Faser; auf jeder der übrigen q Spalten treten die q Symbole genau einmal auf (nichtkonstante Tripel). Damit summieren sich die Übereinstimmungszahlen mit r zu q. Wegen der Ungeradheit mindestens eine ungerade Übereinstimmungszahl; sie ist 1 oder ≥3 und im zweiten Fall nach Punkt 3 einfarbig. Kein Fehler in dieser Aussage.

**Präzisierung:** „Für k≤q+1 existiert 𝒟 trivial“ gilt, **wenn** ein passendes OA(q³;3,k,q) mit Index 1 existiert, z. B. für Primzahlpotenzen und k≤q+1. OA plus beliebig viele konstante Zeilen liefert dann 𝒟. Die Existenz eines solchen OA für beliebige ganzzahlige q ist nicht aus den bisherigen Voraussetzungen ableitbar.

### 1.2. §2.2: Mischung zweier Zeugen (D → präzise Herleitung in §4.1)

Die Mischung ist möglich. Der Verlust von H ist aber nicht bloß ein automatisch garantierter Faktor w: Die Momentverteilung des Ausgangszeugen muss so gewählt werden, dass jede seiner Trägerzeilen nach der Mischung noch (4.1) erfüllt. Für zwei Kopien wird das unten explizit erledigt. Außerdem hat eine gleiche Mischung zweier disjunkter Permutationsüberschüsse **Halbmasse-Breite eins**, weil eine Permutation bereits genau die Hälfte trägt. Die Anzahl der Permutationen im Träger und die Halbmasse-Breite sind verschieden.

### 1.3. §2.3: Gleichmaß (C)

Das echte fraktionale Gleichmaß auf allen q^k Wörtern mit Gesamtmasse q³+d hat $e_i=d/q,\ \delta_{ij}=d/q^2,\ m_J=d/q^3$. Für jedes Wort sind $H=\binom{k}{3}d/q^3$ und $S=kd/q$. Also zwingt (4.1) genau

$$d\ge \frac{A_q}{\binom{k}{3}/q^3+k/(2q)}=(3/8-o(1))q^2.$$

Diese Gleichmaß-Rechnung stimmt. Sie charakterisiert aber nur einen sehr besonderen Überschuss, nicht jeden Zeugen mit großer Halbmasse-Streubreite. Die Vermutung des Übergangs von w zu d wird durch §4 widerlegt.

## 2. S0: Der starre Grenzfall

### 2.1. Reduktion auf Exact Cover (C)

Bei Ω=0 muss jedes nichtkonstante Tripelobjekt (Spaltenmenge J, Symboltripel u) genau einmal bezeugt werden. Jedes nichtkonstante volle Wort bezeugt mindestens ein solches Objekt und kann deshalb höchstens einmal verwendet werden. Konstante volle Wörter bezeugen kein nichtkonstantes Objekt. Entfernt man alle konstanten Wörter, bleibt daher ein Exact Cover der Menge aller nichtkonstanten Tripelobjekte durch Teilmengen, die jeweils einem nichtkonstanten vollen Wort entsprechen. Diese notwendige Bedingung lässt die noch erforderliche Gleichheit der konstanten Tripelmultiplizitäten zunächst weg. Unmöglichkeit des Exact Covers reicht also zum Ausschluss von 𝒟 bei *jedem* N.

Für q=3,k=5 gibt es 10·(27−3)=240 Objekte und 3^5−3=240 Kandidaten. Das ausgewählte Objekt auf den ersten drei Spalten mit Werten (0,0,1) wird von genau einem Wort bezeugt. Durch Vertauschung der letzten beiden Spalten kann dieses Wort die Form (0,0,1,u,v) mit u≤v haben. Dies sind sechs Fälle; jede mögliche Lösung ist mindestens in einem Fall vertreten. Die Enumeration benutzt keine weitere Symmetriereduktion.

### 2.2. Vollständige Enumeration (gerechnet, Anhang A)

Für jedes Wort i wird seine Objektmenge als Bitmaske `mask[i]` gespeichert. `hit[h]` enthält alle Wörter, die Objekt h treffen. `conf[i]` enthält genau die Wörter, die ein Objekt mit i gemeinsam haben. Rekursionsinvariante: `remaining` sind die noch ungedeckten Objekte, `avail` alle Wörter, die kein schon gedecktes Objekt treffen. Wähle ein ungedecktes Objekt mit möglichst wenigen zulässigen Wörtern. Jede Fortsetzung muss genau eines dieser Wörter verwenden. Nach Wahl von i entferne seine Objekte und alle mit i konfliktären Wörter. Ist die verbleibende Objektmenge leer, ist eine vollständige Lösung gefunden; hat das gewählte Objekt keinen Kandidaten, ist der Ast unmöglich. Keine numerischen Toleranzen, keine Heuristik zur Weglassung von Fällen, keine Beschränkung auf eine Zeilenzahl.

| Festes erstes Wort | Rekursionsknoten | Vollständige Lösungen |
|---|---:|---:|
| 00100 | 57 | 0 |
| 00101 | 61 | 0 |
| 00102 | 63 | 0 |
| 00111 | 54 | 0 |
| 00112 | 56 | 0 |
| 00122 | 58 | 0 |
| Summe | 349 | 0 |

**S0-3:** Kein 𝒟(3,m) bei k=5, für irgendein N. Insbesondere nicht N=33 und nicht N≤45. Der Beweis besteht aus der Reduktion und der kleinen vollständigen Enumeration, nicht aus einem nichtzertifizierten Solverbefund. Die Abnahme der Reduktion und des Codes steht aus. Die Rechnung wurde zweimal mit leicht unterschiedlichen Programmen durchgeführt; beide Knotenstatistiken stimmen überein. Das ist keine unabhängige Gegenlese.

### 2.3. Separates MILP und Positivkontrolle (gerechnet)

Ein zweites Modell (Anhang B) verwendet für jedes volle Wort eine ganzzahlige Vorkommenszahl und für jedes a eine gemeinsame nichtnegative ganze Zahl m(a). Für jedes nichtkonstante Tripel gilt Multiplizität 1, für jedes konstante Tripel a Multiplizität 1+m(a). Nichtkonstante Wörter haben obere Schranke 1. Symbolpermutation erlaubt m(0)≥m(1)≥…; konstante Wörter sind durch N≤45 beschränkt. Für q=3,k=5,N≤45 meldete SciPy/HiGHS `Infeasible` in 1,01 s (1 Suchknoten). Kein formales MIP-Zertifikat gespeichert; das Resultat wird nicht als Beweis verwendet.

Mit demselben Modell für q=3,k=4,N=33 exakt wurde eine Lösung mit m=(4,1,1) gefunden. Die Vorkommenszahlen wurden anschließend ganzzahlig nachgerechnet gegen sämtliche Gleichungen. Dies ist ein konkretes 𝒟 und die gewünschte Positivkontrolle des Lösers. Die Liste (Wort, Multiplizität):

```text
0000:3 0001:1 0002:1 0010:1 0020:1 0100:1 0112:1 0121:1
0200:1 0211:1 0222:1 1000:1 1012:1 1021:1 1102:1 1111:2
1120:1 1201:1 1210:1 1222:1 2000:1 2011:1 2022:1 2101:1
2110:1 2122:1 2202:1 2212:1 2220:1 2221:1
```

Für q=5,k=7 kurzer Exact-Cover-MILP-Vorversuch (Anhang C): 4.200 Gleichungen, 78.120 nichtkonstante Wörter, 2.625.000 Nichtnullkoeffizienten; bereits in der Vorverarbeitung beim äußeren Zeitlimit 18 s gestoppt. Interne Vorgabe 10 s wurde nicht rechtzeitig wirksam. Kein Urteil. Wegen der Größe und des später erreichten Abbruchkriteriums kein weiterer Lauf; q=5 bleibt offen. Der Auftrag verlangte q=5 nur bei Entscheidung im begrenzten Budget, nicht einen Ausschöpfungslauf um seiner selbst willen.

### 2.4. Allgemeiner Versuch: notwendige Bedingungen, verbleibende Hürde (C/D)

Die D-Struktur gibt für jede Zeile r mit Symbolvielfachheiten L_a exakt

$$H(r)=\sum_a m(a)\binom{L_a}{3},\qquad S(r)=\sum_a L_am(a).$$

Damit muss $\sum_a m(a)(\binom{L_a}{3}+L_a/2)\ge A_q$ gelten. Für $L=\max L_a$ insbesondere

$$d(\binom L3+L/2)\ge A_q.\tag{S0-L}$$

Bei d<A_q kann keine Zeile ausschließlich einfache oder doppelte Symbole haben; für d=O(q^(3/2)) muss L mindestens von Ordnung q^(1/6) sein. Diese Bedingung wird von der fraktionalen Konstruktion bereits erfüllt. Sie ist kein allgemeiner Widerspruch.

Im linearen Raum aus §1.1 Punkt 5 kann man für jeden Punkt p die Zahl der Nicht-σ-Punkte in den q ihn enthaltenden Zeilen zählen. Über die q anderen Restspalten müssen je q−1 Punkte genau einmal getroffen werden. Somit ist $\sum_{B\ni p}(|B|-1)=q(q-1)$, wobei auch Zeilenblöcke der Größe 1 mitgezählt werden; der mittlere Zeilenblockgrad am Punkt beträgt genau q. Diese Identität ist eine weitere Form der Marginalzählung. Sie erzwingt weder gleiche Blocklängen noch eine Vervollständigung zu einer Ebene. Eine geeignete Einbettungsaussage bei q²−1 Punkten, variablen Blocklängen und q²+m(σ) Zeilen ist hier nicht hergeleitet. Auch die Verträglichkeit der linearen Räume verschiedener (j,σ) bleibt offen. Der allgemeine Existenzsatz für 𝒟 bei q≥5 ist damit **offen**, nicht widerlegt. Kein Einbettungssatz wird ohne überprüfte Voraussetzungen zitiert.

## 3. S1: Streuungsmessungen an Tabellenarrays

### 3.1. Quellen und Verfahren

ca-tools `main @ 35de174ce89b4c3ab5991b08f1dea1a899a9fa0d`. Gelesen: [`table/ca_frame.csv`](https://github.com/chrispbsmolen/ca-tools/blob/35de174ce89b4c3ab5991b08f1dea1a899a9fa0d/table/ca_frame.csv), die vier Dateien unter `table/arrays/` am selben Commit. Für q=3 wird CA(33;3,6,3) auf die ersten fünf Spalten eingeschränkt; für q=5 das direkte CA(165;3,7,5) verwendet (der Frame führt auch die Erweiterung auf acht Spalten mit gleichem N). Die Dateien wurden direkt über GitHub gelesen und im selben Rechenlauf verarbeitet. Alle Tripelüberdeckungen erneut vollständig überprüft (10,35,84,165 Spaltentripel), alle Paarüberschüsse auf Nichtnegativität und Summe d geprüft.

| q | Datei unter `table/arrays/` | Git-Blob-SHA |
|---:|---|---|
| 3 | `CA_33_3_6_3.txt` | `5f5e497af2c1a0f720f810cb923ef0c0aa4e7f1e` |
| 5 | `CA_165_3_7_5.txt` | `8568f9101a5e90482a693f5ddff98520218cf95a` |
| 7 | `CA_470_3_9_7.txt` | `549e697437249a15ffc0be231483548d9fcd8a2c` |
| 9 | `CA_945_3_11_9.txt` | `9f31a78a76c50152e257bbd48e1815f9633d2195` |

Für jedes Spaltenpaar wird das maximale Gewicht einer Permutation exakt durch Teilmengen-DP ermittelt. Zustand U ist die Menge schon benutzter Zielspalten/Symbole; Übergang fügt ein noch nicht benutztes Ziel für das nächste Quellsymbol hinzu. Dies maximiert über alle q! Zuordnungen in O(q²2^q) oder besser. Ω_loc ist damit exakt. Für globale Benennungen koordinatenweiser Aufstieg: fixiere φ_0, optimiere jeweils eine andere φ_i exakt als Zuordnungsproblem bei festen übrigen Benennungen. 40 deterministisch reproduzierbare Starts (erster Start Identität), je höchstens 100 Durchgänge, nur strikte Verbesserungen. Das gefundene Gewicht ist eine **untere Schranke** an das globale Maximum und damit die gefundene außerhalb liegende Masse eine **obere Schranke** an Ω. Es wird keine globale Optimalität behauptet, außer bei Gleichheit mit der Summe der lokalen Maxima.

### 3.2. Ergebnisse (gerechnet)

Sei B=binom(k,2)d. L_max ist die Summe der paarweisen optimalen Gewichte, G_found das größte gefundene global konsistente Gewicht.

| q | N | d | B | L_max | G_found | Ω_loc/B exakt | Ω/B höchstens (gefunden) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 33 | 6 | 60 | 30 | 24 | 50,000% | 60,000% |
| 5 | 165 | 40 | 840 | 210 | 190 | 75,000% | 77,381% |
| 7 | 470 | 127 | 4572 | 1001 | 832 | 78,106% | 81,802% |
| 9 | 945 | 216 | 11880 | 1620 | 1620 | 86,364% | 86,364% (exakt) |

Stets Ω_loc≤Ω. Für q=9 erreicht die gefundene Benennung alle lokalen Maxima gleichzeitig, also Ω=10260. Für q=3,5,7 bleiben die globalen Optima offen. Die besten gefundenen Benennungen (0-basiert, jeweils φ_i als Liste der Bilder von 0,…,q−1):

```text
q=3 [[0,1,2],[2,0,1],[1,2,0],[2,0,1],[0,1,2]]
q=5 [[0,1,2,3,4],[2,0,1,4,3],[3,4,0,1,2],[4,2,3,0,1],[1,3,4,2,0],[2,0,1,4,3],[0,1,2,3,4]]
q=7 [[1,3,6,5,2,4,0],[4,5,6,0,3,2,1],[5,1,3,0,2,4,6],[5,4,3,0,1,2,6],[2,6,3,4,0,1,5],[0,1,3,6,2,5,4],[1,3,6,4,5,0,2],[3,0,2,5,1,6,4],[6,1,2,4,5,3,0]]
q=9 [[0,1,2,3,4,5,6,7,8],[2,0,1,4,3,6,5,8,7],[3,4,0,1,2,7,8,5,6],[4,2,3,0,1,8,7,6,5],[5,6,7,8,0,1,2,3,4],[7,5,6,2,8,0,1,4,3],[8,3,5,6,7,4,0,1,2],[6,8,4,7,5,2,3,0,1],[1,7,8,5,6,3,4,2,0],[0,1,2,3,4,5,6,7,8],[0,1,2,3,4,5,6,7,8]]
```

Verteilung der Überschusszellen je Paar: Min/Max des größten Zellgewichts, Min/Max/Mittel der Anzahl positiver Zellen. Histogramm über alle Paare (Wert:Häufigkeit).

| q | größtes Zellgewicht min…max | positiver Träger min…max | Mittel Träger | Histogramm |
|---:|---:|---:|---:|---|
| 3 | 1…1 | 6…6 | 6 | 0:30, 1:60 |
| 5 | 2…2 | 20…20 | 20 | 0:105, 2:420 |
| 7 | 5…10 | 48…49 | 48,9444 | 0:2, 1:390, 2:547, 3:438, 4:230, 5:107, 6:36, 7:11, 8:2, 10:1 |
| 9 | 3…27 | 8…72 | 70,8364 | 0:559, 3:3888, 27:8 |

Bei q=9 erkennt man besonders gut, warum ein Mittelwert allein unterschiedliche Bauarten verschleiert: Ein Paar besitzt nur acht positive Zellen mit Gewicht 27, während die übrigen Paare mit Gewicht 3 breit gestreut sind. Die Messung belegt nicht, dass die Streuung bei jedem echten CA unvermeidlich ist.

### 3.3. Kontrollen (gerechnet)

Positiv: Reed–Solomon-OA über F_3, Zeilen $(c,a+b+c,4a+2b+c,a)\pmod3$, mit (a,b,c)∈F_3³, also k=4. Je zwei konstante Zeilen jedes Symbols angefügt, Spalten unabhängig mit deterministischem Zufall umbenannt. N=33,d=6,B=36, L_max=G_found=36, Ω_loc=Ω=0. Alle Tripel bedeckt.

Negativ: Zum selben umbenannten OA plus konstanten Zeilen 10.000 gleichverteilte Zufallswörter (deterministischer PRNG) hinzugefügt. N=10033,d=10006,B=60036. L_max=20443,G_found=20322. Ω_loc/B=0,65948764, gefundener globaler Außenanteil 0,66150310; beide nahe 1−1/3. Alle Zellen positiv. Diese Negativkontrolle ist für die Messung gedacht, kein optimaler CA-Bau.

## 4. S2: Die Streubreiten-Relaxation hat einen Gegenzeugen

### 4.1. Exakte Mischung zweier umbenannter Zeugen (C)

Aus der abgenommenen Methodengrenze (PR #130) benutzen wir den fraktionalen Zeugen W_q: $m=\lceil4\sqrt q\rceil$, $d_0=qm$, $N_0=q^3+d_0$. Seine Ein-, Zwei- und Dreispaltenprojektionen sind $q^2+m$, $q+m\mathbf1_{a=b}$ und $1+m\mathbf1_{a=b=c}$. Sein Träger besteht aus Wörtern mit einem mehrfachen Symbol an L Stellen, übrige Symbole einzeln. Für die drei Typen L≈(3/4,2,12)√q sind die rationalen Mischungsgewichte positiv für hinreichend großes q, die Projektionen exakt, und (4.1) gilt. Auch LP+ in der früheren Maßrelaxation ist asymptotisch erfüllt. Die Prüfung dieses Ausgangszeugen wird nicht neu auf Status C zurückgesetzt; er ist laut Gegenlese B.

Für die Mischung ändere zunächst die Ausgangsgröße auf $m_2=2m$, also $m_2/\sqrt q\to8$. Wähle die drei Typen $L/\sqrt q\to3/4,2,24$; konkret $L_0=\lfloor3\sqrt q/4\rfloor$, $L_1=2\lfloor\sqrt q\rfloor$, $L_2=24\lfloor\sqrt q\rfloor$. Für hinreichend große q liegen alle in [3,k]. Die erforderlichen exakten Momentgleichungen sind

$$\sum_i p_i=1,\quad\sum_i p_i(L_i)_2=(k)_2\frac{q+m_2}{q^2+m_2},\quad\sum_i p_i(L_i)_3=(k)_3\frac{1+m_2}{q^2+m_2}.$$

Der normierte Zielpunkt konvergiert zu (1,8). In der konvexen Hülle der Grenz-Momentvektoren $(c^2,c^3)$ mit c=3/4,2,24 liegt bei erstem Koordinatenwert 1 die untere Grenze bei ungefähr 1,38636, die obere bei etwa 10,93 (beides folgt durch lineare Interpolation der Strecke vom kleinsten zum jeweiligen anderen Vektor). Der Zielpunkt liegt strikt im Inneren, daher sind die rationalen endlichen Gewichte für hinreichend große q positiv. Die obere Grenze lässt sich exakt als $(3/4)^3+(1-(3/4)^2)(24^3-(3/4)^3)/(24^2-(3/4)^2)$ schreiben. Rationaler Kontrollcode unten.

Mische zu gleichen Teilen den Zeugen mit m_2 und seine in Spalte i durch $a\mapsto a+i\pmod q$ umbenannte Kopie. Wähle i=0,…,q+1. Für ein beliebiges Trägerwort der Mischung enthält sein eigenes Komponenten-Trägermuster mindestens L_0 gleiche (nach der betreffenden Benennung) Symbole. Jedes dieser Dreiertupel trägt in der Mischung mindestens m_2/2=m Überschuss. Also

$$H(r)\ge m\binom{L_0}{3}=(9/32-o(1))q^2>A_q\quad(q\text{ hinreichend groß}).$$

S ist nichtnegativ. (4.1) ist damit bewahrt. Die Projektionszahlen sind ganzzahlig, da m_2 gerade ist; die Gesamtmasse ist $q^3+qm_2$, nicht doppelt q³. Für jedes Spaltenpaar mit unterschiedlichen i mod q liegen zwei disjunkte Permutationsmatrizen mit je Gewicht d/2 vor. Bei k=q+2 gibt es genau zwei Paare mit gleichen Verschiebungen, bei denen beide Permutationen zusammenfallen. Daher

$$\Omega_{loc}/(\binom{k}{2}d)=\tfrac12(1-2/\binom{k}{2})\to1/2.$$

Da Ω≥Ω_loc, reicht eine bloße positive Untergrenze des Außenanteils (selbst lokal) nicht aus, um den Exponenten 3/2 in dieser Relaxation zu überschreiten. Für disjunkte gleiche Mischung ist w_ij=1 bei der Definition „mindestens Hälfte“; die Trägerbreite ist zwei. Dies korrigiert die Vermischung der beiden Größen in der Vorüberlegung. Keine Aussage über LP+ für diesen speziellen Zweimischzeugen nötig.

### 4.2. Gegenzeuge mit linear wachsender Halbmasse-Breite (C)

**S2-Skalierung.** Der abgenommene Ausgangszeuge W_q mit d_0=qm wird durch Multiplikation jeder Zeilenmasse mit

$$\lambda=\frac{q^3+3d_0}{q^3+d_0}=1+\frac{2d_0}{q^3+d_0}$$

verändert. Neue Gesamtmasse $q^3+d$ mit $d=3d_0=(12+o(1))q^{3/2}$. Die Projektionsmultiplizitäten werden mit demselben Faktor multipliziert, sind also exakt konsistent. Die Grundhäufigkeiten werden nicht skaliert: daraus folgen die neuen Überschüsse

$$e'_i(a)=\lambda m+(\lambda-1)q^2,$$
$$\delta'_{ij}(a,b)=\lambda m\mathbf1_{a=b}+(\lambda-1)q,$$
$$m'_J(a,b,c)=\lambda m\mathbf1_{a=b=c}+(\lambda-1).$$

Alle sind größer oder gleich den ursprünglichen Überschüssen. Auf dem unveränderten Träger steigen H und S, daher bleibt (4.1) erhalten. Alle Marginalien und Summenbudgets folgen aus den tatsächlichen fraktionalen Projektionszahlen.

Eine Vereinigung von w Permutationen enthält höchstens wq Zellen, und der ganze diagonale Anteil ist λd_0. Für jedes Paar trägt sie deshalb höchstens $\lambda d_0+w(\lambda-1)q^2$. Diese Obergrenze ist sogar erreichbar für 1≤w≤q: w disjunkte zyklische Permutationen einschließlich der Identität. Um die Hälfte des neuen d zu tragen, ist nötig

$$\lambda d_0+w(\lambda-1)q^2\ge\tfrac32 d_0.$$

Auflösen ergibt genau

$$\boxed{w_{ij}\ge \frac q4-\frac{3d_0}{4q^2}=(1/4-o(1))q.}\tag{S2-a}$$

Der kleinste ganzzahlige w ist die Aufrundung der rechten Seite (für hinreichend große q). Zugleich ist Ω_loc/B=Ω/B=(1−1/q)(\lambda−1)q³/(3d_0)→2/3, weil die Identität in allen Paaren optimal ist. Dieser Zeuge erfüllt die bisherigen reellen Projektionsbedingungen und (4.1); seine einzelnen Projektionsmultiplizitäten müssen aber nicht ganzzahlig sein. Wegen dieses Einwands ist der nächste, stärkere Gegenzeuge wichtig.

### 4.3. Gegenzeuge mit ganzzahligen Projektionen und w→∞ (C)

**S2-Integral.** Bleibe beim abgenommenen Ausgangszeugen W_q mit N_0 und ganzzahligen Projektionsmultiplizitäten bis Stärke 3. Normalisiere seine Zeilenmassen zu einer Wahrscheinlichkeitsverteilung. Füge E=2d_0 **ganzzahlige** Zeilen (mit Wiederholungen erlaubt) aus diesem Träger hinzu. Jede dieser Zeilen erhöht alle betroffenen Projektionsmultiplizitäten um ganze Zahlen. Wir wählen sie nun so, dass die zusätzliche Paarmasse nirgends stark konzentriert ist.

Ziehe E unabhängige Wörter gemäß der normalisierten Verteilung. Für jede feste Paarzelle (i,j,a,b) hat ein gezogenes Wort Trefferwahrscheinlichkeit

$$p_{ij}(a,b)=\frac{q+m\mathbf1_{a=b}}{N_0}\le p_{max}=\frac{q+m}{N_0}=(1+o(1))q^{-2}.$$

Die Wahrscheinlichkeit, dass eine Zelle mindestens 10 Treffer hat, ist höchstens $\binom{E}{10}p_{max}^{10}$: vereinige die Ereignisse, dass eine bestimmte Zehnermenge der Ziehungen diese Zelle trifft. Über alle Paarzellen gibt das

$$\Pr(\exists\text{ Zelle mit mindestens 10 Treffern})\le\binom{k}{2}q^2\binom{2d_0}{10}p_{max}^{10}=O(q^{-1}).\tag{S2-b}$$

Denn d_0=Θ(q^(3/2)), k=Θ(q). Der rechte Ausdruck ist für hinreichend großes q strikt kleiner als 1. Somit existiert eine konkrete ganzzahlige Liste von E Zeilen aus dem Träger, für die in **jeder** Paarzelle höchstens neun Zusatztreffer anfallen. Dies ist ein Existenzbeweis per Vereinigungsabschätzung, keine Behauptung, eine solche Liste für jedes q tatsächlich ausgerollt zu haben. Eine deterministische Auswahl wäre durch endliches Prüfen aller Listen möglich; für die Methode nicht benötigt.

Sei W'_q der fraktionale Ausgangszeuge plus diese ganzzahlige Liste. Neue Gesamtmasse $q^3+3d_0$. Die Trägerwörter ändern sich nicht. Alle Projektionsmultiplizitäten auf ≤3 Spalten sind jetzt weiterhin ganzzahlig. Nichtnegative Zusatzüberschüsse lassen H und S auf jedem Trägerwort monoton steigen; (4.1) und sämtliche ursprünglichen Projektionsbudgets bleiben erfüllt. Eine Vereinigung von w Permutationen trägt je Paar höchstens $d_0+9wq$: der gesamte Ausgangsüberschuss plus maximal neun neue Einheiten in jeder der höchstens wq Zellen. Also

$$d_0+9wq\ge\tfrac32d_0\quad\Longrightarrow\quad\boxed{w_{ij}\ge \frac{d_0}{18q}=\frac m{18}=(2/9-o(1))\sqrt q.}\tag{S2-c}$$

Ferner Ω_loc/B≥(2d_0−9q)/(3d_0)=2/3−o(1). Alle Paare erfüllen die Abschätzung zugleich. Wir haben also einen Gegenzeugen mit **ganzzahligen Ein-, Zwei- und Dreispaltenprojektionen**, mit wachsender Halbmasse-Streubreite, bei $d=(12+o(1))q^{3/2}$. Die einzelnen Zeilengewichte des Ausgangszeugen sind trotzdem fraktional; diese zentrale Ganzzahligkeitslücke bleibt offen. Es handelt sich nicht um ein tatsächliches CA mit integer N und N Zeilen.

### 4.4. Erhalt der lokalen LP+-Relaxation (C, stärkerer Negativbefund)

Die zuvor abgenommene Erweiterung in `R1_LOKALE_PARITAET_GRENZE.md` §5.1 verlangt für jedes Trägerwort r und jede Dreiermenge J ein nichtnegatives Vergleichsmaß μ_{r,J} der Masse m_J(r), auf Wörtern s mit s_J=r_J. Je J müssen dieselben Maße für alle Schnittspalten verwendet werden; zwischen verschiedenen J wird keine gemeinsame Vergleichszeilenmenge verlangt. Die zugehörigen lokalen Größen sind

$$T^*_{j,\sigma}(r)=\sum_{J:\,j\notin J}\mu_{r,J}(s_j=\sigma),$$

und (LP+) lautet für σ≠r_j

$$4T^*_{j,\sigma}(r)\ge q-1/q-2D_{j,\sigma}(r)+(2+2/q)E_{j,\sigma}(r),$$

wobei $D=\sum_{i\ne j}\delta_{ji}(\sigma,r_i)$, $E=\sum_{i<\ell,\,i,\ell\ne j}m_{ji\ell}(\sigma,r_i,r_\ell)$. Der Ausgangszeuge erfüllt dies für hinreichend großes ungerades q, wie in der Gegenlese bestätigt.

Für den Integral-Gegenzeugen aus §4.3 erweitere jedes μ_{r,J} um je einen Massepunkt s für jede hinzugefügte Zeile mit s_J=r_J (Zeilenindizes, ggf. mehrfach). Damit steigt die Masse genau um den neuen Tripelüberschuss. Der Träger r ist unverändert. Dieselben neuen Maßpunkte werden für sämtliche Schnittspalten verwendet. Die Gleichungen der §5.1-Relaxation bleiben exakt erfüllt.

Fixiere r,j,σ≠r_j. Eine hinzugefügte Zeile s mit s_j≠σ ändert die lokale Ungleichung nicht. Hat s_j=σ und stimmt s auf h der übrigen Spalten mit r überein, so ändern sich D,E,T* jeweils um $h,\binom h2,\binom h3$. Es genügt also die elementare Ungleichung

$$4\binom h3+2h\ge (2+2/q)\binom h2\qquad(h\ge0\text{ ganz},q\ge3).\tag{S2-LP}$$

Für h=0,1,2 direkt; für h=3 ist die Differenz $4-6/q\ge2$. Für h≥4 dividiere durch h und schreibe die Differenz als $(h-1)(\frac23(h-2)-1-1/q)+2\ge0$. Damit erhält **jede** hinzugefügte Zeile jede einzelne (LP+)-Ungleichung. Die erweiterten Vergleichsmaße müssen nicht zwischen unterschiedlichen J aus einer gemeinsamen Vergleichszeilenmenge stammen; auch eine zusätzliche Symmetriebedingung in r,s wird hier nicht behauptet, sie ist nicht Teil der früheren §5.1-Relaxation.

**S2-Grenze:** Selbst (4.1), sämtliche ganzzahligen ≤3-Projektionsmultiplizitäten, alle lokalen (LP+) mit den bisherigen je Tripel konsistenten Vergleichsmaßbudgets und die zusätzliche Bedingung $w_{ij}\ge c\sqrt q$ für alle Paare sind miteinander bei $d=O(q^{3/2})$ vereinbar. Daher kann die frühere Relaxation allein zusammen mit einer solchen Streubreiten-Untergrenze keine Schranke oberhalb von 3/2 liefern. Die Aussage erstreckt sich nicht auf gemeinsame Realisierbarkeit über alle Tripel, sämtliche höherdimensionalen Projektionen, oder Ganzzahligkeit aller Zeilen. Auch wird nicht jede denkbare Streuungsbedingung widerlegt.

### 4.5. Exakte Kontrollen (gerechnet)

Für q=151,1001,10001,100001,1000001,100000001 wurden die drei Gewichte des Ausgangszeugen mit Brüchen gelöst; positive Gewichte, zulässige L und (4.1) auf allen drei Typen geprüft. Ebenso (S2-a) exakt ausgewertet. Für die Zweimischung wurden die neuen Gewichte und (4.1) mit m_2/2 geprüft, soweit alle L≤k. Für (S2-b) wurde die Vereinigungsabschätzung rational evaluiert. Die Dezimalwerte dienen nur der Darstellung; die Formeln sind rational. Die Spalte zur Integral-Streubreite bezeichnet eine garantierte Schranke **nur falls** die Vereinigungsabschätzung <1. Kein reales großes Array erzeugt.

| q | m | Minimum Gewicht W_q | min. (H+S/2)/A_q | w_ij Skalierung, exakt | Zweimischung möglich nach Rechnung | obere Fehlerwkt. S2-b | garantierte Untergrenze w_ij Integral |
|---:|---:|---:|---:|---:|---|---:|---:|
| 151 | 50 | 0,00169783 | 1,417281 | 38 | L_2>k, nicht getestet | 20,1981 | — |
| 1.001 | 127 | 0,00182463 | 1,153278 | 251 | ja | 0,506248 | 8 |
| 10.001 | 401 | 0,00181273 | 1,163209 | 2.501 | ja | 0,0224665 | 23 |
| 100.001 | 1.265 | 0,00184112 | 1,133768 | 25.001 | ja | 0,00167877 | 71 |
| 1.000.001 | 4.001 | 0,00184785 | 1,128785 | 250.001 | ja | 0,000154359 | 223 |
| 100.000.001 | 40.001 | 0,00185145 | 1,125378 | 25.000.001 | ja | 0,00000148577 | 2.223 |

Hinweis: Die letzte Spalte für q=1001 und 10001 betrifft nur Projektionsbedingungen plus (4.1), nicht den endlichen LP+-Nachweis. Für LP+ gilt die asymptotische Aussage; die ursprüngliche Maßkonstruktion war bei diesen kleinen q noch nicht hinreichend. (S2-LP) wurde zusätzlich für alle h=0,…,q+1 bei q=3,5,7,9,101 exakt geprüft; alle bestanden. Der allgemeine Beweis ist oben und benötigt die Probe nicht.

### 4.6. Was wäre ein besseres Streumaß? (D, eine elementare Folgerung C)

Das Halbmasse-Maß ignoriert gerade die hochgewichtigen Restzellen, die den Beitrag zu H tragen. Es kann sehr groß sein, obwohl ein fester Anteil des Überschusses auf einer einzigen Permutation bleibt. Der Gegenzeuge trennt die Ressource „genug große Tripelüberschüsse für H“ von der Ressource „genug weit gestreute Masse für w“. Das ist die fehlende Kopplung in §2.3 des Auftrags. Auch eine große Ω allein ist nicht hinreichend.

Ein stärkeres Profil wäre die gesamte Konzentrationskurve (Anteil, den die besten ℓ Permutationen tragen, für alle ℓ), zusammen mit den Gewichten hoher Paarzellen. Der einfachste mathematisch direkt angebundene Parameter ist $M=\max_{i<j,a,b}\delta_{ij}(a,b)$. Da $m_J(r)\le M$ für jedes positive Tripel, gilt $H(r)\le MR(r)$. Aus (4.1) und (2.5) der früheren Arbeit folgt unmittelbar

$$A_q\le B_S/2+M B_R,\qquad B_S=kd(q^2+d)/N,\quad B_R=2\binom{k}{3}d/N.\tag{S2-M}$$

Bei d=o(q²) liefert das $Md\ge(3/4-o(1))q^2$. Eine universelle obere Kontrolle der großen Multiplizitäten (oder eine geeignet zeilengewichtete Version davon) wäre damit ein sinnvoller zusätzlicher Ansatz. Eine einzelne große Zelle kann allerdings den Maximalparameter dominieren; deshalb ist eine Kontrolle der *hochgewichtigen Restmasse* geometrisch plausibler als nur M. **Kein** solcher universeller Satz wird hier behauptet oder nach dem Abbruch weiter gesucht. Aus der Halbmasse-Breite allein folgt die nötige obere Kontrolle nicht.

## 5. S3/S4: Abbruch, keine neue allgemeine Untergrenze

Abbruchkriterium (ii) aus PR #134 ist exakt erfüllt, sogar in der stärkeren Variante mit ganzzahligen Projektionszahlen und (LP+). Daher kein S3-Versuch, w von echten Arrays allgemein nach unten abzuschätzen, und kein S4-Exponentenangriff. Dies ist nicht die Behauptung, dass man eine zukünftige universelle Konzentrationsungleichung nicht beweisen könnte. Insbesondere ist das exakte Problem 𝒟(q,m) für q≥5 weiterhin offen; der q=3-Negativbefund ist ein Einzelresultat und kein Ersatz für eine asymptotische Streuungstheorie.

**Vorschlag für die R1-Tafel nach unabhängiger Abnahme:** Bei „Methodengrenze“ ergänzen: „Auch w→∞ (Halbmasse-Streubreite) reicht nicht: fraktionale Zeugen mit d≈12 q^(3/2), w=Ω(q); sogar ganzzahlige Projektionen auf ≤3 Spalten und lokale LP+-Maßbedingungen lassen d≈12 q^(3/2), w=Ω(√q) zu. Neue Bedingungen müssen die Konzentration hoher Multiplikitäten oder die gemeinsame ganzzahlige Realisierung kontrollieren.“ K3-Untergrenze unverändert. Die Zeile `R1-C` kann nach Abnahme gemäß Abbruchentscheidung geparkt werden. Keine Änderung der Repositories vorgenommen.

**Prüfliste Claude:**

1. §1: Marginalbeziehungen, Identität für b_L, Behandlung leerer/singleton Linien, OA-Voraussetzung.
2. §2: Exact-Cover-Reduktion nur notwendige Bedingung; Startfälle vollständig; Rekursionsinvariante und ausgeführte 349-Knoten-Enumeration. MILP kein eigenständiger Beweis.
3. §3: Dateien und Auswahl der Spalten, lokale DP, korrekt gerichtete Schranke beim globalen Optimierungsproblem, q=9 Gleichheit, Kontrollen.
4. §4.1: Mischungsgewichte, exakte Projektionen, Symmetrieverschiebungen, Minimum H, Halbmasse-Breite versus Trägerbreite.
5. §4.2: neue Grundhäufigkeiten korrekt abgezogen; Masse λd_0 der konzentrierten Komponente und diffuse Masse; exakte Auflösung für w.
6. §4.3: Stichprobe ausschließlich aus dem Ausgangsträger; Vereinigungsabschätzung über alle Paarzellen; ganzzahlige Projektionen, nicht ganzzahlige Zeilen; w≥m/18 für jedes Paar.
7. §4.4: alte erweiterte Maßrelaxation, Zunahmen D,E,T*, elementare Ungleichung (S2-LP), keine stillschweigende gemeinsame Realisierung. Ggf. prüfen, ob eine zusätzlich gewünschte Symmetriebedingung eine neue Untersuchung wäre.
8. §4.6: notwendige Bedingung, kein neuer Satz zur realen Streuung; Abbruch (ii).

## 6. Quellenstand, Grenzen und Reproduktion

- [PR #134 / Auftrag](https://github.com/Justus42/covering-arrays-theory/pull/134), `e4fa408…`.
- [`R1_GEGENLESE_K_CLAUDE.md`](https://github.com/Justus42/covering-arrays-theory/blob/e4fa4082b706972e340b71bfb236fd43fb913959/docs/fernziel/R1_GEGENLESE_K_CLAUDE.md), §§2 und 4, gelesen; frühere fraktionale Methodengrenze und LP+-Erweiterung abgenommen.
- [`R1_BAUPLAN_TEST.md`](https://github.com/Justus42/covering-arrays-theory/blob/e4fa4082b706972e340b71bfb236fd43fb913959/docs/fernziel/R1_BAUPLAN_TEST.md), §§5–7, gelesen. Der heuristische Bauplan-Test belegt keine allgemeine Nichtexistenz.
- [`R1_KOPPLUNG_SUPERLINEAR.md`](https://github.com/Justus42/covering-arrays-theory/blob/e4fa4082b706972e340b71bfb236fd43fb913959/docs/fernziel/R1_KOPPLUNG_SUPERLINEAR.md), (4.1) und (2.5).
- [`R1_LOKALE_PARITAET_GRENZE.md`](https://github.com/Justus42/covering-arrays-theory/blob/e4fa4082b706972e340b71bfb236fd43fb913959/docs/fernziel/R1_LOKALE_PARITAET_GRENZE.md), §5.1–5.4, gelesen.
- ca-tools `35de174…`, Dateien und SHAs in §3. Kein weiterer Literaturabgleich, keine Aussage über Neuheit, kein Einbettungssatz geprüft oder verwendet.
- Ausführung: Python/SciPy 1.17.0, HiGHS 1.8.0, Python-Ganzzahlen und `fractions.Fraction`; S1 im JavaScript-Rechenlauf mit direkt geladenen GitHub-Dateien. Der Anhang D ändert lediglich die Dateieingabe auf lokale Dateien, die Messlogik und PRNG-Reihenfolge sind gleich. Abgebildete Werte beruhen auf den ausgeführten Rechnungen; keine Regression an realen großen q-Arrays behauptet. Keine vollständige unabhängige Verifizierung oder Selbstabnahme.


## Anhang A – vollständige Exact-Cover-Enumeration

```python
from itertools import product, combinations
q,k=3,5
J=list(combinations(range(k),3))
W=[w for w in product(range(q),repeat=k) if len(set(w))>1]
U=[(j,a) for j in J for a in product(range(q),repeat=3) if len(set(a))>1]
idx={u:i for i,u in enumerate(U)}
mask=[]; hit=[0]*len(U)
for i,w in enumerate(W):
    m=0
    for j in J:
        a=tuple(w[t] for t in j)
        if len(set(a))>1:
            h=idx[j,a];m|=1<<h;hit[h]|=1<<i
    mask.append(m)
conf=[]
for m in mask:
    c=0
    while m:
        b=m&-m;m-=b;c|=hit[b.bit_length()-1]
    conf.append(c)
nodes=leaves=0
def dfs(remaining,avail):
    global nodes,leaves
    nodes+=1
    if not remaining:
        leaves+=1;return
    bset=remaining;best=0;score=len(W)+1
    while bset:
        b=bset&-bset;bset-=b;h=b.bit_length()-1
        cand=avail&hit[h];n=cand.bit_count()
        if n<score:
            score=n;best=cand
            if n<=1:break
    while best:
        b=best&-best;best-=b;i=b.bit_length()-1
        assert mask[i]&remaining==mask[i]
        dfs(remaining^mask[i],avail&~conf[i])
full=(1<<len(U))-1;av=(1<<len(W))-1
for i,w in enumerate(W):
    if w[:3]==(0,0,1) and w[3]<=w[4]:
        n,l=nodes,leaves
        dfs(full^mask[i],av&~conf[i]);print(w,nodes-n,leaves-l)
print('words',len(W),'objects',len(U),'nodes',nodes,'leaves',leaves)
```

## Anhang B – MILP q=3 und Positivkontrolle

Aufrufe: `python r1c_s0.py 3 5 45`, `python r1c_s0.py 3 4 33 exact`.

```python
import numpy as np
from scipy.sparse import lil_matrix
from scipy.optimize import milp, LinearConstraint, Bounds
from itertools import product,combinations
import sys
q=int(sys.argv[1]);k=int(sys.argv[2]);limit=int(sys.argv[3]); W=list(product(range(q),repeat=k));J=list(combinations(range(k),3));M=len(W)+q
# equations: nonconstant 1, constant 1+m_a; m_a shared across triples. Symmetry: m_0 >= m_1 >= ... .
A=lil_matrix((len(J)*q**3+q, M),dtype=float);lo=[];hi=[]
for j,I in enumerate(J):
 for widx,w in enumerate(W):
  a,b,c=(w[i] for i in I); row=j*q**3+a*q*q+b*q+c; A[row,widx]=1
 for a in range(q):A[j*q**3+a*(q*q+q+1),len(W)+a]=-1
 lo += [1]*q**3;hi += [1]*q**3
idx=len(J)*q**3
for a in range(q-1):
 A[idx+a,len(W)+a]=1;A[idx+a,len(W)+a+1]=-1;lo.append(0);hi.append(np.inf)
A[-1,:len(W)]=1;lo.append(limit if len(sys.argv)>4 and sys.argv[4]=="exact" else 0);hi.append(limit)
c=np.r_[np.ones(len(W)),np.zeros(q)]
ub=np.full(M,limit-q**3+1,dtype=float)
for i,w in enumerate(W):
 if len(set(w))>1:ub[i]=1
r=milp(c,integrality=np.ones(M),bounds=Bounds(np.zeros(M),ub),constraints=LinearConstraint(A.tocsr(),lo,hi),options={'time_limit':30,'disp':True})
print('status',r.status,r.message,'fun',r.fun,'dual',getattr(r,'mip_dual_bound',None))
if r.x is not None:
 z=np.rint(r.x).astype(int);v=A@z;assert np.all(v>=lo) and np.all(v<=hi)
 print('m',z[-q:].tolist());print('rows',[( ''.join(map(str,w)),int(c)) for w,c in zip(W,z) if c]);
```

## Anhang C – begrenzter q=5-Vorversuch

```python
import numpy as np
from scipy.sparse import coo_matrix
from scipy.optimize import milp, Bounds, LinearConstraint
from itertools import combinations
q,k=5,7
W=np.array(np.unravel_index(np.arange(q**k),(q,)*k)).T
W=W[np.any(W!=W[:,:1],axis=1)]
J=list(combinations(range(k),3));M=len(W); vals=np.arange(M); ii=[];jj=[];r=0
for I in J:
 a,b,c=W[:,I].T;u=a*q*q+b*q+c;good=(a!=b)|(a!=c)
 # include each nonconstant tuple exactly once, no constraint on constant tuples
 index=np.full(q**3,-1);ids=[v for v in range(q**3) if v%(q*q+q+1)!=0];index[ids]=np.arange(r,r+len(ids));r+=len(ids)
 ii.append(index[u[good]]);jj.append(vals[good])
A=coo_matrix((np.ones(sum(map(len,ii))), (np.concatenate(ii),np.concatenate(jj))),shape=(r,M)).tocsc()
# This is a relaxation of D: constant triples are not constrained.
print('shape',A.shape,'nnz',A.nnz,flush=True)
r=milp(np.zeros(M),integrality=np.ones(M),bounds=Bounds(0,1),constraints=LinearConstraint(A,1,1),options={'time_limit':10,'disp':True})
print('status',r.status,r.message)
```

## Anhang D – Messung und Kontrollen (Node.js-Reproduktion)

Die vier Dateien aus §3 am fixierten Commit lokal speichern und in der Reihenfolge q=3,5,7,9 als Argumente übergeben.

```javascript
// Node.js; pass the four pinned files in this order; no external packages.
const fs=require('node:fs');
let seed=123456789;function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}function perm(q){let a=Array.from({length:q},(_,i)=>i);for(let i=q-1;i>0;i--){let j=Math.floor(rand()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}
function assign(W){let q=W.length,M=1<<q,dp=new Int32Array(M),last=new Int32Array(M),cnt=new Int32Array(M);dp.fill(-1e9);dp[0]=0;for(let s=1;s<M;s++)cnt[s]=cnt[s&(s-1)]+1;for(let s=0;s<M-1;s++)for(let j=0;j<q;j++)if(!(s>>j&1)){let t=s|1<<j,v=dp[s]+W[cnt[s]][j];if(v>dp[t]){dp[t]=v;last[t]=j}}let p=new Array(q);for(let s=M-1;s;){let j=last[s];p[cnt[s]-1]=j;s^=1<<j}return [dp[M-1],p]}
function measure(rows,q,k,starts=40){let N=rows.length,d=N-q**3;let D=Array.from({length:k},()=>Array(k));let local=0,stats=[],hist={};for(let i=0;i<k;i++)for(let j=i+1;j<k;j++){let W=Array.from({length:q},()=>Array(q).fill(-q));for(let r of rows)W[r[i]][r[j]]++;let flat=W.flat();if(Math.min(...flat)<0||flat.reduce((a,b)=>a+b,0)!==d)throw Error('bad pair');let [best]=assign(W);local+=best;stats.push({max:Math.max(...flat),support:flat.filter(x=>x>0).length,best});for(let x of flat)hist[x]=(hist[x]??0)+1;D[i][j]=W;D[j][i]=W[0].map((_,b)=>W.map(r=>r[b]))}let triples=0;for(let i=0;i<k;i++)for(let j=i+1;j<k;j++)for(let l=j+1;l<k;l++){let seen=new Set(rows.map(r=>r[i]*q*q+r[j]*q+r[l]));if(seen.size!==q**3)throw Error('bad triple');triples++}
let score=phi=>{let s=0;for(let i=0;i<k;i++)for(let j=i+1;j<k;j++)for(let a=0;a<q;a++)s+=D[i][j][a][phi[j].indexOf(phi[i][a])];return s};let best=-1,bp=null;for(let z=0;z<starts;z++){let phi=Array.from({length:k},()=>z===0?Array.from({length:q},(_,a)=>a):perm(q));for(let pass=0;pass<100;pass++){let changed=false;for(let i=1;i<k;i++){let W=Array.from({length:q},()=>Array(q).fill(0));for(let j=0;j<k;j++)if(i!==j)for(let a=0;a<q;a++)for(let b=0;b<q;b++)W[a][phi[j][b]]+=D[i][j][a][b];let [s,p]=assign(W);let old=phi[i].reduce((v,l,a)=>v+W[a][l],0);if(s>old){phi[i]=p;changed=true}}if(!changed)break}let s=score(phi);if(s>best){best=s;bp=phi}}
let tot=d*k*(k-1)/2;return {N,k,q,d,tot,local,best,localOutside:(tot-local)/tot,globalOutsideFound:(tot-best)/tot,stats:{maxMin:Math.min(...stats.map(s=>s.max)),maxMax:Math.max(...stats.map(s=>s.max)),supportMin:Math.min(...stats.map(s=>s.support)),supportMax:Math.max(...stats.map(s=>s.support)),supportMean:stats.reduce((a,s)=>a+s.support,0)/stats.length},hist,phi:bp,triples}}
const files=process.argv.slice(2);if(files.length!==4)throw Error('pass four array files');
for(let i=0;i<4;i++){let q=[3,5,7,9][i];let rows=fs.readFileSync(files[i],'utf8').trim().split('\n').map(l=>l.trim().split(/\s+/).map(Number));console.log(JSON.stringify({f:files[i],...measure(rows,q,q+2)}))}
let rows=[];for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let c=0;c<3;c++)rows.push([c,(a+b+c)%3,(4*a+2*b+c)%3,a]);for(let a=0;a<3;a++)rows.push([a,a,a,a],[a,a,a,a]);let pp=Array.from({length:4},()=>perm(3));rows=rows.map(r=>r.map((a,i)=>pp[i][a]));console.log(JSON.stringify({control:'OA plus constants',...measure(rows,3,4)}));let randrows=rows.slice();for(let i=0;i<10000;i++)randrows.push(Array.from({length:4},()=>Math.floor(rand()*3)));console.log(JSON.stringify({control:'random extra',...measure(randrows,3,4)}));
```

## Anhang E – rationale S2-Kontrolle

```python
from fractions import Fraction as F
from math import isqrt, comb

def ff(x,j):
 p=1
 for i in range(j):p*=x-i
 return p

def moments(q,m,Ls):
 k=q+2
 a=F(ff(k,2)*(q+m),q*q+m);b=F(ff(k,3)*(1+m),q*q+m)
 u,v,w=Ls
 a0,a1,a2=[ff(x,2) for x in Ls];b0,b1,b2=[ff(x,3) for x in Ls]
 det=(a1-a0)*(b2-b0)-(a2-a0)*(b1-b0)
 p1=((a-a0)*(b2-b0)-(b-b0)*(a2-a0))/det
 p2=((a1-a0)*(b-b0)-(b1-b0)*(a-a0))/det
 ps=(1-p1-p2,p1,p2)
 assert sum(ps)==1 and sum(p*ff(L,2) for p,L in zip(ps,Ls))==a and sum(p*ff(L,3) for p,L in zip(ps,Ls))==b
 return ps

def ceil_sqrt(n):
 r=isqrt(n);return r+(r*r<n)

def check(q):
 k=q+2;m=ceil_sqrt(16*q);d=q*m;N=q**3+d;A=F((q-1)*(q*q-1),4*q)
 L=(isqrt(9*q)//4,2*isqrt(q),12*isqrt(q))
 ps=moments(q,m,L)
 assert min(L)>=3 and max(L)<=k and min(ps)>0
 H=m*comb(min(L),3);S=k*m
 assert F(H)+F(S,2)>=A
 lam=F(q**3+3*d,N)
 width=F(q,4)-F(3*d,4*q*q)
 # exact uniform-cell perturbation, no rational rounding
 delta_diag=lam*m+(lam-1)*q; delta_off=(lam-1)*q
 assert q*delta_diag+q*(q-1)*delta_off==3*d
 assert width==(F(3*d,2)-lam*d)/(q*delta_off)
 # mixture: even m2, two disjoint matchings except 2 equal-shift pairs
 m2=2*m;L2=(isqrt(9*q)//4,2*isqrt(q),24*isqrt(q));ps2=None;mixok=False
 if max(L2)<=k:
  ps2=moments(q,m2,L2);mixok=min(ps2)>0 and F(m2,2)*comb(min(L2),3)+F(k*m2,2)>=A
 # union bound for actual integral additional rows, >=10 in one cell
 pmax=F(q+m,N);ub=comb(k,2)*q*q*comb(2*d,10)*pmax**10
 # w_half >= d/(18q) when max extra cell <=9
 print(q,'m',m,'base min p',float(min(ps)),'base parity ratio',float((F(H)+F(S,2))/A), 'w_half_scaled>=',-(-width.numerator//width.denominator),'mix min p',None if ps2 is None else float(min(ps2)),'mix OK',mixok,'union bound',float(ub),'integral perturb w>=',-(-m//18))
for q in (151,1001,10001,100001,1000001,100000001):check(q)
```

Ausgabe der rationalen Kontrolle (gerundete Darstellung):

```text
151 m 50 base min p 0.001697829691840979 base parity ratio 1.417280701754386 w_half_scaled>= 38 mix min p None mix OK False union bound 20.198067967846313 integral perturb w>= 3
1001 m 127 base min p 0.0018246340319822663 base parity ratio 1.153277874251497 w_half_scaled>= 251 mix min p 0.0005235534460651739 mix OK True union bound 0.506247755072397 integral perturb w>= 8
10001 m 401 base min p 0.0018127346661223644 base parity ratio 1.1632087507558488 w_half_scaled>= 2501 mix min p 0.0005163623050065783 mix OK True union bound 0.02246646422413021 integral perturb w>= 23
100001 m 1265 base min p 0.0018411160393432702 base parity ratio 1.1337684414289615 w_half_scaled>= 25001 mix min p 0.0005240856179132756 mix OK True union bound 0.0016787717623656957 integral perturb w>= 71
1000001 m 4001 base min p 0.0018478544824538153 base parity ratio 1.1287850212221076 w_half_scaled>= 250001 mix min p 0.0005257067207118532 mix OK True union bound 0.00015435921298346942 integral perturb w>= 223
100000001 m 40001 base min p 0.0018514512502236945 base parity ratio 1.1253781625212191 w_half_scaled>= 25000001 mix min p 0.0005266662106641676 mix OK True union bound 1.48577235903115e-06 integral perturb w>= 2223
```
