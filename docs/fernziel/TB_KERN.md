# TB-KERN – beliebige OA-Kerne ungerader Ordnung

**Datum:** 04.12.2026. **Status C**, zur Abnahme durch Claude. Ein Durchgang, keine Selbstabnahme, kein Neuheitsanspruch. Tafel R1, Zeile „Konstruktionsgrenze“. Repositories ausschließlich gelesen.

## 0. Ergebnis und Quellenstand

- **(TK1–TK5), Herleitung (C):** Die Schranke U5 gilt unverändert für *jeden* vollständigen OA-Kern der Stärke 3, Länge q+1, Index 1, für jede ungerade ganzzahlige Ordnung q≥3, für die ein solcher Kern existiert. Kein Körper, keine Linearität, keine Desargues-Annahme. Der Graph der Übereinstimmung in genau zwei Koordinaten hat tatsächlich dasselbe Spektrum wie im Reed–Solomon-Fall. Beweis über eine intrinsische fehlende Parallelklasse und eine lokale Paritätszählung, nicht durch eine ungeprüfte Übertragung der Eigenwerte des Hamming-Schemas.
- **(TK6), Rechnung (C):** Größter Teilkern in den beiden aktuellen Tabellenarrays: q=7 exakt 181/343 (52,77 %); q=9 zwischen 297 und 298 von 729 (40,74–40,88 %). Der q=9-Fall unterschreitet die vorgegebene Halbmassenschwelle auch mit einer bewiesenen oberen Schranke. Stabilitätsangriff auf Basis dieser Messung parken; daraus folgt kein allgemeiner Nichtstabilitätssatz.

**Vorher gelesen:** Repo `Justus42/covering-arrays-theory`, main `965e38a44debf870934e38abd190360d5fbcaf21`:
[AUFTRAG_TESTBALLONE.md, TB-KERN](https://github.com/Justus42/covering-arrays-theory/blob/965e38a44debf870934e38abd190360d5fbcaf21/docs/fernziel/AUFTRAG_TESTBALLONE.md), [FERNZIEL.md §2 R1](https://github.com/Justus42/covering-arrays-theory/blob/965e38a44debf870934e38abd190360d5fbcaf21/docs/fernziel/FERNZIEL.md), [R1_OBEN.md §4 vollständig](https://github.com/Justus42/covering-arrays-theory/blob/965e38a44debf870934e38abd190360d5fbcaf21/docs/fernziel/R1_OBEN.md). Ergänzend R1_KOPPLUNG_SUPERLINEAR.md §§2–4 gelesen; daraus kein zusätzlicher Satz benötigt.

Tabellenarrays am festen Vergleichscommit `chrispbsmolen/ca-tools @ 35de174ce89b4c3ab5991b08f1dea1a899a9fa0d` gelesen. Die beiden minimalen Frame-Werte bei t=3, v=q und k≥q+2 sind auch am aktuellen `ca-tools main @ e08563eb8946c613ab6bdf99d4b573356550823f` dieselben (470 und 945, mit denselben Dateipfaden). Das ist eine Teilkernmessung an vorhandenen Arrays, keine neue Einreichung.

## 1. Pflichtkontrolle gerade q – zuerst

### (TK1) Stelle der Ungeradheit in U5 (Herleitung C; Rechnung im Anhang A)

Im Original U5a ist die einzige entscheidende Charakteristikannahme die Tangentenzählung in §4.1: Für die Kegelschnittpunkte $[1:x:x^2]$ und $[0:0:1]$ sind die Tangentengleichungen an endlichen Stellen $y_2-2xy_1+x^2y_0=0$ und im Unendlichen $y_0=0$. Für ungerade q hat ein externer Punkt höchstens zwei Tangenten; daraus folgt $s_y\ge(q-1)/2$ für die Sekantenzahl und $\lambda_y=q s_y-J\ge-q$, $J=\binom{q+1}{2}$.

In Charakteristik 2 liegt dagegen der Punkt $[0:1:0]$ auf sämtlichen Tangenten und auf keiner Sekante. Also ist $s_y=0$ und $\lambda_y=-J<-q$ für q≥2. Die Schätzung bricht **genau** dort zusammen. Die Funktion $f(c,b,a)=b$ erweitert dann den vollständigen RS-Kern auf ein OA der Länge q+2: Die q+2 projektiven Spalten sind der Kegelschnitt plus Nukleus. Jede Dreiermenge ist unabhängig: Drei alte Spalten per Vandermonde; Nukleus plus zwei endliche Spalten per Determinante proportional zu $x^2-y^2\ne0$ für x≠y; Nukleus plus Unendlich und eine endliche Spalte unmittelbar. Mithin d=0.

Konkrete Kontrolle für q=2 und q=4 vor der Übertragung: RS-OA und seine Erweiterung durch b auf allen Dreierspalten überprüft. Kleinste Eigenwerte -3 bzw. -10, nicht -2 bzw. -4. Auch die später benötigte Tangenzmatrix-Identität versagt: vgl. exakte ganzzahlige Residuen im Anhang A. Diese Beispiele sind eine echte Negativkontrolle und nicht etwa eine Ausnahme, die durch Rundung beseitigt werden könnte.

## 2. Beliebiger OA-Kern: kombinatorischer Ersatz für U5a

Notation: Q ist eine Menge mit q Symbolen, k=q+1 die Zahl der **alten** Spalten, $X\subset Q^k$ ein OA der Stärke 3, Index 1, $v=|X|=q^3$. Verschiedene Wörter stimmen in höchstens zwei Spalten überein, jede feste Zuordnung auf zwei Spalten besitzt genau q Kernwörter, jede auf einer genau q². Die folgenden Matrizen sind auf X indiziert. $I$ ist die Einheitsmatrix, $U$ die Einsmatrix, $P_i(x,y)=[x_i=y_i]$ (inklusive Diagonale), $P=\sum_i P_i$. $A$ ist die Adjazenzmatrix „genau zwei Übereinstimmungen“ für verschiedene Wörter; $B$ diejenige „genau eine“. Beide sind symmetrisch, Diagonale null.

### (TK2) Fehlende Parallelklasse im Schnitt (Herleitung C, für jedes q)

Fixiere alte Spalte i und Symbol a. Der Schnitt $X_{i,a}$ hat q² Wörter. Auf den übrigen q Koordinaten ist er ein OA der Stärke 2, Index 1. Zwei verschiedene Schnittwörter stimmen dort höchstens einmal überein. Für jede Restkoordinate j bilden die q Klassen mit festem j-Symbol eine Zerlegung in q Geraden (q Punkte je Gerade); Geraden verschiedener solcher Richtungen treffen sich in genau einem Wort.

Definiere auf dem Schnitt die Relation $x\sim y$, wenn x=y oder wenn x und y auf **keiner** der q Restkoordinaten übereinstimmen. Diese Relation ist eine Äquivalenzrelation mit q Klassen zu je q Wörtern:

1. Jeder Punkt x besitzt genau q(q−1) verschiedene Nachbarn, die mit ihm auf einer Restkoordinate übereinstimmen (q Richtungen mit je q−1, keine Doppelzählung). Daher gibt es genau q−1 andere Punkte ohne Restübereinstimmung.
2. Sind x,y verschieden ohne Restübereinstimmung, dann liefert jedes geordnete Paar verschiedener Restkoordinaten (j,l) genau einen Punkt z mit $z_j=x_j,z_l=y_l$ (OA2). z kann weder x noch y sein. Diese q(q−1) Punkte sind alle verschieden, denn ein solcher z stimmt mit x auf genau einer Restkoordinate und mit y auf genau einer überein. Somit besitzen x und y exakt dieselbe Nachbarschaft in dem Graphen „mindestens eine Restübereinstimmung“.
3. Gleichheit von Nachbarschaften ist transitiv; zwei verschiedene Punkte mit gleichen Nachbarschaften können nicht benachbart sein (Schleifenfreiheit). Das ergibt Transitivität von ∼. Die Klassengröße q folgt aus 1.

Jede Klasse L enthält also jedes Symbol jeder Restkoordinate genau einmal. Sie trifft jede der ursprünglichen q Richtungen in genau einem Punkt je Gerade. Man kann sie als fehlende Parallelklasse der vervollständigten affinen Ebene des Schnitts ansehen. Der Beweis benötigt keine Existenzannahme über eine projektive Ebene, keine Koordinatisierung und keinen Vervollständigungssatz aus der Literatur.

Bezeichne mit $F_i(x,y)$ den Indikator, dass x,y in demselben i-Schnitt und in derselben solchen Klasse L liegen. Dann gilt $F_i=I+P_i\circ B$ (Hadamardprodukt). Denn außerhalb der Diagonale bedeutet Gleichheit in i und keine weitere Übereinstimmung genau eine Übereinstimmung. Folglich

$$\sum_i F_i=B+kI,\qquad P=kI+B+2A.\tag{TK2.1}$$

### (TK3) Tangenz zu einer fehlenden Geraden: genau eins (Herleitung C, q ungerade)

Fixiere L wie in TK2 innerhalb $X_{i,a}$ und einen Kernpunkt r außerhalb dieses Schnitts ($r_i\ne a$). Für jede Restkoordinate j betrachte die Gerade

$$G_j=\{x\in X_{i,a}:x_j=r_j\}.$$

Es gibt q solche Geraden, aus paarweise verschiedenen Richtungen, je zwei schneiden sich genau einmal. **Drei sind nie konkurrent**, denn ein Schnittwort könnte sonst mit r auf drei alten Koordinaten übereinstimmen, was die OA3-Eigenschaft verbietet. Auf jeder Geraden G_j liegen somit q−1 verschiedene Doppelschnittpunkte mit den anderen G_l und genau ein weiterer Punkt. Insgesamt gibt es genau q verschiedene Punkte, die auf genau einer der q Geraden liegen; kein Punkt liegt auf drei oder mehr. Diese Punkte sind genau die B-Nachbarn von r im Schnitt, denn r stimmt dort nicht in i überein.

Jede der q Klassen L der fehlenden Parallelklasse trifft alle q G_j jeweils genau einmal (TK2). Für jedes L ist daher die Summe der Inzidenzzahlen gleich q; die Inzidenzzahlen sind nur 0,1,2. **Weil q ungerade ist**, muss L wenigstens einen der Punkte mit Inzidenzzahl 1 enthalten. Da es q disjunkte Klassen und insgesamt genau q solche Punkte gibt, enthält jede Klasse exakt einen. Dies ersetzt den Charakteristikschritt U5a ohne Linearität.

Für r im Schnitt selbst gilt: in seiner eigenen L-Klasse hat r genau q−1 B-Nachbarn, in jeder anderen L-Klasse keinen (dort stimmt er auf einer Restkoordinate zusätzlich zu i überein). Daraus folgt punktweise, für beliebige r,y∈X,

$$\boxed{BF_i=(q-1)F_i+U-P_i.}\tag{TK3.1}$$

Eintrag (r,y) links ist die Zahl der B-Nachbarn von r in der L-Klasse von y. Rechts steht q−1 in derselben Klasse, 0 im gleichen Schnitt aber anderer Klasse, 1 in verschiedenen i-Schnitten. Dies sind alle Fälle. Für gerade q entfällt die Untergrenze eins aus der Parität (es können 0 oder 2 sein); die Matrixidentität ist im Allgemeinen falsch, wie TK1 prüft.

### (TK4) Spektrum ohne Cayley-Struktur (Herleitung C)

Summiere (TK3.1) über i und setze (TK2.1) ein:

$$B(B+kI)=(q-1)(B+kI)+kU-P.$$

Mit k=q+1 ergibt sich exakt

$$\boxed{B^2+2B-(q^2-1)I=kU-P.}\tag{TK4.1}$$

Außerdem ist $BP_i=qU-P_i$: Für r,y zählt der Eintrag links die B-Nachbarn von r im Schnitt von y. Ist r dort, sind es q−1. Ist r außerhalb, ist es einer pro fehlender Klasse, also q. Das entspricht $q-[r_i=y_i]$.

Für jede i sei $W_i$ der Raum der auf der i-Koordinate beruhenden reellen Funktionen mit Mittelwert null. Er hat Dimension q−1. Die Räume $W_i$ sind paarweise orthogonal wegen der exakt gleichmäßigen Paarprojektionen. Zusammen mit den Konstanten bilden sie den Raum $W=\langle\mathbf1\rangle\oplus\bigoplus_i W_i$ der Dimension q². Auf $W_i$ ist $P_i=q^2I$ und jedes $P_j$ mit j≠i null; U ist null. Aus $BP_i=qU-P_i$ folgt B=-I auf $W_i$. Auf Konstanten ist B=(q²−1)I, denn es gibt q−1 B-Nachbarn je i. A ist regulär mit Grad $D=J(q-1)=(q^3-q)/2$, da jedes Paar alter Spalten genau q−1 andere Wörter in der Faser liefert und Doppelzählung durch drei gemeinsame Stellen ausgeschlossen ist. Auf $W_i$ liefert (TK2.1)

$$A=(q^2-k+1)I/2=q(q-1)I/2.$$

Da B symmetrisch ist und W invariant lässt, ist auch $W^\perp$ invariant. Auf $W^\perp$ sind $U=P_i=0$. (TK4.1) reduziert sich dort auf $(B-(q-1)I)(B+(q+1)I)=0$. Somit sind die einzigen möglichen Eigenwerte von B auf diesem Raum q−1 und −q−1. Wegen $A=(-kI-B)/2$ auf diesem Raum hat A die Eigenwerte −q bzw. 0. Insbesondere

$$\boxed{\lambda_{\min}(A)\ge-q.}\tag{TK4.2}$$

Die Multiplizitäten folgen aus Dimension und Spur null von A; vollständig:

| Eigenwert A | Multiplizität |
|---:|---:|
| $(q^3-q)/2$ | 1 |
| $q(q-1)/2$ | $q^2-1$ |
| $-q$ | $q(q^2-1)/2$ |
| 0 | $q(q-1)^2/2$ |

Die letzten beiden Multiplizitäten summieren sich zu $q^3-q^2$; die Spurformel $D+(q^2-1)q(q-1)/2-q m_{-q}=0$ ergibt den angegebenen Wert. q≥3. Das Spektrum ist damit tatsächlich dasselbe wie beim RS-Kern. Der Beweis ist kombinatorisch und selbständig. Eine bloße Distanzverteilung oder Stärke 3 im ambienten Hamming-Schema wäre für diese Folgerung allein kein ausreichendes Argument; die zusätzliche lokale Identität TK3.1 ist der entscheidende Schritt.

## 3. Konsequenz für Covering Arrays

### (TK5) U5 für jeden OA-Kern (Herleitung C)

**Satz.** Sei q≥3 ungerade ganzzahlig. Ein CA(N;3,q+2,q) enthalte nach Auswahl von q+1 alten Spalten auf diesen alle Wörter eines OA der Stärke 3, Länge q+1, Index 1. Dann

$$\boxed{N-q^3\ge \left\lceil\frac{q(q-1)^2}{q+1}\right\rceil.}\tag{TK5}$$

Die verbleibende Spalte kann beliebig gefärbt sein, Korrekturzeilen können beliebige Wörter sein, Wiederholungen sind erlaubt. Keine Annahme eines endlichen Körpers, einer linearen oder miquelianischen Struktur.

**Beweis.** Wähle je Kernwort genau einen Zeilenindex, sodass die Zusatzspalte eine Funktion f:X→Q definiert. Für Farbe a sei $x_a$ ihr 0/1-Indikator auf X, $m_a=\|x_a\|_1$. Sei E die Zahl gleichfarbiger ungeordneter A-Kanten. Mit $v=q^3$, $D=(q^3-q)/2$ und TK4.2 ergibt die Zerlegung $x_a=(m_a/v)\mathbf1+z_a$ mit $z_a\perp\mathbf1$

$$2E=\sum_a x_a^TAx_a\ge\frac{D+q}{v}\sum_a m_a^2-qv\ge (D+q)v/q-qv=v(q-1)^2/2.$$

Der letzte Schritt ist Cauchy–Schwarz $\sum_a m_a^2\ge v^2/q$. Folglich $E\ge q^3(q-1)^2/4$.

Je altem Spaltenpaar und Paarwert entsteht eine Faser mit q Kernwörtern. Sei m die Multiplizität einer neuen Farbe in einer solchen Faser. Es gilt $0\le m\le q$, und $\binom m2\le q(m-1)_+/2$. Je Faser ist die Summe der $(m-1)_+$ genau die Zahl fehlender Farben (Summe der m ist q). Addiere über alle Farben, Paarwerte und alten Spaltenpaare. Jede A-Kante zählt genau einmal. Ist H die Gesamtzahl fehlender Tripel in den J Projektionen mit der Zusatzspalte, folgt $E\le qH/2$. Jede Korrekturzeile liefert höchstens J vorher fehlende Tripel, also $Jd\ge H$, $d=N-q^3$. Damit

$$d\ge H/J\ge2E/(qJ)\ge q(q-1)^2/(q+1).$$

Aufrunden ergibt TK5. Dies ist genau U5 §4.2 mit dem neuen Spektralschritt. Insbesondere ist für diese Kernklasse $d\ge (1-o(1))q^2$.

**Robustheit:** Enthält ein CA auf den alten Spalten q³−r verschiedene Wörter eines *bestimmten* vollständigen OA, kann man die fehlenden r Wörter mit beliebigen Zusatzsymbolen hinzufügen, ohne die Überdeckung zu zerstören. Dann gilt $d+r\ge\lceil q(q-1)^2/(q+1)\rceil$. Daher ist ein subquadratischer Überschuss mit $r=o(q^2)$ unmöglich, nun auch bei nichtlinearen vollständigen Kernen. Ein beliebiger großer Teilkern muss allerdings nicht in ein OA derselben Ordnung vervollständigbar sein. TK5 ist keine allgemeine Untergrenze für beliebige CA; er setzt die Kernstruktur voraus. Keine Behauptung, dass U6 (linearer Quotient) analog ohne Zusatzstruktur übertragbar sei.

### Literaturabgleich (Lesestand, keine Neuheitsentscheidung)

Die geometrische Struktur heißt endliche Laguerre-Ebene: Punkte sind (Spalte, Symbol), Generatoren die Spalten, Kreise die Kernwörter; drei Punkte aus verschiedenen Generatoren bestimmen genau einen Kreis. Das entspricht exakt dem OA3 mit q+1 Spalten. Literaturspuren dieses Durchgangs:

- *Finite Laguerre planes of order 8 are ovoidal*, [DOI 10.1016/S0097-3165(03)00025-6](https://doi.org/10.1016/S0097-3165%2803%2900025-6), Verlagsauszug gelesen: q+1 Generatoren, q Punkte je Generator, q³ Kreise; bekannte ungerade Beispiele miquelianisch. Kein Schluss aus der Klassifikation bekannter Beispiele auf alle möglichen OA.
- S. Adriaensen, *Erdős-Ko-Rado theorems for ovoidal circle geometries and polynomials over finite fields*, [Verlagsseite](https://www.sciencedirect.com/science/article/pii/S0024379522000568), Abstract und Suchauszug zu §5.1 gelesen: Assoziationsschema für **ovoidale** Laguerre-Ebenen ungerader Ordnung. Relevanz für U5/Graphenspektrum klar; keine Aussage über den ganzen nicht-ovoidalen Fall aus dem Auszug abgeleitet. Originalbeweis nicht vollständig gelesen.
- *Classifying pseudo-ovals, translation generalized quadrangles, and elation Laguerre planes of small order*, [DOI 10.1007/s10623-024-01385-y](https://link.springer.com/article/10.1007/s10623-024-01385-y), Verlagsauszug zur Klassifikationsfrage und Desargues-Annahme gelesen. Die Literaturbrücke zu generalisierten Quadrangeln legt nahe, dass TK3/TK4 als bekannte Strukturidentitäten formulierbar sein könnten. Nicht als Neuheitsbeleg verwendbar.
- Die im Auftrag optional genannten Bruck-, Szőnyi–Weiner- und Segre-artigen Stabilitätssätze wurden nicht im Original ausgewertet; nach der Messung (TK6) kein weiterer Stabilitätsangriff. Kein Transfer eines Blocking-Set-Stabilitätssatzes auf Teil-OA behauptet.

Der Satz hier beruht ausschließlich auf den ausgeschriebenen TK2–TK5, nicht auf einem Literaturklassifikationsresultat. Die Originalbeweise zu den genannten Publikationen bleiben gegebenenfalls für eine spätere Neuheitsabgrenzung zu prüfen.

## 4. (b) Teilkernmessung

### (TK6) Exakte Modellierung, geprüfte Schranken (Rechnung C)

Daten aus `ca-tools @ 35de174ce89b4c3ab5991b08f1dea1a899a9fa0d` (Zeilenindizes in Originalreihenfolge):

| q | Datei unter table/arrays/ | Git-Blob-SHA | N |
|---:|---|---|---:|
| 7 | CA_470_3_9_7.txt | 549e697437249a15ffc0be231483548d9fcd8a2c | 470 |
| 9 | CA_945_3_11_9.txt | 9f31a78a76c50152e257bbd48e1815f9633d2195 | 945 |

Für jede der q+2 möglichen weggelassenen Spalten bildet man einen Konfliktgraphen auf den N **Zeilenindizes**. Eine Kante liegt genau dann vor, wenn die beiden Zeilen in mindestens drei der q+1 behaltenen Spalten übereinstimmen. Eine unabhängige Menge ist daher genau ein Teil-OA (jede Dreierprojektion injektiv). Das gilt auch bei Wiederholungen, da gleiche projizierte Wörter in Konflikt stehen. Gesucht ist das Maximum der Unabhängigkeitszahlen über sämtliche Weglassungen. q³ ist eine triviale obere Schranke, aber hier viel zu schwach.

**Verfahren:** je Weglassung 100 deterministische Greedy-Varianten für unabhängige Mengen (jeweils kleinster verbleibender Grad, mit kleiner pseudorandom Tie-/Prioritätsstörung) und 50 Varianten einer disjunkten Cliquenüberdeckung des Konfliktgraphen. Letztere nimmt einen Knoten niedrigen Restgrades, erweitert ihn innerhalb seiner noch unbenutzten Nachbarn zur Clique und entfernt die Clique. Eine unabhängige Menge kann aus jeder Clique höchstens einen Punkt enthalten. Also ist die Zahl der Cliquen eine *exakte obere Schranke*; keine Solver-Gleitkommatoleranz. Jedes ausgegebene Optimum im Fall untere=obere Schranke beruht auf zwei unmittelbar überprüfbaren Zeugen. Alle besten Mengen und alle besten Cliquenpartitionen wurden im Lauf direkt geprüft (Anhang B). Code verwendet vollständige Graphkonstruktion, keine Reduktion der Weglassungen. Kein ILP erforderlich.

| q | ausgelassene Spalte (1-basiert) | Kanten | untere Schranke | obere Schranke |
|---:|---:|---:|---:|---:|
| 7 | 1 | 6751 | 176 | 176 |
| 7 | 2 | 6771 | 177 | 177 |
| 7 | 3 | 6785 | 177 | 177 |
| 7 | 4 | 6798 | 176 | 176 |
| 7 | 5 | 6742 | 180 | 180 |
| 7 | 6 | 6764 | 180 | 180 |
| 7 | 7 | 6745 | 177 | 177 |
| 7 | 8 | 6780 | 177 | 177 |
| 7 | 9 | 6758 | 181 | 181 |
| 9 | 1 | 24192 | 180 | 262 |
| 9 | 2 | 24192 | 180 | 258 |
| 9 | 3 | 24192 | 180 | 259 |
| 9 | 4 | 24192 | 180 | 256 |
| 9 | 5 | 24192 | 180 | 260 |
| 9 | 6 | 22896 | 180 | 259 |
| 9 | 7 | 24192 | 180 | 259 |
| 9 | 8 | 24192 | 180 | 258 |
| 9 | 9 | 24192 | 180 | 259 |
| 9 | 10 | 15984 | 297 | 298 |
| 9 | 11 | 15984 | 297 | 298 |

Global q=7: exakt 181, bestes Spaltenset 1,…,8. Global q=9: 297≤Optimum≤298, Zeuge bei Weglassung 10 oder 11, jede andere Weglassung hat obere Schranke höchstens 262. Keine Behauptung, ob 297 oder 298 exakt ist; die Differenz ist für den Auftrag irrelevant.

| q | größte Teilkernzahl | Anteil an q³ | Fehlzahl mindestens |
|---:|---:|---:|---:|
| 7 | 181 | 52,77 % | 162 |
| 9 | 297–298 | 40,74–40,88 % | 431 |

**Interpretation (D):** Die Tabellenarrays sind weit von einem fast vollständigen Kern entfernt, auch bei bester Spaltenwahl und beliebigen Zeilenlöschungen. Bei q=7 liegt das Maximum knapp *über* der Hälfte; bei q=9 liegt selbst die zertifizierte obere Schranke deutlich darunter. Die Abbruchschwelle „unter etwa q³/2“ ist damit getroffen. Diese zwei Arrays widerlegen nicht einen hypothetischen asymptotischen Stabilitätssatz für d=o(q²); ihre Überschüsse 127 bzw. 216 sind bereits größer als q². Sie rechtfertigen aber keinen weiteren Versuch, die gegenwärtige Tafel allein durch eine vermutete Kernextraktion aus solchen Tabellenarrays zu bewegen. TK5 kann als allgemeiner Klassensatz stehen bleiben, unabhängig von diesem Negativbefund. Keine zusätzliche Suche nach einem anderen Tabellenarray, kein Nachschärfen der 297/298-Lücke, keine Literaturkampagne zur Vervollständigung.

## 5. Prüfliste für Claude / Abbruch

1. TK1: die Tangentenrechnung in U5a, den Nukleus und die gerade OA-Erweiterung prüfen. Kein Schritt darf die falsche Schranke für gerades q liefern.
2. TK2: insbesondere die q(q−1) Kreuzpunkte für nichtbenachbarte x,y, Transitivität, Klassengröße q, Symbolbijektivität. Keine stillschweigende Desargues-Annahme.
3. TK3: q−1 verschiedene Doppelschnittpunkte auf jeder G_j; genau q Punkte mit Inzidenzzahl 1 insgesamt; je fehlender Klasse ungerade Zahl solcher Punkte, daher exakt einer. Das ist die einzige neue Paritätsstelle.
4. TK4: Diagonalen in P_i,F_i korrekt; Matrixprodukt BF_i zählt die richtige Klasse; Summation, BP_i, orthogonale Einzelkoordinatenräume, Invarianz und Spektrum. Insbesondere nicht aus ambienten Krawtchouk-Eigenwerten auf das induzierte Spektrum schließen.
5. TK5: Farbkantenbudget, Faktor q/2, fehlende Tripel, J Beiträge je Korrekturzeile; Geltungsbereich nur vollständiger Kern und Robustheitsvariante mit Vervollständigung zu gegebenem OA.
6. TK6: beide Blob-SHAs, alle q+2 Weglassungen, Graphkriterium; Mengen- und Cliquenzeugen erneut mit Anhang B erzeugen und prüfen. q=7 Gleichheit aller Intervalle, q=9 nur Intervall. Schwelle anhand der Obergrenze, nicht des gefundenen Greedy-Wertes.
7. Status C bleibt bis zur Gegenlese. Tafelvorschlag: U5 „vollständiger RS-Kern“ durch „beliebiger vollständiger OA3-Kern (ungerade q)“ ersetzen, nur nach Abnahme. Keine allgemeine CAN-Untergrenze daraus machen.

**Abbruch:** (a) positiv, (b) Halbmassenschwelle im q=9-Fall getroffen. Auftrag nach einem Durchgang beendet. Die zwei kurzen Greedy-Rechnungen liefen innerhalb eines Toolaufrufs, je deutlich unter dem 30-Minuten-Limit; exakte Einzelzeiten nicht separat protokolliert. Keine zweite Optimierungsrunde, keine Selbstabnahme, keine Repo-Änderung, kein Neuheitsanspruch. Die optionalen Stabilitätsquellen und allgemeine Vervollständigung von Teilkernen bleiben offen.

## Anhang A – Pflichtkontrollen, ausgeführter Python-Code

`OPENBLAS_NUM_THREADS=1 python control.py` (NumPy). Die Gleichungen BF_i und das Matrixpolynom werden mit int64 exakt geprüft; Eigenwert-Histogramme dienen nur der numerischen Anzeige. Die Dimensionen hier sind klein genug, dass kein Integer-Overflow auftritt. Der Lauf prüfte gerade q zuerst.

```python
import numpy as np
from itertools import product,combinations
from collections import Counter

def mul4(a,b):
    z=0
    while b:
        if b&1: z^=a
        b>>=1; a<<=1
        if a&4: a^=7
    return z

def control(q):
    if q==4: add=lambda a,b:a^b; mul=mul4
    elif q==2: add=lambda a,b:a^b; mul=lambda a,b:a*b
    else: add=lambda a,b:(a+b)%q; mul=lambda a,b:a*b%q
    words=[]; colors=[]
    for c,b,a in product(range(q),repeat=3):
        words.append([add(c,add(mul(b,x),mul(a,mul(x,x)))) for x in range(q)]+[a]); colors.append(b)
    W=np.array(words,dtype=np.int64); v=len(W); k=q+1
    assert all(len(set(map(tuple,W[:,j])))==q**3 for j in combinations(range(k),3))
    I=np.eye(v,dtype=np.int64); U=np.ones((v,v),dtype=np.int64)
    P=[(W[:,i,None]==W[None,:,i]).astype(np.int64) for i in range(k)]
    S=sum(P); A=(S==2).astype(np.int64); B=(S==1).astype(np.int64)
    F=[P[i]*B+I for i in range(k)]
    assert all(np.all(f.sum(axis=1)==q) and np.array_equal(f@f,q*f) for f in F)
    defects=[int(np.count_nonzero(B@f-(q-1)*f-U+p)) for f,p in zip(F,P)]
    residual=np.count_nonzero(B@B+2*B-(q*q-1)*I-k*U+S)
    hist=Counter(np.rint(np.linalg.eigvalsh(A)).astype(int))
    # Eigenvalues only numerical display; integer identities above exact.
    full=np.column_stack([W,colors]); extended=all(len(set(map(tuple,full[:,j])))==q**3 for j in combinations(range(k+1),3))
    print(q, 'v',v,'BF defects',defects,'polynomial residual',residual,'A spectrum',sorted(hist.items()),'b extends',extended)
    if q%2: assert not any(defects) and residual==0 and min(hist)==-q and not extended
    else: assert any(defects) and residual>0 and min(hist)==-q*(q+1)//2 and extended
for q in (2,4,3,5,7):control(q)
```

Ausgabe (np.int64-Wrapper der Anzeige entfernt, Werte unverändert):

```text
2 v 8 BF defects [32, 32, 32] polynomial residual 56 A spectrum [(-3,1),(-1,3),(1,3),(3,1)] b extends True
4 v 64 BF defects [3072,3072,3072,3072,3072] polynomial residual 4032 A spectrum [(-10,3),(-2,45),(6,15),(30,1)] b extends True
3 v 27 BF defects [0,0,0,0] polynomial residual 0 A spectrum [(-3,12),(0,6),(3,8),(12,1)] b extends False
5 v 125 BF defects [0,0,0,0,0,0] polynomial residual 0 A spectrum [(-5,60),(0,40),(10,24),(60,1)] b extends False
7 v 343 BF defects [0,0,0,0,0,0,0,0] polynomial residual 0 A spectrum [(-7,168),(0,126),(21,48),(168,1)] b extends False
```

Diese Kontrollen wurden an linearen Beispielen gerechnet, nicht an unbekannten nichtlinearen Laguerre-Ebenen. Die Allgemeinheit beruht auf dem Beweis, nicht auf den Tests.

## Anhang B – Reproduzierbarer Code für (b)

Der ausgeführte JavaScript-Kern ist unten vollständig enthalten. Eingabe im Lauf über GitHub-Lesezugriff am fixierten Commit. Für lokale Reproduktion (Node.js ≥18) die beiden Originaldateien aus diesem Commit lokal ablegen, dann `node teilkern.mjs CA_470_3_9_7.txt CA_945_3_11_9.txt`. Die Lesehülle unten ergänzt die SHA-Prüfung und ermöglicht die Ausgabe der konkreten Zeugen als JSON. Greedy-Schleifen, Seed, Graphaufbau und Vergleichsreihenfolge sind wie im ausgeführten Lauf. Keine externe Bibliothek. Der zusätzliche SHA-Check bezieht sich auf den Git-Blob (Header + Bytes), nicht auf SHA-256. Die ausgeführte Abfrage lieferte die oben genannten Git-Blob-SHAs.

```javascript
import fs from 'node:fs';
import crypto from 'node:crypto';
const cases=[[7,process.argv[2],"549e697437249a15ffc0be231483548d9fcd8a2c"],
             [9,process.argv[3],"9f31a78a76c50152e257bbd48e1815f9633d2195"]];
for(const [q,f,sha] of cases){
  const raw=fs.readFileSync(f);
  const blob=crypto.createHash('sha1').update(`blob ${raw.length}\0`).update(raw).digest('hex');
  if(blob!==sha)throw Error('wrong blob '+f);
  const rows=raw.toString('utf8').trim().split(/\r?\n/).map(x=>x.trim().split(/\s+/).map(Number));
  const n=rows.length,k=q+2;
  if(rows.some(r=>r.length!==k||r.some(a=>!Number.isInteger(a)||a<0||a>=q)))throw Error('bad array');
  let res=[];let seed=123456789;
  let rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
  for(let omit=0;omit<k;omit++){
    let adj=Array.from({length:n},()=>[]),mat=Array.from({length:n},()=>new Uint8Array(n));let edges=0;
    for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
      let h=0;for(let l=0;l<k;l++)if(l!==omit&&rows[i][l]===rows[j][l])h++;
      if(h>=3){adj[i].push(j);adj[j].push(i);mat[i][j]=mat[j][i]=1;edges++}
    }
    let best=[];
    for(let run=0;run<100;run++){
      let rem=new Uint8Array(n).fill(1),deg=Int32Array.from(adj.map(a=>a.length)),s=[];
      while(true){
        let v=-1,score=Infinity;
        for(let i=0;i<n;i++)if(rem[i]){let x=deg[i]+(run===0?0:3*rnd());if(x<score){score=x;v=i}}
        if(v<0)break;
        s.push(v);
        for(let u of [v,...adj[v]])if(rem[u]){rem[u]=0;for(let w of adj[u])deg[w]--}
      }
      if(s.length>best.length)best=s;
    }
    let upper=n,coverBest=[];
    for(let run=0;run<50;run++){
      let rem=new Uint8Array(n).fill(1),deg=Int32Array.from(adj.map(a=>a.length)),cover=[];
      for(;;){
        let v=-1,score=Infinity;
        for(let i=0;i<n;i++)if(rem[i]){let x=deg[i]+(run===0?0:5*rnd());if(x<score){score=x;v=i}}
        if(v<0)break;
        let c=[v],cand=adj[v].filter(i=>rem[i]);
        while(cand.length){
          let u=-1,sc=-Infinity;
          for(let w of cand){let x=cand.reduce((s,j)=>s+mat[w][j],0)+(run===0?0:rnd());if(x>sc){sc=x;u=w}}
          c.push(u);cand=cand.filter(w=>mat[u][w]);
        }
        cover.push(c);
        for(let u of c){rem[u]=0;for(let w of adj[u])deg[w]--}
      }
      if(cover.length<upper){upper=cover.length;coverBest=cover}
    }
    // Im tatsächlichen Lauf geprüfte Zeugen:
    if(best.some((v,i)=>best.slice(i+1).some(w=>mat[v][w])))throw Error('bad independent');
    if(coverBest.length&&(new Set(coverBest.flat()).size!==n||coverBest.some(c=>c.some((v,i)=>c.slice(i+1).some(w=>!mat[v][w])))))throw Error('bad cover');
    // Zusätzliche explizite Partitionskontrolle in dieser Wiedergabehülle:
    if(coverBest.length===0)coverBest=Array.from({length:n},(_,i)=>[i]);
    if(coverBest.flat().length!==n||new Set(coverBest.flat()).size!==n)throw Error('not a partition');
    res.push({omit:omit+1,edges,lower:best.length,upper:Math.min(upper,q**3),best,cover:coverBest});
  }
  console.log(q,res.map(({omit,edges,lower,upper})=>({omit,edges,lower,upper})));
  fs.writeFileSync(`teilkern_q${q}_zeugen.json`,JSON.stringify({q,sha,n,res},null,2));
}
```

Belegart der endlichen Rechnung: C bis unabhängiger Nachrechnung; die Methode liefert im q=7-Fall exakte untere und obere kombinatorische Zeugen, nicht bloß eine heuristische Vermutung. Für q=9 bewusst kein weiterer Optimierungsversuch. Die Wiedergabehülle wurde hier nicht separat gegen lokal gespeicherte Originaldateien ausgeführt; die Graph- und Greedy-Kerne wurden direkt auf den über GitHub gelesenen Originaltexten ausgeführt und lieferten die oben vollständig aufgeführten Werte.
