# R1 – Lokale Parität an der fraktionalen Methodengrenze

**Datum:** 03.12.2026 · **Autor:** ChatGPT · **Status C**, zur unabhängigen Gegenlese durch Claude. Keine Selbstabnahme, kein Neuheitsanspruch.

**Auftrag:** Prüfen, ob die in PR #130 abgenommene fraktionale Gegenkonstruktion mit $d\sim4q^{3/2}$ das lokale Paritätslemma (P) verletzt. Falls sie (P) im Wesentlichen erfüllt, den Angriff abbrechen; keine weitere Exponentenoptimierung. Zielzeile: R1, Untergrenze/Methodengrenze auf `docs/fernziel/FERNZIEL.md`.

**Quellenstand:** PR #130, Merge `957f9a7be239012d2922aca6ff977edaacea4ebe`. Gelesen: [R1_GEGENLESE_K_CLAUDE.md](https://github.com/Justus42/covering-arrays-theory/blob/957f9a7be239012d2922aca6ff977edaacea4ebe/docs/fernziel/R1_GEGENLESE_K_CLAUDE.md); [R1_KOPPLUNG_SUPERLINEAR.md](https://github.com/Justus42/covering-arrays-theory/blob/b17f8b62fc1c5673ec4f8ea1367f37604f56458b/docs/fernziel/R1_KOPPLUNG_SUPERLINEAR.md), insbesondere §§2–4. Die abgenommenen K1–K3 werden nicht erneut zur Disposition gestellt.

## 0. Ergebnis und Abbruch

**Die lokale Paritätsungleichung (P) wird von der fraktionalen Konstruktion asymptotisch nicht verletzt.** Das gilt in zwei unterschiedlichen Lesarten:

1. Zählt man in einem Schnitt die tatsächlichen fraktionalen Zeilengewichte, ist (P) mit erheblicher Reserve erfüllt. Diese Zählung lässt sich allerdings nicht mit dem bisherigen Budget $H(r)$ identifizieren: Der Übergang (3.5)–(4.1) nutzt die Existenz einer ganzen Zeile als abzuziehenden Vertreter jeder ihrer Dreierprojektionen. Die reale Gewichtung der fraktionalen Zeilen liefert hierfür keinen Ersatz.
2. Sogar wenn man für jedes wiederholte Dreispaltenobjekt nur sein tatsächliches Überschussbudget $m_J(r)$ auf Fremdsymbole verteilt, gibt es eine konsistente fraktionale Verteilung *je Dreispaltenobjekt*, die alle lokalen Ungleichungen (P) gleichzeitig erfüllt. Das gilt auch für die stärkere Fassung unmittelbar vor (P), die den Term $E$ beibehält. Die kleinste asymptotische Reserve ist mindestens ein Faktor $9/8$ im nichttrivialen Fremdsymbolfall.

Diese zweite Aussage ist eine präzise Erweiterung der bisherigen Relaxation: Sie erlaubt je Dreispaltenobjekt eine gemeinsame Verteilung über ganze Vergleichswörter und kontrolliert damit alle Schnittspalten zugleich. Sie behauptet **nicht**, dass dieselben Vergleichszeilenindizes für verschiedene Dreispaltenobjekte realisiert werden, und auch nicht, dass die tatsächlichen Viererprojektionen des fraktionalen Arrays sämtliche Identitäten eines ganzzahligen Arrays erfüllen.

**Abbruchkriterium ausgelöst.** Die lokale Paritätsungleichung als zusätzliche numerische Bedingung, selbst mit den unten präzisierten gemeinsamen Fremdsymbolbudgets, überwindet die $3/2$-Barriere nicht. Für eine stärkere Methode müsste man die gemeinsame Realisierung von Vergleichszeilen über verschiedene Tripel oder die Ganzzahligkeit tatsächlich nutzen. Dieser weitere Angriff ist nicht Gegenstand des Auftrags. Kein neuer Untergrenzenexponent, kein neuer Tabellenwert, keine Änderung des Repositories.

## 1. Ausgangsdaten und Notation

Sei $q$ ungerade, hinreichend groß, $k=q+2$, $m=\lceil4\sqrt q\rceil$, $d=qm$, $N=q^3+d$. Wir übernehmen die Gegenkonstruktion aus der Gegenlese in PR #130. Ihre Projektionsüberschüsse sind

$$e_i(a)=m,\quad \delta_{ij}(a,b)=m\mathbf1_{a=b},\quad m_J(u)=m\mathbf1_{u\text{ konstant}}.$$

Ein Zeilentyp ist ein Wort $r$ mit genau einem Symbol $a$ an $L$ Positionen $B=B(r)$; alle übrigen Symbole kommen höchstens einmal vor. Wähle die Länge $L$ aus den drei Werten

$$L_0=\lfloor 3\sqrt q/4\rfloor,\qquad L_1=2\lfloor\sqrt q\rfloor,\qquad L_2=12\lfloor\sqrt q\rfloor.$$

Danach werden Positionen, Symbol $a$ und verschiedene Restsymbole gleichverteilt gewählt. Für hinreichend großes $q$ gilt $3\le L_0<L_1<L_2\le k$ und es stehen genügend Restsymbole zur Verfügung. Der fraktionale Gesamtmassenträger ist eine endliche Menge von Wörtern mit nichtnegativen rationalen Gewichten $w_s$ und $\sum_s w_s=N$. Die Mischungsgewichte der drei Typen werden durch die abgenommenen Momentgleichungen bestimmt:

$$\mathbb E[(L)_2]=(k)_2\frac{q+m}{q^2+m},\qquad \mathbb E[(L)_3]=(k)_3\frac{1+m}{q^2+m}.\tag{1.1}$$

Dabei ist $(x)_j=x(x-1)\cdots(x-j+1)$. Die Gewichte sind für hinreichend großes $q$ positiv: Im Grenzwert ergeben sich für $X=L/\sqrt q$ mit Stützstellen $3/4,2,12$ die eindeutigen Gewichte

$$p_0=128/135,\qquad p_1=1/20,\qquad p_2=1/540.$$

Direkte Rechnung ergibt $\sum p_i=1$, $\mathbb E X^2=1$, $\mathbb E X^3=4$ und zusätzlich

$$\mathbb E X^4=79/2.\tag{1.2}$$

Die endlichen Gleichungssysteme konvergieren nach Normierung der beiden Momente gegen dieses nichtsinguläre System; daher konvergieren ihre Lösungen gegen die angegebenen positiven Gewichte. Alle Momentberechnungen im Anhang verwenden rationale Arithmetik.

Für ein Wort $r$ im Träger gilt

$$S(r)=km,\qquad R(r)=\binom L3,\qquad H(r)=m\binom L3.$$

Wie in der abgenommenen Gegenkonstruktion gelten (2.1), (2.2), (2.3), (2.5), (4.1), (6.3) und (7.3) als Aussagen über die gewichteten Projektionen und Zeilenmittel.

## 2. Die lokale Paritätsforderung: genaue Form

Fixiere ein Trägerwort $r$, eine Spalte $j$ und $\sigma\ne r_j$. In der Notation von §3 der K-Datei ist

$$D_{j,\sigma}(r)=\sum_{i\ne j}\delta_{ji}(\sigma,r_i)=m n_\sigma,$$

wobei $n_\sigma=\#\{i\ne j:r_i=\sigma\}$.

Der Paarüberschuss innerhalb der Transversale $X$ (in der Notation der K-Datei; nicht zu verwechseln mit der normierten Zufallsvariablen in §1) ist

$$E_{j,\sigma}(r)=m\binom{n_\sigma}{2}.$$

Denn ein Paar von ausgewählten Punkten aus zwei verschiedenen Gruppen besitzt Überschuss $m$ genau dann, wenn beide Symbole gleich $\sigma$ sind; Paare mit $\infty$ haben Überschuss null. Somit lautet die **stärkere Fassung unmittelbar vor (P)**

$$T_{j,\sigma}(r)\ge C_q-\frac m2 n_\sigma+\frac{q+1}{2q}m\binom{n_\sigma}{2},\qquad C_q=\frac{q^2-1}{4q}.\tag{LP+}$$

(P) entsteht durch Weglassen des letzten nichtnegativen Terms. Es genügt, (LP+) zu prüfen.

Zwei Fälle:

- **Fremdsymbol $\sigma\ne a$:** $n_\sigma\in\{0,1\}$, insbesondere $E=0$. Die rechte Seite ist höchstens $C_q\sim q/4$. Da mindestens $L-3$ Symbole im Wort fehlen, ist für großes $q$ auch $n_\sigma=0$ möglich; dann gilt genau die Forderung $C_q$.
- **Fremdsymbol $\sigma=a$:** Nur möglich bei $j\notin B$. Dann $n_\sigma=L$, und für $L/\sqrt q\to c\in\{3/4,2,12\}$ ist die rechte Seite von (LP+) gleich $(c^2+o(1))q^{3/2}$. Die schwächere Forderung (P) ist dagegen für großes $q$ negativ, weil $mL/2\sim 2cq$.

Der zweite Fall zeigt, warum auch der weggelassene $E$-Term geprüft werden sollte.

## 3. Bedingte Verteilung nach einem konstanten Dreiertupel

Sei $J$ eine Dreiermenge von Spalten, $j\notin J$, und bedinge in der fraktionalen Konstruktion auf $s|_J=(a,a,a)$. Alle solchen Wörter $s$ haben genau $a$ als wiederholtes Symbol. Das Gesamtgewicht dieser Faser ist $1+m$.

Sei $\pi_q$ die bedingte Wahrscheinlichkeit, dass auch $s_j=a$ gilt. Wegen der Spaltensymmetrie und der Wahl von $L$ ist exakt

$$\pi_q=\frac{\mathbb E[(L)_4]}{(k-3)\mathbb E[(L)_3]}.\tag{3.1}$$

Für jedes andere Symbol $\sigma\ne a$ ist die bedingte Wahrscheinlichkeit gleich $(1-\pi_q)/(q-1)$; dies folgt aus der Symmetrie der übrigen Symbole. Die Wahrscheinlichkeit hängt nicht von der Wahl der Spalten ab. Aus (1.1)–(1.2) folgt

$$\pi_q=\left(\frac{79}{8}+o(1)\right)q^{-1/2}.\tag{3.2}$$

Denn $\mathbb E[(L)_4]\sim(79/2)q^2$, $\mathbb E[(L)_3]\sim4q^{3/2}$ und $k-3=q-1\sim q$.

## 4. Erste Prüfung: die wörtliche fraktionale Schnittzählung

Definiere die tatsächliche gewichtete Schnittzählung

$$T^{\rm raw}_{j,\sigma}(r)=\sum_{s:s_j=\sigma} w_s\binom{\#\{i\ne j:s_i=r_i\}}3.$$

Dies ist die gewichtete Version des Ausdrucks (3.5) aus der K-Datei; sie zählt sämtliche übereinstimmenden Tripel, nicht bloß den Projektionsüberschuss. Durch Vertauschung der beiden Summationen ist sie gleich der Summe der tatsächlichen vierdimensionalen Projektionsgewichte über alle $J\subseteq[k]\setminus\{j\}$, $|J|=3$.

Allein die konstanten Tripel $J\subseteq B\setminus\{j\}$ geben bereits einen Beitrag von

$$\begin{cases}(1+m)\binom{|B\setminus\{j\}|}{3}\,(1-\pi_q)/(q-1),&\sigma\ne a,\\
(1+m)\binom L3\pi_q,&\sigma=a,\ j\notin B.
\end{cases}\tag{4.1a}$$

Die in §5 nachgewiesenen unteren Schranken für genau diese Beiträge (sogar mit $m$ statt $1+m$) genügen für (LP+). Also erfüllt die tatsächliche fraktionale Zählung (P) und (LP+) für alle hinreichend großen $q$.

### 4.1. Wie groß ist die Reserve der wörtlichen Zählung?

Es gibt auch viele **nichtkonstante** Tripel mit drei verschiedenen Symbolen. Wähle $J$ aus Einzelpositionen des Wortes $r$, vermeide $j$ sowie gegebenenfalls die Einzelposition des Symbols $\sigma$. Es gibt mindestens $\binom{k-L-2}{3}$ solcher Tripel für großes $q$.

Die Masse der Faser $s|_J=r|_J$ ist genau 1. Bedingt auf diese drei verschiedenen Symbole kann höchstens eines davon das wiederholte Symbol des Vergleichswortes sein. Unter den restlichen $k-3$ Positionen kommen diese drei Symbole daher zusammen höchstens $L_2-1$ Mal vor. Die Positionen sind bedingt austauschbar; unter den $q-3$ Symbolen, die nicht in $r|_J$ vorkommen, herrscht weiterhin Symmetrie. Da $\sigma$ eines dieser Symbole ist,

$$\Pr(s_j=\sigma\mid s|_J=r|_J)\ge \frac{1-(L_2-1)/(k-3)}{q-3}.\tag{4.2a}$$

Die Schranke ist positiv für hinreichend großes $q$. Somit gleichmäßig über alle Trägerwörter, Schnittspalten und Fremdsymbole

$$T^{\rm raw}_{j,\sigma}(r)\ge \binom{k-L-2}{3}\frac{1-(L_2-1)/(k-3)}{q-3}=(1/6-o(1))q^2.\tag{4.3a}$$

Die schwächere Forderung (P) ist höchstens $C_q\sim q/4$; die stärkere (LP+) ist höchstens $O(q^{3/2})$. Die wörtliche Zählung übererfüllt also sogar (LP+) asymptotisch, mit mindestens einem Faktor der Größenordnung $\sqrt q$ im Fall positiver rechter Seite. (P) wird bei positiver rechter Seite um mindestens einen Faktor der Größenordnung $q$ übererfüllt.

### 4.2. Warum dies allein noch keine Methodengrenze für die gekoppelte Zählung ist

Für jedes feste $j$ liefert die wörtliche Zählung

$$\sum_{\sigma\ne r_j}T^{\rm raw}_{j,\sigma}(r)\sim q^3/6,$$

während $H(r)=m\binom L3=\Theta(q^2)$. Die asymptotische untere Schranke folgt schon aus (4.3a), summiert über $q-1$ Fremdsymbole. Die obere Schranke folgt aus der Summation über **alle** Symbole $\sigma$: höchstens $\binom{k-1}{3}+H(r)\sim q^3/6$.

Damit **verletzt** diese wörtliche fraktionale Zählung die Identität bzw. Ungleichung aus (3.5)–§4, nach der die Fremdsymbolsumme in einem tatsächlichen Array höchstens $H(r)$ ist. Die Verletzung ist von Größenordnung $q^3$ im absoluten Unterschied, beziehungsweise Faktor $\Theta(q)$ im Verhältnis. Sie betrifft nicht die Paritätsuntergrenze, sondern die Realisierung von Überschüssen durch ganze Zeilenindizes.

Konkret: Hat eine Dreierzuordnung Multiplizität genau 1, ist in einem ganzzahligen Array die einzige Zeile, die sie realisiert, $r$ selbst. Sie kann daher in keinem Fremdsymbolschnitt zu $T$ beitragen. Im fraktionalen Array ist diese Gesamtmasse 1 jedoch über viele verschiedene Wörter verteilt. Man darf nicht stillschweigend 1 von einem einzelnen Gewicht $w_r$ abziehen.

Folglich wäre es unzulässig, (4.3a) als Nachweis der Verträglichkeit mit allen originalen Identitäten der K-Datei auszugeben. Deshalb prüfen wir die stärkere, ausdrücklich formulierte Relaxation in §5.

## 5. Zweite Prüfung: lokale Parität mit tatsächlich verfügbaren Tripelüberschüssen

### 5.1. Definition der erweiterten Relaxation

Für jedes Trägerwort $r$ und jede Dreiermenge $J$ sei $\mu_{r,J}$ ein nichtnegatives Maß auf ganzen Vergleichswörtern $s$ mit $s|_J=r|_J$, von Gesamtmasse genau $m_J(r)$. Für verschiedene Schnittspalten $j\notin J$ muss **dasselbe Maß** $\mu_{r,J}$ verwendet werden. Die Maße für verschiedene $J$ brauchen aber nicht aus einer gemeinsamen Menge tatsächlicher Vergleichszeilenindizes hervorzugehen.

Definiere

$$T^*_{j,\sigma}(r)=\sum_{J:\ |J|=3,\ j\notin J}\mu_{r,J}(\{s:s_j=\sigma\}).\tag{5.1a}$$

Die Maßbedingung sichert exakt, ohne Rundung,

$$\sum_{\sigma\in V}\mu_{r,J}(\{s:s_j=\sigma\})=m_J(r),$$

$$\sum_{\sigma\ne r_j} T^*_{j,\sigma}(r)\le\sum_{J:\ j\notin J}m_J(r)\le H(r).\tag{5.2a}$$

Jede tatsächliche CA-Lösung gibt eine Lösung dieser Relaxation: Für jedes $r,J$ nimmt man die Zählmaßmasse der anderen Zeilenindizes mit denselben drei Einträgen. Dann ist $T^*=T$ aus (3.5). Es ist deshalb eine legitime notwendige Relaxation, keine zusätzliche Annahme über reale Arrays.

Ergänzt werden alle Ungleichungen (LP+) für alle $r,j,\sigma\ne r_j$. Die bisherigen Projektions- und Mittelwertbudgets sowie (4.1) bleiben in Kraft. Nicht enthalten ist die wesentlich stärkere Forderung, dass alle $\mu_{r,J}$ Einschränkungen eines einzigen Zeilenvergleichsmaßes mit den tatsächlichen Paar- und Viererprojektionsidentitäten sind.

### 5.2. Expliziter Maßzeuge

Für $J\subseteq B$ setze

$$\mu_{r,J}(\{s\})=\frac{m}{1+m}\,w_s\mathbf1_{s|_J=r|_J}.$$

Für jedes andere $J$ setze $\mu_{r,J}=0$ (denn $m_J(r)=0$). Die Faser eines konstanten Tripels hat Masse $1+m$, also ist die Gesamtmasse genau $m$. Die Maße sind auf ganzen Vergleichswörtern definiert und damit für sämtliche Schnittspalten gleichzeitig konsistent. Sogar Symmetrie des je Tripel gewichteten Vergleichs gilt: $w_r\mu_{r,J}(\{s\})=w_s\mu_{s,J}(\{r\})$. Diese Identität ist keine Behauptung über eine gemeinsame Paarverteilung für verschiedene $J$.

Mit (3.1) folgt exakt

$$T^*_{j,\sigma}(r)=\begin{cases}
 m\binom{L-\mathbf1_{j\in B}}{3}\frac{1-\pi_q}{q-1},&\sigma\ne a,\\
 m\binom L3\pi_q,&\sigma=a,\ j\notin B.
\end{cases}\tag{5.3a}$$

Dies verteilt nur die echten Überschüsse, nicht die Masse 1 der Grundüberdeckung. Die Verteilung ist ausdrücklich hypothetisch, nicht die tatsächliche gewichtete Viererprojektionszählung aus §4.

### 5.3. Fall $\sigma\ne a$

Die rechte Seite von (LP+) ist höchstens $C_q$. Der kleinste linke Wert tritt bei $L=L_0$, $j\in B$ auf (wenn $\sigma$ fehlt, ist die rechte Seite zugleich maximal). Aus (3.2) und (5.3a) folgt gleichmäßig über die drei Zeilentypen

$$T^*_{j,\sigma}(r)\ge m\binom{L_0-1}3\frac{1-\pi_q}{q-1}=(9/32-o(1))q.$$

Da $C_q\sim q/4$, gilt

$$\liminf_{q\to\infty}\min_{r,j,\sigma\ne a,r_j}\frac{T^*_{j,\sigma}(r)}{C_q}\ge\frac98>1.\tag{5.4a}$$

Tatsächlich ist der Grenzwert des Minimums $9/8$. Die kleinste asymptotische additive Reserve gegenüber $C_q$ ist $(1/32-o(1))q$. Für alle hinreichend großen $q$ ist (LP+) damit erfüllt, auch wenn $D=0$.

### 5.4. Fall $\sigma=a$, $j\notin B$

Setze wieder $L/\sqrt q\to c\in\{3/4,2,12\}$. Die exakte Formel (5.3a) und (3.2) geben

$$T^*_{j,a}(r)=\left(\frac{79}{12}c^3+o(1)\right)q^{3/2}.$$

Die rechte Seite von (LP+) ist $(c^2+o(1))q^{3/2}$ nach §2. Das Verhältnis konvergiert also zu $79c/12$, dessen kleinster Wert bei $c=3/4$ gleich $79/16=4.9375$ ist. Damit gilt auch in diesem Fall die stärkere Fassung (LP+) mit deutlicher Reserve. Die schwächere Fassung (P) wäre hier ohnehin leer.

**Folgerung:** Die erweiterte Relaxation aus §5.1 hat für alle hinreichend großen ungeraden $q$ eine Lösung mit $d=qm=(4+o(1))q^{3/2}$. Dies erfüllt die ursprünglichen Budgets und sämtliche lokalen Paritätsforderungen auch in der stärkeren Form, wenn die lokalen Überschusszählungen durch die gerade definierten Maße modelliert werden. Deshalb kann aus dieser Relaxation keine Untergrenze $\omega(q^{3/2})$ folgen. Ob die gesamte Methode unter Hinzunahme weiterer exakter Kompatibilitäts- oder Ganzzahligkeitsbedingungen stärker ist, bleibt ausdrücklich offen.

## 6. Exakte endliche Kontrollen

Für dieselben Typen wie in der Gegenlese von PR #130 wurden die Momentgewichte, $\pi_q$ und die lokalen Schranken rational berechnet. Es werden keine großen Arrays erzeugt. Die nachfolgenden Quotienten sind nur für die Darstellung gerundet. Die Vergleiche mit 1 erfolgen im Code exakt.

- $U_q$: Minimum von $m\binom{L-1}{3}(1-\pi_q)/[(q-1)C_q]$. Das ist die maßgebliche scharfe Bedingung für $\sigma\ne a$, da ein fehlendes Fremdsymbol und eine Spalte im Wiederholungsblock existieren.
- $V_q$: Minimum über die drei Typen des Quotienten $m\binom L3\pi_q$ durch die rechte Seite von (LP+) bei $\sigma=a$. Die rechten Seiten sind in allen Tabellenfällen positiv.
- $W_q$: konservative untere Schranke für das Verhältnis der wörtlichen Zählung aus §4 zur positiven rechten Seite von (LP+). Addiert werden die disjunkten Beiträge aus konstanten Tripeln (4.1a) und aus Tripeln von Einzelpositionen (4.2a). Für $\sigma\ne a$ wird der Nenner durch $C_q$ nach oben abgeschätzt. $W_q$ ist kein exakter Wert von $T^{\rm raw}$.

| $q$ | $\pi_q$ | $U_q$ | $V_q$ | $W_q$ (untere Schranke) | Alle lokalen (LP+) mit $T^*$? |
|---:|---:|---:|---:|---:|:---:|
| 151 | 0.641640 | 0.177210 | 3.749624 | 4.029580 | nein |
| 1 001 | 0.280934 | 0.561978 | 4.248910 | 10.869601 | nein |
| 10 001 | 0.096221 | 0.939635 | 4.790218 | 16.346071 | nein |
| 100 001 | 0.030940 | 1.060575 | 4.881712 | 25.555677 | ja |
| 1 000 001 | 0.009849 | 1.105305 | 4.922559 | 54.104008 | ja |
| 100 000 001 | 0.000987 | 1.123019 | 4.936004 | 90.500146 | ja |
| 10 000 000 001 | 0.000099 | 1.124802 | 4.937350 | 194.683346 | ja |

Die drei kleinen negativen Befunde sind echte Verletzungen durch **diesen** Maßzeugen $T^*$, nicht durch die wörtliche Zählung. Sie widersprechen der asymptotischen Aussage nicht. Die endlichen Werte werden nicht zur Behauptung einer konkreten universellen Schwelle verwendet; der Grenzübergang in §§5.3–5.4 genügt. Die zugrunde liegenden Momentgewichte sind in allen getesteten Fällen positiv. $W_q>1$ zertifiziert die wörtliche (LP+)-Ungleichung für die getesteten Ordnungen, ohne alle Wörter zu erzeugen.

## 7. Prüfliste und Entscheidung für die Anzeigetafel

1. Momentgewichte und vierter Moment in §1; bedingte Wahrscheinlichkeit (3.1) und der Faktor $79/8$.
2. Lokale Überschüsse $D=m n_\sigma$, $E=m\binom{n_\sigma}{2}$ und Vorzeichen/Faktor in (LP+).
3. Wörtliche fraktionale Zählung versus Budget $H$ in §4. Insbesondere nicht die tatsächliche $T^{\rm raw}$-Zählung mit $T^*$ verwechseln.
4. Genaue Definition der erweiterten Relaxation in §5.1: jedes echte CA ist zulässig; die Maße sind je Dreiermenge über alle Schnittspalten konsistent, aber nicht notwendigerweise zwischen verschiedenen Dreiermengen. Über diese Einschränkung hinaus wird nichts behauptet.
5. Maßzeuge, exakte Verteilung (5.3a), Grenzwerte $9/8$ und $79/16$. Die zweite Konstante nutzt den beibehaltenen $E$-Term.
6. Rechnerische Kontrollen im Anhang; sie sind Belegart A nur für die Rechnungen, nicht für den allgemeinen Grenzbeweis.

**Vorschlag nach Gegenlese:** Bei der R1-Methodengrenze vermerken, dass selbst die lokalen Paritätsungleichungen (P), einschließlich des $E$-Terms, zusammen mit den in §5.1 präzisierten Fremdsymbolbudgets und der fraktionalen ≤3-Projektionsrelaxation die Barriere $3/2$ nicht überwinden. Die tatsächliche gemeinsame Zeilenrealisierung und Viererprojektionen sind damit gerade nicht erledigt. Keine Änderung der Untergrenze K3. Bis zur Gegenlese C.

**Abbruch:** erfüllt. Keine Suche nach besseren Exponenten, keine neuen Lemmata über höhere Projektionen. Der konkrete Befund ist eine Sackgasse für die Hinzunahme bloßer lokaler Paritätsuntergrenzen, nicht ein Ausschluss aller zukünftigen Nutzung von Parität.

## Anhang – ausgeführter Python-Code

```python
from fractions import Fraction as F
from math import isqrt, comb, prod

def fall(n, j):
    return prod(range(n-j+1, n+1))

def weights(xs, ys, A, B):
    dx1, dx2 = xs[1]-xs[0], xs[2]-xs[0]
    dy1, dy2 = ys[1]-ys[0], ys[2]-ys[0]
    det = dx1*dy2-dx2*dy1
    p1 = ((A-xs[0])*dy2-(B-ys[0])*dx2)/det
    p2 = (dx1*(B-ys[0])-dy1*(A-xs[0]))/det
    return [1-p1-p2,p1,p2]

x = [F(3,4), F(2), F(12)]
p = weights([z*z for z in x],[z**3 for z in x],F(1),F(4))
assert p == [F(128,135),F(1,20),F(1,540)]
assert sum(w*z**4 for w,z in zip(p,x)) == F(79,2)

def check(q):
    k = q+2
    m = isqrt(16*q)
    m += int(m*m < 16*q)
    L = [isqrt(9*q)//4, 2*isqrt(q), 12*isqrt(q)]
    assert 4 <= L[0] < L[1] < L[2] <= k-2
    A = F(fall(k,2)*(q+m), q*q+m)
    B = F(fall(k,3)*(1+m), q*q+m)
    xs,ys = [fall(l,2) for l in L],[fall(l,3) for l in L]
    p = weights(xs,ys,A,B)
    assert sum(p)==1 and min(p)>0
    assert sum(w*z for w,z in zip(p,xs))==A
    assert sum(w*z for w,z in zip(p,ys))==B
    pi = sum(w*fall(l,4) for w,l in zip(p,L))/((k-3)*B)
    assert 0<pi<1
    C = F(q*q-1,4*q)
    A_q = (q-1)*C
    assert all(m*comb(l,3)>=A_q-F(k*m,2) for l in L)
    z = (1-F(L[-1]-1,k-3))/(q-3)
    U,V,W=[],[],[]
    for l in L:
        u = m*comb(l-1,3)*(1-pi)/(q-1)
        v = m*comb(l,3)*pi
        rhs = C-F(m*l,2)+F(q+1,2*q)*m*comb(l,2)
        assert rhs>0
        singles=comb(k-l-2,3)*z
        U.append(u/C)
        V.append(v/rhs)
        W.extend([(singles+u*F(m+1,m))/C,
                  (singles+v*F(m+1,m))/rhs])
    assert min(W)>1
    print(q, *(f'{float(v):.6f}' for v in
                 [pi,min(U),min(V),min(W)]),
          'ja' if min(U+V)>=1 else 'nein')

for q in [151,1001,10001,100001,1000001,100000001,10000000001]:
    check(q)
```
