# R1-G – Private Tripel und zweites Moment: Ersetzungslemma für zeilenminimale Arrays

**Status C.** ChatGPT, 05.12.2026. Abnahme Claude. Ein Durchgang, keine Selbstabnahme, keine Repo- oder Tafeländerung, kein Neuheitsanspruch.

## 0. Ergebnis und Quellenstand

**Kein neuer Untergrenzenexponent.** Stufe 0 bestanden: Die echte Zeilenminimalität schließt die bloße Anhäufung E1/F4 aus. In Stufe 1 zeigt sich jedoch ein neues, wesentlich stärkeres Hindernis für das ungetrimmte Ziel (G): Man kann in einem beliebigen echten CA mit kleinem Überschuss eine geeignete Zeile durch viele verschiedene Wörter ersetzen, die ihre eigenen privaten Tripel erben. Nach Streichung entbehrlicher Zeilen bleiben diese Ersatzwörter vorhanden. Sie erzeugen auf fast allen Spaltentripeln eine schwere Zelle. Der neue Überschuss ist höchstens ungefähr das Doppelte des alten.

Genauer: Aus jeder hypothetischen Folge echter CAs mit ungeradem q und d=o(q²) entsteht eine Folge echter **zeilenminimaler** CAs mit Überschuss d'=(Θ(d)) und

$$\frac{\sum_{J,u}(m'_J(u))^2}{\binom{k}{3}(d')^2}\ge \frac14-o(1).\tag{G0}$$

Das ist ein bedingter Strukturtransfer, **kein** Nachweis der Existenz subquadratischer CAs. Für das beauftragte kleine Regime folgt: Falls es eine Folge mit d=o(q^(1+θ/2)) gibt, kann sie in eine Folge im selben Regime überführt werden, welche (G) für jedes feste C und θ>0 verletzt. Selbst strikte echte Minimalität reicht nicht zur Verhinderung großer ungetrimmter Momente. Das präzisiert E1; es widerspricht E1 nicht, denn hier werden vorhandene Zeilen ersetzt, nicht bloß neue angehängt.

**Abbruch B**, nicht A: Die Ausgangsfamilie im kleinen Regime ist nicht bekannt. Ein unbedingter Gegenzeuge zu (G) im geforderten Regime wird nicht behauptet. Für den alternativen getrimmten Ansatz fehlt das explizite Lemma (G6). Keine weitere Exponentenjagd. Die endlichen Rechnungen in §5 kontrollieren das Ersetzungslemma, nicht einen neuen asymptotischen Exponenten.

**Quellenstand:** `Justus42/covering-arrays-theory @ 31ed33f63234b3f187809a5c1644dd7e54cbfd55` (vom Auftrag fixiertes main, vollständiger SHA über GitHub aufgelöst). Gelesen über GitHub, ausschließlich lesend:

- [R1_F_STABILITAET.md](https://github.com/Justus42/covering-arrays-theory/blob/31ed33f63234b3f187809a5c1644dd7e54cbfd55/docs/fernziel/R1_F_STABILITAET.md), F1, F2, F3–F5 für die Zeugen und die Rechenkontrolle.
- [R1_F_GEGENLESE_CLAUDE.md](https://github.com/Justus42/covering-arrays-theory/blob/31ed33f63234b3f187809a5c1644dd7e54cbfd55/docs/fernziel/R1_F_GEGENLESE_CLAUDE.md), vollständig. Insbesondere Korrektur des vorigen Abbruchgates; F1/F2 abgenommen B, F4 C.
- [R1_E_SCHWERE_ZELLEN.md](https://github.com/Justus42/covering-arrays-theory/blob/31ed33f63234b3f187809a5c1644dd7e54cbfd55/docs/fernziel/R1_E_SCHWERE_ZELLEN.md), E1, E3.
- [R1_KOPPLUNG_SUPERLINEAR.md](https://github.com/Justus42/covering-arrays-theory/blob/31ed33f63234b3f187809a5c1644dd7e54cbfd55/docs/fernziel/R1_KOPPLUNG_SUPERLINEAR.md), §4 (4.1).

Belegarten: **Herleitung C** = vollständig ausgeschrieben, zur Gegenlese; **Rechnung** = tatsächlich ausgeführte endliche Kontrolle; **D** = offene Lücke. Alle neuen Sätze bleiben C. Kein erneuter Literatur-/Neuheitsabgleich.

## 1. Stufe 0 – Eingaben und Minimalität

### (G1) Genaue Eingabe (Herleitung C)

Seien q≥3, k=q+2, A ein echtes CA(N;3,k,q) mit N=q³+d, d≥0. Zeilenindizes zählen mit Vielfachheit. Setze T=binom(k,3), n_J(u)=Anzahl der Zeilen mit r|_J=u, m_J(u)=n_J(u)−1≥0, R(r)=#{J: m_J(r|_J)>0}. Alle J sind ungeordnete Dreiermengen von Spalten. Je Projektion gilt Σ_u m_J(u)=d. Für q ungerade verwenden wir (4.1): H(r)=Σ_J m_J(r|_J)≥A_q−S(r)/2 und das abgenommene Budget S̄≤B_S. Die im Folgenden benutzten Ersetzungsargumente selbst gelten auch für gerades q.

**Wörtliche Minimalitätsbedingung:** Für **jeden Zeilenindex r** existiert mindestens eine Dreiermenge J(r), für die n_J(r|_J)=1 gilt. Äquivalent: Keine einzelne Zeile kann entfernt werden, ohne Stärke 3 zu verlieren. Insbesondere sind sämtliche Wörter verschieden. Keine Annahme der kleinsten Kardinalität CAN, keine Annahme, dass jede Zeile in jedem Schnitt unentbehrlich ist.

In zusammengelegter Form mit ganzzahligen Wortgewichten x_w≥0 ist dies äquivalent zu: Für jedes w mit x_w>0 gilt x_w=1 und es gibt J mit Σ_{v:v|_J=w|_J}x_v=1. In dieser Summe besitzt dann kein anderes Wort positives Gewicht. Eine Kopie eines Wortes mit x_w≥2 kann niemals privat sein.

**Ausschluss der bisherigen Anhäufung:** Wird zu einem bereits deckenden Array eine Zeile hinzugefügt, besitzt diese kein privates Tripel, denn jede ihrer Dreierzuordnungen war vorher bereits abgedeckt. Das gilt auch bei verschiedenen neuen Wörtern und in zusammengelegter Gewichtsform. Bei Addition eines vollen Gewichts 1 zu einem fraktionalen Zeugen ist für dieses Wort jede Dreierprojektion nach der Addition mindestens 2. Die Eingabe schließt also E1/F4 als direkte Padding-Konstruktionen aus. Sie schließt *nicht* die unten entwickelte Ersetzung eines vorhandenen Wortes aus.

**Fraktionale Varianten:** Ist x_w reell≥0, bedeutet „straff“ hier: jedes positive Wort liegt auf mindestens einer engen Projektionsbedingung n_J=1. Dann folgt x_w≤1; das kann aber aus vielen verschiedenen positiven Gewichten bestehen. Die schwächere Bedingung, dass man den gesamten Trägerpunkt nicht löschen kann, ist n_J(w|_J)−x_w<1 für mindestens ein J; daraus folgt x_w≤1 nicht. Beispiel: x_w=2, n_J=2, w einziger Trägerpunkt dieser Zelle. Der folgende Beweis benutzt echte Zeilen, nicht die schwächere Irredundanz oder allein die fraktionale Straffheit.

### (G2) Prüfung der bisherigen Zeugen (Herleitung C)

- W_q: d_0=qm, m=ceil(4√q), alle nichtkonstanten Tripel haben Masse 1. Jedes Trägerwort hat für hinreichend großes q mindestens drei Einzelpositionen mit verschiedenen Symbolen, also ein straffes Tripel. Wegen der Symmetriemischung können viele Trägerwörter die enge Zelle realisieren. Es sind keine echten privaten Zeilen; W_q ist nicht ganzzahlig realisiert. Insbesondere greift das abgenommene Reinheitslemma E3 bei einer angenommenen echten Realisierung der reinen Schnitte (E5 schließt die Realisierung für ungerades q aus).
- W'_q (S2-Integral): Wie in F3/F4 zu W_q ganze Zeilen hinzufügen. Die tatsächlich hinzugefügten Wörter haben Gewicht >1 (sie stammen aus dem positiven Träger) und alle ihre Tripelmasse ist nach Addition ≥2; sie verletzen sogar die fraktionale Straffheit. Gleiches gilt für F4. Dies ist eine Aussage über die angegebenen Realisierungen; nicht über jede denkbare andere ganzzahlige Realisierung derselben ≤3-Marginalen.
- Beide unangehäuften Zeugen haben d≍q^(3/2); ihre Verträglichkeit oder Unverträglichkeit mit (G) ist **kein Abbruchgrund**. Der vorliegende Angriff geht ausdrücklich weiter in Stufe 1.

## 2. Stufe 1 – Eine lokale Ersetzung mit privaten Tripeln

### (G3) Private Tripel als Ressource (Herleitung C)

Für alle echten CA mit den obigen Parametern, auch nichtminimale und gerade q, gilt

$$\sum_{r\in A} R(r)=\sum_{J,u:m_J(u)>0}(1+m_J(u))\le 2Td.$$

Dies ist die bekannte (2.5) aus der K-Datei, hier zur Wahl einer einzelnen Zeile benutzt. Es existiert r mit R(r)≤2Td/N. Für jedes ganze v mit 3≤v≤k gilt: Es existiert eine v-elementige Spaltenmenge V, auf der höchstens R(r) binom(v,3)/T der Tripel des Wortes r nicht privat sind. Denn für gleichverteiltes V ist die Wahrscheinlichkeit, dass ein bestimmtes J in V liegt, genau binom(v,3)/T. Linearität der Erwartung genügt; keine Unabhängigkeit von Tripeln.

Schreibe L=binom(v,3), g=Anzahl der auf V privaten Tripel von r. Für die gewählte V folgt

$$\boxed{g\ge L\,(1-2d/N).}\tag{G3}$$

Der Gewinn ist nicht die Zahl privater Tripel im gesamten Array. Vielmehr hat eine *einzelne* Zeile auf einer kleinen ausgewählten Koordinatenmenge sehr viele private Tripel. Diese können bei einer Ersetzung getrennten neuen Zeilen jeweils als eigenes privates Tripel zugewiesen werden.

### (G4) Ersetzungslemma (Herleitung C)

**Quantoren:** Für jedes echte CA wie in G3, jedes v mit 4≤v≤k−3 und jede Zeile r sowie V wie in G3 gibt es ein echtes zeilenminimales CA A' derselben Stärke, Spalten- und Alphabetzahl, mit Überschuss d' und folgenden Eigenschaften (wenn d'>0 bzw. g≥1):

$$d'\le d+L-1,\qquad d'\ge g-1,$$
$$\boxed{\sum_{J,u}(m'_J(u))^2\ge \binom{k-v}{3}(g-1)^2.}\tag{G4}$$

Das ursprüngliche A braucht nicht minimal zu sein. Der Satz behauptet weder, dass ein bestimmtes N' optimal ist, noch, dass jedes CA mit d' die schweren Zellen hat. Er konstruiert aus A ein anderes CA.

**Beweis:** Fixiere für jede i∈V ein Symbol b_i≠r_i (möglich für q≥2). Für jedes I⊂V, |I|=3, erzeuge ein Wort w^I durch

$$w^I_i=\begin{cases}r_i,&i\notin V\text{ oder }i\in I,\\ b_i,&i\in V\setminus I.\end{cases}$$

Entferne den gewählten Zeilenindex r und füge diese L Wörter hinzu. Wegen v≥4 sind die Ersatzwörter paarweise verschieden und keines ist r selbst. Bei ursprünglich nichtprivaten I können sie mit alten Wörtern übereinstimmen; dies stört nicht, da vor der Minimierung Indizes gezählt werden.

1. **Überdeckung.** Jede zuvor von einer anderen Zeile gelieferte Dreierzuordnung bleibt erhalten. Für jede Dreiermenge J wähle I⊂V mit |I|=3 und J∩V⊂I. Dies ist möglich, weil |J∩V|≤3≤v. Dann w^I|_J=r|_J. Somit bleibt sogar jede der von r gelieferten Zuordnungen gedeckt, unabhängig davon, ob sie privat war. Das neue Array B hat N−1+L Zeilen und ist ein echtes CA.
2. **Private Zeugen der Ersatzwörter.** Ist I⊂V eines der g ursprünglich privaten Tripel von r, dann deckt keine der verbliebenen alten Zeilen r|_I. Unter den Ersatzwörtern hat nur w^I diese Zuordnung: Für I'≠I gibt es i∈I\I', und w^{I'}_i=b_i≠r_i. Daher besitzt w^I das private Tripel I im neuen B. Diese g verschiedenen Zeilen können in keinem späteren Deckungs-erhaltenden Löschverfahren entfernt werden.
3. **Minimierung.** Lösche aus B nacheinander jede entbehrliche Zeile, solange eine solche existiert. Endlichkeit garantiert Terminierung; ein privates Tripel kann durch Streichungen anderer Zeilen nicht verloren gehen. Alle g Zeugen aus Schritt 2 bleiben. Das Ergebnis A' ist echt zeilenminimal und hat N'≤N−1+L. Insbesondere enthält A' keine doppelten Wörter. Die Konstruktion braucht keine Schranke an die Zahl sonst entbehrlich gewordener Zeilen.
4. **Schwere Zellen.** Auf sämtlichen k−v Spalten außerhalb V stimmen die g erhaltenen Wörter mit r überein. Für jede Dreiermenge J dort gilt n'_J(r|_J)≥g, also m'_J(r|_J)≥g−1. Weil jede Projektion Summe d' besitzt, folgt bereits d'≥g−1 aus einer solchen J (k−v≥3). Summation ihrer Quadrate über alle binom(k−v,3) Dreiermengen gibt G4. Weitere Zellen sind nichtnegativ. Ende.

**Warum dies stärker als E1 ist:** Die hinzugefügten Wörter ersetzen eine vorhandene Zeile, deren vorher private Zuordnungen jetzt als verschiedene private Zeugen dienen. Sie sind nicht nur verschieden, sondern tatsächlich unentbehrlich im globalen CA. Das Phänomen überlebt sogar die vollständige nachträgliche Zeilenminimalisierung.

## 3. Konsequenz für das ungetrimmte Ziel

### (G5) Bedingte Anhäufung bei vollständiger Minimalität (Herleitung C)

Betrachte eine beliebige Folge q→∞ ungerade, für die echte CAs mit d=o(q²) existieren. Nach K3 gilt d→∞. Wähle v als kleinste ganze Zahl mit v≥4 und binom(v,3)≥d (für hinreichend große q). Dann v=(6d)^(1/3)+O(1)=o(q), L=(1+o(1))d; somit ist 4≤v≤k−3 erfüllt. G3 liefert g≥L(1−2d/N)=(1−o(1))L; trivial g≤L. Anwendung von G4 liefert

$$ (1-o(1))d\le d'\le (2+o(1))d,\qquad \frac{\binom{k-v}{3}}{T}=1-o(1).$$

Daraus folgt exakt die asymptotische Aussage G0:

$$\sum_{J,u}(m'_J(u))^2\ge (1-o(1))Td^2\ge(1/4-o(1))T(d')^2.$$

Insbesondere μ'=Σ(m')²/(T d')≥(1/4−o(1))d'. Auch P'≥μ' nach F1a. Diese beiden Größen können also in zeilenminimalen Arrays von der Ordnung des gesamten Überschusses sein, **sofern** die angenommene subquadratische Ausgangsfamilie existiert. Die Paritätsbedingungen (4.1) und die echten lokalen Paritätszählungen gelten in A' automatisch, da es ein tatsächliches CA ist. Es wird kein künstliches Vergleichsmaß benutzt.

**Einsetzen in das kleine Regime des Auftrags.** Fixiere θ mit 4/5<θ<2 (insbesondere θ=9/10, p=29/20 oder θ=1, p=3/2), p=1+θ/2<2, c₀>0. Angenommen, für unendlich viele ungerade q existieren CAs mit d≤(c₀/3)q^p. Dann gilt d=o(q²), und die Konstruktion liefert für hinreichend große dieser q zeilenminimale A' mit d'≤c₀ q^p und

$$\frac{\sum (m')^2}{T(d')^2/q^\theta}\ge(1/4-o(1))q^\theta\longrightarrow\infty.$$

Dies verletzt jede absolute Konstante C in (G) auf dieser Folge. Folglich würde (G) im gesamten vorgegebenen kleinen Regime bereits die Untergrenze Δ(3,q+2,q)>(c₀/3)q^p für alle hinreichend großen ungeraden q implizieren, **unabhängig von C**. Eine Folge mit d=o(q^p) wäre ein besonders klarer Ausgangspunkt. Umgekehrt, wenn Δ≥c q^p bereits bekannt wäre, wäre (G) für ein kleiner gewähltes c₀ leer. Für festes vorgegebenes c₀ folgt aus einer beliebig schwächeren Konstanten der Untergrenze nicht automatisch (G).

Dieser Befund ist kein Beweis, dass (G) falsch ist: Die Existenz der vorausgesetzten Familie unterhalb c₀/3·q^p ist gerade unbekannt. Er zeigt aber, dass die Minimalität nicht als bloße Ausschlussbedingung für künstliche schwere Momente ausreicht. Eine universelle obere Momentabschätzung müsste die Ausgangsfamilien selbst ausschließen. Für θ≥2 wäre zusätzlich das subquadratische Regime für die Auswertung von F1 nötig; keine Aussage in diesem Abschnitt verwendet eine solche unzulässige Auswertung.

**Bezug zur Exponentenrechnung:** Ohne Ersetzung liefert aus (4.1) und exaktem H-Mittel bereits Σm²/(Td)=μ mit dμ≥(3/2−o(1))q² bei d=o(q²) (F1b mit μ statt P). G ergäbe bedingt den Vorfaktor sqrt(3/(2C))−o(1) und p=1+θ/2. Das ist nur die bekannte Implikation, keine durchgeführte Stufe 2 mit nachgewiesenem G. Die Ersetzungsrechnung zeigt den zusätzlichen Grund, das rohe globale Moment nicht mit einer einfachen „keine Anhäufung“-Behauptung anzugreifen.

## 4. Getrimmte Zielform und exakte offene Stelle

### (G6a) Das Paritätsbudget überlebt eine kleine Ausnahmezeilenmenge (Herleitung C)

Für jedes echte CA mit ungeradem q, d=o(q²), und **jede** Menge U von Zeilenindizes mit |U|=o(N), definiere b_J(u)=#{r∈U:r|_J=u}. Kein Zeilenlöschen im Array, keine Anforderung, dass die übrigen Zeilen ein CA bilden. Verwende weiterhin die ursprünglichen m_J(u). Dann gilt exakt

$$Q_U:=\sum_{r\notin U}H(r)=\sum_{J,u}(1+m_J(u)-b_J(u))m_J(u).\tag{G6a}$$

Summiere (4.1) über r∉U. Da S≥0 und ΣS≤N B_S,

$$Q_U\ge (N-|U|)A_q-N B_S/2=(1/4-o(1))Nq^2.$$

Damit ist das Weglassen einer verschwindenden Fraktion von Zeilen in der Momentrechnung zulässig; die Parität bleibt wirksam. Diese Aussage erfordert keine Minimalität. Insbesondere darf man nicht einfach aus den Projektionszahlen des Restarrays 1 subtrahieren und die so entstehenden möglicherweise negativen Überschüsse verwenden.

**Getrimmter Test der Ersetzung:** Im Array A' aus G4 kann man U als die überlebenden Ersatzzeilen wählen (|U|≤L=o(N')). Für jedes ursprünglich private J⊂[k]\V ist die Zelle r|_J ausschließlich von Ersatzzeilen besetzt, daher ist ihr Beitrag zu Q_U null. Es gibt mindestens binom(k−v,3)−R(r)=(1−o(1))T solche Tripel. Gerade die in G4 gezeigte künstliche quadratische Momentmasse auf diesen Zellen entfällt in Q_U vollständig. Das ist ein überprüfbarer Unterschied zum ungetrimmten Moment.

Nicht behauptet wird, dass **alle** Kreuzbeiträge zwischen Ersatzwörtern und alten Wörtern klein genug sind, oder dass der Rest des Arrays selbst minimal oder deckend ist. Die Projektionen, die V treffen, bilden zwar nur O(v/q) aller Tripel; ihre grobe Schranke O(T d'^2 v/q) kann im Zielregime größer als T d'^2/q^θ sein. Für ursprünglich nichtprivate J außerhalb V ist die Zahl der betroffenen Tripel höchstens R(r)≤2Td/N; das allein kontrolliert nicht die anderen Zellen. Somit folgt aus dem Trimmschritt für diese Konstruktion kein universeller Satz.

### (G6) Fehlendes Lemma (D; Abbruch B)

Eine hinreichende, gegen die oben gezeigte Anhäufung robustere Aussage wäre:

> Es gibt festes θ∈(4/5,1] und absolute Konstanten C,c₀>0 sowie eine Funktion ε(q)→0, so dass **jedes** echte zeilenminimale CA(q³+d;3,q+2,q) mit q ungerade und d≤c₀ q^(1+θ/2) eine Zeilenindexmenge U mit |U|≤ε(q)N besitzt, für die
> $$\sum_{J,u} (n_J(u)-b_J(u))m_J(u)\le Td+C T d^2/q^\theta.$$
> Hier ist b_J(u) ausschließlich die tatsächliche Zahl der Ausnahmezeilen in dieser Zelle, nicht frei je Projektion wählbar.

Diese obere Schranke ist **nicht gezeigt**. Wäre sie gezeigt, ergäbe G6a denselben Exponenten und dieselbe führende Konstante wie G (denn Td=o(Nq²)). Ihr konkreter fehlender Schritt: Die schweren Zellen müssen simultan durch eine kleine *gemeinsame* Menge von Zeilen erfasst oder in ihrer Restinzidenz beschränkt werden. Private Tripel sichern nur, dass jede Zeile irgendwo allein vorkommt; G4 zeigt, dass sie keine obere Schranke für das ungetrimmte Moment liefern, ohne schon die Existenz der kleinen Ausgangsarrays auszuschließen. Bei G6 müssten private Tripel **außerhalb** der Ausnahmemenge eine quantitative Schranke für die Zahl der dort weiterhin inzidenten schweren Zellen liefern. Ein lokales Argument über die übrigen Tripel einer einzelnen schweren Faser, welches diese gemeinsame Kontrolle liefert, fehlt.

**Abbruchentscheidung:** Ein Durchgang, B. Die bedingte Konstruktion G5 erfüllt im hypothetischen Ausgangsfall alle Eingaben einschließlich echter ganzzahliger Zeilenminimalität und Parität; ein echter kleiner Ausgangszeuge ist aber nicht verfügbar. Deshalb ist A nicht erfüllt. Stufe 1 liefert das Ersetzungslemma und die exakt abgegrenzte getrimmte Form, nicht G. Keine Stufe 2 zur Behauptung einer neuen Schranke, keine Extrapolation aus den endlichen Rechnungen. Tafel unverändert.

## 5. Endliche Kontrollen (Rechnung)

Kontrolle von G3/G4 und der Minimalisierung, zusätzlich zur im Auftrag nur nach erfolgreichem G verlangten Exponentenkontrolle. Dieselben Daten wie F5, `chrispbsmolen/ca-tools @ 35de174ce89b4c3ab5991b08f1dea1a899a9fa0d`:

| q | Datei in table/arrays/ | Blob-SHA |
|---:|---|---|
| 3 | CA_33_3_6_3.txt, erste fünf Spalten | 5f5e497af2c1a0f720f810cb923ef0c0aa4e7f1e |
| 5 | CA_165_3_7_5.txt | 8568f9101a5e90482a693f5ddff98520218cf95a |

Vollständige Zählung aller Dreierprojektionen, privater Tripel je Zeile, und Σm². Als r wird die erste Zeile mit sämtlichen Tripeln privat gewählt, Index 30 bzw. 160 (0-basiert), beide Nullwort. V={0,1,2,3}, L=4, b_i=1. Beide alten Arrays sind bereits zeilenminimal. Alle vier Ersatzwörter sind privat durch das jeweilige I⊂V, |I|=3. Die anschließende sequenzielle Minimalisierung entfernt in diesen beiden Beispielen keine Zeile. Abschlussprüfung der Überdeckung und Minimalität vollständig.

| q | Array | N | d | Σm² | μ exakt | private Tripel je Zeile min…max |
|---:|---|---:|---:|---:|---:|---|
| 3 | alt | 33 | 6 | 60 | 1 | 6…10 |
| 3 | ersetzt/minimiert | 36 | 9 | 90 | 1 | 1…10 |
| 5 | alt | 165 | 40 | 2400 | 12/7 | 19…35 |
| 5 | ersetzt/minimiert | 168 | 43 | 2535 | 2535/1505 | 1…35 |

Für q=5 haben die vier neuen Zeilen auf J={4,5,6} das gemeinsame Nulltripel, Multiplizität 4 (Überschuss 3); ursprüngliche Multiplizität 1. G4 liefert an diesem J den Beitrag 9. Für q=3 gibt es bei dieser endlichen Kontrolle außerhalb V nur eine Spalte; die Ersetzungsschritte 1–3 gelten trotzdem, aber der Moment-Untergrenzenteil G4 setzt k−v≥3 voraus und wird dort nicht getestet. In keinem kleinen Fall wird L≈d oder das asymptotische Regime behauptet. Die Kontrollen widerlegen oder bestätigen kein asymptotisches G. Kein neuer Tabellenrekord.

### Reproduktionscode (ausgeführt im GitHub-Lesewerkzeug, JavaScript)

Die GitHub-Eingaben wurden direkt am oben genannten Commit abgerufen. Der folgende Code entspricht dem ausgeführten Lauf; `tools.mcp__GitHub__fetch_file` ist der read-only Abruf. Bei lokaler Ausführung kann `z.result.content` durch den Inhalt der festgelegten Dateien ersetzt werden. Alle Zählungen sind ganzzahlig und weit unter 2^53. Der Code berechnet die angegebenen Werte und prüft die Privattripel der Ersatzzeilen sowie die Schlussüberdeckung und Minimalität.

```javascript
const repo="chrispbsmolen/ca-tools",ref="35de174ce89b4c3ab5991b08f1dea1a899a9fa0d";
function comb3(a){let out=[];for(let i=0;i<a.length;i++)for(let j=i+1;j<a.length;j++)for(let l=j+1;l<a.length;l++)out.push([a[i],a[j],a[l]]);return out}
for(let [q,f] of [[3,"CA_33_3_6_3.txt"],[5,"CA_165_3_7_5.txt"]]){
let z=await tools.mcp__GitHub__fetch_file({repository_full_name:repo,path:"table/arrays/"+f,ref});let k=q+2, cols=Array.from({length:k},(_,i)=>i), rows=z.result.content.trim().split(/\r?\n/).map(x=>x.trim().split(/\s+/).map(Number).slice(0,k)), Js=comb3(cols),ix=(r,J)=>r[J[0]]*q*q+r[J[1]]*q+r[J[2]],counts=A=>{let c=Js.map(()=>new Int32Array(q**3));for(let r of A)Js.forEach((J,i)=>c[i][ix(r,J)]++);return c};
function info(A){let c=counts(A);if(c.some(s=>s.some(n=>n<1)))throw Error("coverage");let d=A.length-q**3,ss=c.reduce((a,s)=>a+s.reduce((b,n)=>b+(n-1)**2,0),0),pv=A.map(r=>Js.filter((J,j)=>c[j][ix(r,J)]===1).length);return {N:A.length,d,T:Js.length,sumSquares:ss,mu_num:ss,mu_den:Js.length*d,privateMin:Math.min(...pv),privateMax:Math.max(...pv)}}
let c=counts(rows),ridx=rows.findIndex(r=>Js.every((J,j)=>c[j][ix(r,J)]===1)),r=rows[ridx];if(ridx<0)throw Error("no all private");let V=cols.slice(0,4),I=comb3(V),newrows=I.map(B=>r.map((a,i)=>V.includes(i)&&!B.includes(i)?(a+1)%q:a));let A=rows.filter((_,i)=>i!==ridx).concat(newrows),oldN=rows.length-1,cc=counts(A);
for(let j=0;j<I.length;j++){let i=Js.findIndex(J=>J.join()==I[j].join());if(cc[i][ix(newrows[j],I[j])]!==1)throw Error("private lost")}
let before=info(A),keep=A.map(()=>true),removed=[];
for(let i=0;i<A.length;i++){if(Js.every((J,j)=>cc[j][ix(A[i],J)]>1)){keep[i]=false;removed.push(i);Js.forEach((J,j)=>cc[j][ix(A[i],J)]--);}}
let B=A.filter((_,i)=>keep[i]);let after=info(B),common=Js.filter(J=>J.every(i=>!V.includes(i))).map(J=>({J,n:B.filter(s=>J.every(i=>s[i]===r[i])).length}));if(after.privateMin===0||removed.some(i=>i>=oldN))throw Error("bad trim");
text({q,sha:z.result.sha,original:info(rows),ridx,r,V,newrows,before,removed,after,common})
}
```

### Rohausgabe (unverändert, je Objekt eine Zeile)

```json
{"q":3,"sha":"5f5e497af2c1a0f720f810cb923ef0c0aa4e7f1e","original":{"N":33,"d":6,"T":10,"sumSquares":60,"mu_num":60,"mu_den":60,"privateMin":6,"privateMax":10},"ridx":30,"r":[0,0,0,0,0],"V":[0,1,2,3],"newrows":[[0,0,0,1,0],[0,0,1,0,0],[0,1,0,0,0],[1,0,0,0,0]],"before":{"N":36,"d":9,"T":10,"sumSquares":90,"mu_num":90,"mu_den":90,"privateMin":1,"privateMax":10},"removed":[],"after":{"N":36,"d":9,"T":10,"sumSquares":90,"mu_num":90,"mu_den":90,"privateMin":1,"privateMax":10},"common":[]}
{"q":5,"sha":"8568f9101a5e90482a693f5ddff98520218cf95a","original":{"N":165,"d":40,"T":35,"sumSquares":2400,"mu_num":2400,"mu_den":1400,"privateMin":19,"privateMax":35},"ridx":160,"r":[0,0,0,0,0,0,0],"V":[0,1,2,3],"newrows":[[0,0,0,1,0,0,0],[0,0,1,0,0,0,0],[0,1,0,0,0,0,0],[1,0,0,0,0,0,0]],"before":{"N":168,"d":43,"T":35,"sumSquares":2535,"mu_num":2535,"mu_den":1505,"privateMin":1,"privateMax":35},"removed":[],"after":{"N":168,"d":43,"T":35,"sumSquares":2535,"mu_num":2535,"mu_den":1505,"privateMin":1,"privateMax":35},"common":[{"J":[4,5,6],"n":4}]}
```

## 6. Prüfliste für Claude

1. G1: Wortgewichte ganzzahlig, echte Minimalität versus fraktional straff/irredundant. E1/F4 als reine Additionen ausgeschlossen; W_q/W'_q nicht als Abbruchgrund eingesetzt.
2. G3: Zeilenmittel R, Auswahl einer einzigen Zeile, Erwartung über v-elementige Spaltenmengen. Faktor 2 und Quantoren; keine Annahme unabhängiger privater Tripel.
3. G4: Ersetzungswörter überdecken jede ursprüngliche Zuordnung von r; für gutes I ist das alte private Tripel nun ausschließlich in w^I; diese g Wörter überstehen jede Minimierung. Moment aus genau den gemeinsamen Spaltentripeln, d'≥g−1. Insbesondere nicht annehmen, alle alten Zeilen blieben unentbehrlich.
4. G5: v=o(q), L∼d, g∼L, d'≤(2+o(1))d, Verhältnis mindestens 1/4−o(1). Regimeübertragung mit c₀/3, **bedingte** Anhäufung und kein unbedingter Gegenzeuge. Kein Schluss Δ=Ω(q²).
5. G6a: Trimmsumme auf der unveränderten CA-Realisierung, untere Parität bleibt für jede kleine U erhalten. Künstliche Masse der ursprünglich privaten gemeinsamen Zellen wird vollständig entfernt. G6 ausdrücklich D, keine behauptete obere Abschätzung oder neue Exponentenaussage.
6. Rechnung: beide Originalarrays minimal, vier Ersatzzeilen mit privaten Tripeln, keine zusätzliche Löschung; q=5 gemeinsame Zelle, q=3 außerhalb V zu wenige Spalten für den Momentteil. Rohwerte und Git-Blobs.

**Vorschlag für eine eventuelle spätere Entscheidung:** Nicht das ungetrimmte (G) als einfache Konsequenz der Zeilenminimalität verfolgen. G5 als bedingte Ersetzungsbarriere lesen, nicht als Widerlegung der angestrebten CAN-Untergrenze. Ein neuer Ansatz müsste ein getrimmtes Moment wie G6 oder eine stärkere lokale Optimalitätsbedingung (nicht bloße Zeilenminimalität) wirklich herleiten. In diesem Auftrag keine weitere Untersuchung. Status C bis unabhängiger Gegenlese.
