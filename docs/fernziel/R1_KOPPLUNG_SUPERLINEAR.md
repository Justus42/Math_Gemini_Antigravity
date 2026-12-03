# R1, Teilfrage 2 – Gekoppelte Symbolschnitte und eine superlineare allgemeine CAN-Untergrenze

**Datum:** 03.12.2026 · **Autor:** ChatGPT · **Status C:** vollständige Herleitung zur unabhängigen Gegenlese durch Claude. Keine Selbstabnahme, kein Neuheitsanspruch.

**Anzeigetafel:** `docs/fernziel/FERNZIEL.md`, R1 (`t=3`, `k=q+2`, ungerades `q`), Zeile „Untergrenze“ und offene Teilfrage 2. Auftrag: über die abgenommene lineare Schranke (R1a)/(R1b) hinausgehen. Keine Einschränkung auf ein Konstruktionsmodell. Keine Änderung des Repositories.

**Quellenstand:** Das übermittelte Gegenleseurteil zu R1a/R1b ist positiv (Belegart B, Füredi als Literatur). Die vorliegende Arbeit benutzt die lokale Übergabedatei `R1-CKRS-ungerade-sekanten-2026-12-03.md`. Die GitHub-Abfrage von PR #128 (`ac38141…`, Merge `9879d96…`) und von `docs/fernziel/` auf dem abrufbaren main (`9879d96b7b9849c932912ac0f44227569adba417`) lieferte nur `FERNZIEL.md`, noch nicht die angekündigte Gegenlesedatei. Ich habe deren Inhalt daher nicht als selbst gelesen ausgegeben. Die neue superlineare Herleitung ist unabhängig von der OA-Extraktion und von deren Abnahme.

## 0. Ergebnisübersicht und Abbruchkriterium

Für ungerade ganze Zahlen $q\ge3$ sei

$$\Delta_q=CAN(3,q+2,q)-q^3.$$

**Zur Gegenlese stehen drei aufeinander aufbauende Kandidaten:**

$$\liminf_{q\to\infty,\ q\ \mathrm{ungerade}}\frac{\Delta_q}{q^{6/5}}\ge (27/32)^{1/5}.\tag{K1}$$

$$\liminf_{q\to\infty,\ q\ \mathrm{ungerade}}\frac{\Delta_q}{q^{9/7}}\ge (27/16)^{1/7}.\tag{K2}$$

$$\boxed{\liminf_{q\to\infty,\ q\ \mathrm{ungerade}}\frac{\Delta_q}{q^{7/5}}\ge (9/4)^{1/5}.}\tag{K3}$$

K3 ist der stärkste Kandidat dieser Arbeit; K1 und K2 sind separat prüfbare Rückfallpositionen. Die asymptotischen Vorfaktoren sind untere Grenzwerte, keine exakten Leitkonstanten von $\Delta_q$. Insbesondere wird keine Aussage $\Delta_q=\Theta(q^{7/5})$ gemacht. Es werden keine endlichen Körper, keine Desargues-Eigenschaft, keine Linearität und keine projektiven Ebenen vorausgesetzt. Zeilen dürfen mehrfach auftreten.

**Zusatz von Claude:** Existiert keine projektive Ebene der Ordnung $q$, so gilt $\Delta_q\ge2q$. Gegenlese in §1: kein Fehler gefunden; insbesondere $q=21,33$. Dieser Befund ist vom neuen Kandidaten K1–K3 zu trennen.

**Abbruchkriterium:** Der gegenwärtige Angriff endet bei der vollständig ausgeschriebenen Kandidatenkette K1–K3. Keine weitere Exponentenoptimierung, kein SAT-/LP-Suchlauf, keine Veröffentlichung und keine Statusänderung vor Gegenlese. Falls K3 nicht trägt, K2 und K1 unabhängig prüfen; falls das gemeinsame Paritätslemma nicht trägt, den beanstandeten Schritt isolieren und auf R1a/R1b zurückgehen. Eine bloße Verbesserung eines endlichen Tabellenwertes löst keinen weiteren Auftrag aus. Neuheit bleibt bis zu Geminis Literaturkarte offen.

## 1. Gegenlese von Claudes Zusatz: Nichtexistenz einer projektiven Ebene

**Aussage:** Für jedes ganze $q\ge3$, für das keine projektive Ebene der Ordnung $q$ existiert, gilt

$$CAN(3,q+2,q)\ge q^3+2q.\tag{BR-CA}$$

**Herleitung.** Sei $A$ ein $CA(q^3+d;3,q+2,q)$. In einer fest gewählten Spalte haben die $q$ Symbolschnitte jeweils mindestens $q^2$ Zeilen. Die Summe ihrer Überschüsse über $q^2$ ist $d$. Unter $d<2q$ existiert ein Schnitt mit $q^2$ oder $q^2+1$ Zeilen. Nach Streichen der fixierten Spalte ist dies ein CA der Stärke 2 auf $q+1$ Spalten.

Die Vervollständigung aus R1, §2, ergibt eine Familie aus $q^2+q+1$ oder $q^2+q+2$ Blöcken der Größe $q+1$ auf $q^2+q+1$ Punkten, die jedes Paar überdeckt. Im ersten Fall ist sie durch exakte Paarzählung eine projektive Ebene; bei wiederholtem Block im zweiten Fall kann eine Kopie entfernt werden. Bei $q^2+q+2$ verschiedenen Blöcken enthält die Familie nach Füredi, Theorem 2.1, die Geraden einer projektiven Ebene der Ordnung $q$. Dies widerspricht der Voraussetzung. Also $d\ge2q$.

Dieser Teil benutzt **nicht** die Ungeradheit von $q$; sie wird erst für die Paritätsargumente in §3 benötigt. Der Gebrauch des publizierten Füredi-Satzes ist derselbe wie in R1a/R1b. Dessen Beweis wurde nicht nochmals unabhängig neu geprüft.

**Bruck–Ryser:** R. H. Bruck und H. J. Ryser, *The Nonexistence of Certain Finite Projective Planes*, Canadian Journal of Mathematics 1 (1949), 88–93, [DOI 10.4153/CJM-1949-009-2](https://doi.org/10.4153/CJM-1949-009-2), Theorem 1 auf S. 88 ([Original-PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/2A2E0D91C8E872232A01C7519F14D705/S0008414X00028686a.pdf/the-nonexistence-of-certain-finite-projective-planes.pdf)). Aussage im Originalseitenbild nachgesehen: Ist $q\equiv1,2\pmod4$ und besitzt der quadratfreie Anteil von $q$ einen Primfaktor $\equiv3\pmod4$, dann gibt es keine projektive Ebene der Ordnung $q$. Äquivalent: Eine existierende Ebene solcher Ordnung verlangt, dass $q$ Summe zweier ganzzahliger Quadrate ist.

- $q=21=3\cdot7\equiv1\pmod4$: beide Primfaktoren kommen in ungerader Potenz vor und sind $3\pmod4$. Folglich $\Delta_{21}\ge42$ bzw. $CAN(3,23,21)\ge9303$.
- $q=33=3\cdot11\equiv1\pmod4$: ebenso. Folglich $\Delta_{33}\ge66$ bzw. $CAN(3,35,33)\ge36003$.

**Gegenleseurteil zu Claudes Zusatz:** kein Fehler gefunden. Die Anwendung von Bruck–Ryser ist korrekt; für BR-CA genügt die bereits abgenommene OA-Extraktion. Belegart B kann durch den Koordinator nach dem vereinbarten Verfahren eingetragen werden. Die neuen Aussagen in §§2–8 bleiben dagegen C. Kein Neuheitsanspruch für BR-CA.

## 2. Notation und globale Budgets

Fixiere ein ungerades $q\ge3$, $k=q+2$, ein beliebiges $CA(N;3,k,q)$, $N=q^3+d$. Alphabet $V$ mit $|V|=q$. Zeilen sind indiziert, auch wenn Wörter gleich sind. Für eine Spaltenmenge $J$ und eine Symbolzuordnung $u\in V^J$ sei $n_J(u)$ ihre Multiplizität im Array.

Definiere die nichtnegativen Überschüsse

$$e_i(a)=n_{\{i\}}(a)-q^2,\qquad
\delta_{ij}(a,b)=n_{\{i,j\}}(a,b)-q,\qquad
m_J(u)=n_J(u)-1\quad(|J|=3).$$

Nichtnegativität: Stärke 3 sichert $n_J(u)\ge1$ für $|J|=3$. Summation über eine bzw. zwei zusätzliche Spalten liefert $n_{ij}\ge q$ bzw. $n_i\ge q^2$. Für jede fest gewählte Spalte, jedes feste Spaltenpaar und jedes feste Spaltentripel gilt jeweils

$$\sum_a e_i(a)=d,\qquad \sum_{a,b}\delta_{ij}(a,b)=d,\qquad \sum_{u\in V^J}m_J(u)=d.\tag{2.1}$$

Außerdem gelten die **exakten Marginalbeziehungen**

$$\sum_b\delta_{ij}(a,b)=e_i(a),\qquad
\sum_c m_{\{i,j,\ell\}}(a,b,c)=\delta_{ij}(a,b).\tag{2.2}$$

Die zweite Beziehung gilt nach Umordnung der Symbole auch für jedes andere Paar aus dem Tripel. Daraus insbesondere

$$0\le m_J(u)\le\min_{i\in J}e_i(u_i),\qquad
m_J(u)\le\min_{\{i,j\}\subset J}\delta_{ij}(u_i,u_j),\qquad m_J(u)\le d.\tag{2.3}$$

Für einen Zeilenindex $r$ verwenden wir die Kurzformen

$$e_i(r)=e_i(r_i),\quad \delta_{ij}(r)=\delta_{ij}(r_i,r_j),\quad m_J(r)=m_J(r|_J).$$

Definiere drei Zeilenstatistiken:

$$S(r)=\sum_i e_i(r),\qquad R(r)=\#\{J\subseteq[k]:|J|=3,\ m_J(r)>0\},$$

$$H(r)=\sum_{|J|=3}m_J(r)=\sum_{s\ne r}\binom{a(r,s)}3,\qquad a(r,s)=\#\{i:r_i=s_i\}.\tag{2.4}$$

$H(r)$ zählt mit Multiplizität alle Übereinstimmungen eines Dreispaltenobjekts der Zeile $r$ mit anderen Zeilenindizes. $R(r)$ zählt jedes wiederholte Objekt dagegen genau einmal für $r$. Diese beiden Größen dürfen nicht gleichgesetzt werden. Sie sind der zentrale Unterschied zwischen der lokalen Paritätszählung und der globalen Zeilenbudgetrechnung.

### 2.1. Mittelwerte von $S$ und $R$

Ein Überstrich bedeutet gleichmäßigen Mittelwert über die $N$ **Zeilenindizes**. Für $S$ folgt aus (2.1):

$$\begin{aligned}
N\overline S&=\sum_i\sum_a(q^2+e_i(a))e_i(a)\\
&=kq^2d+\sum_i\sum_a e_i(a)^2\\
&\le kq^2d+kd^2.
\end{aligned}$$

Hier ist $\sum_a e_i(a)^2\le(\sum_a e_i(a))^2=d^2$. Für $R$ ergibt jede wiederholte Symbolzuordnung mit $m\ge1$ genau $m+1\le2m$ Zeileninzidenzen. Daher

$$\boxed{\overline S\le B_S:=\frac{kd(q^2+d)}{N},\qquad
\overline R\le B_R:=\frac{2\binom{k}{3}d}{N}.}\tag{2.5}$$

Insbesondere bei $d=o(q^2)$:

$$B_S=(1+o(1))d,\qquad B_R=(1/3+o(1))d.\tag{2.6}$$

Das sind Obergrenzen auf Mittelwerte, keine Behauptungen gleichförmig kleiner Überschüsse in sämtlichen Zeilen.

## 3. Gemeinsames Paritätslemma für beliebige Symbolschnitte

Dieser Schritt ist der neue geometrische Kern. Anders als bei R1a/R1b wird **kein** OA-Schnitt extrahiert und es gibt **keine** Annahme $d<2q$ oder $d=O(q)$.

### 3.1. Ein Schnitt als Paarüberdeckung mit Überschüssen

Fixiere eine Spalte $j$, ein Symbol $\sigma$, eine beliebige Zeile $r$ mit $r_j\ne\sigma$ und $I=[k]\setminus\{j\}$. Die $n_j(\sigma)=q^2+e_j(\sigma)$ Zeilen des Schnitts $j=\sigma$ überdecken alle Paare auf den $q+1$ übrigen Spalten.

Punkte:

$$P=\{\infty\}\cup(I\times V),\qquad |P|=q^2+q+1.$$

Blöcke (als indizierte Familie, Wiederholungen erlaubt):

- für jede Schnittzeile $s$: $L_s=\{(i,s_i):i\in I\}$;
- für jedes $i\in I$: $G_i=\{\infty\}\cup(\{i\}\times V)$.

Jeder Block hat Größe $q+1$; jedes Paar verschiedener Punkte liegt in wenigstens einem Block. Bezeichne die Zahl der Blöcke durch einen Punkt $p$ mit $\rho(p)$ und die Zahl der Blöcke durch zwei verschiedene Punkte $p,p'$ mit $\lambda(p,p')\ge1$. Definiere $b(p,p')=\lambda(p,p')-1\ge0$.

Für $p=(i,a)$ gilt

$$\rho(p)=1+n_{ji}(\sigma,a)=q+1+\delta_{ji}(\sigma,a),$$

und $\rho(\infty)=q+1$. Insbesondere ist $\eta(p):=\rho(p)-(q+1)\ge0$. Aus der Blockgröße folgt die exakte Identität

$$\sum_{p'\ne p}b(p,p')=q\rho(p)-(|P|-1)=q\eta(p).\tag{3.1}$$

Alle Größen zählen Blockindizes, nicht nur verschiedene Blöcke. Es wird nicht angenommen, dass zwei Blöcke höchstens einen Punkt gemeinsam haben.

### 3.2. Die Transversale von $r$

Setze

$$X=\{\infty\}\cup\{(i,r_i):i\in I\},\qquad |X|=q+2.$$

$|X|$ ist ungerade. Definiere

$$D=D_{j,\sigma}(r):=\sum_{x\in X}\eta(x)=\sum_{i\ne j}\delta_{ji}(\sigma,r_i),$$

$$E=\sum_{\{x,y\}\subset X}b(x,y)\ge0.$$

Für $0\le h\le q+1$ sei $a_h$ die Anzahl der **Blockindizes** mit $h$ Punkten in $X$. Setze

$$o=\sum_{h\ \mathrm{ungerade}}a_h,\qquad T=\sum_{h\ge3}\binom h3 a_h.$$

Anders als in einer projektiven Ebene zählt $T$ ein Tripel mehrfach, falls es in mehreren Blockindizes enthalten ist. Das ist hier beabsichtigt.

### 3.3. Parität durch äußere Punkte, korrigiert um Paarüberschüsse

Für jeden äußeren Punkt $p\notin X$ gilt durch Doppeltzählung

$$\sum_{B\ni p}|B\cap X|=\sum_{x\in X}\lambda(p,x)=|X|+\sum_{x\in X}b(p,x).\tag{3.2}$$

Ist $\sum_x b(p,x)=0$, so ist die rechte Seite ungerade. Dann liegt $p$ in mindestens einem Block mit ungerader Schnittzahl mit $X$. Die Zahl äußerer Punkte, bei denen die Summe positiv ist, ist höchstens

$$\sum_{p\notin X}\sum_{x\in X}b(p,x)=qD-2E,$$

nach (3.1), da jedes Paar innerhalb $X$ zweimal gezählt und abgezogen wird. Es gibt $q^2-1$ äußere Punkte, und jeder ungerade Block enthält höchstens $q$ äußere Punkte. Folglich

$$qo\ge q^2-1-qD+2E.\tag{3.3}$$

Ist die rechte Seite negativ, bleibt die Ungleichung gültig. Keine Ersetzung durch eine unzulässige Gleichheit und keine Begrenzung auf kleine $D$.

### 3.4. Inzidenzidentität mit Überschüssen

Punkt- und Paarzählung liefern

$$\sum_h h a_h=(q+2)(q+1)+D,$$

$$\sum_h h(h-1)a_h=2\binom{q+2}{2}+2E=(q+2)(q+1)+2E.$$

Subtraktion und Isolierung des Terms $h=1$ ergeben

$$a_1=\sum_{h\ge3}h(h-2)a_h+D-2E.\tag{3.4}$$

Für $h\ge3$ gilt wie in R1

$$h(h-2)+\mathbf1_{h\text{ ungerade}}\le4\binom h3.$$

Bei $h=3$ ist dies Gleichheit; für $h\ge4$ ist die Differenz $4\binom h3-h(h-2)=h(h-2)(2h-5)/3\ge8$. Somit

$$o=a_1+\sum_{h\ge3,\ h\ \mathrm{ungerade}}a_h\le4T+D-2E.$$

Kombiniert mit (3.3) erhalten wir

$$4T\ge q-1/q-2D+(2+2/q)E.$$

Da $E\ge0$, genügt die abgeschwächte Fassung

$$\boxed{T\ge\frac{q^2-1}{4q}-\frac{D_{j,\sigma}(r)}2.}\tag{P}$$

Dies ist die robuste Version des Paritätslemmas. Bei $D=E=0$ reproduziert sie die frühere geometrische Ungleichung. Für beliebig große Überschüsse bleibt sie wahr, unter Umständen jedoch lokal leer.

### 3.5. Exakte Interpretation von $T$ als Zeilenübereinstimmungen

Jeder Zusatzblock $G_i$ trifft $X$ in genau zwei Punkten, trägt also null zu $T$ bei. Ein Zeilenblock $L_s$ enthält $|L_s\cap X|=\#\{i\ne j:s_i=r_i\}$ Punkte aus $X$. Deshalb

$$T=\sum_{s:s_j=\sigma}\binom{\#\{i\ne j:s_i=r_i\}}3.\tag{3.5}$$

Da $\sigma\ne r_j$, ist die Anzahl der Übereinstimmungen auf $I$ genau $a(r,s)$ aus (2.4). Auch mehrere gleiche Schnittzeilen werden korrekt mehrfach gezählt. In dieser Herleitung wird keine Aussage über die Zahl *verschiedener* kollinearer Tripel gemacht. Genau die Multiplikität wird später durch globale Überschussbudgets kontrolliert.

## 4. Kopplung aller Schnitte einer Spalte: globale Untergrenze pro Zeile

Fixiere dieselbe Spalte $j$ für alle Zeilen. Für eine Zeile $r$ summiere (P) über die $q-1$ Symbole $\sigma\ne r_j$. Nach (3.5) ist die linke Seite die Summe $\sum_{s:s_j\ne r_j}\binom{a(r,s)}3$. Diese ist höchstens $H(r)$, da $H(r)$ zusätzlich Übereinstimmungen mit anderen Zeilen im eigenen Schnitt enthält.

Für die Fehlerterme gilt durch (2.2) und Nichtnegativität

$$\begin{aligned}
\sum_{\sigma\ne r_j}D_{j,\sigma}(r)&\le\sum_{\sigma\in V}\sum_{i\ne j}\delta_{ji}(\sigma,r_i)\\
&=\sum_{i\ne j}e_i(r_i)\le S(r).
\end{aligned}$$

Damit für **jeden** Zeilenindex $r$:

$$\boxed{H(r)\ge A_q-S(r)/2,\qquad A_q:=\frac{(q-1)(q^2-1)}{4q}.}\tag{4.1}$$

Insbesondere $A_q=(1/4+o(1))q^2$. Der wesentliche Gewinn ist die Addition über $q-1$ Schnitte bei nur einem globalen Fehlerterm $S(r)$, statt $q$ unabhängigen Extraktionsfehlern. Es wird kein Tripelobjekt als neuer Überschuss mehrfach berechnet: $H$ zählt ausdrücklich Zeilenpaare, während §5 und §6 deren mögliche Multiplizität über die wirklichen Budgets kontrollieren.

$H(r)=0$ und $S(r)=0$ wären zugleich unmöglich. Insbesondere gibt es für ungerades $q$ kein solches CA mit $d=0$ (eine Nebenfolgerung); für die nachfolgenden Divisionen gilt also $d>0$. Aus (2.3) folgt zudem: $S(r)=0$ impliziert $H(r)=0$, was (4.1) verletzt. Daher $S(r)>0$ für jede Zeile.

## 5. Erster Abschluss (K1): Einzelspaltenüberschüsse und Hölder

Dies ist ein eigenständiger Abschluss von §§2–4. Sei $\mathcal T_r=\{J:|J|=3,m_J(r)>0\}$, also $|\mathcal T_r|=R(r)$. Aus (2.3) folgt

$$m_{\{i,j,\ell\}}(r)\le (e_i(r)e_j(r)e_\ell(r))^{1/3}.$$

Hölder mit Exponenten $3$ und $3/2$ liefert

$$\begin{aligned}
H(r)&\le\sum_{\{i,j,\ell\}\in\mathcal T_r}(e_i e_j e_\ell)^{1/3}\\
&\le R(r)^{2/3}\left(\sum_{i<j<\ell}e_i e_j e_\ell\right)^{1/3}\\
&\le \frac{S(r)R(r)^{2/3}}{6^{1/3}}.\tag{5.1}
\end{aligned}$$

Letzte Ungleichung: In $S^3=(\sum_i e_i)^3$ kommt jedes Produkt mit drei verschiedenen Indizes genau sechsmal vor, alle übrigen Terme sind nichtnegativ. Für $R(r)=0$ sind beide Seiten null.

Zusammen mit (4.1), Division durch $S(r)>0$:

$$A_q/S(r)\le 1/2+R(r)^{2/3}/6^{1/3}.$$

Mitteln, Cauchy–Schwarz ($\overline{1/S}\ge1/\overline S$) und Konkavität von $x^{2/3}$ ($\overline{R^{2/3}}\le\overline R^{2/3}$) ergeben

$$A_q\le\overline S\left(\frac12+\frac{\overline R^{2/3}}{6^{1/3}}\right).$$

Mit (2.5) folgt die **endliche notwendige Ungleichung**

$$\boxed{A_q\le B_S\left(\frac12+(B_R^2/6)^{1/3}\right).}\tag{K1-fin}$$

Diese ist für alle ungeraden $q\ge3$ und jedes zulässige $d$ gültig, ohne asymptotische Voraussetzung.

### 5.1. Asymptotik und Konstante

Zur unteren Grenzwertaussage genügt es, jede Folge ungerader $q\to\infty$ mit $d=O(q^{6/5})$ zu betrachten. Existiert keine solche Folge, ist K1 trivial. Auf einer solchen Folge gilt $d=o(q^2)$, also (2.6). Ferner $d\to\infty$ (anderenfalls wäre die rechte Seite von K1-fin beschränkt, $A_q\sim q^2/4$ aber nicht). Folglich

$$\frac{q^2}{4}(1+o(1))\le (1+o(1))\frac{d^{5/3}}{54^{1/3}}.$$

Potenzieren mit $3/5$ ergibt

$$d\ge\left((27/32)^{1/5}-o(1)\right)q^{6/5}.$$

Damit K1 (Kandidat C). Numerisch $(27/32)^{1/5}\approx0.96659$. Der Übergang benutzt keine angenommene asymptotische Größenordnung der wahren CAN-Zahl, sondern eine beliebige Folge, auf der ihr normierter Überschuss beschränkt ist.

## 6. Zweiter Abschluss (K2): Paarüberschüsse und gewichtete Dreiecke

Der folgende Schritt ist von §5 algebraisch unabhängig, verwendet K1 nur, um bei der Konstantenrechnung $d/q\to\infty$ festzuhalten. Die Exponentenaussage K2 kann auch ohne K1 durch die Fallunterscheidung $d=O(q)$ hergeleitet werden.

### 6.1. Gewichtetes Dreieckslemma

Seien $w_{ij}=w_{ji}\ge0$ Kantengewichte eines einfachen Graphen auf $k$ Knoten ($w_{ii}=0$), und sei $P_w=\sum_{i<j}w_{ij}$. Sei $\mathcal T$ eine Menge von $R$ verschiedenen Dreiecken, also ungeordneten Dreiermengen von Knoten. Für nichtnegative Zahlen $u_J\le\min_{\{i,j\}\subset J}w_{ij}$ ($J\in\mathcal T$) gilt

$$\boxed{\sum_{J\in\mathcal T}u_J\le\frac{2P_w}{6^{2/3}}R^{1/3}.}\tag{W}\label{W}$$

**Herleitung.** Für ein Dreieck $J=\{i,j,\ell\}$ gilt $u_J\le(w_{ij}w_{j\ell}w_{i\ell})^{1/3}$. Durch Hölder ($3/2,3$) ergibt sich

$$\sum_{J\in\mathcal T}(w_{ij}w_{j\ell}w_{i\ell})^{1/3}\le R^{1/3}\left(\sum_{i<j<\ell}\sqrt{w_{ij}w_{j\ell}w_{i\ell}}\right)^{2/3}.$$

Sei $W$ die reelle symmetrische Matrix mit $W_{ij}=\sqrt{w_{ij}}$ für $i\ne j$ und Diagonale null. Dann

$$\operatorname{tr}(W^3)=6\sum_{i<j<\ell}\sqrt{w_{ij}w_{j\ell}w_{i\ell}},\qquad
\operatorname{tr}(W^2)=2P_w.$$

Für ihre reellen Eigenwerte $\lambda_i$ gilt

$$\operatorname{tr}(W^3)=\sum_i\lambda_i^3\le\sum_i|\lambda_i|^3\le\left(\sum_i\lambda_i^2\right)^{3/2}=(2P_w)^{3/2}.$$

Die letzte Abschätzung ist die übliche Monotonie der $\ell^p$-Normen; elementar auch $\sum|\lambda_i|^3\le (\max|\lambda_i|)\sum\lambda_i^2$. Kombination ergibt (W). Bei $R=0$ gilt (W) direkt. Für $w\in\{0,1\}$ erhält man insbesondere für die Zahl aller Dreiecke in einem Graphen mit $h$ Kanten

$$\#\mathrm{Dreiecke}\le (2h)^{3/2}/6.\tag{6.1}$$

Die Matrix wird über $\mathbb R$ benutzt; dies ist keine Strukturannahme an das Alphabet.

### 6.2. Anwendung auf eine Zeile

Setze $P(r)=\sum_{i<j}\delta_{ij}(r)$. Benutze (W) mit $w_{ij}=\delta_{ij}(r)$, $u_J=m_J(r)$ und $\mathcal T=\mathcal T_r$. (2.3) sichert alle Voraussetzungen. Dann

$$H(r)\le c_0P(r)R(r)^{1/3},\qquad c_0=2/6^{2/3}.\tag{6.2}$$

Doppeltzählung wie zuvor ergibt

$$\overline P=\frac1N\sum_{i<j}\sum_{a,b}(q+\delta_{ij}(a,b))\delta_{ij}(a,b)\le B_P:=\frac{\binom k2 d(q+d)}{N}.\tag{6.3}$$

### 6.3. Asymptotik K2

Betrachte eine beliebige Folge ungerader Ordnungen mit $d=O(q^{9/7})$, sonst ist die untere Grenzwertaussage trivial. Aus K1 folgt $d/q\to\infty$. Alternativ: Unter $d=O(q)$ liefern (4.1), (6.2), (6.3) und die folgende Mittelwertrechnung bereits einen Widerspruch, da dann $\overline P=O(q)$, $\overline R=O(q)$ und $A_q=\Theta(q^2)$. Auf der betrachteten Folge gilt (2.6) und

$$B_P\le(1+o(1))d^2/(2q).$$

Sei $G$ die Menge der Zeilenindizes mit $S(r)\le q^{1/100} B_S$. Nach Markov hat $G$ relative Größe $f=|G|/N\ge1-q^{-1/100}=1-o(1)$. Auf $G$ ist $S(r)=O(q^{9/7+1/100})=o(q^2)$, also gleichmäßig

$$c_0P(r)R(r)^{1/3}\ge H(r)\ge(1/4-o(1))q^2=:A'_q>0.$$

Insbesondere $R(r)>0$ auf $G$. Die Funktion $x\mapsto x^{-1/3}$ ist auf $x>0$ konvex. Mit Mittelwerten über $G$ und Jensen folgt

$$\overline P\ge f\,\overline{P}_G\ge \frac{f A'_q}{c_0}\,\overline{R^{-1/3}}_G\ge \frac{f A'_q}{c_0}(\overline R_G)^{-1/3}\ge \frac{f^{4/3} A'_q}{c_0 B_R^{1/3}}.$$

Letzter Schritt: $\overline R_G\le\overline R/f\le B_R/f$, und negative Potenz kehrt die Ungleichung um. Daher

$$A'_q\le (1+o(1))c_0 B_P B_R^{1/3}\le(1+o(1))\frac{d^{7/3}}{108^{1/3}q}.$$

Mit $A'_q=(1/4-o(1))q^2$ folgt

$$d\ge\left((27/16)^{1/7}-o(1)\right)q^{9/7}.$$

Dies ist K2, Status C. Der Vorfaktor ist $(27/16)^{1/7}\approx1.0776$ (die exakte symbolische Form ist maßgeblich).

## 7. Stärkster Abschluss (K3): Abschneiden der Paarüberschüsse

K2 verliert durch das mögliche Quadrat $d^2$ in $B_P$. Wir behandeln hohe Paarüberschüsse gesondert. Dieser Abschnitt verwendet nur §§2–4 und das gewichtete Dreieckslemma (W) aus §6.1, **nicht** K1 oder K2. Auch wenn eine der dortigen asymptotischen Auswertungen scheitert, bleibt K3 separat prüfbar.

### 7.1. Exakte Zerlegung und zwei Obergrenzen pro Zeile

Sei $b>0$ ein Schwellwert (reell erlaubt). Definiere für einen Zeilenindex $r$

$$w_{ij}^{(b)}(r)=\min(\delta_{ij}(r),b),\qquad P_b(r)=\sum_{i<j}w_{ij}^{(b)}(r),$$

$$h_b(r)=\#\{\{i,j\}:i<j,\ \delta_{ij}(r)>b\}.$$

Zerlege $H$ ohne Doppelzählung in

$$H_\mathrm{klein}(r)=\sum_{|J|=3}\min(m_J(r),b),\qquad
H_\mathrm{groß}(r)=\sum_{|J|=3}(m_J(r)-b)_+,$$

so dass $H=H_\mathrm{klein}+H_\mathrm{groß}$. Hier $x_+=\max(x,0)$.

Für $J\in\mathcal T_r$ ist nach (2.3) $\min(m_J(r),b)\le\min_{\{i,j\}\subset J}w_{ij}^{(b)}(r)$. Daher (W):

$$\boxed{H_\mathrm{klein}(r)\le c_0 P_b(r) R(r)^{1/3}.}\tag{7.1}$$

Ein positiver Summand in $H_\mathrm{groß}$ verlangt $m_J(r)>b$. Nach (2.3) haben dann **alle drei** Paare aus $J$ Überschuss $>b$. Also gehört $J$ zu den Dreiecken des einfachen Graphen mit Kantenmenge $\{\{i,j\}:\delta_{ij}(r)>b\}$. Jeder Summand ist höchstens $d$, da $m_J(r)\le d$. Mit (6.1):

$$\boxed{H_\mathrm{groß}(r)\le \frac d6(2h_b(r))^{3/2}.}\tag{7.2}$$

Dieser Schritt ist entscheidend: Große Multiplikitäten dürfen nicht einzeln mit $d$ multipliziert werden, ohne ihre Kompatibilität in den drei Paarprojektionen zu berücksichtigen. Sie müssen Dreiecke desselben zeilenabhängigen Graphen bilden.

### 7.2. Globale Budgets für $P_b$ und $h_b$

Für jede Zahl $\delta\ge0$ gilt

$$(q+\delta)\min(\delta,b)\le(q+b)\delta.$$

Falls $\delta\le b$ folgt dies aus $q+\delta\le q+b$; sonst aus $b(q+\delta)=qb+b\delta\le q\delta+b\delta$. Ferner

$$(q+\delta)\mathbf1_{\delta>b}\le(1+q/b)\delta,$$

denn für $\delta>b$ gilt $q\le(q/b)\delta$; sonst ist die linke Seite null.

Bei Mittelung über Zeilenindizes erscheint jede Paarzuordnung mit $q+\delta$ Zeilen. Mit (2.1) erhalten wir deshalb

$$\boxed{\overline{P_b}\le B_b:=\frac{(q+b)\binom k2 d}{N},\qquad
\overline{h_b}\le C_b:=\frac{(1+q/b)\binom k2 d}{N}.}\tag{7.3}$$

Insbesondere wird kein Punkt- oder Zeilenüberschuss mehrfach als unabhängige Ressource eingesetzt. Diese Mittelwerte folgen direkt aus dem Überschuss $d$ jeder Paarprojektion.

### 7.3. Endliche notwendige Ungleichung (optional für numerische Anwendung)

Für beliebiges $b>0$, $0<\varepsilon<1/3$ sei $G$ die Menge aller Zeilenindizes mit zugleich

$$S(r)\le B_S/\varepsilon,\quad R(r)\le B_R/\varepsilon,\quad P_b(r)\le B_b/\varepsilon.$$

Nach Markov und der Vereinigungsabschätzung für die drei Ausnahmemengen gilt $|G|/N\ge1-3\varepsilon$. Für $r\in G$ folgt aus (4.1) und (7.1)

$$H_\mathrm{groß}(r)\ge A_q-\frac{B_S}{2\varepsilon}-c_0B_b B_R^{1/3}\varepsilon^{-4/3}=:L.$$

Setze $L_+=\max(L,0)$. (7.2) erzwingt auf $G$ für $d>0$

$$h_b(r)\ge\frac12(6L_+/d)^{2/3}.$$

Mittelung und (7.3) geben die exakte notwendige Bedingung

$$\boxed{C_b\ge\frac{1-3\varepsilon}{2}\left(\frac{6L_+}{d}\right)^{2/3}.}\tag{K3-fin}$$

Die Bedingung ist bei $L\le0$ trivial, bleibt aber korrekt. Das ist ein endlicher Ausdruck ohne geometrische Existenzannahme. Für die asymptotische Auswertung genügt eine feste Wahl der Parameter als Funktionen von $q$; eine numerische Optimierung ist nicht erforderlich und wurde nicht vorgenommen.

### 7.4. Asymptotische Auswertung: Exponent $7/5$

Betrachte eine beliebige Folge ungerader $q\to\infty$ mit $d=O(q^{7/5})$. Auf einer Folge mit $d/q^{7/5}\to\infty$ ist K3 trivial. Für die betrachtete Folge wählen wir

$$b=q^{21/20},\qquad \varepsilon=q^{-1/100}.$$

Für hinreichend großes $q$ liegt $\varepsilon<1/3$. Die Wahl ist nicht als optimale endliche Schwelle gemeint; benötigt werden $b/q\to\infty$ und hinreichend langsames Wachstum. Aus $d=O(q^{7/5})=o(q^2)$ folgen (2.6) und (7.3). Insbesondere

$$B_S=O(q^{7/5}),\qquad B_R=O(q^{7/5}),\qquad B_b=O(q^{29/20}),$$

denn $(q+b)\binom{k}{2}/N=O(q^{1/20})$. Außerdem

$$C_b=(1+o(1))\frac d{2q},\tag{7.4}$$

weil $q/b=q^{-1/20}\to0$, $\binom{k}{2}\sim q^2/2$ und $N=q^3+d\sim q^3$. Die beiden Fehlerterme in $L$ erfüllen

$$\frac{B_S}{2\varepsilon}=O(q^{141/100})=o(q^2),$$

$$c_0 B_b B_R^{1/3}\varepsilon^{-4/3}
=O(q^{29/20+7/15+1/75})=O(q^{193/100})=o(q^2).$$

Die Exponentenrechnung: $29/20=1.45$, $7/15=0.4666\ldots$, $1/75=0.0133\ldots$, Summe $1.93$. Damit

$$L_+=L=(1/4-o(1))q^2>0.$$

K3-fin liefert mit $1-3\varepsilon=1-o(1)$ und (7.4):

$$ (1+o(1))\frac d{2q}\ge \frac{1-o(1)}2\left(\frac{(3/2-o(1))q^2}{d}\right)^{2/3}.$$

Multipliziere mit $2q$, fasse die positiven Faktoren $1+o(1)$ zusammen und erhebe zur dritten Potenz:

$$\frac{d^3}{q^3}\ge (1-o(1))\frac{9q^4}{4d^2}.$$

Multiplikation mit $d^2q^3$ ergibt

$$d^5\ge(9/4-o(1))q^7,$$

folglich

$$\boxed{d\ge\bigl((9/4)^{1/5}-o(1)\bigr)q^{7/5}.}$$

Damit K3. Formal zur Grenzwertaussage: Wäre der behauptete untere Grenzwert falsch, gäbe es eine Folge ungerader $q\to\infty$ mit $d=\Delta_q$ und einem beschränkten Verhältnis $d/q^{7/5}$, das durch eine feste positive Konstante unter $(9/4)^{1/5}$ bleibt. Auf genau dieser Folge gilt die vorstehende Rechnung und liefert den Widerspruch. Der Beweis macht keine Aussage, dass $d$ tatsächlich $O(q^{7/5})$ sei.

**Relevanz:** K3 wäre eine superlineare allgemeine Untergrenze für R1 mit Exponent $1.4$. Sie gilt insbesondere auch für ungerade Primzahlpotenzen und für nichtdesarguessche Fälle; sie benötigt die Existenz einer projektiven Ebene überhaupt nicht. Die Lücke zu allgemeinen asymptotischen Obergrenzen bleibt groß. Aus der Kopplung folgt kein Beweis für einen Exponenten $3/2$ oder $2$. Neuheit ist offen.

## 8. Rechnerische Kontrollen (A nur für die Rechnungen)

### 8.1. Kleine und mittlere Ordnungen: K1-fin

Als zusätzlicher Kontrollwert wurde K1-fin mit exakter rationaler Arithmetik für ausgewählte ungerade $q$ ausgewertet. Für $d>0$ lässt sich die Ungleichung ohne Rundungsfehler entscheiden: Setze $x=A_q/B_S-1/2$. Dann gilt K1-fin genau dann, wenn $x\le0$ oder $6x^3\le B_R^2$. Sowohl $B_S$ als auch $B_R$ wachsen streng mit $d>0$; daher kann der kleinste zulässige ganzzahlige Wert per Bisektion gefunden werden. Die Monotonie von $d(q^2+d)/(q^3+d)$ folgt etwa durch Ableiten (Zähler der Ableitung $q^5+2dq^3+d^2>0$), diejenige von $d/(q^3+d)$ ebenso. Der Vergleich benutzt R1b und berücksichtigt BR-CA bei 21/33 separat.

| q | R1b | K1-fin | Maximum aus R1b, K1-fin und ggf. BR-CA |
|---:|---:|---:|---:|
| 7 | 11 | 5 | 11 |
| 9 | 17 | 8 | 17 |
| 11 | 17 | 11 | 17 |
| 13 | 23 | 14 | 23 |
| 15 | 23 | 18 | 23 |
| 17 | 29 | 21 | 29 |
| 19 | 29 | 25 | 29 |
| 21 | 35 | 29 | 42 |
| 23 | 35 | 33 | 35 |
| 25 | 41 | 37 | 41 |
| 31 | 47 | 49 | 49 |
| 33 | 53 | 54 | 66 |
| 49 | 77 | 91 | 91 |
| 101 | 155 | 229 | 229 |
| 251 | 377 | 710 | 710 |
| 1001 | 1505 | 3815 | 3815 |
| 10001 | 15005 | 60910 | 60910 |

Die Tabelle ist lediglich eine Rechenkontrolle. K3 ist asymptotisch deutlich stärker, aber sein hier benutzter finite-Ausdruck hat durch die Markov-Verluste keine behauptete Verbesserung bei diesen kleinen Ordnungen. Keine Einreichung und keine Optimierung von Zellen. Die Werte der letzten Spalte für 1001 und 10001 beziehen sich nur auf das Maximum der beiden Formeln; es wurde keine vollständige Untersuchung der Existenz von Ebenen für diese großen zusammengesetzten Ordnungen vorgenommen.

```python
from fractions import Fraction as F
from math import comb

def k1_ok(q, d):
    if not d:
        return False
    n = q**3 + d
    k = q + 2
    S = F(k*d*(q*q+d), n)
    R = F(2*comb(k,3)*d, n)
    A = F((q-1)*(q*q-1), 4*q)
    x = A/S - F(1,2)
    return x <= 0 or 6*x**3 <= R**2

def k1_bound(q):
    lo, hi = 0, q**3
    assert k1_ok(q,hi)
    while hi-lo > 1:
        m = (lo+hi)//2
        if k1_ok(q,m):
            hi = m
        else:
            lo = m
    return hi

def r1b(q):
    L = (q+3)//4
    B = comb(q+1,3)
    Q = q*q*(q-1)
    return min(2*q, (Q*L+B-L-1)//(B-L))

for q in [7,9,11,13,15,17,19,21,23,25,31,33,49,101,251,1001,10001]:
    print(q, r1b(q), k1_bound(q),
          max(r1b(q), k1_bound(q), 2*q if q in (21,33) else 0))
```

### 8.2. Kontrollen an erzeugten Arrays mit wiederholten Zeilen

Ein unabhängiger kurzer Rechenschritt erzeugte für $q=3,5,7$ jeweils ein gültiges (nicht optimiertes) CA durch zufällige Startzeilen und Ergänzen fehlender Tripel. Danach wurden absichtlich fünf Zeilenkopien hinzugefügt. Überprüft wurden jede Tripelüberdeckung, die lokalen Paritätsabschätzungen (P) in einer fixierten Spalte für alle Zeilen und alle anderen Symbole, die Marginalschranken (2.3), (4.1), (5.1), die beiden Teilabschätzungen (7.1)/(7.2) bei $b=q+1$ sowie die globalen Mittelwertbudgets (2.5), (7.3). Alle Prüfungen bestanden; die Rechnungen waren ganzzahlig oder rational, keine numerische Toleranz.

```text
q=3, N=82, d=55, row checks=82, local slice checks=164: OK
q=5, N=453, d=328, row checks=453, local slice checks=1812: OK
q=7, N=1484, d=1141, row checks=1484, local slice checks=8904: OK
```

Diese Tests sind nur Regressionstests für Vorzeichen, Multiplizitäten und Formeln. Bei den hohen Überschüssen sind viele lokale Untergrenzen schwach; die Tests ersetzen keine Beweiskontrolle und belegen keinen asymptotischen Exponenten. Reproduktionscode folgt im Anhang.

## 9. Prüfliste für Claude und Einordnung des Resultats

1. **BR-CA:** Ist die Anwendung des Füredi-Satzes für $q^2+1$ Schnittzeilen durch die abgenommene R1-Kette gedeckt? Prüfe die Fälle 21/33 gegen Bruck–Ryser S. 88. Dieser Zusatz ist eine getrennte Gegenlese von Claudes Aussage.
2. **Hauptscharnier:** §3.1–3.4. Prüfe insbesondere $\sum_{p'\ne p}b(p,p')=q\eta(p)$, das Vorzeichen von $D-2E$ in (3.4), die äußere Punktzahl und die Zählung mit Blockmultiplizität. (P) muss auch für Schnitte mit weit mehr als einer Zusatzzeile gelten. Es darf keine projektive Ebene stillschweigend benutzt werden.
3. **Kopplung:** §3.5–4. Prüfe, dass für $\sigma\ne r_j$ die Summe über Schnittzeilen genau der betreffenden Teilsumme von $H(r)$ entspricht und dass $\sum_\sigma\delta_{ji}(\sigma,r_i)=e_i(r_i)$ exakt ist. Das ist die Stelle, an der der lineare geometrische Verlust pro Schnitt zu einer quadratischen Multiplikität pro Zeile wird.
4. **Budget:** §2. Prüfe, dass $R$ im Unterschied zu $H$ nur wiederholte Objekte zählt, und dass $m_J(r)\le\delta_{ij}(r)$ für **jedes** der drei Paare folgt. Die Summe aller $m_J$ in einer festen Tripelprojektion ist $d$, nicht $qd$. Zeileninzidenzen eines wiederholten Objekts sind $m+1\le2m$.
5. **K1:** §5. Hölder, Faktor 6, Division durch positives $S(r)$, Jensen/Cauchy, asymptotische Konstante. K1-fin sollte als eigenes endliches Ergebnis geprüft werden.
6. **K2:** §6. Dreieckslemma (W), Faktor $6^{2/3}$, Jensen über die gute Zeilenmenge, $d/q\to\infty$. (W) separat prüfen; es ist auch Grundlage von K3.
7. **K3:** §7. Hohe Tripel erzwingen alle drei hohen Paarüberschüsse. Die Zeilenmittel in (7.3) müssen mit $q+\delta$ und nicht mit $q$ gewichtet werden. Kontrolle der Markov-Vereinigungsabschätzung, der Schwellwerte $b,\varepsilon$, der beiden Fehlerexponenten und des Faktors $9/4$. Prüfung des Grenzwertarguments unabhängig von K1/K2.
8. **Status:** Erst nach unabhängiger Gegenlese entscheiden, welche der drei Aussagen auf B angehoben werden kann. Kein Neuheitsanspruch; die noch ausstehende Literaturkarte kann stärkere bekannte Aussagen enthalten.

**Vorschlag für die R1-Anzeigetafel nach erfolgreicher Abnahme:**

| Zeile | Kandidat | Beleg bis Abnahme |
|---|---|---|
| Untergrenze bei Nichtexistenz einer Ebene | $\Delta_q\ge2q$ | Gegenlese von Claudes Zusatz: kein Fehler; Bruck–Ryser/Füredi als Literatur |
| Allgemeine Untergrenze, robustes Paritätslemma und Kopplung | $\Delta_q\ge((9/4)^{1/5}-o(1))q^{7/5}$ | **C** (K3, §§2–4, 6.1, 7) |
| Rückfallpositionen | K2 ($9/7$), K1 ($6/5$) | **C** (separat prüfbar) |

**Offen:** Die tatsächliche Ordnung von $\Delta_q$, bessere Obergrenzen, Neuheit, stärkere Exponenten, mögliche Stabilitätsaussagen. Die hier entwickelte Methode koppelt sämtliche Schnitte einer Spalte und die Marginalbudgets über andere Spalten. Sie klassifiziert keine Paare kompatibler projektiver Ebenen. Das wäre ein anderer möglicher späterer Ansatz; in diesem Auftrag nicht verfolgt.

## Literatur und Abhängigkeiten

1. C. J. Colbourn, G. Kéri, P. P. Rivas Soriano, J.-C. Schlage-Puchta, *Covering and radius-covering arrays: Constructions and classification*, Discrete Applied Mathematics 158 (2010), 1158–1180. [DOI](https://doi.org/10.1016/j.dam.2010.03.008), [Preprint](https://old.sztaki.hu/~keri/arrays/Colbourn_Keri_Rivas-Soriano_Schlage-Puchta.pdf), Thm. 8.1, S. 23–24 des Preprints. Die OA-Extraktion wurde im vorherigen R1-Dokument vollständig ausgeschrieben. Hier nur für BR-CA benötigt; K1–K3 benutzen eine allgemeinere Paarüberdeckung.
2. Z. Füredi, *A projective plane is an outstanding 2-cover*, Discrete Mathematics 74 (1989), 321–324, [DOI](https://doi.org/10.1016/0012-365X(89)90143-X), [Autoren-PDF](https://www.renyi.hu/~furedi/PUBS3/furedi_085_A-projective-plane-is-an-outstanding-2-cover.pdf), Thm. 2.1, S. 322. Im R1-Auftrag im Original nachgesehen. Nur BR-CA, nicht K1–K3.
3. R. H. Bruck, H. J. Ryser, *The Nonexistence of Certain Finite Projective Planes*, Canadian Journal of Mathematics 1 (1949), 88–93. [DOI](https://doi.org/10.4153/CJM-1949-009-2). Thm. 1, S. 88, in diesem Auftrag im Originalseitenbild nachgesehen. Nur die Beispiele zu BR-CA.
4. `R1-CKRS-ungerade-sekanten-2026-12-03.md`, §§2–4, R1a/R1b, und die vom Auftraggeber mitgeteilte positive Gegenlese. Ausgangspunkt für die Paritätsrechnung. Die aktuelle Gegenlesedatei war im abrufbaren Repo-Stand nicht sichtbar; ihr Urteil wurde nicht als eigene Lesung ausgegeben.
5. `docs/fernziel/FERNZIEL.md`, [abrufbarer main 9879d96](https://github.com/Justus42/covering-arrays-theory/blob/9879d96b7b9849c932912ac0f44227569adba417/docs/fernziel/FERNZIEL.md), R1/Teilfrage 2.

Für K1–K3 wurden nur elementare Zählungen, Hölder, Jensen, Markov, Cauchy–Schwarz und reelle symmetrische Matrizen verwendet. Keine spezielle externe finite-geometrische Aussage wird dafür als Blackbox benötigt. Diese Feststellung ist keine Behauptung, dass dieselbe Methode nicht bereits in der Literatur vorkommt.

## Anhang: ausgeführter Kontrollcode zu §8.2

```python
from itertools import combinations, product
from collections import Counter
from fractions import Fraction as F
from math import comb
import random

# Generate reproducible examples, not optimal arrays; append repeated rows.
def make_ca(q):
    rng=random.Random(3100+q); k=q+2
    J=list(combinations(range(k),3))
    rows=[tuple(rng.randrange(q) for _ in range(k)) for _ in range(2*q**3)]
    for inds in J:
        seen={tuple(r[i] for i in inds) for r in rows}
        for u in product(range(q),repeat=3):
            if u not in seen:
                r=[rng.randrange(q) for _ in range(k)]
                for i,x in zip(inds,u):r[i]=x
                rows.append(tuple(r))
    return rows+[rows[0]]*3+[rows[-1]]*2

def check(q,rows):
    k=q+2; N=len(rows); d=N-q**3
    I=list(range(k)); J2=list(combinations(I,2)); J3=list(combinations(I,3))
    C1={i:Counter(r[i] for r in rows) for i in I}
    C2={J:Counter(tuple(r[i] for i in J) for r in rows) for J in J2}
    C3={J:Counter(tuple(r[i] for i in J) for r in rows) for J in J3}
    assert all(len(c)==q**3 for c in C3.values())
    E=lambda r,i:C1[i][r[i]]-q*q
    D=lambda r,i,j:C2[tuple(sorted((i,j)))][tuple(r[l] for l in sorted((i,j)))]-q
    A=F((q-1)*(q*q-1),4*q)
    totals=Counter(); local=0
    for r in rows:
        S=sum(E(r,i) for i in I)
        ms={J:C3[J][tuple(r[i] for i in J)]-1 for J in J3}
        H=sum(ms.values()); R=sum(m>0 for m in ms.values())
        assert H>=A-F(S,2)
        assert 6*H**3<=R**2*S**3
        b=q+1 # finite test of arbitrary clipping threshold
        P=sum(min(D(r,i,j),b) for i,j in J2)
        h=sum(D(r,i,j)>b for i,j in J2)
        L=sum(min(m,b) for m in ms.values()); U=H-L
        assert 36*L**3<=8*P**3*R
        assert 36*U**2<=d*d*(2*h)**3
        for J,m in ms.items():
            assert all(m<=E(r,i) for i in J)
            assert all(m<=D(r,i,j) for i,j in combinations(J,2))
        # Compute cross-slice parity bound directly for one fixed column.
        j=0
        HH=0
        for sig in range(q):
            if sig==r[j]:continue
            Dsig=sum(C2[(j,i)][(sig,r[i])]-q for i in I if i!=j)
            T=sum(comb(sum(s[i]==r[i] for i in I if i!=j),3) for s in rows if s[j]==sig)
            assert T>=F(q*q-1,4*q)-F(Dsig,2)
            HH+=T;local+=1
        assert H>=HH
        totals.update(S=S,R=R,P=P,h=h,H=H)
    assert totals['S']<=k*d*(q*q+d)
    assert totals['R']<=2*comb(k,3)*d
    assert totals['P']<=(q+b)*comb(k,2)*d
    assert F(totals['h'])<= (1+F(q,b))*comb(k,2)*d
    print(f'q={q}, N={N}, d={d}, row checks={N}, local slice checks={local}: OK')
for q in (3,5,7):check(q,make_ca(q))

```
