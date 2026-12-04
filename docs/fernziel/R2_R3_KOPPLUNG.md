# R2/R3-KOPPLUNG – Punktierungsparität und gemeinsame Überschussbudgets

**Datum:** 04.12.2026 · **Autor:** ChatGPT · **Status C:** vollständige Herleitung zur unabhängigen Gegenlese durch Claude. Keine Selbstabnahme, kein Neuheitsanspruch.

**Anzeigetafel:** `docs/fernziel/FERNZIEL.md`, R2 (allgemeine Untergrenze), R3 (B2, gemeinsame Beweisprinzipien), offene Teilfrage 3. Die Sofortfolgerung aus R1 betrifft zusätzlich eine andere Spaltendiagonale; sie darf nicht in R4 mit festem `k=q+2` eingetragen werden.

**Arbeitsgrundlage (nur lesend):**

- `Justus42/covering-arrays-theory @ 2e16fde3a637e4431b6e5ccf85202717cf5effe4`, insbesondere [`FERNZIEL.md`](https://github.com/Justus42/covering-arrays-theory/blob/2e16fde3a637e4431b6e5ccf85202717cf5effe4/docs/fernziel/FERNZIEL.md), §§2–3, 6. PR #130 und die Gegenlese K1–K3 werden als abgeschlossene Vorarbeit übernommen. R1/K3 ist dort Belegart B.
- `Justus42/open-conjecture-targets @ 43088a648c708d989f61e1ba1e69155bb6b29ab5`, unter `ziele/can-464/`. Gelesen: vollständige Prosa-Beweisketten B2 (Glieder 0–14), B3 (Glieder 0–10), einschlägige Lean-Definitionen und Satzsignaturen; außerdem Literaturabgleich R15-03 und Abschlussvermerke R18. Die bereits dokumentierten erfolgreichen Lean-Läufe werden nicht erneut ausgeführt. Die neuen Aussagen werden nicht formalisiert.
- Die Literaturkarte ist als PDF im CA-Repo vorhanden (Blob-SHA `d13239c7b0569147860d095b32c6eede71183e5d`). Der Connector konnte die binären Daten liefern, der PDF-Abruf zur lesbaren Sichtprüfung gelang in dieser Sitzung nicht. Ich stütze den Kartenvergleich daher ausdrücklich auf die Inhaltszusammenfassung und den angegebenen Parameterbereich in `FERNZIEL.md`, §§2 und 6, nicht auf eine behauptete vollständige Lesung des PDFs. Keine umfassende Neuheitsrecherche.

## 0. Ergebnis und Abbruchkriterium

Alle folgenden neuen Herleitungen haben Status **C**. Die unten angegebenen endlichen arithmetischen Prüfwerte wurden vor Festhalten der Kandidatenschranke mit Python-Ganzzahlen ausgewertet (§6, Anhang). Rechenkontrollen erhalten dadurch nicht den Status eines Satzbeweises.

**Sofortfolgerung:** Für ganze `t≥3`, ungerades `q≥3`,

$$\Delta(t,q+t-1,q)\ge q^{t-3}\Delta(3,q+2,q)\ge ((9/4)^{1/5}-o(1))q^{t-8/5}.$$

Dies ist die Standard-Symbolschnittreduktion mit K3. Sie gilt auf der Diagonalen `k=q+t−1`, nicht auf der R4-Diagonalen `k=q+2` für `t>3`.

**Hauptergebnis (R2-K, Kandidat):** Sei `q≥3` ungerade, `k=q+2`, `t=q−1`, und ein beliebiges `CA(N;t,k,q)` mit `N=q^t+x` gegeben. Setze

$$V=1+(q+2)(q-1)=q^2+q-1,\qquad r=x\bmod(q-1),\qquad \pi_q(x)=r(q-1-r).$$

Dann lautet die neue notwendige Bedingung

$$\boxed{(V+(q+2)q^4)x-(q+2)q^2(q+1)\pi_q(x)\ \ge\ q^{q-1}(q^3-V).}\tag{R2-K}$$

Die linke Seite ist auf den ganzen `x≥0` streng steigend. Insbesondere

$$\boxed{\liminf_{q\to\infty,\;q\text{ ungerade}}\frac{\Delta(q-1,q+2,q)}{q^{q-3}}\ge1.}\tag{R2-K-asym}$$

Die alte B3-Wurzelordnung `q^{t/2}` wird damit durch die Ordnung `q^{t−2}` der unteren Schranke ersetzt (`t=q−1`). Das ist keine Aussage über die wahre Ordnung von Δ. Die Herleitung benötigt weder Linearität noch einen endlichen Körper. Zeilen dürfen mehrfach auftreten.

Endliche Rechenergebnisse vor Abnahme:

| q | R2: B3 | R2: R2-K | R2: Maximum | R3: B2 |
|---:|---:|---:|---:|---:|
| 5 | 640 | 640 | 640 | 3295 |
| 7 | 117852 | 119214 | 119214 | 848638 |

**R3:** Keine neue asymptotische Verbesserung gegenüber B2. Bloßes Summieren der B2-Schnittungleichungen schöpft nur das schon vorhandene Überschussbudget aus (§5). Der neue R2-K-Schritt nutzt dagegen eine Parität über *alle punktierten Arrays*; nicht nur über die seltensten Symbolschnitte. Er verbindet die bereits formalisierte B2-Lochschranke mit der Paritätsidee der erweiterten perfekten Codes.

**Abbruchkriterium:** Der freigegebene Versuch endet hier, da ein expliziter Kandidat über die B3-Wurzelordnung hinaus hergeleitet und bei q=5,7 ausgewertet wurde. Keine weitere Exponentenoptimierung, kein LP-/SDP-Auftrag, keine neue Tabellensuche, keine Optimierung von R3 und keine Repository-Änderung vor Gegenlese. Sollte R2-K nicht tragen, die beanstandete Zeile isolieren; B2/B3 und K3 behalten ihren bereits bestehenden Status. Reine Kapazitätsabschätzungen ohne die neue Paritätskopplung werden nur als Diagnose erwähnt, nicht als zusätzlicher Forschungsstrang.

## 1. Aufgabe 0 – Sofortfolgerung und genaue Lage auf der Anzeigetafel

### 1.1. Standardreduktion

Sei `A` ein beliebiges `CA(N;t,k,q)` mit `t≥3`, `k≥t`, `q≥2`, und `x=N−q^t`. Fixiere eine Menge `F` von genau `t−3` Spalten. Für jede Symbolzuordnung `a∈Q^F` bezeichne `A_a` die Folge aller Zeilen mit `A|_F=a`, unter Streichung von `F`. Sie hat Stärke 3 auf `k−t+3` Spalten: Jedes Tripel auf drei Restspalten, ergänzt um `a` auf `F`, ist ein `t`-Tupel im ganzen Array und wird daher von einer Zeile aus `A_a` bezeugt. Das gilt auch bei mehrfach vorkommenden Wörtern. Bei `t=3` gibt es genau den leeren Schnitt.

Es gibt `q^{t−3}` Schnitte; ihre Zeilenindizes partitionieren die des ganzen Arrays. Somit

$$N=\sum_{a\in Q^F}|A_a|\ge q^{t-3}CAN(3,k-t+3,q).$$

Subtrahiere `q^t=q^{t−3}q^3`:

$$\boxed{\Delta(t,k,q)\ge q^{t-3}\Delta(3,k-t+3,q).}\tag{S0}$$

Setze `k=q+t−1`. Dann ist `k−t+3=q+2`. Für ungerade `q` gilt nach dem gegengelesenen K3

$$\Delta(3,q+2,q)\ge ((9/4)^{1/5}-o(1))q^{7/5}.$$

Multiplikation liefert die im Auftrag genannte Folgerung, mit `t−3+7/5=t−8/5`. Die kleine Fehlergröße hängt nur von `q` ab, daher darf `t≥3` auch mit `q` wachsen. Für `k≥q+t−1` gilt die entsprechende untere Schranke ebenfalls (Spaltenmonotonie). Keine Primzahlpotenzannahme erforderlich.

### 1.2. Kein Schluss auf R4 bei festem `k=q+2`

Wenn `k=q+2` festgehalten wird, ergeben `t−3` Schnitte dagegen Restlänge

$$k'=q+5-t.$$

Bei `t≥4` ist `k'≤q+1` und K3 nicht anwendbar. Für Primzahlpotenzen `q` und `3≤k'≤q+1` existiert sogar ein OA der Stärke 3 mit `q^3` Zeilen: Zeilen sind die Polynome `f(X)=a+bX+cX²` über `F_q`, Spalten die Auswertungen an den `q` Körperelementen sowie der Leitkoeffizient `c`. Je drei endliche Auswertungen bestimmen `f` eindeutig; `c` und zwei endliche Auswertungen ebenfalls. Nach Spaltenstreichung ist deshalb `Δ(3,k',q)=0`. Die Reduktion (S0) ist in diesem Fall trivial. Für zusammengesetzte Nicht-Primzahlpotenzen folgt aus diesem Beispiel keine Aussage.

Insbesondere:

- **R2:** `t=q−1`, `k=q+2`. Restlänge `6`, für `q≥5` höchstens `q+1`. Die S0-Diagonale hätte Länge `2q−2`, also für `q≥5` mehr Spalten als R2.
- **R3:** `t=q`, `k=q+2`. Restlänge `5`. Für große `q` liegt diese unterhalb von `q+2`. Die S0-Diagonale hätte Länge `2q−1`.
- **R4:** `3≤t≤q`, `k=q+2`. Nur bei `t=3` stimmt die Diagonale von S0 mit R4 überein. Somit beantwortet S0 nicht die in der Literaturkarte/Anzeigetafel offene allgemeine Frage bei `4≤t≤q−2`.

Zum Zahlenabgleich bei q=5,7 werden die abgenommenen endlichen R1b-Werte `Δ(3,7,5)≥10` und `Δ(3,9,7)≥11` verwendet, **nicht** der asymptotische K3-Ausdruck als endliche Untergrenze:

| q | t | k=q+t−1 | Δ nach S0+R1b | N mindestens | Vergleichszelle |
|---:|---:|---:|---:|---:|---|
| 5 | 4 | 8 | 50 | 675 | R2 hat k=7, B3 640 |
| 7 | 6 | 12 | 3773 | 121422 | R2 hat k=9, B3 117852 |
| 5 | 5 | 9 | 250 | 3375 | R3 hat k=7, B2 3295 |
| 7 | 7 | 13 | 26411 | 849954 | R3 hat k=9, B2 848638 |

Die Zahlen dürfen wegen der unterschiedlichen Spaltenzahl nicht als Verbesserungen von B2/B3 ausgegeben werden.

### 1.3. Literaturkarte / Neuheit

Die Reduktion ist Standard (Symbolfixierung, in `ca-tools` u. a. Regel R2). Das Neuheitsmoment wäre gegebenenfalls die eingesetzte R1-Untergrenze K3, nicht (S0). Gegenüber der zugänglichen Zusammenfassung der Literaturkarte in `FERNZIEL.md` ist dies eine Folgerung auf einem anderen Parameterbereich; dort wird R4 ausdrücklich bei `k=q+2` formuliert. Eine behauptete Verbesserung der dortigen R4-Literaturschranke für `t≥4` wäre ein Kategorienfehler. Ob die S0-Folgerung in diesem anderen Regime eine beste bekannte Untergrenze ist, bleibt offen. Der Original-PDF-Volltext wurde in dieser Sitzung nicht lesbar abgerufen, und kein Neuheitsanspruch wird aus seinem Schweigen abgeleitet.

## 2. Aufgabe 1 – Welches Prinzip steckt in B2/B3?

Notation in diesem Dokument: `x` ist der Überschuss des ganzen Arrays, `e` der Überschuss eines Symbolschnitten, `π_q(u)=(u mod (q−1))·(q−1−(u mod (q−1)))`. `q` ist eine ganze Alphabetgröße, nicht die Bezeichnung für einen Körper. Beide Originalbeweise verwenden den Hammingraum auf dem Alphabet Q.

### 2.1. B2: Flächenüberschüsse und Radius-1-Löcher

B2 betrifft `CA(N;t,t+2,q)` mit `t≥q≥2`. Ein Schnitt nach einer Spalte und einem Symbol hat `n=t+1` Spalten, Stärke `n−2=t−1`, Größe `M=q^{n−2}+e`. Jede Koordinatenfläche (genau zwei freie Stellen) muss mindestens einen Zeilenpunkt enthalten. Die Menge `U` der Schnittwörter ist ein Code, ohne Mindestabstandsannahme.

Der Beweis zählt besetzte Achsengeraden durch Wörter, Kreuzungen zweier besetzter Geraden in Koordinatenflächen und die nicht von Radius-1-Kugeln um `U` erreichten Wörter. Für `s=q−1`, `J=binom(n,2)` lautet die entscheidende, selbständige Lochschranke

$$H_1\le q^n-(1+ns)M+J\,[q e-\pi_q(e)],\qquad n-1\ge q.\tag{B2-H}$$

Sie gilt auch für wiederholte Zeilen (Entdoppeln und Monotonie). Diese Aussage wird später nicht für einen Symbolschnitt, sondern für eine **Punktierung** eines R2-Arrays benutzt. Ihre Voraussetzungen müssen deshalb separat nachgewiesen werden.

Wie entsteht die lineare Abhängigkeit von `e`? In jeder Fläche seien `m` die Zeilenzahl und `a,b` die Anzahlen benutzter Werte in den beiden freien Koordinaten. Nach Verrechnung der mehrfach besetzten Geraden ist der Flächenbeitrag `(a−1)(b−1)+(m−1)`. Für `z=m−1` gilt `(a−1)(b−1)≤min(z,q−1)^2`. In jeder Orientierung summieren sich die `z` zu `e`. Der gekappte quadratische Beitrag ist höchstens `(q−1)e−π_q(e)`; volle Teile der Größe `q−1` und ein Rest maximieren ihn. Einschließlich der linearen `z`-Summe ergibt sich `q e−π_q(e)` je Orientierung. Das ist bereits ein Abschneideprinzip wie in R1, aber auf Flächen statt Paarüberschüssen.

Die Außenverrechnung von B2 lautet `N−M−H_1≤n x`. Eine Zeile außerhalb des Schnitts, die in einer Radius-1-Kugel liegt, hat auf mindestens einer der `n` Stärke-t-Projektionen ohne Schnittspalte ein bereits durch eine Schnittzeile besetztes Tupel; je Projektion gibt es nur `x` Nicht-Erstauftreten. Von jedem Lochwort darf nur die erste äußere Zeile unbelastet bleiben. Somit

$$t x+(qJ-ns)e-J\pi_q(e)\ge q^{t-1}s(n-q).\tag{B2-e}$$

Ein seltenstes Symbol liefert `e≤y=floor(x/q)`, und Monotonie erlaubt `e` durch `y` zu ersetzen. Das ist der eigentliche B2-Satz. Bei `t=q` kommt die Größenordnung `q^{q−2}` aus dem Hamming-Kugelüberschuss im Grundterm `q^{t−1}s(n−q)` und aus der linearen Begrenzung der Flächenfehler.

**Fundstellen:** [B2-Prosa, Glieder 3–8 und 9–11](https://github.com/Justus42/open-conjecture-targets/blob/43088a648c708d989f61e1ba1e69155bb6b29ab5/ziele/can-464/behauptungen/b2-symbolschnitt-t-t2-q.md); [B2Chain.lean](https://github.com/Justus42/open-conjecture-targets/blob/43088a648c708d989f61e1ba1e69155bb6b29ab5/ziele/can-464/lean/Can464/B2Chain.lean), `holeRhs` (Z. 239 ff.), `glied3_dedup`, `glied3_holeRhs`, `glied4`–`glied7_sq`, `glied8_inj` (Z. 1025 ff.), `glied8` (Z. 1062 ff.), `glied10`, `glied11_e`, `glied11_y`, `b2_bound_of_glieder`; [Solution.lean](https://github.com/Justus42/open-conjecture-targets/blob/43088a648c708d989f61e1ba1e69155bb6b29ab5/ziele/can-464/lean/Can464/Solution.lean), `b2_bound`, `ca_5_7_5_ge_3295`.

### 2.2. B3: Radius-2-Löcher und ein ganzzahliges quadratisches Polynom

B3 hat `q` ungerade, `t=q−1`, `k=q+2`. Der Schnitt nach Spalte und Symbol hat `n=q+1`, Stärke `n−3=q−2`, Größe `M=q^{q−2}+e`. Für die Menge `U` der verschiedenen Schnittwörter sei `V_0` die Menge der Wörter außerhalb aller Radius-1-Kugeln; für `w∈V_0` bezeichne `d_2(w)` die Zahl der Schnittwörter im Abstand genau 2. Die Radius-2-Löcher sind die `w∈V_0` mit `d_2(w)=0`.

Setze `m=(q−1)/2` ganz. Für jede ganze Zahl `a≥0` gilt

$$\mathbf1_{a=0}\le\frac{(a-m)(a-m-1)}{m(m+1)}=1-\frac4{q+1}a+\frac8{q^2-1}\binom a2.\tag{B3-P}$$

Bei `a=0` herrscht Gleichheit; sonst ist das Produkt zweier aufeinanderfolgender ganzer Zahlen nichtnegativ. Die Voraussetzung ungerades `q` macht `m` ganzzahlig. Das ist die lokale ganzzahlige Nichtnegativitätsbedingung in B3. Summation über `V_0` begrenzt die Löcher durch nulltes, erstes und zweites Moment der Distanz-2-Belegungen. Die Momente werden mittels Kugelschnitten und Paarabständen `1,2,3,4` auf Projektionsüberschüsse zurückgeführt.

Genauer: Für jede `(n−3)`-Projektion seien `z(u)=n_T(u)−1`; für jede `(n−4)`-Projektion seien `r(u)=n_T(u)−q`. Beide Überschüsse haben je Projektion die Summe `e`. Die beiden globalen Quadratsummen sind

$$Q_3=\sum_{|T|=n-3}\sum_u\binom{z(u)}2,\qquad Q_2=\sum_{|T|=n-4}\sum_u\binom{r(u)}2.$$

Sie erfassen Paarhäufigkeiten in den 3- bzw. 4-freien Fasern. Nach Eliminierung des Abstands-4-Terms und Begrenzung der übrigen Abstandsbeiträge durch die entsprechenden Projektionsgleichungen ergibt sich in Glied 7, **vor** den abschließenden Quadratsummenabschätzungen,

$$H_2\le3q(q-2)e+\frac{24}{q+1}Q_3+\frac{48}{q^2-1}Q_2.$$

Mit

$$Q_3\le\binom{q+1}3\binom e2,\qquad Q_2\le\binom{q+1}4\binom e2$$

folgt

$$H_2\le F(e)=3q(q-2)e+2q(3q-4)\binom e2=q(3q-4)e^2-2qe.$$

Die Außenverrechnung ist nun `N−M−H_2≤J x`, `J=binom(q+1,2)`: Zwei freie Koordinaten werden gestrichen, um eine bereits belegte Stärke-t-Projektion zu finden. Ein seltenstes Symbol und Monotonie ergeben

$$ (J-1)x+q(3q-4)y^2-(2q-1)y\ge q^{q-2}(q-1),\quad y=\lfloor x/q\rfloor.\tag{B3}$$

**Woher kommt die Wurzel?** Nicht allein aus (B3-P). Der entscheidende Verlust ist die obere Schranke `binom(e,2)` für jede Überschuss-Quadratsumme: Sie lässt den gesamten Überschuss in einer einzigen Faser konzentriert sein, für jede Projektionsorientierung unabhängig. Daher ist `F(e)` quadratisch. Mit `y≈x/q` ist sein führender Term `(3−4/q)x²`. Die rechte Seite ist `(1−1/q)q^{q−1}`. Der lineare Term von Größenordnung `q²x` ist im Regime `x≈q^{(q−1)/2}` asymptotisch vernachlässigbar. Das erklärt den Vorfaktor `1/√3` und den Exponenten `t/2` der B3-Untergrenze (nicht notwendigerweise von Δ selbst).

**Fundstellen:** [B3-Prosa, Glieder 1–9](https://github.com/Justus42/open-conjecture-targets/blob/43088a648c708d989f61e1ba1e69155bb6b29ab5/ziele/can-464/behauptungen/b3-radius2-q-ungerade.md); [B3Chain.lean](https://github.com/Justus42/open-conjecture-targets/blob/43088a648c708d989f61e1ba1e69155bb6b29ab5/ziele/can-464/lean/Can464/B3Chain.lean), `glied3_pointwise`, `glied3`, `Q2`, `Q3`, `Pd`, `glied5`, `glied6`, `glied7_core`, `glied7`, `glied7_holes`, `glied8`, `glied2`, `glied9`, `b3Bound`, `b3Cell475`, `b3Cell697`; [B3Count.lean](https://github.com/Justus42/open-conjecture-targets/blob/43088a648c708d989f61e1ba1e69155bb6b29ab5/ziele/can-464/lean/Can464/B3Count.lean), `cnt`, `cnt_eq` und die expliziten `fS_*`-Zähllemmata für die Kugelschnitte. Die mathematischen Sätze sind in `B3Challenge.lean` als Props definiert und in `B3Chain.lean` gebunden. Die Vorgänger-Literaturverbindung zu Bespalov (Parität der Länge erweiterter 1-perfekter Codes) ist bereits im Repo [R15-03](https://github.com/Justus42/open-conjecture-targets/blob/43088a648c708d989f61e1ba1e69155bb6b29ab5/ziele/can-464/versuche/r15-03-literaturabgleich-bespalov.md), §§1–6, beschrieben. Die dort nicht gelesene JCTA-Fassung wird hier nicht als neu geprüft ausgegeben.

### 2.3. Gemeinsames Prinzip und Grenze der direkten Summation

B2 und B3 übersetzen Überdeckung in Hamming-geometrische Aussagen: Stärke kontrolliert die Belegung von Koordinatenfasern; besetzte Fasern, Kugeln und Kugelschnitte bestimmen Löcher; das globale Budget je Stärke-t-Projektion bezahlt mehrfach belegte Tupel. Eine lokale ganzzahlige Ungleichung bzw. Abschneidung beschränkt, wie viele Löcher aus einem gegebenen Überschuss entstehen können. Eine einzige seltenste Symbolklasse genügt im vorhandenen Beweis zur quantitativen Schlussfolgerung.

Eine bloße Addition der Einzel-Schnittungleichungen ist **noch keine** neue Kopplung. Bei genau gleichmäßigen Symbolüberschüssen `e_{c,a}=x/q` (wenn `q|x`) sind die Einzelungleichungen für jede Spalte und jedes Symbol numerisch identisch. Sie schließen nicht aus, dass dieselbe Art extremaler Faserbelegung in allen Schnitten postuliert wird. Für eine stärkere Aussage muss zusätzliche Konsistenz zwischen den Schnitten oder eine andere gemeinsam gezählte Objektmenge eingebracht werden. Die R1-Paritätsgeometrie auf projektiven Ebenen lässt sich wegen der Restlänge 6 nicht einfach in B3 einsetzen.

**Vorüberlegung zur Kapazität:** Nach Entdoppeln im B3-Schnitt kann eine 3-freie Faser höchstens `q³` verschiedene Wörter, eine 4-freie höchstens `q⁴` enthalten. Daher sind für `e≥1` die Faktoren `binom(e,2)` je Orientierung bereits nach oben beschränkbar durch

$$\tfrac12 e(\min(e,q^3-1)-1),\qquad \tfrac12 e(\min(e,q^4-q)-1)$$

bzw. null bei `e=0`. Das folgt aus `z≤min(e,q³−1)` und `r≤min(e,q⁴−q)`. Bei den B3-Grenzwerten q=5,7 ist `e≤3` bzw. `e≤29`, also bleibt diese Vorüberlegung wirkungslos. Sie diagnostiziert, warum die quadratische Abschätzung für große q grob wird. Der folgende Beweis nutzt sie **nicht**; stattdessen wird direkt die B2-Lochschranke auf einer anderen Objektebene gekoppelt.

## 3. Aufgabe 2 – R2-K: Kopplung aller Punktierungen

### 3.1. Ausgangsarray und punktierte Wörter

Fixiere eine ungerade ganze Zahl `q≥3`, `k=q+2` (also ungerade), `t=q−1=k−3`, `n=k−1=q+1`, `N=q^t+x`, und ein beliebiges `CA(N;t,k,q)`. Zeilenindizes seien `i=1,…,N`, Wörter `u_i∈Q^k`. `x≥0` folgt aus der Abdeckung eines festen Stärke-t-Tupels.

Für jede Spalte `c∈[k]` bezeichne `p_c:Q^k→Q^n` die Punktierung (Streichung genau dieser Koordinate, **keine** Symbolfixierung). `A^{(c)}=(p_c(u_i))_{i=1}^N` behält alle `N` Zeilenindizes. Sie hat Stärke `t=n−2`, denn jede `t`-Spaltenprojektion der Punktierung ist eine `t`-Spaltenprojektion des ursprünglichen Arrays. Folglich ist `A^{(c)}` ein CA der Stärke `n−2` mit Überschuss

$$e=N-q^{n-2}=x.$$

Wichtig: `n=q+1` erfüllt genau die Voraussetzung `n−1≥q` der B2-Lochschranke (B2-H). Der **Hauptsatz** B2 hat dagegen `t≥q` und ist nicht unmittelbar auf das punktierte Array anwendbar. Hier wird ausschließlich seine allgemeiner formulierte, in Lean abgesicherte Lochschranke `B2Chain.glied8` benutzt.

Für `v∈Q^n` definiere die Radius-1-Belegung

$$f_c(v)=\#\{i\in[N]:d_H(p_c(u_i),v)\le1\}.$$

Sie zählt ausdrücklich Zeilenindizes, auch wenn Wörter nach der Punktierung gleich geworden sind. Setze `H_c=#{v:f_c(v)=0}`. Dies ist genau die Löcherzahl der B2-Lochschranke, da eine Belegung null von Multiplizitäten unabhängig ist.

### 3.2. Globales Budget für die Abweichung von einer perfekten Überdeckung

Die Radius-1-Kugel im Raum `Q^n` hat

$$1+n(q-1)=1+(q+1)(q-1)=q^2$$

Wörter. Doppeltzählung der Inzidenzen zwischen den N Zeilenindizes und ihren Kugelwörtern ergibt

$$\sum_{v\in Q^n}f_c(v)=q^2 N=q^{q+1}+q^2x.$$

Da `|Q^n|=q^{q+1}`, gilt exakt

$$\sum_v(f_c(v)-1)=q^2x.$$

Die negativen Summanden sind genau `−1` an den `H_c` Löchern. Bei allen übrigen Wörtern ist `f_c(v)−1≥0`. Daher die Identität

$$\boxed{D_c:=\sum_{v\in Q^n}|f_c(v)-1|=q^2x+2H_c.}\tag{3.1}$$

Die Menge `A^{(c)}` braucht kein Code mit Mindestabstand 3 zu sein. `D_c` zählt die Abweichung von einer 1-perfekten Überdeckung im punktierten Hammingraum, ohne Perfektheit vorauszusetzen.

Einsetzen von `n=q+1`, `M=N=q^{q−1}+x`, `J=binom(q+1,2)`, `e=x` in (B2-H) ergibt für **jede** Spalte `c`

$$\begin{aligned}
H_c&\le q^{q+1}-q^2(q^{q-1}+x)+J[qx-\pi_q(x)]\\
&=-q^2x+J[qx-\pi_q(x)].\tag{3.2}
\end{aligned}$$

Kombination von (3.1), (3.2) und `2J=q(q+1)` ergibt

$$\begin{aligned}
D_c&\le q^2x+2[-q^2x+J(qx-\pi_q(x))]\\
&=(2Jq-q^2)x-2J\pi_q(x)\\
&=q^3x-q(q+1)\pi_q(x).
\end{aligned}$$

Also

$$\boxed{D_c\le q^3x-q(q+1)\pi_q(x).}\tag{3.3}$$

Das ist das gemeinsame Budget. Es enthält keine unbekannte Quadratsumme über den Überschuss `x`. Zur Selbständigkeit des Dokuments wird (B2-H) in §7 nochmals mit allen benötigten Spezialvoraussetzungen hergeleitet; man kann §7 auch durch das bereits formalisierte `glied8` ersetzen.

### 3.3. Parität im vollen Hammingraum

Für jedes Wort `w∈Q^k` definiere `a_j(w)=#{i:d_H(u_i,w)=j}` für `j=0,1,2`. Nach Punktierung einer Spalte verändert sich der Abstand um eins genau dann, wenn die gestrichene Koordinate zu den Abweichungspositionen gehört.

Eine Zeile im Abstand 0 oder 1 zu `w` zählt in `f_c(p_c(w))` für **alle k** Spalten `c`. Eine Zeile im Abstand 2 zählt genau für die **zwei** Punktierungen an ihren Abweichungspositionen. Eine Zeile im Abstand mindestens 3 zählt nie. Somit für jedes `w`, mit Multiplizität der Zeilenindizes,

$$\boxed{\sum_{c=1}^k f_c(p_c(w))=k(a_0(w)+a_1(w))+2a_2(w).}\tag{3.4}$$

Sei `W_0={w∈Q^k:a_0(w)+a_1(w)=0}`, also die Menge der Radius-1-Löcher **im vollen** Hammingraum. Für `w∈W_0` ist die rechte Seite von (3.4) gerade. Weil `k=q+2` ungerade ist, kann nicht für alle Spalten `f_c(p_c(w))=1` gelten. Mehr noch:

$$\sum_c(f_c(p_c(w))-1)=2a_2(w)-k$$

ist ungerade, also von null verschieden. Mit der Dreiecksungleichung folgt lokal

$$\boxed{1\le \sum_c |f_c(p_c(w))-1|\qquad(w\in W_0).}\tag{3.5}$$

Damit ist die Kopplung hergestellt: dieselben vollen Wörter werden in allen Punktierungen betrachtet. Das vermeidet einen hypothetischen unabhängigen Fehlerhaushalt je Schnitt, wie er an der R1-Methodengrenze möglich war. Hier genügt die Parität der Anzahl von Koordinaten, keine Projektivebene, keine Desargues-Annahme und keine Flächensymmetrie des Arrays.

### 3.4. Summation der lokalen Defekte, untere Schranke auf die Zahl voller Löcher

Die Radius-1-Kugel im vollen Raum hat `V=1+k(q−1)=q²+q−1` Wörter. Die Vereinigung der `N` Kugeln um die Zeilenwörter hat höchstens `VN` Wörter (auch bei Wiederholungen). Somit

$$|W_0|\ge q^k-VN.\tag{3.6}$$

Die untere Schranke kann negativ sein; die Ungleichung bleibt gültig. Für jede Spalte `c` hat jedes `v∈Q^n` genau `q` volle Urbilder unter `p_c`. Summation von (3.5), Erweiterung der nichtnegativen Summe auf alle `w∈Q^k`, Vertauschung der Summen und (3.3) liefern

$$\begin{aligned}
|W_0|&\le\sum_{w\in W_0}\sum_{c=1}^k|f_c(p_c(w))-1|\\
&\le\sum_{w\in Q^k}\sum_{c=1}^k|f_c(p_c(w))-1|\\
&=q\sum_{c=1}^kD_c\\
&\le kq\,[q^3x-q(q+1)\pi_q(x)].\tag{3.7}
\end{aligned}$$

Der Faktor `q` zählt **alle** vollen Urbilder, nicht etwa die q Symbolklassen von Zeilen in einem Schnitt. Die Mehrfachzählung über Spalten ist genau die Summe der lokalen Absolutabweichungen, und jede wird durch (3.3) bezahlt. Kein Mittelwerttausch über eine angenommene gleichmäßige Symbolverteilung.

Aus (3.6) und (3.7):

$$q^k-V(q^t+x)\le kq^4x-kq^2(q+1)\pi_q(x).$$

Weil `k=t+3`, ist `q^k=q^t q^3`. Umstellen ergibt die in §0 angekündigte Ungleichung

$$\boxed{(V+kq^4)x-kq^2(q+1)\pi_q(x)\ge q^t(q^3-V).}\tag{R2-K}$$

Der Beweis benutzt nur (B2-H) sowie elementare, exakte Zählidentitäten. Er ist insbesondere unabhängig von den B3-Abschätzungen `Q_2,Q_3` und deren quadratischem Verlust. B3 kann weiterhin als unabhängige Untergrenze verwendet werden.

### 3.5. Monotonie und asymptotischer Abschluss

Mit `s=q−1`, `r=x mod s`, gilt für alle ganzen `x≥0` einschließlich des Restklassenwechsels

$$\pi_q(x+1)-\pi_q(x)=(r+1)(s-r-1)-r(s-r)=s-1-2r\le q-2.$$

Beim Restwechsel `r=s−1` ist das erste Produkt null, wie verlangt. Daher wächst die linke Seite `L_K(x)` von (R2-K) pro ganzzahligem Schritt um mindestens

$$\begin{aligned}
&V+kq^4-kq^2(q+1)(q-2)\\
&=V+kq^2\,[q^2-(q+1)(q-2)]\\
&=V+kq^2(q+2)=V+k^2q^2>0.
\end{aligned}$$

Da `L_K(0)=0` und `q^t(q^3-V)>0` bei `q≥3`, gibt es einen wohldefinierten ersten ganzzahligen Treffer. Der kleinste zulässige `x` kann exakt durch Bisektion berechnet werden; §6 nennt auch die beiden Grenzwerte `L_K(x−1), L_K(x)`.

Für die Asymptotik genügt `π_q(x)≥0`: Aus (R2-K) folgt stets

$$\boxed{x\ge\frac{q^{q-1}(q^3-q^2-q+1)}{q^2+q-1+(q+2)q^4}=q^{q-3}\frac{1-q^{-1}-q^{-2}+q^{-3}}{1+2/q+(q^2+q-1)/q^5}.}\tag{3.8}$$

Der letzte Bruch konvergiert für `q→∞` gegen 1. Damit `liminf Δ/q^{q−3}≥1`. Anders als bei K3 ist kein bedingtes Folgenargument über eine angenommene obere Größenordnung des Überschusses erforderlich: (3.8) gilt für jedes zulässige N. Weil `t=q−1`, ist die neue untere Größenordnung `q^{t−2}`. Ihr Verhältnis zur B3-Größenordnung `q^{t/2}` wächst wie `q^{(q−5)/2}`. Für `q=5` sind beide Exponenten gleich, daher ist die endliche Prüfung besonders wichtig. Für `q≥7` wird hier keine generelle Dominanz der exakten Formeln ohne Prüfung behauptet; §6 zeigt den positiven Vergleich bei `q=7`.

**Was ist bewiesen worden, falls die Herleitung trägt?** Ein quantitatives Hindernis für beliebige CAs des R2-Typs, nicht nur für nahezu perfekte Codes einer speziellen Konstruktion. Die relative notwendige Überschussordnung liegt nun mindestens bei `(1−o(1))/q²`, ebenso wie bei B2 (`(2−o(1))/q²` bei `t=q`). Die genaue Ordnung von Δ bleibt offen. Die Aussagen (R2-K), (3.8) und (R2-K-asym) bleiben C bis zur unabhängigen Gegenlese.

## 4. In welchem Sinn ist das die Kopplung aus R1?

| Baustein | R1 | R2-K |
|---|---|---|
| Lokal gezähltes Objekt | Blockinzidenzen im Symbolschnitten, Tripelübereinstimmungen | volle Wörter und Radius-1-Belegungen aller Punktierungen |
| Ganzzahligkeit/Parität | ungerade Transversale in Paarüberdeckung | ungerade Länge `k`; ein Abstand-2-Zeilenwort zählt genau zweimal |
| Lokale notwendige Bedingung | (P), anschließend (4.1) | (3.5): mindestens eine Einheit Absolutabweichung je vollem Lochwort |
| Gemeinsames Budget | Spalten-/Paar-/Tripelüberschüsse | B2-Lochschranke plus exakte Inzidenzbilanz (3.1) |
| Kopplung | Summe über Fremdsymbole, Kontrolle der Konzentration | Summe über alle Punktierungen desselben Wortes |
| Abschneiden | K3-Schwellwert für Paarüberschüsse | bereits in der B2-Flächenabschätzung `min(z,q−1)^2` enthalten |
| Hölder/Dreiecke | Begrenzung der Konzentration | nicht benötigt |

Die direkte Übertragung der R1-Projektivebenen oder ihrer Hölder-Ungleichungen wäre nicht gerechtfertigt. Übertragbar ist das Prinzip, ein lokales ganzzahliges Hindernis über eine globale, unabhängig kontrollierbare Zählgröße zu koppeln. Die neue Parität im vollen Hammingraum entspricht dem grundlegenden Paritätsobstruktionsprinzip für erweiterte 1-perfekte Codes (vgl. den bereits im Repo enthaltenen Bespalov-Literaturabgleich). Die neue quantitative Ableitung hier ist davon zu unterscheiden; kein Neuheitsurteil.

## 5. R3: Was das Summieren sämtlicher Symbolschnitte liefert – und was nicht

Für `t≥q`, `k=t+2`, `n=t+1`, `s=q−1`, `J=binom(n,2)`, `D=q^t s(n−q)` gilt aus B2 vor Wahl des seltensten Symbols für **jedes** Symbol `a` einer festen Spalte `c`

$$t x+(qJ-ns)e_{c,a}-J\pi_q(e_{c,a})\ge D/q.$$

Das ist (B2-e); die Seltenheitsannahme wurde im Originalbeweis erst beim Übergang von `e` zu `floor(x/q)` gebraucht. In einer Spalte ist `∑_a e_{c,a}=x`, weil alle Schnitte mindestens `q^{t−1}` Zeilen haben und ihre Zeilenzahlen `N` summieren. Addition über sämtliche `q` Symbole gibt

$$ (qt+qJ-ns)x-J\sum_a\pi_q(e_{c,a})\ge D.\tag{5.1}$$

Der Restterm ist nichtnegativ. Weglassen ergibt

$$x\ge\frac{D}{qt+qJ-ns}.$$

Bei `t=q` ist der Nenner `q²+q·q(q+1)/2-(q²−1)=(q³+q²)/2+1`, der Zähler `q^q(q−1)`. Daher ist die erhaltene untere Schranke `(2−o(1))q^{q−2}`, dieselbe führende Ordnung und Konstante wie B2. Diese lineare Relaxation folgt ohnehin direkt aus B2, indem `π_q(y)≥0` und `y≤x/q` eingesetzt werden. Sie ist also keine neue Verschärfung.

Die exakte (5.1) könnte bei einzelnen Verteilungen der Symbolüberschüsse andere Restterme erzwingen. Sie allein kann aber nicht die asymptotische Größenordnung verbessern: `x` darf z. B. als Vielfaches von `q(q−1)` gewählt werden, so dass `e_{c,a}=x/q` für alle c,a gleich ist und jeder Restterm null ist. Ein solches **skalare Profil** erfüllt die Schnittungleichungen und ihre Summen bereits bei einem `x` der gleichen asymptotischen Ordnung. Es wird nicht behauptet, dass ein tatsächliches Array mit diesem Profil existiert, oder dass alle stärkeren Projektionsbedingungen erfüllt sind.

Der neue R2-K-Beweis lässt sich nicht unmittelbar auf R3 übertragen. Nach Punktierung eines R3-Arrays bleiben Stärke `t=n−1` (statt `n−2`) und `N=q^t+x` erhalten; die Belegung der Radius-1-Kugeln ist bei `t=q` im Mittel nahe `q`, nicht nahe 1. Außerdem ist der volle Radius-1-Kugelgrundterm bei `t=q` bereits größer als der volle Raum. Die untere Abschätzung `q^k-(1+k(q−1))N` ist dann negativ, statt eine positive Menge von Wörtern mit der Paritätsobstruktion zu erzwingen. Bei `t>q` ist auch die spezialisierte perfekte Kugelgröße `q²` der R2-Punktierung nicht mehr gegeben. Das sind konkrete Stellen, an denen die neue Kopplung aus §3 nicht weitergeht.

**R3-Zahlenprobe bei t=q:** Für q=5 liefert das lineare Summenbudget `x≥165`, `N≥3290` gegenüber B2 `x≥170`, `N≥3295`. Für q=7 `x≥25083`, `N≥848626` gegenüber B2 `x≥25095`, `N≥848638`. Kein Gewinn. Keine neue LP-/Tripel- oder SDP-Rechnung; die bereits abgeschlossene R18-Linie wurde nicht wieder geöffnet (vgl. [R18-02](https://github.com/Justus42/open-conjecture-targets/blob/43088a648c708d989f61e1ba1e69155bb6b29ab5/ziele/can-464/versuche/r18-02-tripel-vorversuch.md), [R18-03](https://github.com/Justus42/open-conjecture-targets/blob/43088a648c708d989f61e1ba1e69155bb6b29ab5/ziele/can-464/versuche/r18-03-vermerk-entscheidung.md)).

## 6. Aufgabe 3 – Exakte Zahlenprobe vor der neuen Behauptung

Die folgenden Werte wurden mit dem Kontrollcode im Anhang ermittelt. Es wird ausschließlich der erste ganzzahlige Treffer einer hergeleiteten monotonen Ungleichung gesucht, kein CA gesucht und keine numerische Toleranz verwendet. Für B2 und B3 ist die Monotonie schon Bestandteil der formalen Sätze; für R2-K siehe §3.5.

### 6.1. B3 und R2-K auf denselben Zellen

| q | (t,k,q) | q^t | B3: x | R2-K: x | N aus B3 | N aus R2-K | Maximum |
|---:|---|---:|---:|---:|---:|---:|---:|
| 3 | (2,5,3) | 9 | 2 | 1 | 11 | 10 | 11 |
| 5 | (4,7,5) | 625 | 15 | 15 | 640 | 640 | 640 |
| 7 | (6,9,7) | 117649 | 203 | 1565 | 117852 | 119214 | **119214** |
| 9 | (8,11,9) | 43046721 | 3870 | 381263 | 43050591 | 43427984 | 43427984 |
| 11 | (10,13,11) | 25937424601 | 94567 | 163416237 | 25937519168 | 26100840838 | 26100840838 |

Die größeren Werte sind Kontrollrechnungen, keine weiteren Forschungsziele oder Tabelleneinreichungen. Bei q=5 kein neuer endlicher Gewinn; bei q=7 steigt der **Überschuss** von 203 auf 1565, die untere CAN-Schranke um 1362. Der in FERNZIEL angegebene obere Tabellenwert 163268 (q=7) wird nicht überschritten. Der q=5-Oberwert dort ist 825, ebenfalls nicht überschritten. Nicht selbst als beste publizierte Schranke abgenommen.

Die exakten Grenzprüfungen für den geforderten Bereich:

| q | Ungleichung | RHS | x₀ | L(x₀−1) | L(x₀) |
|---:|---|---:|---:|---:|---:|
| 5 | B3 | 500 | 15 | 398 | 678 |
| 5 | R2-K | 60000 | 15 | 57456 | 62910 |
| 7 | B3 | 100842 | 203 | 98386 | 105183 |
| 7 | R2-K | 33882912 | 1565 | 33854272 | 33886520 |

Bei R2-K für q=5 sind `V=29`, `k=7`, `L_K(x)=4404x−1050π_5(x)` und die rechte Seite `625·(125−29)=60000`. Bei q=7 sind `V=55`, `k=9`, `L_K(x)=21664x−3528π_7(x)`, rechte Seite `117649·(343−55)=33882912`. Die Faktoren `1050=7·25·6`, `3528=9·49·8` lassen sich direkt aus der Formel kontrollieren. Diese Rechnungen wurden vor Ausschreiben des Satzkandidaten ausgeführt.

### 6.2. B2 / R3

| q | (t,k,q) | B2: RHS | x₀ | A(x₀−1) | A(x₀) | N aus B2 | N aus (5.1) ohne Rest |
|---:|---|---:|---:|---:|---:|---:|---:|
| 5 | (5,7,5) | 2500 | 170 | 2483 | 2524 | 3295 | 3290 |
| 7 | (7,9,7) | 705894 | 25095 | 705866 | 705993 | 848638 | 848626 |

Hier ist `A(x)=tx+(qJ−ns)floor(x/q)−Jπ_q(floor(x/q))` die alte B2-Linke. Keine neue Schranke für R3 beansprucht.

### 6.3. Regressionskontrolle an tatsächlichen kleinen CAs (mit Wiederholungen)

Zur Kontrolle der Zählfaktoren erzeugt der Code im Anhang für q=3 und q=5 jeweils ein zufälliges Startarray mit anschließendem deterministischem Auffüllen aller fehlenden Stärke-t-Tupel und fügt fünf Kopien vorhandener Zeilen hinzu. Die Überdeckung sämtlicher Stärke-t-Projektionen wird unabhängig durch Mengenbildung überprüft. Danach werden für **jedes volle Wort** und **jede Punktierung** die Radius-1- bzw. Radius-2-Inzidenzen gezählt. Insbesondere werden überprüft: (3.1), die konkrete B2-Lochschranke (3.2), (3.3), die punktweise exakte Identität (3.4), die lokale Paritätsabschätzung (3.5), beide Seiten von (3.6)/(3.7), und der endgültige R2-K-Ausdruck. Die Kugeln werden durch Änderung null, einer bzw. genau zweier Koordinaten erzeugt, so dass nicht versehentlich andere Distanzklassen vermischt werden.

Ausgeführte Ausgabe:

```text
Kontrolle q=3 N=33 x=24 Hstar=57 totalDev=3288 punctureH=[2, 1, 1, 2, 2]: OK
Kontrolle q=5 N=2220 x=1595 Hstar=32303 totalDev=1412455 punctureH=[261, 265, 247, 233, 231, 232, 214]: OK
```

Die Arrays sind ausdrücklich nicht nahe optimal; solche Kontrollen bestätigen weder die asymptotische Schranke noch ihre Neuheit. Sie prüfen nur die Implementierung der Zählidentitäten und die Behandlung von Multiplizitäten. Für q=7 wurde ausschließlich die obige exakte skalare Rechnung durchgeführt; kein großes Array erzeugt.

## 7. Selbständiger Nachweis der in §3 benutzten B2-Lochschranke (Spezialfall n=q+1)

Dieser Abschnitt ist keine neue Aussage, sondern die für R2 nötige Spezialisierung der bereits formalisierten B2-Kette Glieder 3–8 in eigenen Worten. Er ermöglicht die Prüfung von R2-K ohne Lean-Kenntnisse.

Sei `B=CA(M;n−2,n,q)` mit `n=q+1`, `q≥2`, `M=q^{n−2}+e`. Betrachte zunächst den Fall paarweise verschiedener Wörter, so dass die Wortmenge `U` genau `M` Punkte besitzt. Sei `H` die Zahl der Punkte außerhalb aller Radius-1-Kugeln. Jede Achsengerade besitzt `q` Punkte. Eine Achsengerade ist besetzt, wenn sie mindestens einen Punkt aus U enthält. Setze `L=∑_{g besetzt} (|U∩g|−1)≥0`. Jede Zeile liegt auf genau `n` Geraden; damit ist die Zahl besetzter Geraden `nM−L`. Für jeden Punkt `v` sei `a(v)` die Anzahl besetzter Geraden durch ihn. Doppeltzählung gibt

$$\sum_{v\notin U}a(v)=q(nM-L)-nM.$$

Denn an jedem der M verschiedenen Punkte in U sind alle n Geraden durch diesen Punkt besetzt. Ein Wort liegt genau dann in einer Radius-1-Kugel, wenn `a(v)>0`. Für ganze `a≥0` gilt `1_{a>0}≥a−binom(a,2)`. Also

$$\begin{aligned}
H&=q^n-M-\sum_{v\notin U}\mathbf1_{a(v)>0}\\
&\le q^n-(1+n(q-1))M+qL+\sum_{v\notin U}\binom{a(v)}2.\tag{7.1}
\end{aligned}$$

Eine Koordinatenfläche F hat zwei freie Stellen, alle anderen fest. Sie enthält wegen der Stärke `n−2` mindestens eine Zeile. Bezeichne `m_F=|U∩F|`, `a_F,b_F` die Anzahlen verschiedener Werte in den beiden freien Stellen unter den Punkten aus U in F. Zwei Geraden verschiedener Richtung durch einen Punkt v bestimmen genau eine solche Fläche. In einer festen Fläche gibt es `a_F b_F` Kreuzungen zweier besetzter Geraden der freien Richtungen, von denen genau `m_F` auf U liegen. Folglich

$$\sum_{v\notin U}\binom{a(v)}2=\sum_F(a_F b_F-m_F).$$

Außerdem ist in F die Summe der Belegungsüberschüsse ihrer besetzten Geraden in den beiden freien Richtungen `2m_F−a_F−b_F`. Jede besetzte Gerade im Raum tritt so in `n−1=q` Flächen auf. Daher

$$\sum_F(2m_F-a_F-b_F)=(n-1)L=qL.$$

Einsetzen in (7.1) ergibt

$$H\le q^n-(1+n(q-1))M+\sum_F\bigl((a_F-1)(b_F-1)+m_F-1\bigr).\tag{7.2}$$

Setze `z_F=m_F−1≥0`, `s=q−1`. Für jede feste Orientierung der zwei freien Spalten gibt es `q^{n−2}` Flächen, die den Raum und damit die M Zeilen partitionieren. Also `∑_F z_F=e`. Da `a_F,b_F≤min(m_F,q)`, ist `(a_F−1)(b_F−1)≤min(z_F,s)^2`. Schreibe jedes `z_F` als Summe von Teilen der Größe s und höchstens einem Rest kleiner s; die Quadratsumme dieser Teile ist mindestens `min(z_F,s)^2`. Alle Teile zusammen haben Summe e. Verschiebe jeweils eine Einheit vom kleineren auf den größeren zweier positiver nichtvoller Teile (bis der größere voll ist oder der kleinere verschwindet). Die Summe der Quadrate steigt; am Ende bleiben volle Teile s und ein Rest `r=e mod s`. Daher

$$\sum_{F\;\text{einer Orientierung}}\min(z_F,s)^2\le \lfloor e/s\rfloor s^2+r^2=se-\pi_q(e).$$

Zusammen mit der linearen `z_F`-Summe ergibt sich aus (7.2) für die `J=binom(n,2)` Orientierungen

$$H\le q^n-(1+n(q-1))M+J[qe-\pi_q(e)].$$

Noch zu prüfen ist die Übertragung auf wiederholte Wörter: Entdoppeln entfernt nur Kopien, erhält die Überdeckung und die Löcher H. Das kleinere Array habe `M'=q^{n−2}+e'`, also `0≤e'≤e`. Bei `n=q+1` vereinfacht sich die rechte Seite zu `-q²e+J(qe−π_q(e))`. Der Zuwachs bei `e→e+1` ist mindestens

$$-q^2+Jq-J(q-2)=2J-q^2=q>0,$$

wobei die Restdifferenz aus §3.5 benutzt wird. Also gilt die Lochschranke auch mit dem ursprünglichen Überschuss e. Dieser letzte Schritt ist notwendig: Bei wiederholten Zeilen dürfen die Punktzahlen `m_F` in (7.2) nicht mit der Anzahl von Zeilenindizes identifiziert werden. Erst die monotone Endungleichung wird auf die ursprüngliche Multiplizität übertragen. Dies ist genau der Spezialfall des Lean-Satzes `B2Chain.glied8` mit `n=q+1`.

## 8. Prüfauftrag an Claude und Tafelvorschlag

Gegenlese, nicht Selbstabnahme:

1. **S0 (§1):** Nachweis aller Schnitte, korrekte Diagonale und Exponent. Insbesondere nicht mit R4 bei festem `k=q+2` verwechseln. Die literarische Neuheit bleibt unabhängig davon offen.
2. **B2-H (§3.1/§7):** Prüfe, dass `A^{(c)}` eine *Punktierung*, kein Symbolschnitt, und dennoch ein CA der Stärke `n−2` mit `n=q+1` ist. Vergleiche genau mit `holeRhs`, `glied8` und den Voraussetzungen `hq`, `hqn` in `B2Chain.lean`. Prüfe, dass bei Wiederholungen nur die Endschranke übertragen wird.
3. **(3.1)–(3.3):** Der Radius-1-Ball hat genau `q²` Wörter; die Inzidenzsumme zählt Zeilenindizes; die Lochzahl zählt verschiedene Wörter; Absolutabweichung ist `q²x+2H_c`, nicht `q²x+H_c`. Vorzeichen des Restterms und Faktor `q(q+1)` prüfen.
4. **(3.4)–(3.5):** Für jede Zeile im Abstand genau 2 gibt es genau zwei Punktierungen, in denen der Abstand ≤1 wird. `k` ist ungerade. Die Paritätsabweichung von einer Belegung eins gilt nur außerhalb der vollen Radius-1-Vereinigung; genau dort wird sie verwendet.
5. **(3.6)–(3.7):** Vereinigungsschranke für volle Kugeln; jede Punktierung hat q volle Urbilder; Addition der lokalen absoluten Defekte über sämtliche Spalten. Es darf keine unzulässige Unabhängigkeit von Punktierungen oder Gleichverteilung von Zeilen angenommen werden.
6. **(R2-K):** Nachrechnen der Konstanten, insbesondere `kq²(q+1)` beim Restterm und `V+kq⁴` beim linearen Koeffizienten. Monotonie einschließlich Restwechsel; (3.8) nach Division durch `q^{q−3}`; kein unzulässiger Grenzschluss bei variierendem t.
7. **Zahlen:** §6 mit eigenem Code nachrechnen. q=5 muss 640 bleiben; q=7 muss 119214 ergeben; B2-Zellen unverändert. Die Kontrollen an kleinen CAs ersetzen keine Gegenlese.
8. **R3 (§5):** Die reine Schnitt-Summation ist nur die bestehende lineare Relaxation von B2. Das Profil gleicher `e_{c,a}` ist keine CA-Konstruktion und kein Ausschluss jeder denkbaren weiteren R3-Kopplung. Den konkreten Fehlschritt bei Übertragung der R2-Parität auf R3 überprüfen.

Vorschlag für die Anzeigetafel – **nicht eingetragen**:

| Zeile | Kandidat / Befund | Beleg bis Abnahme |
|---|---|---|
| R2, Untergrenze | (R2-K), `Δ ≥ (1−o(1))q^{t−2}`, t=q−1, ungerades q; q=5: 640, q=7: 119214 | C |
| R3, gemeinsame Prinzipien | B2-H ist in R2-K quantitativ nutzbar; Summation der bisherigen R3-Schnitte allein verbessert nicht die führende B2-Schranke | C (Herleitung §5, Einschätzung zur Reichweite getrennt) |
| Zusatzdiagonale R1→höhere Stärke | `k=q+t−1`: `Δ ≥ ((9/4)^{1/5}−o(1))q^{t−8/5}` | C für diese Folgerung; K3 selbst B |
| R4, `k=q+2` | Kein Fortschritt aus S0 bei t>3 | Keine Statusänderung |

**Offen:** Neuheit der quantitativen Punktierungsparität; tatsächliche Größenordnung von Δ; mögliche weitere Verbesserungen von B2; R4 im mittleren Stärkebereich. Die vorliegende Arbeit beansprucht keinen Ausschluss künftiger Kopplungswege. Auftrag endet entsprechend §0 vor unabhängiger Gegenlese.

## Quellen (Commit-fixiert)

- [CA-Fernziel und Literaturkarten-Zusammenfassung](https://github.com/Justus42/covering-arrays-theory/blob/2e16fde3a637e4431b6e5ccf85202717cf5effe4/docs/fernziel/FERNZIEL.md); [R1-Kopplung](https://github.com/Justus42/covering-arrays-theory/blob/2e16fde3a637e4431b6e5ccf85202717cf5effe4/docs/fernziel/R1_KOPPLUNG_SUPERLINEAR.md), [Gegenlese Claude](https://github.com/Justus42/covering-arrays-theory/blob/2e16fde3a637e4431b6e5ccf85202717cf5effe4/docs/fernziel/R1_GEGENLESE_K_CLAUDE.md).
- [B2-Prosa](https://github.com/Justus42/open-conjecture-targets/blob/43088a648c708d989f61e1ba1e69155bb6b29ab5/ziele/can-464/behauptungen/b2-symbolschnitt-t-t2-q.md); [B2Chain.lean](https://github.com/Justus42/open-conjecture-targets/blob/43088a648c708d989f61e1ba1e69155bb6b29ab5/ziele/can-464/lean/Can464/B2Chain.lean); [Solution.lean](https://github.com/Justus42/open-conjecture-targets/blob/43088a648c708d989f61e1ba1e69155bb6b29ab5/ziele/can-464/lean/Can464/Solution.lean).
- [B3-Prosa](https://github.com/Justus42/open-conjecture-targets/blob/43088a648c708d989f61e1ba1e69155bb6b29ab5/ziele/can-464/behauptungen/b3-radius2-q-ungerade.md); [B3Challenge.lean](https://github.com/Justus42/open-conjecture-targets/blob/43088a648c708d989f61e1ba1e69155bb6b29ab5/ziele/can-464/lean/Can464/B3Challenge.lean); [B3Chain.lean](https://github.com/Justus42/open-conjecture-targets/blob/43088a648c708d989f61e1ba1e69155bb6b29ab5/ziele/can-464/lean/Can464/B3Chain.lean); [B3Count.lean](https://github.com/Justus42/open-conjecture-targets/blob/43088a648c708d989f61e1ba1e69155bb6b29ab5/ziele/can-464/lean/Can464/B3Count.lean).
- [R15-03 Literaturabgleich zu Bespalov](https://github.com/Justus42/open-conjecture-targets/blob/43088a648c708d989f61e1ba1e69155bb6b29ab5/ziele/can-464/versuche/r15-03-literaturabgleich-bespalov.md); [Status can-464](https://github.com/Justus42/open-conjecture-targets/blob/43088a648c708d989f61e1ba1e69155bb6b29ab5/ziele/can-464/STATUS.md); [R18-Abschlussentscheidung](https://github.com/Justus42/open-conjecture-targets/blob/43088a648c708d989f61e1ba1e69155bb6b29ab5/ziele/can-464/versuche/r18-03-vermerk-entscheidung.md).

## Anhang – Ausgeführter Kontrollcode

Python 3, ausschließlich ganzzahlige Rechnungen. Der Code wertet die Schranken aus, prüft zusätzlich die Zählidentitäten an erzeugten CAs für q=3,5 und belässt alle Repositories unverändert.

```python
from math import comb
from itertools import combinations, product
from collections import Counter
from random import Random

def first(f,b):
    lo,hi=-1,1
    while f(hi)<b:hi*=2
    while hi-lo>1:
        m=(lo+hi)//2
        if f(m)>=b:hi=m
        else:lo=m
    return hi, f(hi-1), f(hi)

def pi(q,x):
    r=x%(q-1)
    return r*(q-1-r)

def b3(q,x):
    y=x//q
    return (comb(q+1,2)-1)*x+q*(3*q-4)*y*y-(2*q-1)*y

def r2(q,x):
    k=q+2;v=1+k*(q-1)
    return (v+k*q**4)*x-k*q*q*(q+1)*pi(q,x)

def b2(q,x):
    t=q;n=t+1;J=comb(n,2);s=q-1;y=x//q
    return t*x+(q*J-n*s)*y-J*pi(q,y)

def r1b(q):
    L=(q+3)//4; B=comb(q+1,3)
    return min(2*q, (q*q*(q-1)*L+B-L-1)//(B-L))

for q in (3,5,7,9,11,13):
    k=q+2;t=q-1;v=1+k*(q-1);Q=q**t
    R1=q**(q-2)*(q-1); R2=(q**3-v)*Q
    x,prev,at=first(lambda x:b3(q,x),R1)
    y,p2,a2=first(lambda x:r2(q,x),R2)
    print(f'R2 q={q}: B3 RHS={R1} x={x} N={Q+x} endpoints={prev},{at}; R2-K RHS={R2} x={y} N={Q+y} endpoints={p2},{a2}; combined={Q+max(x,y)}')
for q in (5,7):
    rhs=q**(q-1)*(q-1); x,p,a=first(lambda x:b2(q,x),rhs)
    D=q*rhs; denom=q*q+q*comb(q+1,2)-(q+1)*(q-1)
    lin=(D+denom-1)//denom
    print(f'R3 q={q}: RHS={rhs}; B2 x={x} N={q**q+x} endpoints={p},{a}; cut-sum linear x={lin} N={q**q+lin}')
    for t in (q-1,q):
        d=q**(t-3)*r1b(q)
        print(f'R1 lift q={q}, t={t}, k={q+t-1}: d>={d}, N>={q**t+d}')

# Generate CAs with repeated rows, exact arithmetic checks at q=3 and q=5.
def make_ca(q):
    k=q+2;t=q-1;rng=Random(20261204+q)
    rows=[tuple(rng.randrange(q) for _ in range(k)) for _ in range(2*q**t)]
    for T in combinations(range(k),t):
        seen={tuple(r[i] for i in T) for r in rows}
        for a in product(range(q),repeat=t):
            if a not in seen:
                r=[rng.randrange(q) for _ in range(k)]
                for i,b in zip(T,a):r[i]=b
                rows.append(tuple(r))
    return rows+[rows[0]]*3+[rows[-1]]*2

def ball1(w,q):
    yield w
    for i,a in enumerate(w):
        for b in range(q):
            if b!=a:yield w[:i]+(b,)+w[i+1:]

def ball2_exact(w,q):
    for i,j in combinations(range(len(w)),2):
        for a in range(q):
            if a==w[i]:continue
            for b in range(q):
                if b==w[j]:continue
                yield w[:i]+(a,)+w[i+1:j]+(b,)+w[j+1:]

def check(q,rows):
    k=q+2;t=q-1;n=k-1;J=comb(n,2);N=len(rows);x=N-q**t
    assert all(len({tuple(w[i] for i in T) for w in rows})==q**t
               for T in combinations(range(k),t))
    fs=[]; abs_sums=[]; hs=[]
    for c in range(k):
        f=Counter(v for w in rows for v in ball1(w[:c]+w[c+1:],q))
        H=q**n-len(f)
        assert sum(f.values())==q*q*N
        D=H+sum(v-1 for v in f.values())
        assert D==q*q*x+2*H
        assert H<=-q*q*x+J*(q*x-pi(q,x))
        assert D<=q**3*x-q*(q+1)*pi(q,x)
        fs.append(f);hs.append(H);abs_sums.append(D)
    A1=Counter(v for w in rows for v in ball1(w,q))
    A2=Counter(v for w in rows for v in ball2_exact(w,q))
    total=0;Hstar=0
    for w in product(range(q),repeat=k):
        z=[f[w[:c]+w[c+1:]] for c,f in enumerate(fs)]
        assert sum(z)==k*A1[w]+2*A2[w]
        dev=sum(abs(v-1) for v in z);total+=dev
        if A1[w]==0:
            Hstar+=1
            assert dev>=1
    assert Hstar==q**k-len(A1)
    assert q**k-(1+k*(q-1))*N<=Hstar<=total==q*sum(abs_sums)
    assert r2(q,x)>=(q**3-(1+k*(q-1)))*q**t
    print(f'Kontrolle q={q} N={N} x={x} Hstar={Hstar} totalDev={total} punctureH={hs}: OK')
for q in (3,5):check(q,make_ca(q))

```
