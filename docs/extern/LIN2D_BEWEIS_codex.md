# Aussage LIN-2D für Quadrate von Primzahlpotenzen

Codex, 02.12.2026 · Gemini (2D-Konstruktion), Fable (Nachbau in [PR #103](https://github.com/Justus42/covering-arrays-theory/pull/103)). Der Beweis verwendet das Skalierungsargument aus [M₃, Aussage G, §2](M3_UNTERGRENZE_codex.md#2-eine-familie-von-gegenbeispielen).

**Bewiesen (algebraisches Argument).** Sei $s$ eine Primzahlpotenz, $q=s^2$, $K=\mathbb F_s\subset F=\mathbb F_q$ und $w\in F\setminus K$. Setze

$$
U=\{(x_0+x_1w,\ y,\ y+x_0w,\ y+x_1w):x_0,x_1,y\in K\},\qquad
R=\{\lambda u:\lambda\in F^\times,\ u\in U\}\cup\{0\}.
$$

Dann erfüllt $R$ die Bedingungen Typ 0, 1 und 2 des Modells $M(R)$ mit $k=q+2$ und $v=q$, und $|R|=q^2+qs-s$.

## 1. Überdeckung durch Skalieren

Die ersten beiden Koordinaten eines Vektors aus $U$ bestimmen seine drei Parameter, weil $(1,w)$ eine $K$-Basis von $F$ ist. Die Parametrisierung ist $K$-linear, also hat $U$ die $K$-Dimension drei.

Sei $P:F^4\to F^2$ eine $F$-lineare Abbildung mit $\ker(P)\cap U=\{0\}$. Dann hat $P(U)$ die $K$-Dimension drei. Für jeden Zielvektor $z\in F^2\setminus\{0\}$ hat die Gerade $Fz$ die $K$-Dimension zwei. Im vierdimensionalen $K$-Raum $F^2$ folgt

$$
\dim_K(P(U)\cap Fz)\ge 3+2-4=1.
$$

Daher gibt es $u\in U$ und $\mu\in F^\times$ mit $P(u)=\mu z$. Der Vertreter $\mu^{-1}u\in R$ hat Bild $z$. Der Nullvektor liefert das Ziel $0$. Also ist $P(R)=F^2$.

## 2. Die drei Bedingungen von M(R)

Schreibe $(c,d,a,b)=(x_0+x_1w,y,y+x_0w,y+x_1w)$. Typ 0 fordert alle Koeffizientenpunkte $(c,d)$. Typ 1 fordert für jedes $\alpha\in F$ auf jeder Geraden $c+\alpha d=t$ jeden Wert in jeder der beiden Zusatzspalten. Typ 2 fordert alle geordneten Symbolpaare $(a,b)$. Dies sind die Projektionen in der Tabelle. Für jede genügt es nach §1, den Kern auf $U$ zu prüfen. [Modellbedingungen, §1](../phase8/NOTIZ_4_UNTERGRENZEN_C1_C2.md#1-rahmen-und-vorarbeit)

| Typ | Projektion $P$ | Folgerung aus $P(u)=0$ für $u\in U$ |
| --- | --- | --- |
| 0 | $(c,d)$ | $d=0$ gibt $y=0$. Aus $c=0$ folgen $x_0=x_1=0$. |
| 1 ($a$) | $(c+\alpha d,a)$ | $a=0$ gibt $y=x_0=0$. Daher ist $d=0$ und aus $c+\alpha d=0$ folgt $c=0$, also $x_1=0$. |
| 1 ($b$) | $(c+\alpha d,b)$ | $b=0$ gibt $y=x_1=0$. Daher ist $d=0$ und aus $c+\alpha d=0$ folgt $c=0$, also $x_0=0$. |
| 2 | $(a,b)$ | $a=0$ gibt $y=x_0=0$, danach gibt $b=0$ auch $x_1=0$. |

Alle Zeilen verwenden nur die $K$-lineare Unabhängigkeit von $1,w$. Damit gelten die drei Bedingungen für jede Wahl von $w\in F\setminus K$.

Bei $v<q$ kann man $a$ und $b$ surjektiv auf die $v$ Symbole abbilden. Jeder verlangte Wert der Zusatzspalten lässt sich auf einen Urbildwert zurückführen, und jedes verlangte Paar auf ein Urbildpaar. Die Koeffizientenpunkte bleiben erhalten. Nach Entfernen identischer Tupel gelten die drei Bedingungen weiter. Die exakte Größe im folgenden Abschnitt bezieht sich auf die ursprüngliche Liste mit $v=q$.

## 3. Exakte Größe

Die Bilder der drei Parametereinheitsvektoren sind

$$
u_0=(1,0,w,0),\qquad u_1=(w,0,0,w),\qquad u_2=(0,1,1,1).
$$

Sie sind auch über $F$ linear unabhängig. In einer verschwindenden $F$-Linearkombination liefert die zweite Koordinate zuerst den Koeffizienten von $u_2$ gleich null. Die dritte und vierte Koordinate liefern dann die Koeffizienten von $u_0$ und $u_1$ gleich null, da $w\ne0$.

Sind $u,v\in U\setminus\{0\}$ und $v=\lambda u$ für ein $\lambda\in F^\times$, so sind nach dieser Unabhängigkeit auch die drei Basiskoeffizienten von $v$ die mit $\lambda$ multiplizierten Basiskoeffizienten von $u$. In einer Komponente, in der der Koeffizient von $u$ ungleich null ist, ist $\lambda$ der Quotient zweier Elemente aus $K^\times$. Also liegt $\lambda$ in $K^\times$. Damit erzeugen die $K$-Geraden in $U$ paarweise verschiedene $F$-Geraden. Anders ausgedrückt bilden ihre projektiven Punkte eine Baer-Unterebene im projektiven $F$-Erzeugnis von $U$.

Jede dieser $(s^3-1)/(s-1)=q+s+1$ Geraden über $F$ enthält $q-1$ Nichtnullvektoren. Zusammen mit dem Nullvektor ergibt das

$$
|R|=1+(q-1)(q+s+1)=q^2+qs-s.
$$

**Gerechnet.** [PR #103](https://github.com/Justus42/covering-arrays-theory/pull/103) enthält die [Erzeugung](../../scripts/pruefer/lineare_listen_2d.py) und die [Listen](../../data/phase8_linear2d/) zu $q=4,9,16,25$. Die Größen sind $22,105,316,745$ und die Prüfung von $M(R)$ ergab je null Lücken.
