# Aussage LIN-3D für Quadrate von Primzahlpotenzen

Codex, 02.12.2026 · Aufbauend auf [LIN-2D](LIN2D_BEWEIS_codex.md) und [M₃, Aussage G, §2](M3_UNTERGRENZE_codex.md#2-eine-familie-von-gegenbeispielen).

**Bewiesen (algebraisches Argument).** Sei $q=s^2$, $K=\mathbb F_s\subset F=\mathbb F_q$. Für $M_3$ mit $k=q+3$, $v=q$, $T=4$, Modus `full-bg3`, ist das Minimum unter Listen $R=\bigcup_{\lambda\in\Lambda}\lambda U$ mit $K$-Unterraum $U\le F^6$ und $\varnothing\ne\Lambda\subseteq F^\times$

$$
(s+1)q^3-sq^2 .
$$

Es wird mit voller Skalierung eines $K$-Unterraums vom Rang sechs erreicht. Ohne Skalierung beträgt das Minimum $q^4$. Bei $q=4$ und $q=9$ sind die skalierten Minima $160$ und $2673$, gegenüber den gemergten $105$ und $1319$. Die Minima gelten innerhalb der beschriebenen linearen Klasse von Vertreterlisten.

## 1. Projektionskerne und die Rang-5-Schranke

Schreibe $(x,y,z)=(c_0,c_1,c_2)$ und $(\ell_1,\ell_2,\ell_3)=(a,b,c)$. Typ 0 und 3 sind die Projektionen auf die Koeffizienten bzw. Labels. Typ 1 fordert alle $(x-vz,y-wz,\ell_i)$, Typ 2 alle $(x+\alpha y+\beta z,\ell_i,\ell_j)$ für $i\ne j$. In `full-bg3` laufen $v,w,\alpha,\beta$ unabhängig durch $F$. Alle diese Projektionen müssen $R$ auf $F^3$ abbilden. [M₃-Bedingungen, §1.2](../phase9/M3_DETERMINISTIC_CONSTRUCTION_PROOF.md)

Hat ein Projektionsbild $P(U)$ Rang höchstens vier über $K$, so trifft es höchstens $1+s+s^2+s^3$ der $F$-Geraden durch null in $F^3$ außerhalb von null. Jede getroffene $F$-Gerade enthält nämlich eine $K$-Gerade aus $P(U)$. Insgesamt gibt es $1+s^2+s^4>1+s+s^2+s^3$ solcher $F$-Geraden. Skalierung bleibt auf diesen Geraden. Darum muss jedes $P(U)$ Rang mindestens fünf haben. Bei Rang fünf von $U$ wäre jedes $P|_U$ injektiv.

Sei nun $r=\dim_K U\ge5$, und nehme an, dass alle Projektionen auf $U$ injektiv sind. Setze $H=U\cap\{z=0\}$ und $D=U\cap\{y=z=0\}$. Die Injektivität von Typ 0 gibt $\dim_K D\le2$ und $\dim_K H\le r-1$, denn der ganze Raum $U$ könnte bei $r\ge5$ nicht injektiv nach $F^2$ projizieren.

- Für jedes $i$ liegt $L_i=U\cap\{\ell_i=0\}$ in $H$. Bei $z\ne0$ läge der Vektor im Kern der Typ-1-Projektion mit $(v,w)=(x/z,y/z)$. Ferner ist $\dim_K L_i\ge r-2$.
- Für jedes $i\ne j$ liegt $L_i\cap L_j$ in $D$. Bei $(y,z)\ne(0,0)$ ließen sich $\alpha,\beta$ mit $x+\alpha y+\beta z=0$ wählen, was einen Typ-2-Kernvektor ergäbe.

Jeder dieser Paarschnitte hat in $H$ Dimension mindestens $2(r-2)-(r-1)=r-3$. Für $r\ge6$ widerspricht das $\dim_K D\le2$. Bei $r=5$ müssen alle Paarschnitte gleich $D$ sein, mit Dimension zwei. Dann liegt $D$ im Kern der Typ-3-Projektion. Somit erzwingen Typ 0–2 bei Rang fünf einen Typ-3-Kern, sofern Typ 0–2 selbst injektiv sind.

## 2. Untergrenze ohne Skalierung

Verwende auf $F^6$ die nichtausgeartete $K$-Paarung $\operatorname{Tr}_{F/K}(u\cdot v)$. Wenn $U$ selbst alle Projektionen surjektiv erfüllt, trifft sein Orthogonalraum $V=U^\perp$ keinen der $F$-Zeilenräume der Projektionen außerhalb von null. Denn ein solcher Vektor wäre $P^\top t$ für ein $t\ne0$ und würde das volle Bild $P(U)=F^3$ unter der Spurpaarung annihilieren.

Schreibe die Koordinaten in $V$ als $(A,B,C,d_1,d_2,d_3)$. Typ 0 und 3 erzwingen, dass sowohl die Labelprojektion als auch die Koeffizientenprojektion auf $V$ injektiv sind. Bei $d_i=0$ muss $A=0$ gelten. Sonst läge der Vektor wegen $(\alpha,\beta)=(B/A,C/A)$ im Typ-2-Zeilenraum für die beiden anderen Labels. Bei $d_i=d_j=0$ muss zusätzlich $B=0$ gelten. Bei $B\ne0$ läge er wegen $w=-C/B$ im Typ-1-Zeilenraum für das verbleibende Label.

Damit greift das Dimensionsargument aus §1 auf $V$ mit $H=V\cap\{A=0\}$, $D=V\cap\{A=B=0\}$ und $L_i=V\cap\{d_i=0\}$. Die beiden injektiven Projektionen auf $V$ liefern die benötigten Dimensionsschranken für $H,D$ und den verschwindenden Dreierschnitt. Folglich ist $\dim_K V\le4$, also $\dim_K U\ge8$. Das ergibt $|U|\ge s^8=q^4$.

## 3. Untergrenze mit Skalierung

Für $\omega\in F\setminus K$ ist $W=U\cap\omega U$ der größte $F$-Unterraum in $U$. Ist $0\ne u\in U\cap\omega U$, so liegen $u,\omega^{-1}u$ in $U$ und spannen $Fu$ über $K$ auf. Umgekehrt liegt jede volle $F$-Gerade in $U$ auch in $\omega U$. Für $h=\dim_F W$ liefert das Zählen der vollen $F$-Geraden und der Geraden, die $U$ in Rang eins treffen, die exakte Größe der vollen Skalierung

$$
|F^\times U|=q^h+(q-1)\frac{s^r-q^h}{s-1}=(s+1)s^r-sq^h .
$$

- **$r=6$.** Nach §1 hat mindestens ein Projektionsbild Rang genau fünf. Mit höchstens $s$ Skalarklassen modulo $K^\times$ hätte sein skaliertes Bild höchstens $1+s(s^5-1)<s^6$ Elemente, da alle Bilder null gemeinsam haben. Daher werden alle $s+1$ Skalarklassen gebraucht. Es gilt $h\le2$, weil bei $h=3$ der Raum $U$ $F$-linear wäre und jedes Projektionsbild geraden $K$-Rang hätte. Die Größenformel ergibt mindestens $(s+1)q^3-sq^2$.
- **$r=7$.** Nach §2 sind mindestens zwei Skalarklassen nötig. Verschiedene skalierte Kopien von $U$ schneiden sich in $W$, denn für jedes $\mu\in F^\times\setminus K^\times$ gilt das gleiche Argument für $U\cap\mu U$ wie für $U\cap\omega U$. Mit $h\le3$ ergibt das mindestens $2s^7-q^3=(s+1)q^3-sq^2+s^5(s-1)^2$.
- **$r\ge8$.** Eine Kopie allein hat mindestens $q^4$ Elemente, was die behauptete Schranke übertrifft, da $q^4-((s+1)q^3-sq^2)=s^5(s-1)^2(s+1)>0$.

## 4. Konstruktion am Minimum

Wähle $\theta\in F\setminus\{0,1\}$ und setze $c=z-a-b$. Definiere

$$
\begin{aligned}
S &= \{(a+d,\ b+\theta c,\ z,\ a,\ b,\ c): a,b,d,z\in F,\ c=z-a-b\},\\
U &= \{(a+d,\ b+\theta c,\ z,\ a,\ b,\ c): a,b\in F,\ d,z\in K,\ c=z-a-b\},\\
W &= \{u\in U : d=z=0\}.
\end{aligned}
$$

Aus den sechs Koordinaten lassen sich die vier Parameter $a,b,d,z$ zurückgewinnen. Daher hat $S$ Dimension vier über $F$, $U$ Rang sechs über $K$ und $W$ Dimension zwei über $F$. Es gilt $S=\operatorname{span}_F U$.

| Typ | Kern auf $W$ | Surjektivität auf $S$ |
| --- | --- | --- |
| 0 | Bei $z=d=0$ gilt $x=a$ und $y=(1-\theta)b-\theta a$. Aus $x=y=0$ folgen $a=b=0$. | Die Formen $y=b+\theta c$ und $z=a+b+c$ in den freien Labels sind unabhängig. Danach stellt $d$ den Wert von $x$ ein. |
| 1 | Bei $z=0$ geben die ersten beiden Projektionskomponenten $x=y=0$ wie bei Typ 0. | Bei einem vorgegebenen Label liefern die übrigen beiden jeden Wert von $(y,z)$, weil ihre Koeffizienten in $y$ paarweise verschieden sind ($0,1,\theta$) und in $z$ beide eins. Danach stellt $d$ den Wert von $x-vz$ ein. |
| 2 | Bei $z=0$ gilt $a+b+c=0$. Zwei Null-Labels erzwingen auch das dritte und damit $u=0$. | Bei zwei vorgegebenen Labels ist $d$ frei und stellt jeden Wert von $x+\alpha y+\beta z$ ein. |
| 3 | Drei Null-Labels geben $u=0$, da $d=z=0$. | Die drei Labels sind auf $S$ frei. |

Der Kern auf $S$ ist für jedes $P$ eine $F$-Gerade mit trivialem Schnitt mit $W$. Über die Parameter $(d,z)$ lässt sich ihr Schnitt mit $U$ ablesen. Bei Typ 0 und 3 ist die Kernrichtung $F(1,0)$, also hat der Kern auf $U$ Rang eins. Bei Typ 1 ist am Kernpunkt mit $z=1$ das Label $a$ durch $\ell_i=0$, $y=w$ und $z=1$ eindeutig festgelegt. Die Richtung ist $F(v-a,1)$. Bei Typ 2 seien $\eta$ der Koeffizient des verbleibenden Labels in $y$ und $\varepsilon$ dessen Koeffizient in $a$. Da dieses Label gleich $z$ ist, lautet die Kernrichtung $F(-\alpha\eta-\beta-\varepsilon,1)$. Bei einer Richtung $F(t,1)$ hat der Kern auf $U$ Rang eins für $t\in K$ und Rang null sonst.

Für jede Projektion $P$ ist $P(W)$ damit eine $F$-Ebene in $F^3$. Weil $P(S)=F^3$ und $U$ den Raum $S$ über $F$ erzeugt, enthält $P(U)$ einen Vektor außerhalb von $P(W)$. Für ein Ziel außerhalb von $P(W)$ lässt sich dieser Vektor so skalieren, dass seine Klasse im eindimensionalen Quotienten $F^3/P(W)$ die Zielklasse trifft. Jede Nebenklasse eines Bildpunkts aus $P(U)$ modulo $P(W)$ liegt ganz in $P(U)$, und dieselbe Eigenschaft gilt für seine Skalierungen. Die Ziele in $P(W)$ liegen bereits in $P(U)$. Damit erfüllt $F^\times U$ alle vier Typen und $S$ erreicht das unskalierte Minimum.

Modulo $W$ entsprechen die Parameter von $U$ den Paaren $(d,z)\in K^2$. Ihre Skalierungen bestehen aus $d=0$ und den Paaren $d\ne0$ mit $z/d\in K$. Das sind $q+s(q-1)$ Paare. Zu jedem Paar sind $a,b$ frei in $F$, also ist die Listengröße $q^2(q+s(q-1))=(s+1)q^3-sq^2$.

## 5. Reproduktion und Prüfung

**Gerechnet.** Der Generator wählt $\theta$ als erstes Feldelement außerhalb von $\{0,1\}$ in der Kodierung von `GeneralGF`. Für alle vier Vertreterlisten meldet der Projektionsprüfer bei $T=4$ null Lücken in jedem Typ. Die Neugenerierung ergab dieselben SHA-256-Werte. [Generator](../../data/phase9_linear3d/lineare_listen_3d.py) · [Listen und Prüfsummen](../../data/phase9_linear3d/)

| $q$ | $s$ | Vertreter | Fehlende Ziele (Typ 0/1/2/3) | Prüfdauer |
| --- | --- | --- | --- | --- |
| 4 | 2 | 160 | 0 / 0 / 0 / 0 | 0,04 s |
| 9 | 3 | 2673 | 0 / 0 / 0 / 0 | 0,16 s |
| 16 | 4 | 19456 | 0 / 0 / 0 / 0 | 2,58 s |
| 25 | 5 | 90625 | 0 / 0 / 0 / 0 | 36,30 s |

Vom Repository-Stamm aus

~~~sh
python3 -B data/phase9_linear3d/lineare_listen_3d.py data/phase9_linear3d
for q in 4 9 16 25; do
  python3 -B scripts/phase9_m3_lift.py --q "$q" --t 4 \
    --reps data/phase9_linear3d/R3_q"$q"_lin_m*.txt --check-m3 --mode full-bg3
done
(cd data/phase9_linear3d && sha256sum -c SHA256SUMS)
~~~
