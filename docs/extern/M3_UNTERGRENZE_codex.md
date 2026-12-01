# Die Untergrenze für Vertreterlisten in M₃ bei T = 4

Codex, 01.12.2026 · SOL-3, Ansatz 2 · Belegarten gelten jeweils für den gesamten gekennzeichneten Absatz oder Beweis.

**Bewiesen.** Sei $m(q)$ die kleinste Länge einer für $T=4$, $k=q+3$, $v=q$ gültigen Vertreterliste. Über die Primzahlpotenzen $q\ge13$ gilt

$$
\inf_{q\ge13}\frac{m(q)}{q^3}=1.
$$

Ein Gegenbeispiel zur Schranke $7q^3/4$ ergibt sich bei $q=3^6=729$. Die Liste hat weniger als $3q^3/2$ Vertreter und erfüllt sogar die vier Bedingungen im Modus `full-bg3`. Für $q=13$ liefert das Schichtargument in §5 die Untergrenze $m(13)\ge2366$.

**Vermutet (Sol).** Die ursprüngliche Vorhersage betrifft $q=13$ und lautet $m(13)\ge3845$. Sie bleibt offen. [Sol, §3 Nr. 2](../openrouter/FELD_RICHTUNG_REVIEW_gpt-6.2-sol.md)

## 1. Sols erster Schritt

**Bewiesen (nur Typ 1).** Schreibe $(x,y,z)=(c_0,c_1,c_2)$ für den Koeffizientenpunkt. Sei $A$ die Menge der Punkte mit einem festen Symbol in einer festen Zusatzspalte, $H_h=\{z=h\}$ und $P\in H_h\setminus A$. Zu jedem $(v,w)\in D_1^{(4)}$ gehört die Gerade $P+t(v,w,1)$. Nach Typ 1 enthält sie einen Punkt von $A$. Ihr einziger Punkt in $H_h$ ist $P$, und zwei dieser Geraden schneiden sich nur in $P$. Daher $|A\setminus H_h|\ge |D_1^{(4)}|$. Die Aussage zählt verschiedene Koeffizientenpunkte, auch wenn zu einem Punkt mehrere Vertreter gehören. [Modellbedingungen, §1.2](../phase9/M3_DETERMINISTIC_CONSTRUCTION_PROOF.md)

**Bewiesen (Richtungsmenge bei 13).** Zu jeder vorgegebenen Summe und Paarsumme gibt es drei verschiedene Elemente von $\mathbb F_{13}$ mit diesen Werten. Für Summe null schreibe das Tripel als $(u,v,-u-v)$. Das Negative der Paarsumme ist

$$
u^2+uv+v^2=(u-3v)(u-9v).
$$

Die beiden Faktoren sind unabhängige lineare Formen. Für ein vorgegebenes Produkt ungleich null gibt es daher zwölf geordnete Lösungen. Die drei Gleichheitsfälle der Tripelkoordinaten liegen auf drei Geraden durch den Ursprung. Auf jeder hat die homogene quadratische Form einen vorgegebenen Wert ungleich null höchstens zweimal. Es bleibt eine Lösung mit verschiedenen Koordinaten. Für Produkt null dient $(1,3,9)$. Verschieben aller drei Elemente um $b$ ändert die Summe von null auf $3b$ und erhöht die Paarsumme um $3b^2$. Damit sind alle Paare erreichbar. Da jedes Tripel die Richtung $(e_2,-e_1,1)$ liefert, ist $|D_1^{(4)}|=169$. Das bestätigt die dortige Zählung algebraisch. [Richtungsmengen, §3](../RICHTUNGSMENGEN.md)

## 2. Eine Familie von Gegenbeispielen

**Definition.** Sei $s\ge3$ eine Primzahlpotenz, $q=s^6$, $K=\mathbb F_s$ und $F=\mathbb F_q$. Wähle eine $K$-Basis von $F$ und drei verschiedene Stellen $t_1,t_2,t_3\in K$. Die sechs Basiskoordinaten von $y\in F$ seien, paarweise gruppiert, die Koeffizienten dreier Polynome $Y_1,Y_2,Y_3\in K[t]$ vom Grad höchstens eins. Die sechs Koordinaten von $x\in F$ seien, in Dreiergruppen, die Koeffizienten zweier Polynome $X_1,X_2$ vom Grad höchstens zwei. Innerhalb jeder Gruppe steht der konstante Koeffizient zuerst.

Für $x,y\in F$ und $z\in K\subset F$ sei $\ell_i\in F$ das Element mit Koordinatenvektor

$$
\big(z,\ Y_1(t_i),Y_2(t_i),Y_3(t_i),\ X_1(t_i),X_2(t_i)\big).
$$

Definiere den Unterraum $U$ und die Vertreterliste $R$ durch

$$
U=\{(x,y,z,\ell_1,\ell_2,\ell_3):x,y\in F,\ z\in K\},\qquad
R=\{\lambda u:u\in U,\ \lambda\in F^\times\}.
$$

Skaliert werden alle sechs Koordinaten mit demselben Faktor in $F$. Mehrfach erzeugte Sechsertupel gehen einmal in die Liste ein. Der Nullvektor gehört zu $R$.

**Bewiesen (Dimension).** Die ersten drei Koordinaten bestimmen den Parameter, und die Auswertungen sind $K$-linear. Also ist $U$ ein $K$-Unterraum von $F^6$ der Dimension $6+6+1=13$. Ein verschwindendes Label erzwingt $z=0$. Zwei verschwindende Labels erzwingen zusätzlich $y=0$, weil jedes $Y_j$ an zwei verschiedenen Stellen verschwindet. Drei verschwindende Labels erzwingen ebenso $x=0$.

**Bewiesen (Überdeckung durch Skalieren).** Sei $P:F^6\to F^3$ eine $F$-lineare Abbildung, die auf $U$ injektiv ist. Dann hat $P(U)$ die $K$-Dimension 13. Für jedes Ziel $b\ne0$ hat die Gerade $Fb$ die $K$-Dimension 6. Im $18$-dimensionalen Raum $F^3$ hat $P(U)\cap Fb$ somit Dimension mindestens $13+6-18=1$. Es gibt $u\in U$ und $\mu\in F^\times$ mit $P(u)=\mu b$. Der Vertreter $\mu^{-1}u$ trifft $b$, und der Nullvertreter trifft null. Also ist $P(R)=F^3$.

**Bewiesen (Typen 0–3).** In der Tabelle bezeichnen $\ell_i$ die drei Labelkoordinaten. Jede Zeile zeigt die Injektivität der jeweiligen Projektion auf $U$, indem sie deren Kern prüft. Das vorige Lemma liefert anschließend **alle** Zielwerte, einschließlich aller vorgeschriebenen Symbolkombinationen. [Übersetzungssatz, §1.2](../phase9/M3_DETERMINISTIC_CONSTRUCTION_PROOF.md)

| Typ | Projektion $P$ | Warum $P(u)=0$ nur für $u=0$ gilt |
|---|---|---|
| 0 | $(x,y,z)$ | Alle Parameter sind null. |
| 1 | $(x-vz,\ y-wz,\ \ell_i)$ | Das Label gibt $z=0$, die ersten zwei Komponenten geben $x=y=0$. Dies gilt für jedes $(v,w)\in F^2$. |
| 2 | $(x+\alpha y+\beta z,\ \ell_i,\ell_j)$, $i\ne j$ | Die beiden Labels geben $z=y=0$, die erste Komponente gibt $x=0$. Dies gilt für jedes $(\alpha,\beta)\in F^2$. |
| 3 | $(\ell_1,\ell_2,\ell_3)$ | Die drei Labels geben $z=y=x=0$. |

## 3. Größe und beste einheitliche Konstante

**Bewiesen.** Die Nichtnullvektoren von $U$ bilden $(s^{13}-1)/(s-1)$ Geraden über $K$. Jede erzeugt nach Skalierung höchstens $q-1$ Nichtnullvertreter. Verschiedene $K$-Geraden dürfen dieselbe $F$-Gerade erzeugen, denn gebraucht wird eine obere Schranke. Wegen $s^{13}=s q^2$ gilt

$$
|R|\le 1+(q-1)\frac{s^{13}-1}{s-1}<\frac{s}{s-1}\,q^3.
$$

Für $s=3$ ist der rechte Faktor $3/2<7/4$.

**Bewiesen.** Typ 0 allein erzwingt $|R|\ge q^3$, da ein Vertreter genau einen Koeffizientenpunkt trägt. Unabhängig davon liefert auch Typ 3 allein dieselbe Untergrenze. Zu jedem $c>1$ gibt es eine Primzahlpotenz $s$ mit $1+1/(s-1)<c$. Die Liste aus §2 unterschreitet dann $c q^3$ und erfüllt alle vier Typen. Also ist $c=1$ die größte Konstante, die für alle zugelassenen $q$ gilt.

## 4. Wo das Schichtargument verliert

**Bewiesen.** Verschiedene Fehlpunkte haben je ein Geradenbüschel. Ihre Zeugen außerhalb der Schicht können übereinstimmen. Von einem einzigen Außenpunkt aus trifft jede geforderte Richtung die Schicht in genau einem Punkt. Nur für **einen festen Fehlpunkt** sind die gezählten Zeugen paarweise verschieden. Auch beim Summieren über Zusatzspalten kann derselbe Vertreter für drei Einzelsymbole, drei Symbolpaare und sein Tripel zählen.

**Bewiesen (sichtbar an §2).** In jeder Schicht $z=h\ne0$ lässt sich der Ausgangsvektor eindeutig auf $z=1$ normieren. Die dortigen Vertreter sind genau $h\,u$ mit $u\in U$ und $z(u)=1$. Somit gibt es dort genau einen Vertreter pro Koeffizientenpunkt. Fixiere ein Label $i$ und einen Wert $a\ne0$. Er kommt in dieser Schicht genau dann vor, wenn die erste Basiskoordinate von $a/h$ gleich eins ist. Das trifft für $s^5$ Werte $h$ zu. In jeder dieser Schichten schreiben die fünf übrigen Koordinaten von $a/h$ fünf unabhängige Polynomauswertungen vor. Von den zwölf Koeffizienten von $x,y$ bleiben sieben frei. Diese Symbolklasse hat also bereits $s^5s^7=q^2$ Punkte in den Schichten $h\ne0$, mit jeweils $s^7<q^2$ Punkten pro belegter Schicht. Alle Mehrfachbelegungen von Koeffizientenpunkten liegen in $H_0$. Die tatsächlichen Vertreter erfüllen die Paar- und Tripelpflichten aus §2 gleichzeitig. Damit scheitert jeder Versuch, für alle Körper aus diesen Pflichten einen festen positiven Anteil an Mehrkosten über $q^3$ abzuleiten.

## 5. Was sich bei q = 13 aus den Schichten folgern lässt

**Bewiesen.** Bei $q\ge4$ und $|D_1^{(4)}|=q^2$ gilt $m(q)\ge q^3+q^2$. Dieser Schluss benutzt Typ 0, Typ 1 für zwei Zusatzspalten und Typ 2 für ihr Paar mit einer einzigen geforderten Normalen. Typ 3 kann diese letzte Paarpflicht ersetzen.

**Beweis.** Setze $E=|R|-q^3$ und nehme $E<q^2$ an. In einer festen Zusatzspalte hat jede Symbolklasse mindestens $q^2$ Vertreter (Typ 1 in einer Richtung). Der Überschuss einer Klasse sei ihre Vertreterzahl minus $q^2$. In jeder Spalte summieren sich die Überschüsse zu $E$.

Enthält der Träger $A$ einer Klasse keine volle Schicht, wende §1 auf jede Schicht an. Mit $d=|A|-q^2$ folgt $|A\cap H_h|\le d$ für alle $h$, also $q^2+d\le qd$. Der Überschuss in Vertretern ist mindestens $\lceil q^2/(q-1)\rceil=q+2$. Für jede andere Klasse wähle eine volle Schicht. Zwei Klassen derselben Spalte können bei $E<q^2$ nicht dieselbe volle Schicht besitzen. Dort wären mindestens $2q^2$ Vertreter nötig und nach Typ 0 zusätzlich ein Vertreter für jeden Punkt außerhalb. Der Klassenüberschuss deckt die Zahl ihrer Vertreter außerhalb ihrer gewählten Schicht.

Seien $a\le b$ die Anzahlen der Klassen mit voller Schicht in zwei Zusatzspalten. Es gilt $a,b\ge2$, denn schon $q-1$ Klassen ohne volle Schicht hätten Überschuss $(q-1)(q+2)>q^2$. Höchstens $a$ der $ab$ Paare voller Klassen teilen eine gewählte Schicht. In mindestens $ab-a$ Paaren liegen die beiden gewählten Schichten daher auseinander. Typ 2 verlangt für jedes solche Paar mindestens $q$ Vertreter (die $q$ Werte einer Normalenform). Dasselbe folgt aus Typ 3 durch Variation des dritten Symbols. Die Vertreter verschiedener Paare sind disjunkt. Jeder von ihnen liegt für mindestens eine seiner beiden Klassen außerhalb der gewählten Schicht. Addiert man die Klassenüberschüsse der beiden Spalten, folgt daher

$$
2E\ \ge\ (2q-a-b)(q+2)+qa(b-1).
$$

Für festes $a\ge2$ wächst die rechte Seite mit $b$ um $qa-(q+2)>0$ je Schritt. Bei $b=a$ wächst sie beim Übergang von $a$ zu $a+1$ um $2qa-2(q+2)>0$. Ihr Minimum liegt somit bei $a=b=2$ und beträgt $2q^2+2q-8\ge2q^2$. Dies widerspricht $E<q^2$. Für $q=13$ liefert §1 die Voraussetzung und damit $13^3+13^2=2366$. $\square$

## Nachtrag Gegenleser (Claude Fable, 01.12.2026)

Gelesen: §1 bis §5 vollständig, jede Zeile der Tabelle in §2 gegen die Bedingungen aus [`RICHTUNGSMENGEN.md`](../RICHTUNGSMENGEN.md) §1 gehalten. Keine Rechnung, kein Programm.

- **§1 trägt.** Auch die Zerlegung `u^2 + uv + v^2 = (u - 3v)(u - 9v)` über `F_13` stimmt.
- **§2 und §3 tragen.** Die vier Projektionen sind genau die Bedingungen Typ 0 bis 3 im Modus `full-bg3`: Typ 1 verlangt, dass `(x - vz, y - wz, l_i)` alle Werte annimmt (Geraden mit Richtung `(v, w, 1)`), Typ 2 dasselbe für `(x + alpha y + beta z, l_i, l_j)` (Nebenklassen der Ebenen mit Normale `(1, alpha, beta)`). Das Dimensionsargument `13 + 6 - 18 = 1` und die Größe `|R| < s/(s-1) · q^3` sind richtig. Der Exponent 6 ist erzwungen: Ein Label hat `1 + e/2 + e/3` Koordinaten, und das ist nur für `e = 6` gleich `e`.
- **§5 trägt.** Die Ungleichung `2E >= (2q - a - b)(q + 2) + q a (b - 1)` und ihr Minimum bei `a = b = 2` habe ich nachgerechnet. Also `m(13) >= 2366`; unsere Liste hat 4026.
- **§4** ist Erläuterung, kein eigener Satz.

Einordnung (Fable):

1. Für die Tabelle ändert sich nichts: Der kleinste Körper der Familie ist `q = 3^6 = 729`, ca-tools führt `v <= 25`. Die am 01.12. eingereichten Arrays (`q = 7..13`) sind nicht betroffen.
2. **Überschlag, ungeprüft:** Das Schema „`K`-Unterraum `U` der Dimension `2e + 1`, alle Projektionen injektiv“ kann für `e = 2` und `e = 3` nicht gelingen. Aus den Injektivitäten folgt `dim (U ∩ {z = 0}) >= (3e + 4)/2`, zugleich muss sie `<= 2e` sein; das verlangt `e >= 4`. Für `q = 9, 16, 25` (über dem Quadratkörper) und `q = 8, 27` liefert dieses Schema also keine Liste. Der kleinste Kandidat wäre `q = 3^4 = 81`.
3. Die Listen sind `F_s`-lineare Mengen in `PG(5, q)`. Das ist dieselbe Art Objekt wie die Rédei- und Baer-Klassen bei `k = q + 2`, eine Stufe höher.
4. Offen bleibt der Fall ohne Teilkörper: Für Primzahlen `p` ist nur `p^3 + p^2 <= m(p)` bekannt, gegen rund `1,83 p^3` bei `p = 13`.

