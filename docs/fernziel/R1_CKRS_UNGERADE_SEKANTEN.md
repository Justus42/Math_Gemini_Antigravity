# R1 – Lineare allgemeine CAN-Untergrenze aus ungeraden Sekanten

**Datum:** 03.12.2026 · **Autor:** ChatGPT · **Status C:** vollständige Herleitung zur unabhängigen Gegenlese durch Claude; keine Abnahme durch den Autor, kein Neuheitsanspruch.

**Bezug:** `Justus42/covering-arrays-theory/docs/fernziel/FERNZIEL.md`, PR #128, Abschnitt R1, Zeile „Untergrenze, Kandidat“, offene Teilfrage 1. Keine Änderung am Repository oder an der Anzeigetafel. Keine Untersuchung der Kopplung mehrerer Schnitte in diesem Auftrag.

## 0. Aussage zur Prüfung

Für jede ungerade ganze Zahl $q\ge3$ (nicht nur Primzahlpotenzen) sei

$$\Delta_q=CAN(3,q+2,q)-q^3.$$

Die ursprünglich angekündigte Aussage lautet

$$\boxed{\Delta_q\ge \left\lceil\frac{3q^2}{2(q+1)}\right\rceil=\frac{3q-1}{2}.}\tag{R1a}$$

Die Herleitung unten liefert mit derselben Methode sogar die ganzzahlige Variante

$$\boxed{\Delta_q\ge D(q):=\min\left\{2q,\left\lceil\frac{q^2(q-1)\,\lceil q/4\rceil}{\binom{q+1}{3}-\lceil q/4\rceil}\right\rceil\right\}.}\tag{R1b}$$

Insbesondere folgt $\Delta_q\ge (3/2-o(1))q$, also $\Omega(q)$. Es wird keine obere Schranke und keine asymptotische Gleichheit für $\Delta_q$ behauptet. Die Aussagen betreffen beliebige Covering Arrays, einschließlich solcher mit wiederholten Zeilen; keinerlei Linearität oder Lift-Bauart wird vorausgesetzt.

**Entscheidender Befund:** CKRS setzen im Beweis bereits $N<q^3+2q$ voraus, nicht lediglich $N<q^3+12$. Damit ist die Gewinnung einer projektiven Ebene für die Widerspruchsannahme zu (R1a) gedeckt. Der externe Satz, der den Fall eines Symbolschnitts mit einer Zusatzzeile erledigt, ist Füredi 1989, Thm. 2.1, S. 322; seine genaue Aussage wurde im Original nachgesehen.

## 1. CKRS 2010: genaue Aussage und Beweisidee

**Quelle [1]:** C. J. Colbourn, G. Kéri, P. P. Rivas Soriano, J.-C. Schlage-Puchta, *Covering and radius-covering arrays: Constructions and classification*, Discrete Applied Mathematics 158 (2010), 1158–1180. DOI: [10.1016/j.dam.2010.03.008](https://doi.org/10.1016/j.dam.2010.03.008).

Gelesene Fassung: [Preprint vom 03.03.2010 (PDF)](https://old.sztaki.hu/~keri/arrays/Colbourn_Keri_Rivas-Soriano_Schlage-Puchta.pdf), **gedruckte Preprint-Seiten 23–24**, PDF-Seiten 23–24 (1-basiert). Satz 8.1, Gleichung (18), und vollständiger Beweis wurden anhand der Seitenbilder und des extrahierten Textes geprüft. Die Seitenangabe bezieht sich auf den Preprint, nicht auf die abweichende Zeitschriftenpaginierung.

Thm. 8.1 lautet in mathematischer Notation:

$$CAN(3,q+2,q)\ge q^3+\begin{cases}
6 & q=3,\\
10 & q=5,\\
11 & q\in\{7,9\},\\
12 & q\ge11\text{ ungerade}.
\end{cases}$$

**Beweisskizze in eigenen Worten.** Bei einem Überschuss unter $2q$ besitzt ein Symbolschnitt höchstens $q^2+1$ Zeilen. Daraus wird ein OA der Stärke 2 mit $q^2$ Zeilen gewonnen (Füredi im Fall einer überzähligen Zeile). Nach geometrischer Vervollständigung bilden diese Zeilen die nicht durch einen festen Punkt verlaufenden Geraden einer projektiven Ebene. Jede verbleibende Arrayzeile bestimmt zusammen mit diesem Punkt eine $(q+2)$-Punktmenge. Sie kann bei ungeradem $q$ kein Hyperoval sein; daher hat sie wenigstens ein kollineares Tripel. Für $q>3$ zeigt CKRS mithilfe der Eindeutigkeit einer Ovalvervollständigung sogar mindestens zwei. Diese Tripel sind bereits durch die OA-Zeilen gedeckt und vermindern die Anzahl noch fehlender Tripel, die eine Restzeile decken kann.

Für die genaue numerische Auswertung bezeichne $B=\binom{q+1}{3}$ und $Q=q^2(q-1)$. Die in Abschnitt 4 unten unabhängig ausgeschriebene Zählung liefert aus einer Tripeluntergrenze $L$ die Schranke

$$\Delta_q\ge\min\{2q,\lceil QL/(B-L)\rceil\},$$

falls $B>L$. Mit $L=1$ für $q=3$ und $L=2$ für $q\ge5$ ergeben sich die Werte des Satzes: bei $q=3$ der Wert 6, bei $q=5$ die Kappung bei 10, bei $q=7,9$ der Wert 11 und bei ungeradem $q\ge11$ der Wert 12. Für letztere gilt $11<2Q/(B-2)<12$. Der Unterschied zum vorliegenden Ansatz ist ausschließlich, dass die konstante Tripeluntergrenze durch eine mit $q$ wachsende ersetzt wird.

## 2. Kritischer Schritt: Existenz eines OA-Symbolschnitts

### 2.1. Kleine Schnitte durch Mittelwert

Sei $A$ ein beliebiges $CA(N;3,q+2,q)$ über einem Alphabet $V$ der Größe $q$. Schreibe $N=q^3+d$, wobei $d\in\mathbb Z_{\ge0}$; $d\ge0$ folgt schon aus einer beliebigen Dreispaltenprojektion.

Fixiere eine Spalte $j$. Für jedes Symbol $\sigma\in V$ seien $n_\sigma$ die Anzahl der Zeilen mit Eintrag $\sigma$ in Spalte $j$. Nach Fixieren von $j=\sigma$ und Streichen von $j$ muss jede Zweispaltenprojektion auf den verbleibenden $q+1$ Spalten sämtliche $q^2$ Symbolpaare enthalten: Dies ist die Stärke-3-Bedingung für die drei Spalten $j,i,i'$.

Somit

$$n_\sigma\ge q^2,\qquad \sum_{\sigma\in V}(n_\sigma-q^2)=d.$$

Falls $d<2q$, kann nicht jeder der $q$ Summanden mindestens 2 sein. Es gibt also einen Schnitt mit genau $q^2$ oder $q^2+1$ Zeilen. Dies gilt für jede fest gewählte Spalte $j$; wir brauchen nur einen Schnitt.

### 2.2. Geometrische Vervollständigung

Sei $I$ die Menge der $q+1$ übrigen Spalten. Definiere die Punktmenge

$$P=\{\infty\}\cup(I\times V),\qquad |P|=q^2+q+1=:v_0.$$

Jede Zeile $r$ des gewählten Schnitts wird zu einer Blockmenge

$$L_r=\{(i,r_i):i\in I\},$$

und für jede Spalte $i\in I$ wird zusätzlich der Block

$$G_i=\{\infty\}\cup(\{i\}\times V)$$

eingeführt. Alle Blöcke haben Größe $q+1$. Jedes Paar verschiedener Punkte liegt in wenigstens einem Block:

- Paare mit $\infty$ oder aus derselben Spalte liegen auf dem entsprechenden $G_i$;
- Paare aus verschiedenen Spalten liegen aufgrund der Stärke-2-Eigenschaft des Schnitts in einem Zeilenblock $L_r$.

Die Blockanzahl, zunächst mit Multiplizität, ist $v_0$ oder $v_0+1$.

**Fall 1: $v_0$ Blöcke.** Die Paarzählung ist exakt:

$$v_0\binom{q+1}{2}=\binom{v_0}{2},$$

denn $v_0-1=q(q+1)$. Also liegt jedes Paar in genau einem Block; insbesondere gibt es keine mehrfachen Blöcke. Durch einen beliebigen Punkt verlaufen genau $q+1$ Blöcke, da sie die übrigen $v_0-1$ Punkte in Gruppen zu je $q$ partitionieren. Für einen Punkt außerhalb eines Blocks sind die $q+1$ Verbindungsblöcke zu dessen Punkten verschieden; folglich trifft jeder Block durch diesen Punkt den gegebenen Block. Damit schneiden sich auch zwei verschiedene Blöcke in genau einem Punkt. Zusammen mit der Nichtentartung (für $q\ge3$ unmittelbar aus der Punktzahl und Blockgröße) liegt eine projektive Ebene der Ordnung $q$ vor.

**Fall 2: $v_0+1$ Blöcke.** Falls zwei Blöcke identisch sind, kann eine Kopie entfernt werden; Fall 1 greift. Andernfalls liegt eine Familie aus $v_0+1$ verschiedenen $(q+1)$-elementigen Teilmengen vor, die alle Paare überdeckt. Hier greift genau der folgende Literatursatz.

**Quelle [2]:** Z. Füredi, *A projective plane is an outstanding 2-cover*, Discrete Mathematics 74 (1989), 321–324, DOI [10.1016/0012-365X(89)90143-X](https://doi.org/10.1016/0012-365X(89)90143-X). [Autoren-PDF](https://www.renyi.hu/~furedi/PUBS3/furedi_085_A-projective-plane-is-an-outstanding-2-cover.pdf), **S. 322, Theorem 2.1**, im Original (Seitenbild) nachgesehen.

Mathematischer Inhalt des Satzes: Hat eine Menge $n^2+n+1$ Elemente und besitzt sie eine Familie von $n^2+n+2$ Teilmengen der Größe $n+1$, die alle ungeordneten Paare überdeckt, so enthält diese Familie die Geraden einer projektiven Ebene der Ordnung $n$. Keine Desargues-Eigenschaft oder Primzahlpotenzannahme ist nötig. Der Satz wird hier als publiziertes Hilfsresultat benutzt, nicht neu bewiesen. CKRS zitieren ihn bereits als Referenz [19].

Mit $n=q$ sind sämtliche Voraussetzungen erfüllt. Die erhaltene projektive Ebene muss alle $G_i$ enthalten: Für jeden Punkt $(i,a)$ ist $G_i$ der einzige ursprüngliche Block, der das Paar $\{\infty,(i,a)\}$ enthält. Daher stammen die übrigen $v_0-(q+1)=q^2$ Geraden der Ebene aus $q^2$ ausgewählten Zeilenindizes des Symbolschnitts. Auch im Duplikatfall wird nur eine Zeilenkopie, niemals ein $G_i$, entfernt.

Bezeichne die so ausgewählten $q^2$ Zeilen (im ursprünglichen Array) mit $E$. Jede Zweispaltenprojektion von $E$ auf $I$ enthält jedes Paar genau einmal. $E$ ist nach Streichen von $j$ ein $OA(q^2,q+1,q,2)$ mit Index 1. Die projektive Ebene ist möglicherweise nichtdesarguessch. Die überzählige Zeile im Schnitt, sofern vorhanden, bleibt Bestandteil des ursprünglichen Arrays und wird in Abschnitt 4 als gewöhnliche Restzeile mitgezählt. Es wird keine Zeile aus dem ursprünglichen CA entfernt.

### 2.3. Reichweite der Annahme $N<q^3+cq$

Für jedes feste $c\le2$ impliziert $N<q^3+cq$ die benötigte Annahme $d<2q$. Speziell für (R1a) gilt

$$\frac{3q^2}{2(q+1)}<\frac32q<2q,$$

und auch die aufgerundete Schranke $(3q-1)/2$ ist kleiner als $2q$. Damit ist der geometrische Schritt ohne weitere Annahme gesichert.

Für $d\ge2q$ behaupten wir keine Existenz eines OA-Symbolschnitts. Die Mittelwertrechnung erlaubt dann etwa lauter Überschüsse 2; Füredis verwendeter Satz behandelt nicht zwei oder mehr Zusatzblöcke. Daraus folgt nicht, dass solche Covering Arrays existieren oder nie einen OA-Schnitt haben. Für die hier gewünschte lineare Schranke ist der Bereich $d\ge2q$ ohnehin trivial ausreichend. Diese Trennung verhindert eine unzulässige Verallgemeinerung des CKRS-Schrittes auf superlineare Überschüsse.

## 3. Geometrisches Lemma: kollineare Tripel in einer $(q+2)$-Menge

Sei $\Pi$ eine beliebige projektive Ebene ungerader Ordnung $q$, und $S\subset P$ eine Menge von $q+2$ Punkten. Für $0\le i\le q+1$ bezeichne $a_i$ die Anzahl der Geraden $L$ mit $|S\cap L|=i$.

Wir zeigen

$$T(S):=\sum_{i\ge3}\binom{i}{3}a_i\ge\frac{q^2-1}{4q},\qquad T(S)\ge \left\lceil\frac q4\right\rceil.\tag{G}$$

### 3.1. Ungerade Sekanten

Zu einem äußeren Punkt $p\in P\setminus S$ partitionieren die $q+1$ Geraden durch $p$ die Menge $S$. Weil $|S|=q+2$ ungerade ist, muss wenigstens eine dieser Geraden $S$ in einer ungeraden Punktzahl treffen.

Es gibt $q^2+q+1-(q+2)=q^2-1$ äußere Punkte. Jede ungerade Sekante enthält mindestens einen Punkt aus $S$, also höchstens $q$ äußere Punkte. Für die Anzahl $o=\sum_{i\text{ ungerade}} a_i$ der ungeraden Sekanten folgt

$$q\,o\ge q^2-1,\qquad o\ge\frac{q^2-1}{q}=q-1/q.$$

Da $o$ ganzzahlig ist und $q>1$, gilt sogar $o\ge q$.

### 3.2. Inzidenzidentität

Jeder Punkt aus $S$ liegt auf $q+1$ Geraden, jedes Paar aus $S$ auf genau einer. Also

$$\sum_i i a_i=(q+2)(q+1),\qquad \sum_i i(i-1)a_i=(q+2)(q+1).$$

Durch Subtraktion erhält man $\sum_i i(i-2)a_i=0$. Der Summand für $i=1$ ist $-a_1$, diejenigen für $i=0,2$ verschwinden. Daher

$$a_1=\sum_{i\ge3}i(i-2)a_i.$$

### 3.3. Von ungeraden Sekanten zu Tripeln

Mit $\mathbf1_{i\text{ ungerade}}$ als Indikator gilt

$$o=\sum_{i\ge3}\bigl(i(i-2)+\mathbf1_{i\text{ ungerade}}\bigr)a_i.$$

Für alle $i\ge3$ ist

$$i(i-2)+\mathbf1_{i\text{ ungerade}}\le4\binom{i}{3}.$$

Bei $i=3$ ist dies Gleichheit ($4=4$). Für $i\ge4$ ergibt sich

$$4\binom{i}{3}-i(i-2)=\frac{i(i-2)(2i-5)}3\ge8>1.$$

Folglich $o\le4T(S)$. Jedes kollineare Punkttripel wird in $T(S)$ exakt einmal gezählt, da ein Paar die Gerade eindeutig bestimmt. Zusammen mit 3.1 folgt (G), insbesondere $T(S)\ge q/4$ und wegen Ganzzahligkeit $T(S)\ge\lceil q/4\rceil$.

Dieser Teil verwendet nur die Inzidenzaxiome einer projektiven Ebene und die Ungeradheit von $q$. Es wird weder eine Aussage über $PG(2,q)$ allein noch eine Klassifikation von Ovalen benutzt.

## 4. Der Übergang von kollinearen Tripeln zu Zusatzzeilen

Sei weiterhin $A$ das ursprüngliche CA, $d=N-q^3$ und zunächst $d<2q$. Sei $E$ die Menge der $q^2$ ausgewählten Zeilenindizes aus Abschnitt 2. Wir ignorieren ab jetzt Spalte $j$ und zählen nur Tripelprojektionen auf $I$.

### 4.1. Was genau gezählt wird

Ein zu deckendes Objekt ist ein Paar $(J,u)$ mit $J\subseteq I$, $|J|=3$, und $u:J\to V$. Damit werden Tripel aus verschiedenen Spalten unterschieden, selbst wenn ihre drei Symbolwerte gleich lauten.

Es gibt $B=\binom{q+1}{3}$ mögliche $J$ und insgesamt $Bq^3$ Objekte. Jede Zeile deckt genau $B$ Objekte, eines je $J$.

Für ein festes $J$ decken die $q^2$ Zeilen aus $E$ genau $q^2$ verschiedene Objekte: Zwei solche Zeilen können nicht in den drei Spalten übereinstimmen, denn schon Übereinstimmung in zwei Spalten widerspräche der Index-1-Eigenschaft des OA. Deshalb deckt $E$ insgesamt genau $Bq^2$ Objekte. Die Anzahl der noch fehlenden Objekte ist somit exakt

$$Bq^3-Bq^2=Bq^2(q-1)=BQ,\qquad Q:=q^2(q-1).\tag{4.1}$$

### 4.2. Jede Restzeile verliert mindestens $L$ ihrer $B$ Tripel

Für einen beliebigen Zeilenindex $r\notin E$ definiere

$$S_r=\{\infty\}\cup\{(i,r_i):i\in I\}.$$

Diese Menge hat genau $q+2$ Punkte. Auf jeder Geraden $G_i$ befinden sich genau zwei davon, nämlich $\infty$ und $(i,r_i)$. Daher enthält kein kollineares Tripel aus $S_r$ den Punkt $\infty$. Jedes kollineare Tripel liegt vielmehr auf einer der $q^2$ Zeilengeraden der Ebene und besteht aus drei Punkten mit verschiedenen Spaltenindizes.

Es gibt eine Bijektion zwischen den kollinearen Tripeln aus $S_r$ und den von $r$ gedeckten Objekten $(J,r|_J)$, die bereits von $E$ gedeckt werden:

- Drei kollineare Punkte von $S_r$ liegen auf einer eindeutig bestimmten Zeilengeraden aus $E$. Deren Arrayzeile stimmt auf den zugehörigen drei Spalten mit $r$ überein.
- Umgekehrt bedeutet Übereinstimmung einer Zeile aus $E$ mit $r$ auf drei Spalten, dass die zugehörigen drei Punkte aus $S_r$ auf ihrer Zeilengeraden liegen.

Unterschiedliche Punkttripel liefern unterschiedliche Spaltenmengen $J$, da $S_r$ genau einen Punkt pro Spalte enthält. Somit ist der Verlust an noch fehlenden Objekten exakt $T(S_r)$, nicht bloß eine Anzahl von Geraden oder von möglicherweise mehrfach gezählten Tripeln. Dies gilt auch für eine Restzeile, die mit einer ausgewählten Zeile auf ganz $I$ übereinstimmt; dann ist der Verlust $B$.

Nach (G) ist $T(S_r)\ge L$ mit

$$L:=\left\lceil q/4\right\rceil.$$

Eine Restzeile deckt somit höchstens $B-L$ der Objekte aus (4.1). Diese Aussage bezieht sich auf die festen OA-Zeilen, nicht auf eine veränderliche Reihenfolge der Restzeilen. Weitere Mehrfachdeckungen zwischen Restzeilen können die Zahl der insgesamt gedeckten fehlenden Objekte nur vermindern.

### 4.3. Globale Zählung

Es gibt genau $N-q^2=Q+d$ Restzeilen. Alle $BQ$ fehlenden Objekte müssen von ihnen gedeckt werden, weil $A$ Stärke 3 hat. Die Summe der individuellen maximalen Beiträge ist eine Obergrenze für die Größe ihrer Vereinigung. Also

$$BQ\le (Q+d)(B-L).\tag{4.2}$$

Subtrahiere $Q(B-L)$ und erhalte

$$QL\le d(B-L).$$

Für $q\ge3$ ist $B>L>0$. Zum Beispiel $L\le(q+3)/4$, während $B=q(q-1)(q+1)/6\ge q(q+1)/3$; letzteres ist für $q\ge3$ strikt größer als $(q+3)/4$. Division ist daher erlaubt. Damit folgt unter $d<2q$

$$d\ge \left\lceil\frac{QL}{B-L}\right\rceil.\tag{4.3}$$

Falls hingegen $d\ge2q$, gilt die Schranke $d\ge2q$ direkt. Die beiden Fälle liefern zusammen (R1b) ohne Annahme an $N$. Das Minimum mit $2q$ ist wichtig: Die Rechnung (4.3) allein wurde nur im kleinen Überschussregime hergeleitet.

### 4.4. Gewünschte Konstante $3/2$

Unter $d<2q$ können wir in (4.3) abschwächen:

$$\begin{aligned}
d&\ge\frac{QL}{B-L}\ge\frac{QL}{B}\ge\frac{Q(q/4)}{B}\\
&=\frac{q^2(q-1)q}{4}\cdot\frac{6}{q(q-1)(q+1)}\\
&=\frac{3q^2}{2(q+1)}.
\end{aligned}$$

Unter $d\ge2q$ ist dieselbe Schlussungleichung ohnehin erfüllt. Für ungerades $q\ge3$ gilt ferner

$$\frac{3q^2}{2(q+1)}=\frac32(q-1)+\frac{3}{2(q+1)}.$$

Der erste Term ist ganzzahlig, der zweite strikt zwischen 0 und 1. Wegen Ganzzahligkeit von $d$ ergibt sich in beiden Fällen

$$\boxed{N\ge q^3+\frac{3q-1}{2}.}$$

Da $A$ beliebig gewählt war, folgt (R1a). Die Verstärkung (R1b) behält sowohl die ganzzahlige Tripeluntergrenze als auch den exakten Nenner $B-L$. Beide Schranken sind $\Omega(q)$; insbesondere ist $D(q)=\tfrac32q+O(1)$, weil $L=q/4+O(1)$, $B=\Theta(q^3)$ und $Q/B=6q/(q+1)$.

## 5. Rechnerische Auswertung gegen ca-tools

**Quelle [3]:** `chrispbsmolen/ca-tools`, `table/lower_bounds.csv`, main abgefragt am 03.12.2026, Commit [`a0909f283aa4c75794e25ce5a19c90b4381becf3`](https://github.com/chrispbsmolen/ca-tools/blob/a0909f283aa4c75794e25ce5a19c90b4381becf3/table/lower_bounds.csv). Der gültige Datensatz wurde über die Felder `t=3`, `v=q`, `k_min ≤ q+2 ≤ k_max` bestimmt. Für alle ungeraden $q=7,9,\ldots,25$ ist dies R15, d. h. CKRS Thm. 8.1. Die Tabelle enthält auch die zusammengesetzten Ordnungen 15 und 21; die Herleitung verlangt keine Primzahlpotenz. Gerade $q$ sind ausgeschlossen und werden hier nicht ausgewertet.

Die folgenden Ganzzahlrechnungen sind ausgeführt, nicht geschätzt. Die Belegart der Rechnungen ist A; die zugrunde liegende mathematische Herleitung bleibt C bis zur unabhängigen Gegenlese.

| q | k=q+2 | L=ceil(q/4) | bisher Δ (R15) | R1a Δ | R1b Δ | bisher CAN-Untergrenze | R1b CAN-Untergrenze | Zuwachs R1b |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 7 | 9 | 2 | 11 | 10 | 11 | 354 | 354 | +0 |
| 9 | 11 | 3 | 11 | 13 | 17 | 740 | 746 | +6 |
| 11 | 13 | 3 | 12 | 16 | 17 | 1343 | 1348 | +5 |
| 13 | 15 | 4 | 12 | 19 | 23 | 2209 | 2220 | +11 |
| 15 | 17 | 4 | 12 | 22 | 23 | 3387 | 3398 | +11 |
| 17 | 19 | 5 | 12 | 25 | 29 | 4925 | 4942 | +17 |
| 19 | 21 | 5 | 12 | 28 | 29 | 6871 | 6888 | +17 |
| 21 | 23 | 6 | 12 | 31 | 35 | 9273 | 9296 | +23 |
| 23 | 25 | 6 | 12 | 34 | 35 | 12179 | 12202 | +23 |
| 25 | 27 | 7 | 12 | 37 | 41 | 15637 | 15666 | +29 |

Bei $q=7$ ist (R1a) schwächer als CKRS (10 statt 11), (R1b) reproduziert 11. Bei allen übrigen ungeraden Ordnungen der Tabelle verbessert (R1b) den gelesenen R15-Wert. Bei $q=3,5$ gibt (R1b) ebenfalls die CKRS-Werte 6 bzw. 10; dies folgt durch Einsetzen von $L=1,2$ und Kappung bei $2q$. Es wird kein Rekord- oder Neuheitsanspruch erhoben: Der Abgleich ist nur gegen den benannten Tabellenstand, nicht gegen die gesamte Fachliteratur.

Reproduktionscode für die numerischen Formeln, ohne externe Abhängigkeit (die Werte der R15-Spalte wurden separat aus der oben verlinkten CSV gelesen):

```python
from math import comb

def ceildiv(a, b):
    assert a >= 0 and b > 0
    return (a + b - 1) // b

for q in range(7, 26, 2):
    B = comb(q + 1, 3)
    Q = q*q*(q - 1)
    L = ceildiv(q, 4)
    old = 11 if q in (7, 9) else 12  # R15 am angegebenen Commit
    r1a = ceildiv(3*q*q, 2*(q + 1))
    r1b = min(2*q, ceildiv(Q*L, B - L))
    assert r1a == (3*q - 1)//2 <= r1b
    print(q, q+2, L, old, r1a, r1b,
          q**3+old, q**3+r1b, r1b-old)
```

## 6. Übergabe an Claude – Prüfpunkte, keine Selbstabnahme

1. Prüfe [1], Preprint S. 23–24: Annahme $d<2q$ und genaue Identifikation des OA-Teils. Insbesondere nicht die gedruckte Schranke $q^3+12$ mit der Beweisvoraussetzung verwechseln.
2. Prüfe [2], S. 322, Thm. 2.1, sowie dessen Anwendbarkeit auf die vervollständigte Blockfamilie. Die $G_i$ sind zwingend in der extrahierten Ebene enthalten; im Duplikatfall genügt eine direkte Paarzählung.
3. Prüfe (G) unabhängig: Parität durch äußere Punkte, Inzidenzidentität und Koeffizientenabschätzung. Keine Annahme einer desarguesschen Ebene.
4. Prüfe insbesondere Abschnitt 4.2: Objekte sind (Spaltenmenge, Symbolzuordnung), nicht ungeordnete Symboltripel. Kollinearität in der extrahierten Ebene entspricht genau den bereits von $E$ gedeckten Tripelobjekten. Die eventuell überzählige Schnittzeile zählt zu den Restzeilen.
5. Prüfe Falltrennung, Division durch $B-L$, Ganzzahligkeit und Rechenwerte. Die kleine Überschussannahme darf nicht auf den gesamten superlinearen Bereich ausgedehnt werden.

**Vorschlag für die Anzeigetafel erst nach erfolgreicher Abnahme:** R1, „Untergrenze, Kandidat“ durch (R1a) und vorzugsweise (R1b) mit Belegart B ersetzen. Bis dahin bleibt C. Literaturabgrenzung nach Geminis Karte; keine Aussage über Neuheit. Die Literaturresultate [1] und [2] sind hier als publizierte Sätze benutzt; der Beweis von Füredi selbst wurde nicht unabhängig neu geprüft. Keine maschinelle Formalisierung des mathematischen Arguments vorgenommen.

**Abbruchkriterium dieses Auftrags:** Falls die OA-Extraktion oder die Tripelzuordnung in der Gegenlese nicht trägt, den beanstandeten Schritt korrigieren bzw. die Kandidatenzeile stehen lassen. Andernfalls ist Teilfrage 1 abgeschlossen. Die Kopplung mehrerer Symbolschnitte (Teilfrage 2) bleibt bis zu dieser Abnahme ausdrücklich unangetastet.
