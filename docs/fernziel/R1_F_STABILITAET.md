# R1-F – Stabilität des Reinheitslemmas: Zielform und Gegenzeugen

**Status C.** ChatGPT, 05.12.2026. Abnahme ausschließlich Claude. Ein Durchgang, Abbruch nach Stufe 0 gemäß Auftrag. Kein Neuheitsanspruch, keine Repository- oder Tafeländerung.

## 0. Ergebnis und Lesestand

**Negativbefund für den beauftragten Stabilitätsweg, kein neuer Exponent.** Eine unmittelbar exponentenwirksame Größe ist die nach Symbolüberschuss gewichtete mittlere Restkonzentration

$$P=\frac{1}{kd}\sum_{j,\sigma}e_j(\sigma)\left(e_j(\sigma)-\frac{\tau_j(\sigma)}{k-1}\right).$$

Ein Satz $P=O(d/q^\theta)$ für ein festes $\theta>4/5$ wäre hinreichend für eine Verbesserung von K3. Insbesondere wäre $P=O(d/q)$ hinreichend für die Ordnung $q^{3/2}$. Die beiden vorhandenen Zeugen $W_q,W'_q$ sind mit der letzteren Zielform aber verträglich. Nach dem ausdrücklich vorgegebenen Gate ist dies kein freigegebener Ansatz für Stufe 1. Das schwächere, in Stufe 1 vorgeschlagene Stabilitätslemma $e\le C\tau+c$ würde zudem nicht die erforderliche Kontrolle von $P$ liefern: selbst mit dieser Bedingung lässt die erweiterte Projektionsrelaxation Restkonzentration $P=\Theta(d)$ zu (F4). Diese letzte Aussage ist **keine** Widerlegung eines Satzes über echte zeilenminimale Arrays.

Wichtige logische Unterscheidung: Die Verträglichkeit mit einem Zeugen bei $d\asymp q^{3/2}$ widerlegt nicht die Möglichkeit, eine Untergrenze der Ordnung $q^{3/2}$ zu beweisen. Sie erfüllt lediglich das vom Auftraggeber gewählte Abbruchkriterium. Eine Behauptung, dass alle denkbaren Stabilitätsbeweise unmöglich seien, folgt nicht. Stufe 1 und Stufe 2 wurden nicht begonnen; die bedingte Exponentenrechnung gehört zur Zielform in Stufe 0.

**Quellenstand:** `Justus42/covering-arrays-theory`, `main @ f856f0ed477e3a20c0c0f388b6b9478113e96c10`. PR #159 gemergt, Merge gleich diesem Commit. Nur Lesezugriff. Gelesen:

- [R1_E_SCHWERE_ZELLEN.md](https://github.com/Justus42/covering-arrays-theory/blob/f856f0ed477e3a20c0c0f388b6b9478113e96c10/docs/fernziel/R1_E_SCHWERE_ZELLEN.md), insbesondere E1, E3, E4, E6, E7, auch E2 für den Anhäufungszeugen.
- [R1_E_GEGENLESE_CLAUDE.md](https://github.com/Justus42/covering-arrays-theory/blob/f856f0ed477e3a20c0c0f388b6b9478113e96c10/docs/fernziel/R1_E_GEGENLESE_CLAUDE.md), vollständig. E1/E3/E5 abgenommen B, E4/E6/E7 nicht sämtlich vollständig geprüft; keine Hochstufung hier.
- [R1_C_STREUUNG.md](https://github.com/Justus42/covering-arrays-theory/blob/f856f0ed477e3a20c0c0f388b6b9478113e96c10/docs/fernziel/R1_C_STREUUNG.md), §4, insbesondere S2-Integral, S2-LP, S2-M.

Belegart **Herleitung C**: ausgeschrieben zur Gegenlese, nicht selbst abgenommen. **Rechnung**: tatsächlich ausgeführte endliche Zählung, nicht Beleg für einen allgemeinen Satz. **D**: Einschätzung oder markierte Lücke.

## 1. (F1) Exakte Zielform aus den Tripelbudgets (Herleitung C)

### 1.1 Quantoren und Notation

Sei $q\ge3$ ungerade ganzzahlig, $k=q+2$ und $A$ ein echtes CA mit $N=q^3+d$ indizierten Zeilen, Stärke 3. Im beauftragten Rahmen ist $A$ **zeilenminimal** (keine einzelne Zeile entfernbar), nicht notwendigerweise von minimaler Kardinalität. Für den asymptotischen Teil betrachten wir Folgen solcher Arrays mit $q\to\infty$ und $d=o(q^2)$. Die nachfolgenden endlichen Zählidentitäten selbst benötigen weder Zeilenminimalität noch Ungeradheit (außer bei Verwendung von (4.1)). Wegen der bekannten Nichtexistenz eines OA in ungerader Ordnung ist $d>0$.

Schreibe $m_J(u)=n_J(u)-1\ge0$ für jede Dreiermenge $J$ und jede Symbolzuordnung $u$. $e_j(\sigma)=n_j(\sigma)-q^2$, $\delta_{ji}(\sigma,a)=n_{ji}(\sigma,a)-q$. Fixiere einen Schnitt $(j,\sigma)$, setze $e=e_j(\sigma)$ und

$$D_i=\max_a\delta_{ji}(\sigma,a),\quad \tau=\sum_{i\ne j}(e-D_i),\quad h=e-\frac{\tau}{k-1}=\frac{1}{k-1}\sum_{i\ne j}D_i.$$

Dies gilt je Schnitt, auch für $e=0$ (dann $h=\tau=0$). Es gilt $0\le h\le e$. Die Bezeichnung $h$ hier ist die mittlere maximale Paarzellenmasse, **nicht** der Schnittzahlparameter aus E3. Definiere $P=(kd)^{-1}\sum_{j,\sigma} e_j(\sigma)h_j(\sigma)$. Da $\sum_{j,\sigma}e_j(\sigma)=kd$, ist $P$ ein gewichteter Mittelwert und $P\le M$.

### 1.2 Zweites Moment statt rohem Maximum

Für jedes Paar $i,l\ne j$, $i\ne l$, besitzt die Matrix $m_{jil}(\sigma,a,b)$ nichtnegative Einträge, Summe $e$, Zeilen- bzw. Spaltenrandsummen $\delta_{ji}(\sigma,a)$ bzw. $\delta_{jl}(\sigma,b)$. Jeder Eintrag ist daher höchstens $\min(D_i,D_l)$. Folglich

$$\sum_{a,b}m_{jil}(\sigma,a,b)^2\le e\min(D_i,D_l)\le \frac e2(D_i+D_l).$$

Summiere zunächst über die ungeordneten Paare $i,l\ne j$: jeder $D_i$ erscheint genau $k-2$ Mal. Summiere dann über $j,\sigma$: jedes Quadrat einer Dreierzuordnung wird genau dreimal gezählt, einmal je Spalte des Tripels. Damit

$$3\sum_{J,u}m_J(u)^2\le\frac{k-2}{2}\sum_{j,\sigma}e_j(\sigma)\sum_{i\ne j}D_i.$$

Also

$$\boxed{\sum_{J,u}m_J(u)^2\le \binom{k}{3}dP.}\tag{F1a}$$

Dies ist eine exakte obere Schranke, keine Gleichsetzung verschiedener Tripel oder Zeilen. Der über Zeilenindizes gemittelte Wert der bekannten Statistik $H(r)=\sum_J m_J(r|_J)$ ist exakt

$$\overline H=\frac{1}{N}\sum_{J,u}(1+m_J(u))m_J(u)=\frac{\binom{k}{3}d+\sum_{J,u}m_J(u)^2}{N}.$$

Zusammen mit (F1a), der bekannten Zeilenungleichung $H(r)\ge A_q-S(r)/2$ aus (4.1) und dem Mittelwertbudget $\overline S\le B_S$ folgt

$$\boxed{A_q\le \frac{B_S}{2}+\frac{B_R}{2}(1+P).}\tag{F1b}$$

Dabei $A_q=(q-1)(q^2-1)/(4q)$, $B_S=kd(q^2+d)/N$, $B_R=2\binom{k}{3}d/N$ wie in S2-M. Die Halbierung vor $B_R$ beruht auf der exakten Identität für das zweite Moment und nicht auf einem neuen geometrischen Lemma. Die Herleitung benötigt nur die ≤3-Marginalen und (4.1); sie behauptet gerade keinen Durchbruch der bisherigen Relaxation.

Bei $d=o(q^2)$ ist $B_S=(1+o(1))d=o(q^2)$, $B_R=(1/3+o(1))d$, $A_q=(1/4+o(1))q^2$. Folglich

$$d(1+P)\ge(3/2-o(1))q^2,$$

und weil $d=o(q^2)$,

$$\boxed{dP\ge(3/2-o(1))q^2.}\tag{F1c}$$

Dies ist stärker als die bloße Konsequenz $Md\ge(3/4-o(1))q^2$, aber ohne eine neue obere Schranke an $P$ kein neuer Untergrenzenexponent. Insbesondere ist $P\le M$ allein nicht hinreichend.

## 2. (F2) Expliziter Zielkorridor (bedingte Herleitung C)

Eine hinreichende **punktweise** Zielform lautet: Es gibt absolute Konstanten $C>0$ und festes $\theta>4/5$, so dass in jeder Folge echter zeilenminimaler CAs im oben genannten Regime für alle hinreichend großen $q$ und **jeden** Schnitt $(j,\sigma)$

$$\boxed{e_j(\sigma)-\frac{\tau_j(\sigma)}{q+1}\le C\frac{d}{q^\theta}.}\tag{Z_\theta}$$

Schwächer und für denselben Zweck ausreichend ist die gewichtete Form

$$\sum_{j,\sigma}e_j(\sigma)\left(e_j(\sigma)-\frac{\tau_j(\sigma)}{q+1}\right)\le C\frac{kd^2}{q^\theta}.\tag{Z'_\theta}$$

Die Konstanten dürfen nicht mit $q,d$ oder dem Schnitt wachsen. Beide Formen implizieren $P\le Cd/q^\theta$. Aus F1c folgt dann bedingt

$$d\ge\left(\sqrt{3/(2C)}-o(1)\right)q^{1+\theta/2}.$$

Für $\theta=4/5$ ist der Exponent 7/5; für $4/5<\theta<1$ ein echter Gewinn; für $\theta=1$ genau 3/2; für $\theta>1$ mehr als 3/2. Allgemeiner liefert $P\le C d^\alpha q^\beta$ mit $\alpha\ge0$ den Exponenten $(2-\beta)/(1+\alpha)$, also einen Gewinn bei $\beta<3/5-7\alpha/5$. Diese Sätze sind ausschließlich **Implikationen**, die Zielungleichungen selbst sind nicht bewiesen.

Die relevante Unreinheit müsste folglich quantitativ bis auf einen Rest $h$ kontrolliert werden. Für (Z_1) heißt das $\tau\ge(q+1)(e-Cd/q)$, wo die rechte Seite positiv ist. Die vorgeschlagene Stabilitätsform $e\le C\tau+c$ besagt dagegen nur $\tau\ge(e-c)/C$ und damit $h\le e-(e-c)/(C(q+1))$. Das spart bei großen $e$ im Wesentlichen nur einen relativen Anteil $O(1/q)$. Sie ist **nicht** algebraisch gleichwertig mit (Z_1); insbesondere kontrolliert sie keine Summe $\sum e^2$ und keine schwere Restmasse $\sum eh$.

## 3. (F3) Pflichtprüfung von Z an den beiden Zeugen (Herleitung C)

### 3.1 W_q (rein)

Setze $m=\lceil4\sqrt q\rceil$, $d_0=qm$. Alle Schnitte des Ausgangszeugen haben exakt $e=m$, $\tau=0$, $h=m$. Also $P=m=d_0/q$. Damit gilt (Z_1) **mit C=1**, ebenso die gewichtete Form. Für jedes $\theta\le1$ sind beide Ziele mit diesem Zeugen verträglich. Für $\theta>1$ wächst $h/(d_0/q^\theta)=q^{\theta-1}$ ohne Schranke, also wird diese stärkere Zielform verletzt. Letztere würde bereits eine Überschreitung der 3/2-Barriere erfordern und ist nicht bewiesen.

Der einfache Stabilitätssatz $e\le C\tau+c$ mit absoluten Konstanten scheitert an W_q für jedes feste $c$. E3/E5 erklären bereits, warum die reine ganzzahlige Realisierung unmöglich ist. W_q ist dennoch fraktional zulässig. Selbst eine naive fraktionale Minimalitätsforderung, dass jedes Trägerwort an einem engen Tripel (Multiplizität genau 1) beteiligt ist, gilt für hinreichend große q: jedes Wort besitzt drei Einzelpositionen mit verschiedenen Symbolen. Die zugehörige nichtkonstante Dreierzuordnung trägt Gesamtmasse 1. Diese Eigenschaft darf nicht mit dem Vorhandensein einer einzigen ganzzahligen Zeile verwechselt werden.

### 3.2 W'_q (S2-Integral)

Zu W_q werden $2d_0$ ganze Zeilen aus seinem Träger hinzugefügt. Jede Paarzelle erhält höchstens neun zusätzliche Treffer. Schreibe $u_j(\sigma)$ für die Anzahl dieser Zusatzzeilen im Schnitt. Dann exakt

$$d'=3qm,\quad e=m+u,\quad m\le D_i\le m+9,\quad m\le h\le m+9.$$

Die Schranke an $D_i$ nutzt den fortbestehenden diagonalen Ausgangsüberschuss und die Neunerschranke auf **alle** zusätzlichen Paarzellen. Sie ist unabhängig von der Größe des einzelnen $u$. Somit $P\in[m,m+9]$. (Z_1) gilt für hinreichend große q sogar mit $C=1$ (da $d'/q=3m$). (Z'_1) gilt ebenfalls. Alle Formen mit $\theta\le1$ sind verträglich; für $\theta>1$ ist bereits $P\ge m$ unvereinbar mit $P\le Cd'/q^\theta$.

Die älteren LP+-Bedingungen und die wachsende Halbmasse-Breite bleiben nach S2-Integral/S2-LP erfüllt. Es ist nicht erforderlich, eine konkrete große Stichprobe auszurollen, da die hier benötigten Aussagen für jede dort garantierte Liste gelten.

**Gate:** Schon der reine W_q und ebenso W'_q erfüllen das auf einen Gewinn bis 3/2 gerichtete Ziel. Der Auftrag fordert ausdrücklich Abbruch bei dieser Verträglichkeit. Das ist der erste Abbruchgrund. Es bleibt logisch möglich, (Z_1) durch einen anderen Beweis zu zeigen. Die Zeugen können eine solche Verbesserung auf 3/2 nicht widerlegen, weil ihre eigenen Überschüsse von Ordnung $q^{3/2}$ sind. Sie verbieten dagegen eine Verbesserung *über* 3/2 innerhalb der gesamten alten Relaxation.

## 4. (F4) Weshalb e ≤ Cτ+c auch als Zwischenlemma nicht reicht (Herleitung C)

Dieser Abschnitt ist die Prüfung der Anhäufungszeugen aus E1/E2 innerhalb Stufe 0. Er entwickelt keinen Projektor-Stabilitätsbeweis.

### 4.1 Gleichmäßig gestreute Zusatzlast ist mit S2-Integral vereinbar

Für den Vergleich des lokalen Stabilitätsziels mit W'_q darf eine Liste mit zusätzlich $m\le u_j(\sigma)\le3m$ für alle Schnitte gewählt werden. Existenz: Bei den unabhängigen Ziehungen in S2-Integral hat jede einzelne Symbolzelle Trefferwahrscheinlichkeit exakt $1/q$ (gleichmäßige Einspaltenmarginalen von W_q), also $u\sim\mathrm{Bin}(2qm,1/q)$ mit Erwartung $2m$. Die üblichen binomialen Chernoff-Abschätzungen (aus Markov für $\exp(\pm t u)$ und $1+x\le \exp x$) liefern

$$\Pr(u<m\text{ oder }u>3m)\le 2\exp(-m/6).$$

Über die $kq$ Schnitte ist die Fehlerwahrscheinlichkeit $o(1)$. Die Wahrscheinlichkeit einer Paarzelle mit mindestens zehn Zusatztreffern ist nach S2-b ebenfalls $O(q^{-1})$. Die Vereinigungsabschätzung beider Fehlerarten ist kleiner als 1 für hinreichend große q. Also können beide Bedingungen gleichzeitig erfüllt werden. Es wird keine Ausrollung dieser großen Liste behauptet.

Für diese Wahl gilt in jedem Schnitt von W'_q $2m\le e\le4m$, $\tau=(k-1)(e-h)\ge(k-1)(m-9)$. Somit $e/\tau=O(1/q)$ gleichmäßig. W'_q erfüllt den vorgeschlagenen Satz $e\le C\tau+c$ für **jedes** feste $C>0$ und $c\ge0$ bei hinreichend großem q, obwohl $P\asymp\sqrt q$ erhalten bleibt.

### 4.2 Dieselbe Bedingung erlaubt sogar P=Θ(d) in der erweiterten Relaxation

Fixiere beliebiges $C>0$. Wähle eine feste Zahl $0<\varepsilon<\min(1/2,C/2)$ und füge dem eben gewählten W'_q genau $p=\lfloor\varepsilon qm\rfloor$ Kopien eines Trägerwortes $r$ hinzu. Der neue Überschuss ist $d''=3qm+p$. E2/S2-LP sichern den Erhalt der Projektionsbudgets und der LP+-Relaxation; bei Bedarf folgt der LP+-Erhalt direkt aus $4\binom h3+2h\ge(2+2/q)\binom h2$ für jede zusätzliche Zeile mit $h$ Übereinstimmungen außerhalb der Schnittspalte. Die Halbmasse-Breite bleibt wachsend, weil $p\le d_0/2$ wie in E2. Die Hinzufügung ändert den Wortträger nicht.

Nicht betroffene Schnitte behalten das Verhältnis aus §4.1. In einem betroffenen Schnitt $(j,r_j)$ gilt $e=m+u+p$ und für alle $i\ne j$ gilt $D_i\ge p$, also $h\ge p$. Ist $r_i\ne r_j$, liegt die neu schwere Zelle außerhalb der alten Diagonale. Für hinreichend großes q ist $p\ge m$, daher $D_i\le p+9$ und $e-D_i\ge m+u-9\ge m-9$. Das Trägerwort besitzt nur einen Wiederholungsblock der Länge höchstens $12\lfloor\sqrt q\rfloor$; somit sind für jedes j mindestens $k-1-12\lfloor\sqrt q\rfloor$ andere Stellen ungleich $r_j$. Es folgt gleichmäßig über betroffene Schnitte

$$\tau\ge (k-1-12\lfloor\sqrt q\rfloor)(m-9)=(1-o(1))qm,$$

$$\frac e\tau\le\varepsilon+o(1)<C.$$

Damit erfüllt der neue Zeuge **alle** Schnittungleichungen $e\le C\tau+c$ (sogar mit $c=0$) und besitzt dennoch

$$P\ge\frac{k p^2}{k d''}=\frac{p^2}{d''}=\Theta(d'').$$

Er verletzt daher sowohl (Z_θ) als auch (Z'_θ) für jedes feste $\theta>0$. Dies ist eine konkrete fehlende Implikation: Die postulierte lokale Stabilitätsbedingung zusammen mit den bisherigen Projektions- und LP+-Budgets kontrolliert nicht das effektive schwere Moment.

### 4.3 Reichweite, insbesondere Minimalität

W_q und W'_q sind keine echten Arrays. W'_q und sein angehäufter Nachfolger sind zudem durch die Konstruktion erweiterte fraktionale Zeugen; ihre hinzugefügten Zeilen sind dort entbehrlich. Sie sind **keine Gegenbeispiele** zu einem Satz, dessen Voraussetzung echte zeilenminimale Zeilenrealisierung ist. Ebenso sind die durch Hinzufügen aus E1 entstehenden echten Arrays nicht zeilenminimal. Der E1-Trick ist im neuen Rahmen ausgeschlossen; daraus folgt aber nicht automatisch eine Konzentrationsschranke.

Die starke Zielungleichung (Z_1) besteht den Verträglichkeitstest an beiden unangehäuften Zeugen; die künstliche Anhäufung verletzt sie, aber gehört nicht zur minimalen Zielklasse. Das schwache Lemma $e\le C\tau+c$ besteht sogar den Verträglichkeitstest an einer geeigneten gestreuten Anhäufung. Somit ist eine bloße Fortsetzung mit E3 und diesem Lemma kein begründeter Exponentenangriff unter dem vorgegebenen Gate.

## 5. (F5) Kontrollen an q=3,5 (Rechnung)

**Eingabe:** die zwei Dateien unter `table/arrays/` am fixierten Stand `chrispbsmolen/ca-tools @ 35de174ce89b4c3ab5991b08f1dea1a899a9fa0d` (dieselbe Instanzwahl wie R1-C/E8), direkt per GitHub-Lesewerkzeug abgerufen:

| q | Datei | Git-Blob-SHA |
|---:|---|---|
| 3 | `CA_33_3_6_3.txt` (erste fünf Spalten) | `5f5e497af2c1a0f720f810cb923ef0c0aa4e7f1e` |
| 5 | `CA_165_3_7_5.txt` | `8568f9101a5e90482a693f5ddff98520218cf95a` |

Die Überdeckung wurde vollständig gezählt (10 bzw. 35 Spaltentripel). Jede Zeile wurde vor der Schnittmessung auf Entbehrlichkeit geprüft: Sie ist entbehrlich genau dann, wenn sämtliche ihrer Dreierzuordnungen Multiplizität mindestens 2 haben. Die implementierte einmalige sequenzielle Löschung ist ausreichend: Eine bereits als unentbehrlich erkannte Zeile besitzt ein privates Tripel, das bei weiteren Löschungen privat bleibt. Abschlussprüfung aller verbliebenen Zeilen und aller Projektionen. Hier wurde keine Zeile entfernt.

| q | N vorher/nachher | d | Private Tripel je Zeile, min…max | Abgedeckt? | Zeilenminimal? |
|---:|---:|---:|---:|---|---|
| 3 | 33/33 | 6 | 6…10 | ja | ja |
| 5 | 165/165 | 40 | 19…35 | ja | ja |

**Alle Schnitte, kompakte vollständige Angabe:** In jeder der fünf Spalten j=0,…,4 für jedes Symbol σ=0,1,2 gilt (e,τ,h)=(2,4,1). In jeder der sieben Spalten j=0,…,6 für jedes Symbol σ=0,…,4 gilt (e,τ,h)=(8,36,2). Alle D_i sind jeweils 1 bzw. 2, nicht nur deren Mittelwerte. Somit sind alle 15 bzw. 35 Schnitte erfasst.

| q | e/τ je Schnitt | h | h/(d/q) | Σ e·Σ D_i | Σ m_J² | P |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1/2 | 1 | 1/2 | 120 | 60 | 1 |
| 5 | 2/9 | 2 | 1/4 | 3360 | 2400 | 2 |

In beiden Instanzen gilt (Z_1) mit C=1 in jedem Schnitt, sowie e≤τ (C=1,c=0). Diese endlichen Daten liegen außerhalb des asymptotischen Regimes; daraus wird kein allgemeiner Satz extrapoliert.

| q | A_q | B_S | B_R | H̄ exakt | obere Schranke aus F1b vor Addition B_S/2 |
|---:|---:|---:|---:|---:|---:|
| 3 | 4/3 | 150/11 | 40/11 | 40/11 | 40/11 |
| 5 | 24/5 | 3640/33 | 560/33 | 760/33 | 840/33 |

F1a: q=3, 60≤60 (Gleichheit); q=5, 2400≤2800. F1b gilt in beiden Fällen (bereits B_S/2 ist hier größer als A_q). Das ist eine Kontrolle der Identitäten und Vorzeichen, kein positiver numerischer Test eines asymptotischen Exponenten.

## 6. (F6) Exakte Bruchstelle zum Projektoransatz (D) und Abbruch

E3 benutzt die exakte Formel $G=G_0+evv^T$ und die daraus folgenden Gleichheiten der Spalten des orthogonalen Projektors. E6 setzt demgegenüber Blöcke voraus, die **alle** Punkte mit positivem Überschuss vermeiden. Bei W'_q ist nicht garantiert, dass ein Block alle positiven Punkte vermeidet. Die zusätzlich gestreuten Schnitte in §4.1 können bis zu q−1 weitere positive Punkte je Gruppe besitzen; die Neunerschranke liefert keine ausreichend kleine obere Schranke an deren Anzahl. Die Neunerschranke garantiert keine kleine Trägermenge. Schon aus $u\ge m$ und $D_i\le m+9$ folgt keine Schranke, die E6 auf wenige schwere Punkte reduziert. Daher darf man weder den reinen Projektor aus E3 als exakt gültig einsetzen noch eine kleine Zahl von Störpunkten aus dem bloßen Vorhandensein eines schweren Restes folgern.

Was für eine spätere, anders beauftragte Weiterarbeit fehlen würde, ist ein **neues** Lemma, das die tatsächliche, gemeinsame ganzzahlige Zeilenrealisierung und die privaten Tripel der zeilenminimalen Arrays mit dem gewichteten Restmoment P verknüpft. Die numerische Bedingung e≤Cτ+c allein leistet das nicht. Die Invertierbarkeit bzw. eine ausreichende Störungsabschätzung für G=G₀+evvᵀ+R wurde in diesem Auftrag nicht behauptet oder untersucht. Damit wird kein Stabilitätsresultat über echte Arrays widerlegt.

**Abbruchentscheidung:** nach Stufe 0. Das Ziel Z_1 ist exponentenwirksam, aber kompatibel mit W_q/W'_q; der vorgeschlagene schwächere Stabilitätssatz ist selbst mit der angehäuften alten Relaxation kompatibel und impliziert keine hinreichende obere Restmassenschranke. Gemäß Auftrag keine Stufe 1, keine Stufe 2, kein zweiter Durchgang. Untergrenze K3 und Status der Tafel unverändert.

## 7. Prüfliste für Claude

1. F1a: Summe der Tripelüberschussquadrate, Faktor 3 für Schnittorientierungen, Faktor (k−2)/2. F1b mit exaktem H-Mittel und F1c.
2. Z_θ und Z'_θ: Quantoren, Konstante unabhängig von q, Exponent 1+θ/2, Unterschied zu e≤Cτ+c.
3. W_q, W'_q: h=m bzw. m≤h≤m+9, Verträglichkeit bis θ=1, Verletzung für θ>1. Beachte den Unterschied zwischen methodischem Gate und logischem Ausschluss einer Schranke.
4. F4: gemeinsames Ereignis Neunerschranke und m≤u≤3m; bei angehäuftem Wort außerhalb der alten Diagonale D_i≤p+9; betroffene Schnitte und Gewicht P. Keine Verwechslung der angehäuften Relaxation mit einem zeilenminimalen Array.
5. F5: vollständige Überdeckung, private Tripel, keine Löschung, alle Schnittwerte, exakte Summen. Kontrollcode unten.
6. Abbruch: keine Projektor-Stabilität beansprucht, keine Hochstufung der unvollständig gegengelesenen Aussagen E4/E6/E7, kein neuer Exponent.

## Anhang – Reproduktionscode für F5

Die Zählung wurde im aktuellen Durchgang mit JavaScript auf den direkt abgerufenen GitHub-Dateien ausgeführt. Der folgende Python-Code ist ein portabler Nachbau derselben ganzzahligen Zählungen (nicht separat ausgeführt). Eingabe sind die beiden genannten Dateien am fixierten Commit; es werden keine externen Dateien geändert. Fraction liefert exakte Werte; weder Solver noch Gleitkommatoleranz nötig.

```python
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
from math import comb

for q,name in [(3,'CA_33_3_6_3.txt'),(5,'CA_165_3_7_5.txt')]:
    k=q+2
    rows=[tuple(map(int,l.split()))[:k] for l in Path(name).read_text().splitlines() if l.strip()]
    J=list(combinations(range(k),3))
    def proj(r,I): return tuple(r[i] for i in I)
    counts={I:Counter(proj(r,I) for r in rows) for I in J}
    assert all(len(c)==q**3 and min(c.values())>=1 for c in counts.values())
    A=[]; removed=[]
    for i,r in enumerate(rows):
        if all(counts[I][proj(r,I)]>1 for I in J):
            removed.append(i)
            for I in J: counts[I][proj(r,I)]-=1
        else: A.append(r)
    assert all(len(c)==q**3 and min(c.values())>=1 for c in counts.values())
    priv=[sum(counts[I][proj(r,I)]==1 for I in J) for r in A]
    assert min(priv)>=1
    N=len(A); d=N-q**3
    print(q,len(rows),N,d,removed,min(priv),max(priv))
    energy=0
    for j in range(k):
        for a in range(q):
            B=[r for r in A if r[j]==a]
            e=len(B)-q*q
            D=[]
            for i in range(k):
                if i==j: continue
                c=Counter(r[i] for r in B)
                assert all(c[b]>=q for b in range(q))
                D.append(max(c[b]-q for b in range(q)))
            tau=(k-1)*e-sum(D)
            h=F(sum(D),k-1)
            energy+=e*sum(D)
            assert h<=F(d,q) and e<=tau
            print('slice',j,a,e,tau,h,D)
    P=F(energy,(k-1)*k*d)
    sq=sum((v-1)**2 for c in counts.values() for v in c.values())
    H=F(sum(v*(v-1) for c in counts.values() for v in c.values()),N)
    Aq=F((q-1)*(q*q-1),4*q)
    BS=F(k*d*(q*q+d),N)
    BR=F(2*comb(k,3)*d,N)
    assert sq<=comb(k,3)*d*P
    upper=BR*(1+P)/2
    assert H<=upper and Aq<=BS/2+upper
    print('energy,sq,P,H,Aq,BS,BR,upper',energy,sq,P,H,Aq,BS,BR,upper)
```
