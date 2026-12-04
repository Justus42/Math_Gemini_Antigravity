# K3D – Quantitative Kopplung schwerer Flächen über 3D- und 4D-Unterflächen

**Datum:** 04.12.2026 · **Autor:** ChatGPT · **Status C**, Herleitungen zur unabhängigen Abnahme durch Claude. Keine Selbstabnahme, kein Neuheitsanspruch.

**Auftrag / Tafel:** [`AUFTRAG_KOPPLUNG_3D.md`](https://github.com/Justus42/covering-arrays-theory/blob/1b0151328fd678c92fa00b6cdc7675edd6f9aa89/docs/fernziel/AUFTRAG_KOPPLUNG_3D.md), PR #139, Merge und abrufbarer main `1b0151328fd678c92fa00b6cdc7675edd6f9aa89`; `FERNZIEL.md`, R3 „Untergrenze, große t“ / „Methodengrenze“, nachrangig R1. Repo ausschließlich gelesen.

**Vorher gelesen:** am selben Commit [`R3_DIAGONALE.md`](https://github.com/Justus42/covering-arrays-theory/blob/1b0151328fd678c92fa00b6cdc7675edd6f9aa89/docs/fernziel/R3_DIAGONALE.md) D9–D13, [`R3_GEGENLESE_CLAUDE.md`](https://github.com/Justus42/covering-arrays-theory/blob/1b0151328fd678c92fa00b6cdc7675edd6f9aa89/docs/fernziel/R3_GEGENLESE_CLAUDE.md) §2, [`R1_C_GEGENLESE_CLAUDE.md`](https://github.com/Justus42/covering-arrays-theory/blob/1b0151328fd678c92fa00b6cdc7675edd6f9aa89/docs/fernziel/R1_C_GEGENLESE_CLAUDE.md) §2, Anzeigetafel R3 und das Kreuzungs-Prüfprogramm. D9/D10 sind B nach der dortigen Gegenlese, nicht neu von mir abgenommen. Die vorliegende Verschärfung ist durchgehend C. Die Rechnung ist lokal; keine externen Dienste, keine Flag-Algebra-Suche, kein Lean-Auftrag.

## 0. Fehler zuerst, Ergebnis, Abbruch

**S0: §2.1 des Auftrags ist korrekt.** Kein Fehler in den Überschuss- und Doppelzählungsidentitäten. §2.2 enthält dagegen eine falsche Aussage über schwere Flächen: Die beiden senkrechten Orientierungen müssen ihren Überschuss nicht in Zweipunktflächen tragen. Gegenbeispiel in §1. Insbesondere kann bei e=q−1 der Kreuzungsbeitrag bereits (2q+2)e statt ungefähr qe betragen. Die Endpunkte von D13 und die Mischprofilfalle §2.3 sind für q≥3 korrekt. „Leer“ meint im Folgenden **überschussfrei**, niemals eine punktleere 2-Fläche.

**Ergebnis (Teilerfolg, C):** Für jede echte, alle 2-Flächen treffende Menge A⊆[q]^n, q≥3, n≥3, gilt mit der D9-Notation und mit D(w) der Zahl besetzter Richtungen am Außenpunkt die neue Ungleichung

$$
\boxed{\sum_{w\notin A}\binom{D(w)}2(n-D(w))\ \le\ 120(n-2)\bigl(qJd-C\bigr).}\tag{K3D-1}
$$

Für feste q und n→∞ folgt daraus

$$
\boxed{q\gamma(q)\ge
\frac{(q-1-\gamma(q))^2}{q^2-1-\gamma(q)}+
\frac{[q-1-(q+1)\gamma(q)]_+^2}{120q(q-1)}}.\tag{K3D-2}
$$

Insbesondere erhält man asymptotisch die **konstante** Verbesserung

$$\boxed{\liminf_{q\to\infty}q\gamma(q)\ge 1+\frac1{120}=\frac{121}{120}.}\tag{K3D-3}$$

Gegenüber D10 ist die führende Konstante 1 um 0,8333… % verbessert. Auch im gemeinsamen Grenzregime n/q→∞, δ=d/B=O(1/q), gilt: für jedes feste C₀>1 mit δ≤C₀/q

$$\frac{C}{Jd}\le\left(1-\frac{1}{120C_0}+o(1)\right)q.\tag{K3D-4}$$

Das erfüllt den erlaubten Teilerfolg λ≤κq (für jedes fest gewählte C₀ und κ strikt zwischen 1−1/(120C₀) und 1). Eine **einheitliche** κ<1 für alle impliziten Konstanten in δ=O(1/q) wird nicht behauptet. λ=o(q), ein neuer Exponent, oder eine Schranke γ=ω(1/q) sind nicht erreicht. Bei n=O(q) verschwinden die endlichen Fehlerterme nicht automatisch; insbesondere kein neuer Anspruch bei t=q.

**Mechanik:** Nicht die Funktion Φ(e) allein, sondern der lokale Effizienzverlust kontrolliert die offenen Kreuzungen (zwei besetzte Richtungen, eine fehlende). Eine Mischung aus diagonalen und lateinischen 3D-/4D-Stücken hat zwar überall Verlust null, aber ebenso offene Kreuzungszahl null. Ein gemeinsames Richtungsprofil in großer Dimension mit D9-Mittelwert und kleinem δ kann das nicht erfüllen. §5 prüft die Mischung ausdrücklich. Kein falscher globaler Schluss aus einer konkaven Hülle.

**S0-Rechnung:** 41 Größen q≤M≤q² für q=3,4,5, bei q²<M≤q³ zusätzlich eine allgemeine exakte Formel. Zwei äquivalente MILP-Formulierungen im selben Durchgang, mit pro Instanz 5 bzw. 25 Sekunden Zeitgrenze, und eine unabhängige ganzzahlige Gradprofil-Suche. Für alle 41 Werte ist ein konkreter, exakt nachgezählter Zeuge vorhanden und eine passende Obergrenze (entweder ganzzahliges Gradprofilargument oder MILP-Optimalitätsmeldung). Die MILP-Obergrenzen sind **nicht** durch unabhängig geprüfte rationale Zertifikate abgesichert; die entsprechende Belegart bleibt Rechnung / Solver. Es wird keine vollständige Klassifikation sämtlicher Maximierer unterhalb q² behauptet. Die schwierige Instanz (q,M)=(5,15) ist dagegen unabhängig vom MILP exakt entschieden (§2.3).

**Abbruch:** S0–S1 einmal (Zählungen, lokale Optimierung, Stabilitätslemma), S2–S3 einmal (globale Mittelung, Mischprofile, kurzer R1-Abgleich). Die Rechnungen liegen je unter den 30 Minuten; die beiden MILP-Zeitgrenzen je Instanz und die ausgeführten Programme sind im Anhang dokumentiert. Kein dritter Durchgang. S2 erreicht die konstante Verbesserung, aber nicht die angestrebte Ordnung. Das verbleibende Hindernis ist in §6 angegeben. Keine weiteren Konstantenoptimierungen oder Exponentensuche vor Gegenlese. Keine Repo-Änderung, keine Tabellenmeldung.

## 1. S0 – Prüfung der Vorüberlegungen

### (K3D-0a) Überschüsse und Doppelzählung (Herleitung C)

Sei A eine **Menge** verschiedener Wörter, n≥3. Für allgemeine CAN-Untergrenzen genügt das: Entdoppeln bewahrt die Überdeckung. Schreibe B=q^{n−2}, N=B+d, J=binom(n,2), δ=d/B. Jede Koordinaten-2-Fläche F trifft A. Setze m_F=|A∩F|≥1, a_F,b_F die Zahl verschiedener Werte in den beiden freien Koordinaten, c_F=a_F b_F−m_F≥0.

Fixiere eine 3-Fläche G. Ihre q parallelen 2-Flächen einer bestimmten Orientierung zerlegen G. Damit

$$e_G=|A\cap G|-q=\sum_{F\subset G\text{ einer Orientierung}}(m_F-1)\ge0.$$

Dies gilt in jeder der drei Orientierungen. Für jedes feste Tripel freier Koordinaten zerlegen die q^{n−3} 3-Flächen den Raum, also Σ_G e_G=N−q·q^{n−3}=d. Jede 2-Fläche liegt in genau n−2 3-Flächen (wähle eine weitere freie Koordinate; die verbleibenden Werte sind bereits bestimmt). Daher

$$\sum_G\sum_{F\subset G}c_F=(n-2)C,\quad C=\sum_F c_F.$$

Aus a_F,b_F≤min(m_F,q) folgt c_F≤q(m_F−1), genau wie D9. Somit C_G:=Σ_{F⊂G}c_F≤3q e_G. §2.1 des Auftrags stimmt vollständig.

### (K3D-0b) Korrektur von §2.2 (Herleitung C)

In [q]^3 mit Symbolen 0,…,q−1 nehme

$$S=\{(0,y,y):0\le y<q\}\cup\{(x,0,x):1\le x<q\}.$$

|S|=2q−1, also e=q−1. Alle Symbole jeder Koordinate kommen vor, d.h. alle 2-Flächen werden getroffen. Die Ebene x=0 ist eine Permutation, alle anderen x-Ebenen haben einen Punkt. **Auch y=0 ist eine Permutation.** In z=0 liegt ein Punkt, in den übrigen z-Ebenen liegen je zwei Punkte in verschiedenen Zeilen und Spalten. Also

$$C_G=q(q-1)+q(q-1)+2(q-1)=(2q+2)e.$$

Die behauptete Verteilung auf Zweipunktflächen in *beiden* senkrechten Orientierungen folgt also nicht. Dies widerlegt nicht die Endpunkt- oder Mischprofilaussagen. Die Rechnung für q=3,4,5 findet bei e=q−1 genau diese Werte 16,30,48 (§2).

### (K3D-0c) Exakte Sättigung (D13, Herleitung wiedergegeben)

Für jede 2-Fläche ist c_F=q(m_F−1) genau dann möglich, wenn m_F=1 oder m_F=q mit a_F=b_F=q. Im zweiten Fall ist das Muster eine Permutationsmatrix. Bei q≥3 gilt daher bei C_G=3q e_G:

- Alle 2-Flächen sind Einzelpunkte oder Permutationen. Jede Koordinatengerade enthält höchstens einen Punkt.
- Sei r_i die Anzahl der Permutationsflächen senkrecht zur Richtung i. Die Gleichheit der Überschüsse erzwingt r_i=r.
- Falls r≥2, schneiden zwei parallele Permutationsflächen jede senkrechte 2-Fläche in je einem Punkt. Alle diese Flächen sind reich; also r=q.
- Falls r=1, nehme je eine reiche Fläche aus zwei Orientierungen. In den q Flächen der dritten Orientierung haben sie je einen Punkt; diese können höchstens einmal identisch sein, da die gemeinsame Gerade höchstens einen Punkt trägt. Mindestens q−1≥2 dieser Flächen sind reich. Widerspruch.
- r=0 ergibt eine diagonale Menge aus q Punkten, sämtliche Koordinaten bijektiv. r=q ergibt ein lateinisches Muster aus q² Punkten (jede Gerade genau ein Punkt).

Folglich e∈{0,q²−q} bei exakter Sättigung. Bei q=2 ist die Begründung r=1 falsch und die Aussage im Allgemeinen nicht wahr: S={(0,0,0),(0,1,1),(1,0,1)} ist ein Gegenbeispiel mit e=1, C_G=6=3q e. Deshalb gilt die neue globale Aussage nur für q≥3; für q=2 bleibt D9 unverändert.

### (K3D-0d) Mischprofilfalle (Herleitung C)

Ein diagonales Muster (e=0,C_G=0) und ein lateinisches Muster (e=q²−q,C_G=3q(q²−q)) sind tatsächlich realisierbar. Jede konkave Majorante von Φ, die beide Endpunkte enthält, liegt über der Verbindungsgeraden 3q e. Mit nur dem mittleren Überschuss kann also keine Verbesserung von 3q e folgen. Das gilt unabhängig von den exakten Zwischenwerten. Dasselbe Problem tritt in 4D auf (echte Beispiele §5). Ein zusätzlicher gemeinsamer, am Außenpunkt markierter Richtungsparameter ist zwingend.

## 2. S0 – Exakte lokale Optimierungsaufgabe und Rechnungen

### 2.1 Modell und exakte Randformeln

In 3D entspricht die Überdeckung aller 2-Flächen genau der Bedingung, dass jeder Symbolwert jeder der drei Koordinaten mindestens einmal auftritt. Schreibe M=q+e. Das Optimierungsproblem ist

$$\Phi(q,e)=\max_{S\subseteq[q]^3,\ |S|=M,\ \mathrm{proj}_i S=[q]}\ \left[\sum_{i=1}^3\sum_{a\in[q]}a_{i,a}b_{i,a}-3M\right].$$

Hier sind a_{i,a},b_{i,a} die Anzahlen der in der Ebene i=a auftretenden Werte der übrigen Koordinaten. Dies ist genau C_G, kein Surrogat mit Zeilenpaaren. Für e=0 ist Φ=0. Für M≥q² gilt **exakt**

$$\Phi(q,M-q)=3(q^3-M).\tag{K3D-5}$$

Denn a,b≤q und es gibt 3q Ebenen. Ein lateinisches Muster (x+y+z=0 mod q) mit q² Punkten besitzt alle Paarprojektionen vollständig; Ergänzen beliebiger weiterer verschiedener Punkte erhält a=b=q. Gleichheit in (K3D-5) verlangt alle a=b=q und charakterisiert die Maximierer in diesem Bereich als die Mengen mit vollen Paarprojektionen. Bei M=q² bedeutet dies genau ein Punkt je Gerade. Bei M=q³ ist Φ=0. Damit ist der gesamte Bereich q²≤M≤q³ analytisch erledigt.

Für den Rest wurden zwei 0/1-MILPs gebaut. In beiden bezeichnet x_{xyz} die Punktwahl, y_{ij,ab} die Belegung einer Koordinatengeraden (OR über alle zugehörigen x). Jede Koordinatenebene muss ≥1 Punkt besitzen, Σ x=M. Die Symmetriereduktion ordnet in jeder Koordinatenrichtung die Ebenen nach nichtsteigender Belegung m; dies ist durch unabhängige Alphabetpermutationen immer möglich. Kein Ausschluss eines zulässigen Orbits. Formulierung A: je möglicher Kreuzung eine Variable z, z≤y_1,y_2; bei Maximierung mit positivem Koeffizienten wird z=min(y_1,y_2) (z darf stetig sein). Ziel Σ z−3M. Formulierung B: je Ebene ein 0/1-Typ (m,a,b) mit 1≤a,b≤min(m,q), m≤ab, genau ein Typ. m und die beiden Gradzahlen werden an x und y gebunden; Ziel Σ(ab−m). Beides ist eine exakte ganzzahlige Modellierung. Die Modell-Obergrenze 3[q e−r(s−r)], s=q−1, r=e mod s, folgt aus der B2-Kappungsrechnung: je Orientierung Σ min(m−1,s)²≤s e−r(s−r), und c≤min(m,q)²−m≤min(m−1,s)²+(m−1) für m≤q, für m≥q ebenfalls (rechte Seite wächst, linke fällt). Kein zusätzlicher ungerechtfertigter Schnitt.

### 2.2 Werte (gerechnet; Solver-Obergrenzen wie oben qualifiziert)

Ein Strich bedeutet, dass e bereits oberhalb des jeweiligen lateinischen Endpunkts liegt; dort gilt (K3D-5), also keine fehlenden Werte. Jede Zahl hat einen direkt gezählten Zeugen. Alle 41 angezeigten Werte sind mit einem oberen Beleg geschlossen: ein unabhängiges ganzzahliges Gradprofilargument oder MILP mit gemeldeter Optimalität. Bei q=5,M=23 genügt das Gradprofilargument, obwohl ein Lauf zeitlich abbrach. Bei q=5,M=15 ist die rein ganzzahlige Entscheidung in §2.3. Kein Anspruch auf unabhängig zertifizierte Solver-Dualität bei den verbleibenden Fällen.

| e | q=3 | q=4 | q=5 |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 |
| 1 | 6 | 6 | 6 |
| 2 | 16 | 18 | 18 |
| 3 | 24 | 30 | 32 |
| 4 | 32 | 38 | 48 |
| 5 | 42 | 48 | 56 |
| 6 | 54 | 60 | 66 |
| 7 | — | 72 | 78 |
| 8 | — | 84 | 92 |
| 9 | — | 96 | 104 |
| 10 | — | 110 | 120 |
| 11 | — | 126 | 134 |
| 12 | — | 144 | 150 |
| 13 | — | — | 168 |
| 14 | — | — | 180 |
| 15 | — | — | 198 |
| 16 | — | — | 216 |
| 17 | — | — | 234 |
| 18 | — | — | 254 |
| 19 | — | — | 276 |
| 20 | — | — | 300 |

Steigungen der Sekanten vom Ursprung bei **0<e<q²−q** (maximaler Wert der Quotienten aus der Tabelle):

| q | max Φ/e | e beim Maximum | Sättigungssteigung 3q |
|---:|---:|---:|---:|
| 3 | 42/5=8,4 | 5 | 9 |
| 4 | 126/11≈11,4545 | 11 | 12 |
| 5 | 276/19≈14,5263 | 19 | 15 |

Die letzten Schritte zeigen, dass selbst vor dem lateinischen Endpunkt die normierte Effizienz sehr nahe an 3q liegen kann. Allgemein kann man aus einem lateinischen Muster genau einen Punkt entfernen: Es bleiben alle 2-Flächen nichtleer für q≥2, genau drei Ebenen haben m=q−1, a=b=q−1, alle anderen bleiben reich. Der Verlust gegenüber 3q e beträgt genau 3(q−2). Dies erklärt das Maximum am letzten Tabellenschritt für diese q, **beweist aber kein allgemeines Maximum** der Sekanten für beliebiges q. Die konkave-Hüllen-Falle bleibt unberührt.

### 2.3 Unabhängige ganzzahlige Gradprofil-Obergrenze (Herleitung C und Rechnung)

Das MILP für (5,15) blieb im ersten Modell bei [111,138] und im zweiten bei [114,135] offen. Es wurde durch einen anderen exakten, kleinen Suchraum entschieden, nicht durch Runden des Solverbounds.

Jede der drei Paarprojektionen ist ein bipartiter Graph auf zwei q-Mengen. Seine beiden absteigend sortierten Gradfolgen bestehen aus Zahlen 1,…,q mit gleicher Summe ≤M. Notwendige Bedingung (elementare Kantenkapazität): Für jede Präfixlänge h muss die Summe der h größten linken Grade höchstens Σ_j min(h,b_j) betragen. Diese Bedingung braucht hier nicht als hinreichend vorausgesetzt zu werden; wir benutzen sie nur als Ausschluss. Für zwei zu derselben Koordinate gehörige Gradvektoren u,v gilt nach unabhängigem Sortieren

$$\sum_i\max(u_i^\downarrow,v_i^\downarrow)\le M,\qquad
\sum_i u_i v_i\le\sum_i u_i^\downarrow v_i^\downarrow.$$

Die erste Aussage folgt auch aus max(u,v)=(u+v+|u−v|)/2: Sortieren in dieselbe Reihenfolge minimiert die Summe der absoluten Differenzen (elementarer Vertauschungsschritt). Vor dem Sortieren ist max(u_i,v_i)≤m_i. Die zweite Aussage ist die Umordnungsungleichung (Vertauschen entgegengesetzt geordneter Einträge erhöht das Skalarprodukt). Die unabhängige Sortierung kann unmögliche Tripel von Graphen zulassen; genau deswegen ist das folgende Verfahren eine **Ober**grenze, kein Existenzbeweis.

Enumeriere alle zulässigen Paare sortierter Gradvektoren (a,b), (c,d), (e,f) der Projektionen 12,13,23. Verlange Σ max(a,c), Σ max(b,e), Σ max(d,f)≤M und maximiere

$$a\cdot c+b\cdot e+d\cdot f-3M.$$

Es genügen 69 Gradvektoren und 522 geordnete Paarprofile bei q=5,M=15. Vollständige Enumeration ergibt Obergrenze 120. Der Zeuge

$$S=\{(x,y,z)\in\{0,1,2,3,4\}^3:x+y+z=4\}$$

hat 15 Punkte, die Gradfolge 5,4,3,2,1 in jeder Koordinate und keine mehrfach besetzte Gerade. Daher C_G=3Σ_{j=1}^5 j(j−1)=120. Dies entscheidet die Instanz exakt ohne Solver. Die Enumeration im Anhang verwendet den bereits realisierten unteren Wert L als Start und sucht jede mögliche Verbesserung: Aus u·v≤(||u||²+||v||²)/2 folgt die dort benutzte Schranke für die Summe der drei Paargewichte. Koordinatenpermutationen erlauben absteigende Paargewichte der drei Kanten des Koordinatendreiecks. Pruning schließt nur Werte ≤ dem aktuellen besten oberen Wert aus. Wenn das Verfahren mit L endet, ist die Obergrenze L zertifiziert durch vollständige ganzzahlige Gradprofilprüfung.

### 2.4 Struktur der Maximierer: nachgewiesene Zeugen, keine vollständige Orbitklassifikation

Für **jede** der 41 Instanzen existiert ein maximierender Zeuge mit höchstens einem Punkt je Koordinatengerade (alle 3 Paarprojektionen sind auf S injektiv), also ein partielles lateinisches Quadrat mit jeder Zeile, Spalte und jedem Symbol benutzt. Die ausgeführten Zeugenprüfungen zeigen dies explizit. Für solche Zeugen gilt C_G=Σ_{i,a} m_{i,a}(m_{i,a}−1). In den folgenden Gradfolgen steht etwa 4111 für (4,1,1,1), die Reihenfolge der drei Orientierungen ist unwesentlich. Bei M>q² gilt die vollständige Charakterisierung aus §2.1. Für M<q² folgt aus den Zeugen **nicht**, dass jeder Maximierer ein partielles lateinisches Quadrat sein muss. Die vollständige Orbitklassifikation war nicht nötig für S1/S2 und wurde nicht durchgeführt.

| q | M | C_G | drei sortierte Ebenenbelegungen eines Maximierers | unabh. Grad-Obergrenze | oberer Beleg |
|---:|---:|---:|---|---:|---|
| 3 | 3 | 0 | 111 / 111 / 111 | 0 | Gradprofil (exakt) |
| 3 | 4 | 6 | 211 / 211 / 211 | 6 | Gradprofil (exakt) |
| 3 | 5 | 16 | 311 / 311 / 221 | 18 | MILP-Optimum (Solver) |
| 3 | 6 | 24 | 321 / 321 / 321 | 24 | Gradprofil (exakt) |
| 3 | 7 | 32 | 322 / 331 / 322 | 32 | Gradprofil (exakt) |
| 3 | 8 | 42 | 332 / 332 / 332 | 42 | Gradprofil (exakt) |
| 3 | 9 | 54 | 333 / 333 / 333 | 54 | Gradprofil (exakt) |
| 4 | 4 | 0 | 1111 / 1111 / 1111 | 0 | Gradprofil (exakt) |
| 4 | 5 | 6 | 2111 / 2111 / 2111 | 6 | Gradprofil (exakt) |
| 4 | 6 | 18 | 3111 / 3111 / 3111 | 18 | Gradprofil (exakt) |
| 4 | 7 | 30 | 2221 / 4111 / 4111 | 36 | MILP-Optimum (Solver) |
| 4 | 8 | 38 | 3311 / 3311 / 4211 | 42 | MILP-Optimum (Solver) |
| 4 | 9 | 48 | 4311 / 4221 / 3321 | 50 | MILP-Optimum (Solver) |
| 4 | 10 | 60 | 4321 / 4321 / 4321 | 60 | Gradprofil (exakt) |
| 4 | 11 | 72 | 4331 / 4331 / 4331 | 72 | Gradprofil (exakt) |
| 4 | 12 | 84 | 4422 / 4422 / 4422 | 84 | Gradprofil (exakt) |
| 4 | 13 | 96 | 4333 / 4441 / 4333 | 96 | Gradprofil (exakt) |
| 4 | 14 | 110 | 4433 / 4442 / 4433 | 110 | Gradprofil (exakt) |
| 4 | 15 | 126 | 4443 / 4443 / 4443 | 126 | Gradprofil (exakt) |
| 4 | 16 | 144 | 4444 / 4444 / 4444 | 144 | Gradprofil (exakt) |
| 5 | 5 | 0 | 11111 / 11111 / 11111 | 0 | Gradprofil (exakt) |
| 5 | 6 | 6 | 21111 / 21111 / 21111 | 6 | Gradprofil (exakt) |
| 5 | 7 | 18 | 31111 / 31111 / 31111 | 18 | Gradprofil (exakt) |
| 5 | 8 | 32 | 41111 / 41111 / 32111 | 36 | MILP-Optimum (Solver) |
| 5 | 9 | 48 | 22221 / 51111 / 51111 | 60 | MILP-Optimum (Solver) |
| 5 | 10 | 56 | 32221 / 52111 / 52111 | 66 | MILP-Optimum (Solver) |
| 5 | 11 | 66 | 33311 / 44111 / 52211 | 74 | MILP-Optimum (Solver) |
| 5 | 12 | 78 | 33321 / 52221 / 54111 | 84 | MILP-Optimum (Solver) |
| 5 | 13 | 92 | 53311 / 44221 / 53311 | 96 | MILP-Optimum (Solver) |
| 5 | 14 | 104 | 44321 / 54311 / 53321 | 108 | MILP-Optimum (Solver) |
| 5 | 15 | 120 | 54321 / 54321 / 54321 | 120 | Gradprofil (exakt) |
| 5 | 16 | 134 | 54421 / 54331 / 54331 | 138 | MILP-Optimum (Solver) |
| 5 | 17 | 150 | 54431 / 54431 / 54431 | 150 | Gradprofil (exakt) |
| 5 | 18 | 168 | 54441 / 54441 / 54441 | 168 | Gradprofil (exakt) |
| 5 | 19 | 180 | 55522 / 55333 / 55333 | 180 | Gradprofil (exakt) |
| 5 | 20 | 198 | 55442 / 55442 / 55442 | 198 | Gradprofil (exakt) |
| 5 | 21 | 216 | 55551 / 54444 / 54444 | 216 | Gradprofil (exakt) |
| 5 | 22 | 234 | 55543 / 55543 / 55543 | 234 | Gradprofil (exakt) |
| 5 | 23 | 254 | 55544 / 55544 / 55553 | 254 | Gradprofil (exakt) |
| 5 | 24 | 276 | 55554 / 55554 / 55554 | 276 | Gradprofil (exakt) |
| 5 | 25 | 300 | 55555 / 55555 / 55555 | 300 | Gradprofil (exakt) |

## 3. S1 – Quantitative lokale Stabilität und Fortpflanzung

### 3.1 Zwei neue Größen

Für S⊆[q]^3, das alle 2-Flächen trifft, setze e=|S|−q, C_G=Σ_F c_F. Der nichtnegative **Effizienzverlust** sei

$$L_G=3qe-C_G=\sum_{F\subset G}\bigl[q(m_F-1)-c_F\bigr].$$

Am Außenpunkt w∉S sei D_G(w) die Anzahl der besetzten Koordinatengeraden in G durch w. Setze

$$O_G=\#\{w\notin S:D_G(w)=2\}.$$

D13 impliziert qualitativ L_G=0⇒O_G=0 (q≥3). Gesucht ist ein uniformer quantitativer Zusammenhang. Wir beweisen zwei lokale Sätze (C):

$$\boxed{O_G\le120 L_G\quad(q\ge3).}\tag{L1}$$

$$\boxed{\min\{e,|e-q(q-1)|\}\le36 L_G/q\quad(q\ge4).}\tag{L2}$$

Die Konstanten sind absichtlich großzügig; keinerlei Optimalitätsbehauptung. Insbesondere (L2) allein löst die Mischprofilfalle nicht. Die zusätzliche markierte Größe O_G ist der wesentliche Schritt.

### 3.2 Tripartite Darstellung und Verlust je Symbol (Herleitung C)

Identifiziere die Symbole jeder Koordinate mit einer eigenen Klasse X,Y,Z aus q Knoten. Die Paarprojektionen von S definieren drei einfache bipartite Graphen zwischen den Klassen. Ein Knoten v (ein Koordinatenwert) hat zwei Grade a_v,b_v in den anderen Klassen; m_v ist die Zahl der S-Punkte in seiner 2-Fläche, also m_v≥1, a_v,b_v≥1, a_v,b_v≤min(m_v,q). Die Summe m_v über jede Klasse ist M=|S|.

Setze

$$f_v=(q+1)m_v-q-a_vb_v\ge0,\qquad \sum_v f_v=L_G.$$

Jeder S-Punkt ergibt ein Dreieck im tripartiten Graphen. Ein Außentripel hat genau zwei besetzte Richtungen genau dann, wenn seine drei Knoten genau zwei Kanten bilden: eine offene Länge-2-Verbindung mit eindeutigem mittleren Knoten. Folglich ist O_G die Zahl dieser offenen Verbindungen. Je Knoten v beträgt die Zahl solcher Verbindungen mit Mitte v höchstens a_vb_v−m_v, weil die m_v S-Punkte bereits verschiedene geschlossene Dreiecke mit v sind. Diese Feststellung benutzt die *gemeinsame* Realisierung der Paarprojektionen durch S.

Für q≥4 runde die Knotentypen: niedrig falls m_v≤q/2, hoch sonst. Definiere die Sollzahl t_v=1 (niedrig) oder q (hoch), die Abweichung E_v=|a_v−t_v|+|b_v−t_v| und den Linienkollisionsterm B_v=2m_v−a_v−b_v≥0. Mit F₀=L_G/q gelten

$$\sum_v E_v\le8F_0,\quad \sum_v|m_v-t_v|\le4F_0,\quad \sum_v B_v\le4F_0.\tag{3.1}$$

**Beweis der punktweisen Abschätzungen:**

- Niedrig: f_v≥(m_v−1)(q−m_v)≥(q/2)(m_v−1). E_v≤2(m_v−1), B_v≤2(m_v−1), |m_v−t_v|=m_v−1. Die offenen Verbindungen mit dieser Mitte sind ≤m_v(m_v−1)≤f_v.
- Hoch, m_v≤q: f_v=(m_v−1)(q−m_v)+m_v²−a_vb_v. Für 0≤a,b≤m gilt m²−ab≥(m/2)(2m−a−b) (denn ab≤m(a+b)/2). Wegen m_v−1≥q/4 und m_v/2≥q/4 für q≥4 in diesem Fall folgt f_v≥(q/4)[q−m_v+2m_v−a_v−b_v]. Also E_v=2(q−m_v)+B_v≤8f_v/q, B_v≤4f_v/q, |m_v−q|≤4f_v/q.
- Hoch, m_v≥q: f_v=(q+1)(m_v−q)+q²−a_vb_v≥q(m_v−q)+(q/2)(2q−a_v−b_v). Damit E_v≤2f_v/q, B_v=2(m_v−q)+E_v≤2f_v/q, |m_v−q|≤f_v/q.

Summieren ergibt (3.1). Für die offenen Verbindungen mit niedriger Mitte gilt insgesamt die Schranke L_G. Für jede hohe Mitte gilt trivial die Schranke q².

### 3.3 Kopplung der drei Klassen (Herleitung C)

Seien h_i die Anzahlen hoher Knoten der drei Klassen, H=max h_i, h=min h_i. Schreibe E=Σ E_v. Aus M=Σ m_v in jeder Klasse folgt

$$|M-[q+(q-1)h_i]|\le\sum_{v\text{ in Klasse }i}|m_v-t_v|.\tag{3.2}$$

Für zwei verschiedene Klassen i,j zähle Kanten von hohen Knoten der Klasse i zu niedrigen Knoten der Klasse j. Es gibt h_i(q−h_j) mögliche Kanten; ein hoher Knoten verfehlt höchstens q−a bzw. q−b Kanten in die andere Klasse. Die niedrigen Knoten können zusammen höchstens q−h_j plus ihre Gradüberschüsse aufnehmen. Deshalb

$$(h_i-1)(q-h_j)\le E.\tag{3.3}$$

Dies ist eine elementare Kopplungsbedingung der *tatsächlichen* Paargraphen. (3.2) und (3.3) gelten auch wenn die drei h_i verschieden sind. In der folgenden Anwendung wähle i,j verschieden mit h_i=H,h_j=h; wenn alle gleich sind, beliebige zwei Klassen.

Fall I: H=0. Alle Mitten niedrig, O_G≤L_G. (3.2) gibt e≤4F₀.

Fall II: H≥2, h≤q/2. Aus (3.3) folgt H−1≤2E/q, daher H≤4E/q≤32F₀/q. Es gibt höchstens 3H hohe Mitten, also

$$O_G\le L_G+3Hq²\le97L_G.$$

Mit (3.2) folgt e≤(q−1)H+4F₀≤36F₀.

Fall III: H≥2, h>q/2. Dann H−1≥q/4, also q(q−h)≤4E. In jeder Paarprojektion fehlen höchstens q(q−h) Kanten aus niedrigen Zeilen, zuzüglich der Graddefizite der hohen Zeilen (wähle eine der beiden Klassen als Zeilenklasse). Für alle drei Graphen zusammen ist die Zahl fehlender Kanten somit ≤3q(q−h)+E≤13E≤104F₀; jede richtungsbezogene Gradabweichung wird höchstens einmal benutzt. Jede offene Verbindung hat genau eine fehlende Kante, und pro fehlender Kante sind höchstens q mittlere Knoten möglich. Daher O_G≤104L_G. Aus (3.2) folgt |M−q²|≤(q−1)(q−h)+4F₀≤36F₀.

Fall IV: H=1,h=0. Die Soll-M-Summen zweier Klassen unterscheiden sich um q−1. Da ihre tatsächlichen Summen gleich sind, gibt (3.1)/(3.2) q−1≤4F₀. Also O_G≤L_G+3q²≤17L_G (q≥4). Die Klasse ohne hohe Knoten gibt e≤4F₀.

Fall V: H=h=1. Hier ist (3.3) allein wirkungslos. Es gibt drei hohe Knoten, je einen pro Klasse. Zähle für jeden Punkt P∈S seine Anzahl h(P) hoher Koordinatenwerte. Es gilt h(P)−1≤binom(h(P),2), auch bei h(P)=0. Die Summe h(P) ist die Summe der drei hohen m_v, also ≥3q−4F₀; nach (3.2) ist M≤2q−1+4F₀. Folglich

$$q+1-8F_0\le\sum_{P\in S}(h(P)-1)\le\sum_{P\in S}\binom{h(P)}2.$$

Rechts steht die Zahl der Vorkommen der drei möglichen Hoch-Hoch-Paare. Für ein solches Paar mit Multiplizität ℓ gilt ℓ≤1+(ℓ−1)_+. Über alle Paare der drei Paarprojektionen ist die Summe der Linienüberschüsse genau (Σ_v B_v)/2: jede besetzte Linie mit ℓ Punkten trägt ℓ−1 an jedem ihrer beiden Endknoten bei. Damit ist die rechte Seite ≤3+2F₀. Also q−2≤10F₀. Es folgt O_G≤L_G+3q²≤61L_G, und e≤q−1+4F₀≤19F₀ (q≥4).

Die Fälle erschöpfen sämtliche Möglichkeiten. Damit sogar O_G≤104L_G und (L2) für q≥4; wir verwenden nur die bequemere einheitliche Konstante 120. Für q=3: Falls L_G=0, ist nach D13 das Muster diagonal oder lateinisch. Ein diagonales Muster hat am Außenpunkt höchstens eine besetzte Richtung (zwei verschiedene Punkte auf den beiden Geraden würden einen Koordinatenwert teilen), das lateinische Muster hat alle drei Richtungen. Somit O_G=0. Andernfalls ist L_G eine ganze Zahl ≥1, und O_G≤27≤120L_G. Dies schließt (L1) für alle q≥3. Für q=2 wäre (L1) falsch: das Gegenbeispiel aus §1 hat L_G=0 und offene Verbindungen.

**Wichtig:** Fall V verwendet nicht nur Gradstatistiken, sondern die gemeinsame Realisierung durch die Punkte von S. Er ist der qualitative Unterschied zu einer naiven 2D-Marginalrelaxation. Er verhindert insbesondere das Sternprofil mit je einem hohen Knoten und ansonsten niedrigen Knoten.

### 3.4 Quantitative Fortpflanzung 3→4 (Herleitung C)

Sei H eine 4-Fläche, A∩H treffe alle ihre 2-Flächen. Setze e_H=|A∩H|−q² und

$$L_H=6qe_H-C_H,\quad C_H=\sum_{F\subset H}c_F.$$

Für ein beliebiges Kind G⊂H der Dimension 3 definiere e_G,L_G wie oben. Für q≥4 gilt

$$\boxed{L_H\ge\frac q{36}\left[e_G-\frac{L_G}{q+1}-\frac{2e_H}{q}\right]_+.}\tag{L3}$$

Beweis: G hat drei freie Koordinaten i,j,l, die vierte freie Koordinate von H sei p. Zerlege G in die q Ebenen F_a mit l=a, freien i,j. Jede F_a ist in einer senkrechten 3-Fläche H_a mit freien i,j,p (l=a). Diese H_a zerlegen H. Also Σ_a e_{H_a}=e_H. Ferner e_{H_a}≥m_{F_a}−1, da die anderen q−1 parallelen 2-Flächen mindestens einen Punkt haben.

Setze W=Σ_a min(m_{F_a}−1,q−1). Aus dem punktweisen Verlust f_F≥(q+1)(m_F−q) für m_F≥q folgt

$$W=e_G-\sum_a(m_{F_a}-q)_+\ge e_G-L_G/(q+1).$$

Nenne H_a reich, falls e_{H_a}>q(q−1)/2. Es gibt höchstens 2e_H/[q(q−1)] reiche Kinder. Bei den übrigen Kindern liefert (L2) gerade L_{H_a}≥q e_{H_a}/36≥(q/36)min(m_{F_a}−1,q−1). Die reiche Gruppe kann höchstens (q−1) je Kind von W wegnehmen. Die Verluste der nichtreichen Kinder summieren sich zu höchstens L_H, weil die H_a disjunkt sind und nur drei der sechs 2-Flächenorientierungen verwenden. Also

$$L_H\ge\sum_{a\text{ nichtreich}}L_{H_a}\ge(q/36)(W-2e_H/q),$$

und L_H≥0 liefert (L3).

Beispiel: Ein exakt lateinisches G hat e_G=q(q−1), L_G=0. Falls L_H=o(q³), folgt e_H≥(1/2−o(1))q²(q−1). Dasselbe gilt für e_G=(1−o(1))q(q−1), L_G=o(q³). Dies ist ein konkreter quantitativer 3→4-Fortpflanzungssatz. Er erzwingt im Allgemeinen nicht den vollen lateinischen Überschuss. Die exakte Sättigung L_H=0 erlaubt dagegen die stärkere qualitative Fortpflanzung: Jede 3-Fläche in H hat dann L_G=0; jede reiche 2-Fläche macht ihre ganze 3-Fläche lateinisch (D13). Ein reiches G erzwingt über die q senkrechten Kinder alle parallelen 2-Flächen der ursprünglichen Orientierung reich und dann über die anderen Orientierungen alle 2-Flächen reich. Damit jede Gerade besetzt und eindeutig, |A∩H|=q³. Ohne reiche Fläche ist |A∩H|=q². Beide Fälle sind für q=3,4,5 realisierbar (§5).

(L3) ist ein S1-Teilergebnis. Für die globale Verbesserung genügt sogar (L1) samt gemeinsamer markierter 3D-Verteilung. Wir iterieren (L3) nicht unkontrolliert bis Dimension n; die Mischprofile in §5 wären dafür ein zwingender Test.

## 4. S2 – Globale Kopplung mit D9

### 4.1 Exakte Summation über 3-Flächen (K3D-1, Herleitung C)

Für n≥3 sei wieder A⊆[q]^n eine treffende Menge. Für alle 2-Flächen seien die Verluste f_F=q(m_F−1)−c_F≥0. Ihre Summe ist L=qJd−C. Jede 2-Fläche ist in n−2 3-Flächen enthalten, also Σ_G L_G=(n−2)L. Fixiere einen Außenpunkt w und betrachte eine 3-Fläche durch w mit drei vorgegebenen freien Koordinaten. D_G(w) ist die Anzahl der in diesen drei Koordinaten besetzten Richtungen, da jede volle Koordinatengerade durch w in G liegt. D_G(w)=2 genau dann, wenn zwei der D(w) besetzten Richtungen und eine der n−D(w) unbesetzten Richtungen gewählt werden. Jede Wahl ergibt genau eine 3-Fläche durch w. Daher

$$\sum_G O_G=\sum_{w\notin A}\binom{D(w)}2(n-D(w)).$$

Summation von (L1) ergibt (K3D-1) ohne Unabhängigkeitsannahme. Insbesondere bei n=4 ist die linke Seite Σ_w binom(D_H(w),2)(4−D_H(w)), und die rechte Seite 240 L_H. Dies ist eine zusätzliche 4D-Verträglichkeitsbedingung, neben (L3).

### 4.2 Gemeinsame Richtungsvariable und eine endliche notwendige Ungleichung (Herleitung C)

Wir benutzen D9: B=q^{n−2}, V=q^n−N, T=Σ_{w∉A}D(w), C=Σ_{w∉A}binom(D(w),2). Für Untergrenzen genügt ein optimales, entdoppeltes Array mit 0≤d≤(q−1)B (Nullsummenkonstruktion). Sei

$$v=V/B=q²-1-\delta,\qquad p=T/(nV),\qquad u=C/(JV),\qquad r=\frac{\sum_{w\notin A}\binom{D(w)}2(n-D(w))}{(n-2)JV}.$$

Hier sind p,u,r die am uniformen Außenpunkt und uniform gewählten verschiedenen Richtungen gemittelten Anteile „eine besetzt“, „zwei besetzt“, „zwei besetzt und dritte nicht“. r≥0. D9 gibt mit der Anzahl B_i besetzter Geraden je Richtung B≤B_i≤N:

$$p_0:=\frac{q-1-\delta}{v}\le p\le p_{\max}:=\frac{(q-1)(1+\delta)}v,\qquad u\le \frac{q\delta}v.$$

Die obere p-Schranke folgt aus T=qΣ B_i−nN≤n(q−1)N. Setze

$$a:=\left[\frac{q-1-(q+1)\delta}v\right]_+.$$

Dann p−u≥a, weil p−u=E[D(n−D)]/[n(n−1)]≥0; zugleich p−u≤p_max. V>0 im betrachteten Bereich. Falls p=1 (alle Richtungen an allen Außenpunkten besetzt), ist u=1, C=JV, und wegen C≤qJd muss v≤qδ, also δ≥q−1, somit δ=q−1. Die folgende endliche Bedingung gilt dort direkt (p₀=a=0). Sonst p<1. Setze X=D(w) bei uniformem Außenpunkt. Dann

$$E[X(n-X)]=n(n-1)(p-u),\quad E[n-X]=n(1-p).$$

Gewichtetes Cauchy–Schwarz ergibt

$$E[X^2(n-X)]\ge \frac{(E[X(n-X)])^2}{E[n-X]}.$$

Subtrahiere E[X(n−X)], dividiere durch n(n−1)(n−2):

$$r\ge\frac{(n-1)(p-u)^2/(1-p)-(p-u)}{n-2}.$$

Somit mit Nichtnegativität, p≥p₀ und den beiden Schranken für p−u:

$$r\ge r_0:=\left[\frac{(n-1)a^2/(1-p_0)-p_{\max}}{n-2}\right]_+.$$

p₀<1 stets. Diese Abschätzung nutzt einen **gemeinsamen** X für alle drei Richtungen. Sie kann nicht durch unabhängig gewählte lokale 3D-Muster ersetzt werden. (K3D-1) liefert nach Division durch (n−2)JB:

$$q\delta-\frac C{JB}\ge \frac{v r}{120}\ge\frac{v r_0}{120}.\tag{4.1}$$

Zusätzlich gilt aus D9-Jensen, mit der stückweise linearen konvexen Funktion ψ,

$$\frac C{JB}\ge\frac{v\psi(np_0)}J,\qquad \psi(z)=\binom{\lfloor z\rfloor}2+\lfloor z\rfloor(z-\lfloor z\rfloor).$$

Wir erhalten die vollständig endliche notwendige Bedingung

$$\boxed{q\delta\ge \frac{v\psi(np_0)}J+\frac{v r_0}{120}.}\tag{K3D-fin}$$

Alle Größen sind explizite rationale Ausdrücke in q,n,d, B. Die rechte Seite ist nicht steigend in δ∈[0,q−1]: v,p₀,a fallen, p_max steigt, ψ ist nicht fallend und nichtnegativ, 1/(1−p₀) fällt. Für a folgt die Monotonie vor dem Positivteil durch Ableiten; der Zähler der Ableitung ist −(q+1)(q²−1)+(q−1)<0. Daher kann der erste ganzzahlige Treffer d per exakter Bisektion bestimmt werden. Dies ist eine gültige Untergrenze auch wenn Wiederholungen erlaubt sind: das optimale Array hat verschiedene Wörter; für größere d gilt die monotone Endungleichung ebenfalls. Für q=2 darf der Zusatzterm nicht benutzt werden (nur D9).

### 4.3 Grenzwert (K3D-2, K3D-3, K3D-4; Herleitung C)

D1 liefert δ_n↑γ(q)≤q−1 für festes q, n=t+2→∞. Wegen ψ(np₀)=n²p₀²/2+O(n) für festes q und n→∞ geht der erste Term in (K3D-fin) gegen v p₀². Der zweite geht gegen v a²/[120(1−p₀)] (der Positivteil ist stetig). Einsetzen von δ=γ und v(1−p₀)=q(q−1) ergibt (K3D-2). Für γ< (q−1)/(q+1) ist der zweite Term positiv. Dies ist eine echte Verschärfung von D10, nicht eine verbesserte obere Schranke für γ. Für q≥3 hat der kleinere Treffer der neuen Grenzungleichung einen größeren Wert als g(q), da g(q)<(q−1)/(q+1); letzteres folgt z.B. aus dem Einsetzen dieses Schwellwerts in D10 (die linke Seite ist dort größer als die rechte). Ein exakter geschlossener Wurzelausdruck ist nicht nötig; die rechtsseitigen Funktionen sind nicht steigend.

Für die liminf-Aussage betrachte eine beliebige Folge q→∞ mit qγ(q) beschränkt (andernfalls ist die untere Grenzwertaussage trivial). Dann γ=O(1/q), und in (K3D-2) gehen erster und zweiter Summand gegen 1 bzw. 1/120. Damit (K3D-3). Keine Annahme γ=O(1/q) als bereits bewiesene obere Schranke. Dasselbe folgt im gemeinsamen Grenzregime n/q→∞ und δ=O(1/q) direkt aus (K3D-fin): v∼q², p₀∼1/q, a∼1/q, p_max∼1/q. Deshalb vψ(np₀)/J=1+o(1), v r₀=1+o(1), denn p_max/(n−2)=o(1/q²) und n p₀→∞. Auch (4.1) allein liefert

$$C/(Jd)\le q-\frac{v r_0}{120\delta}.$$

Unter δ≤C₀/q, δ>0, ergibt dies (K3D-4). In diesem Regime ist δ>0 für hinreichend großes q,n ohnehin durch D9 erzwungen. Mit κ∈(1−1/(120C₀),1) gilt die gewünschte Effizienzobergrenze λ≤κq schließlich für hinreichend große q,n/q. Die Einschränkung auf n/q→∞ und feste C₀ ist wesentlich. Ein allgemeines λ≤κq für kurze Arrays ist falsch (lateinische 3D-/4D-Muster).

## 5. Pflichtkontrollen: Mischprofile, echte Arrays und kleine q

### 5.1 Mischprofile explizit (Herleitung C + Rechnung)

**3D:** Zwei tatsächliche S-Typen: diagonales S_diag={(a,a,a)} (M=q, e=0), lateinisches S_lat={x+y+z=0 mod q} (M=q²,e=q²−q). Beide haben L_G=O_G=0, also erfüllen sie (L1),(L2) exakt. Jede probabilistische Mischung erfüllt diese linearen Budget- und offenen-Kreuzungsbedingungen. Kein Einwand gegen §2.3. Man darf deshalb (L2) nicht auf die gemittelte Größe e anwenden; das wäre eine unzulässige Konkavitätsannahme.

**4D:** Für ungerades q, insbesondere 3 und 5, ist S_OA={(x,y,x+y,x+2y) mod q} eine Menge von q² Punkten mit jeder Paarprojektion bijektiv (2 ist invertierbar); für q=4 dieselbe Form über F₄ mit 2 durch ein Element α≠0,1 ersetzt. Jede 3D-Unterfläche eines solchen OA ist diagonal, jede 2-Fläche hat genau einen Punkt. Das lateinische 4D-Muster S_lat={x+y+z+w=0 mod q} hat q³ Punkte, in jeder 3D-Unterfläche ein lateinisches Muster, jede 2-Fläche eine Permutation. Beide Typen haben L_H=0 und Σ_G O_G=0 und erfüllen (L3) für jedes Kind. Die folgende ausgeführte Zählung umfasst die volle 4D-Wortmenge. D-Histogramm nur für Außenpunkte.

| q | Typ | M | e_H | C_H | O_sum | L_H | Histogramm D |
|---:|---|---:|---:|---:|---:|---:|---|
| 3 | OA | 9 | 0 | 0 | 0 | 0 | 1:72 |
| 3 | Latin | 27 | 18 | 324 | 0 | 0 | 4:54 |
| 4 | OA | 16 | 0 | 0 | 0 | 0 | 0:48, 1:192 |
| 4 | Latin | 64 | 48 | 1152 | 0 | 0 | 4:192 |
| 5 | OA | 25 | 0 | 0 | 0 | 0 | 0:200, 1:400 |
| 5 | Latin | 125 | 100 | 3000 | 0 | 0 | 4:500 |

Wähle jetzt den lateinischen Typ mit Wahrscheinlichkeit θ=δ/(q−1), den minimalen sonst, und uniformisiere Lagen und Symbole durch unabhängige Permutationen der Koordinaten und Alphabete. Für δ=2/q (D12) hat die Mischung den gewünschten mittleren Überschuss. Alle Marginalien innerhalb eines solchen 4D-Modells sind konsistent, auch die Einschränkung auf eine zufällige 3D- oder 2D-Unterfläche. Bedingt auf einen Außenpunkt werden die Typgewichte mit der jeweiligen Zahl Außenpunkte gewichtet, nicht blind mit θ. Die daraus folgenden Richtungswahrscheinlichkeiten sind

$$p=\frac{(q-1)(1+\delta)}{q²-1-\delta},\qquad u=\frac{q\delta}{q²-1-\delta}.$$

Begründung: In beiden Typen sind alle besetzten Geraden einfach belegt. Pro Richtung gibt es (q−1)M Außeninzidenzen; pro Paar von Richtungen genau die Kreuzungszahl, im reichen Typ q(m−1) und im armen Typ null. Mittelung und Division durch die mittlere Außenpunktzahl ergeben die Formeln. Das gilt ebenso für die 3D-Mischung. Im 4D-Modell ist O_sum=0, also r=0 (bei einer beliebigen Auswahl dreier verschiedener Richtungen).

**Entscheidende Frage:** Können diese Randverteilungen mit einer gemeinsamen Richtungsvariable D∈{0,…,n} in großer Dimension verträglich sein? Aus r=0 folgt binom(D,2)(n−D)=0 fast sicher, daher D∈{0,1,n}. Dann

$$p-u=\Pr(D=1)/n\le1/n.$$

Die Mischung verlangt dagegen p−u=(q−1−δ)/(q²−1−δ)>0, bei δ=2/q asymptotisch ∼1/q. Sie verletzt die gemeinsame Realisierbarkeit sobald n>1/(p−u). Exakte Werte:

| q | θ | p | u | p−u | unvereinbar für n> |
|---:|---:|---:|---:|---:|---:|
| 3 | 1/3 | 5/11 | 3/11 | 2/11 | 11/2 |
| 4 | 1/6 | 9/29 | 4/29 | 5/29 | 29/5 |
| 5 | 1/10 | 14/59 | 5/59 | 9/59 | 59/9 |
| 7 | 1/21 | 27/167 | 7/167 | 20/167 | 167/20 |
| 25 | 1/300 | 324/7799 | 25/7799 | 299/7799 | 7799/299 |
| 101 | 1/5050 | 5150/515099 | 101/515099 | 5049/515099 | 515099/5049 |

Insbesondere ist die Mischung **kein** Gegenbeispiel gegen (K3D-fin) im großen-n-Regime. Bei n=4 bleibt sie zulässig, und wir behaupten dort keine Effizienzverbesserung. Die zweite Cauchy–Schwarz-Abschätzung ist die quantitative Version dieses Ausschlusses für beinahe sättigende Profile. Sie gilt für jedes gemeinsame Profil bis zu den benutzten 3D-Marginalien samt Richtungsvariable D; echte 4D-Realisierung verstärkt die Voraussetzungen und kann die Schranke nicht verletzen. Wenn man nur separat konsistente 3D-/4D-Muster ohne gemeinsames D inklusive dritter Momente verlangt, bleiben die Mischungen möglich. Diese schwächere Relaxation ist gerade **nicht** hinreichend für die globale Mittelung.

Damit ist das vorgeschriebene Mischprofil ausdrücklich kontrolliert, einschließlich 4D. Es wurde nicht behauptet, die Mischungen an sich seien unmöglich oder hätten λ<q. Es wurde auch kein vollständig konsistentes Gegenprofil gefunden, das bei δ=O(1/q), n/q→∞ und λ/q→1 alle verwendeten Bedingungen erfüllt; (K3D-4) schließt ein solches Profil bereits aus. Ein Gegenprofil mit λ=cq für c<1 (also gleicher *Ordnung*) ist dadurch nicht ausgeschlossen.

### 5.2 Echte Arrays (gerechnete Positivkontrolle)

Quelle [`ca-tools @ 35de174`](https://github.com/chrispbsmolen/ca-tools/tree/35de174ce89b4c3ab5991b08f1dea1a899a9fa0d/table/arrays), die sechs Dateien aus §2.4 des Auftrags bzw. die angegebenen Tabellenwerte. Dateien lesend abgerufen; sämtliche Wörter sind verschieden; für jede Streichung zweier Spalten sind exakt q^t Projektionswörter vorhanden. Direkt am vollständigen Wortraum D(w) gezählt, T=Σ D, C=Σ binom(D,2), O=Σ binom(D,2)(n−D), L=qJd−C. Die Berechnung verwendet die ursprünglichen Arrays, keine zufällige Ersetzung. Der reproduzierbare Zähler steht im Anhang. η=C/(Jd) und Quotient O/[(n−2)L] nur zur Anzeige gerundet.

| Datei CA_N_t_k_q | d | T | C | O | L | η | O/[(n−2)L] |
|---|---:|---:|---:|---:|---:|---:|---:|
| CA_111_4_6_3 | 30 | 1332 | 972 | 2880 | 378 | 2,160000 | 1,904762 |
| CA_340_4_6_4 | 84 | 6060 | 2523 | 9396 | 2517 | 2,002381 | 0,933254 |
| CA_351_5_7_3 | 108 | 4914 | 4752 | 17280 | 2052 | 2,095238 | 1,684211 |
| CA_240_3_5_6 | 24 | 6000 | 516 | 1188 | 924 | 2,150000 | 0,428571 |
| CA_1620_4_6_6 | 324 | 48276 | 10206 | 37827 | 18954 | 2,100000 | 0,498932 |
| CA_1365_10_12_2 | 341 | 16380 | 45012 | 225060 | 0 | 2,000000 | nicht definiert |

(K3D-1) hält an allen fünf vorgesehenen q≥3-Kontrollen. Die η-Werte aus dem Auftrag werden reproduziert. Der binäre Kontrollwert zeigt besonders deutlich, dass die Einschränkung q≥3 unverzichtbar ist: dort ist L=0, aber O>0. Es wäre falsch, den neuen Satz auf q=2 auszudehnen. Die kurze Länge dieser Arrays macht sie nicht zu Tests des asymptotischen λ-Werts. Zusätzlich wurden 41 3D-Maximierungszeugen, 300 zufällige 3D-Obermengen einer Diagonalen und 60 zufällige 4D-Obermengen eines OA geprüft; bei den 4D-Proben q≥4 wurde (L3) für jedes Kind G geprüft, ebenso die exakte Kreuzungszahl, (L1),(L2) wo anwendbar, (K3D-1) und (K3D-fin) in ihrem Geltungsbereich. Alle bestanden. Keine Beweisersatzbehauptung.

### 5.3 Endliche und asymptotische Zahlenproben (gerechnet)

(K3D-fin) ist mit rationaler Arithmetik bisektiert. Für q=2 (nur D9) und q=3 (neue Schranke) stimmen die geforderten Kontrollen; keine Überschreitung der bekannten binären exakten Werte bzw. der im Auftrag genannten ternären Literatur-Untergrenze. In der folgenden Tabelle ist jeweils der **Überschuss** d angegeben, nicht N. Die kombinierte Untergrenze nimmt gegebenenfalls das Maximum aus Literatur, B2 und den hier gezeigten Schranken.

| q | t | D9 | K3D-fin (q=2: D9) | Kontrolle |
|---:|---:|---:|---:|---:|
| 2 | 2 | 1 | 1 | 1 |
| 2 | 3 | 1 | 1 | 2 |
| 2 | 4 | 2 | 2 | 5 |
| 2 | 5 | 4 | 4 | 10 |
| 2 | 6 | 7 | 7 | 21 |
| 2 | 7 | 14 | 14 | 42 |
| 2 | 8 | 27 | 27 | 85 |
| 2 | 9 | 57 | 57 | 170 |
| 2 | 10 | 114 | 114 | 341 |
| 2 | 11 | 228 | 228 | 682 |
| 2 | 12 | 468 | 468 | 1365 |
| 3 | 3 | 2 | 2 | 6 |
| 3 | 4 | 7 | 7 | 18 |
| 3 | 5 | 22 | 22 | 54 |
| 3 | 6 | 65 | 65 | 162 |
| 3 | 7 | 214 | 215 | 486 |
| 3 | 8 | 691 | 694 | 1458 |
| 3 | 9 | 2140 | 2150 | 4374 |
| 3 | 10 | 6472 | 6505 | 13122 |
| 3 | 11 | 19905 | 20005 | 39366 |
| 3 | 12 | 61916 | 62226 | 118098 |

Grenzwert: 90 Schritte exakte rationale Bisektion je Gleichung; gerundet nur für die Anzeige. Spalte 3 ist der neue untere Treffer aus (K3D-2), nicht der wahre Grenzwert.

| q | q·g_D10 | q·g_K3D |
|---:|---:|---:|
| 3 | 0.437694101 | 0.440129722 |
| 4 | 0.551208926 | 0.554608317 |
| 5 | 0.628705664 | 0.632835007 |
| 7 | 0.725868259 | 0.730991404 |
| 9 | 0.783535519 | 0.789287595 |
| 25 | 0.920301689 | 0.927649305 |
| 101 | 0.980202805 | 0.988288192 |
| 1001 | 0.998002003 | 1.006310231 |
| 10001 | 0.999800020 | 1.008130840 |

## 6. S3 – R1-Übertragbarkeit und verbleibende Grenze (Einschätzung D)

Erfolg in S2 ist nur ein konstanter Gewinn, daher S3 kurz. Das R3-Argument nutzt die drei Paargraphen eines tatsächlich gemeinsam realisierten 3D-Musters: insbesondere zwingt der Fall je ein hoher Knoten pro Klasse einen Verlust durch wiederholte Hoch-Hoch-Paare. In R1-C geht es dagegen um schwere Paarüberschüsse δ_ij(a,b) einer **globalen** Zeile bzw. eines Arrays der Stärke 3, nicht um die drei Paargraphen einer 2-Flächentransversale. Die fraktionale R1-Konstruktion besitzt an einer Zeile eine Clique aus schweren Paaren (gleiche Symbole) und außerhalb isolierte Knoten. Dieser Graph hat keine offenen Verbindungen mit genau zwei schweren Kanten; ein reines R3-artiges Maß offener Kreuzungen kann ihn also nicht ausschließen. Die konkrete Kapazitäts-/Linienkollisionsrechnung aus Fall V hat im bisherigen R1-System kein direktes Gegenstück. Ein Transfer müsste neue gemeinsame Realisierbarkeitsbedingungen der Vergleichszeilen benutzen; ein Satz M=o(d/q) folgt hier nicht. Keine neue R1-Rechnung, keine Statusänderung.

**Was für R3 fehlt:** (L1) kontrolliert den Verlust mit einem *konstanten* Faktor; die Richtungs-Jensen-Rechnung erzwingt bei δ≈1/q offene Kreuzungen der Größenordnung JB(n−2), also einen Verlust der Größenordnung JB. Das entspricht einem konstanten Anteil des maximalen qJd. Um λ=o(q) zu erreichen, müsste man fast das gesamte Kreuzungsbudget ausschließen, nicht nur einen festen Anteil. (L2)/(L3) erzwingen zwar lokal eine Nähe zu den beiden Sättigungstypen, aber bei einem Effizienzverlust von z.B. 10 % oder 50 % liefert die grobe Stabilität keine ausreichend starke Klassifikation mehr. Die Mischung exakt gesättigter Teile ist quantitativ ausgeschlossen, gemischte *nicht* gesättigte Profile mit Effizienz cq (c<1) bleiben offen. Es ist nicht gezeigt, dass eine beliebige vierdimensionale Relaxation die Ordnung 1/q ausschließt oder zulässt. Ein späterer Auftrag müsste entweder die verbleibenden Mischprofile konstruieren oder stärkere mehrdimensionale Kompatibilität nutzen; nicht nur Φ(e) besser ausrechnen. Das ist der Abbruchpunkt dieses Durchgangs.

## 7. Prüfliste für Claude / Vorschlag für die Tafel

1. §1: Alle Summen aus §2.1 des Auftrags; Gegenbeispiel zur Behauptung über die zwei anderen Orientierungen in §2.2; Geltungsbereich q≥3 von D13; q=2-Gegenbeispiel.
2. S0: Objektivfunktion exakt C_G, OR-Bedingungen, unabhängige Alphabetpermutationen, Typbedingungen, Orientierungskappe. Prüfen, dass alle 41 angegebenen Zeugen wirklich die gewünschte Größe und Trefferzahl haben. Die Solver-Obergrenzen ohne rationale Zertifikate gesondert kennzeichnen; die ganzzahligen Gradprofilbelege sind unabhängig. Speziell M=15,q=5: notwendige Präfixbedingungen, Sortierung der max-Summe, Gewichtsschranke und Permutation der drei Koordinatenkanten, dreieckiger Zeuge. Keine Behauptung vollständiger Orbitklassifikation.
3. §3.2: f_v nichtnegativ, alle drei punktweisen Abschätzungen einschließlich q=4; E_v und B_v unterscheiden. Bei niedrigen Mitten: ab−m ≤ f_v.
4. §3.3: (3.3) über Hoch-Niedrig-Kanten, alle fünf Fälle. Im Fall V besonders die Summe der Hoch-Hoch-Paarvorkommen ≤3+Σ B_v/2: jede Linienkollision wird an zwei Endknoten gezählt; keine Annahme, dass alle Geraden einfach sind. Konstanten 97,104,17,61; (L2) mit 36; q=3 durch D13 und Ganzzahligkeit; q=2 ausgeschlossen.
5. §3.4: (L3): e_{H_a}≥m_{F_a}−1; Σ e_{H_a}=e_H; W≥e_G−L_G/(q+1); reich-Schwelle und Abzug 2e_H/q; kein Faktorverlust bei Σ L_{H_a}≤L_H (drei Orientierungen, disjunkte Kinder). Exakte Sättigung separat, nicht mit quantitativer Annäherung gleichsetzen.
6. §4.1: exakte Summe der offenen Kreuzungen Σ binom(D,2)(n−D). Jedes Richtungstripel wird einmal gezählt. Verlust-Summe (n−2)L. Gemeinsame Realisierung am selben Außenpunkt.
7. §4.2: p,u,r normiert auf Außenpunkte und verschiedene Richtungen; p₀,pmax und u-Schranke; gewichtetes Cauchy–Schwarz und Vorzeichen; p=1 separat; (K3D-fin) Monotonie. Keine Annahme unabhängiger Richtungsindikatoren.
8. §4.3: Grenzübergang n→∞ zuerst bei festem q, dann q→∞; v(1−p₀)=q(q−1), Positivteil; gemeinsamer Grenzübergang nur n/q→∞. (K3D-4) nur für festes C₀. Ziel λ=o(q) bleibt offen. Kein Anspruch bei t=q.
9. §5.1: **Mischprofile als Pflichtkontrolle**: tatsächliche OA-/Latin-Muster in 3D/4D, gewichtete Außenpunktmischung, r=0. Nur ihre Erweiterung auf ein gemeinsames D bei großem n wird ausgeschlossen. Eine bloß paarweise konsistente Marginalienliste reicht nicht; sie wird nicht als globales Array behandelt. Prüfen, ob ein im Auftrag gemeintes 4D-Gegenprofil noch weitere Bedingungen erfüllen sollte als hier benannt.
10. §5.2/5.3: echte ca-tools-Arrays, alle sechs Projektionskontrollen; q=2 nicht auf neuen Satz anwenden; endliche rationale Bisektion, alle Tabellenwerte; zufällige Tests nur Regression. S3 ist Einschätzung, kein Satz.

**Vorschlag für eine zusätzliche R3-Tafelzeile erst nach erfolgreicher Abnahme:**

| | Aussage | Status bis Abnahme |
|---|---|---|
| Kopplung schwerer 3D-Unterflächen | O≤120(n−2)(qJd−C), (K3D-fin); γ≥g_K3D und liminf qγ≥121/120 | C |
| Fortpflanzung 3→4 | (L3), Verlust oder großer Überschuss der Elternfläche | C |
| Methodengrenze | Exakt/nearly sättigende Diagonal-/Latin-Mischprofile durch gemeinsames drittes Richtungsmoment quantitativ ausgeschlossen; λ=o(q) weiterhin offen | C |
| R1 | kein direkter Transfer; gemeinsame Realisierung der Vergleichszeilen fehlt | D |

Keine Veränderung der bisherigen B-/A-Belege und kein Neuheitsanspruch. Die angegebenen Konstanten sind nur hinreichend. Literatur zur möglichen Bekanntheit nicht erneut durchsucht, da dieser Auftrag eine konkrete Kopplungsprüfung und keinen Neuheitsabgleich verlangt.

## Anhang A – Ausgeführte lokale MILP-Programme, ganzzahlige Gradprofil-Suche und Zeugen

Umgebung: Python 3, NumPy/SciPy `milp` (HiGHS); C++17. Zwei Modellformulierungen als ein S0-Rechendurchgang: zunächst alle Instanzen 5 s je Instanz, dann nur die noch nicht geschlossenen Instanzen 25 s je Instanz. Je 6 Prozesse, solver threads=1. Solver meldet Gleitkomma-Dualgrenzen; die ganzzahlige Suchrechnung und die direkte Zeugenprüfung arbeiten ohne Gleitkomma. Wiederholung bei abweichenden Solver-Versionen kann bei Zeitgrenzen andere Zwischenstände liefern. Der Gradprofilbeweis für (5,15) ist davon unabhängig. Die konkreten erhaltenen Zeugen und die Solverwerte sind unten eingebettet. Um die Skripte zu wiederholen, kopiere die jeweiligen Codeblöcke in Dateien eines Arbeitsverzeichnisses; das Repo muss nicht geändert werden.

### A1. Formulierung A (`solve.py`)

```python
import itertools as it, numpy as np, math, sys, json, time
from scipy.optimize import milp, Bounds, LinearConstraint
from scipy.sparse import coo_matrix
from concurrent.futures import ProcessPoolExecutor

def solve(arg):
 q,M,limit=arg
 pts=list(it.product(range(q),repeat=3)); pairs=list(it.combinations(range(3),2)); ed=[(i,j,a,b) for i,j in pairs for a in range(q) for b in range(q)]; eid={e:len(pts)+i for i,e in enumerate(ed)}; N=len(pts)+len(ed); wedges=[]
 for i in range(3):
  j,l=[x for x in range(3) if x!=i]
  for p in pts:
   def e(i,j):return eid[tuple(sorted((i,j)))+tuple(p[z] for z in sorted((i,j)))]
   wedges.append((e(i,j),e(i,l)))
 nv=N+len(wedges); rows=[]; lo=[];hi=[]
 def add(d,l=-np.inf,h=np.inf):rows.append(d);lo.append(l);hi.append(h)
 add({i:1 for i in range(len(pts))},M,M)
 for i in range(3):
  slices=[[j for j,p in enumerate(pts) if p[i]==a] for a in range(q)]
  for a in range(q):
   add({j:1 for j in slices[a]},1,np.inf)
   if a: add({**{j:1 for j in slices[a-1]},**{j:-1 for j in slices[a]}},0,np.inf)
 for e,y in eid.items():
  i,j,a,b=e; L=[v for v,p in enumerate(pts) if p[i]==a and p[j]==b]
  add({y:-1,**{v:1 for v in L}},0,np.inf)
  for v in L:add({v:1,y:-1},-np.inf,0)
 for i,(a,b) in enumerate(wedges,N):
  add({i:1,a:-1},h=0);add({i:1,b:-1},h=0)
 e=M-q; s=q-1; r=e%s; U=3*(M+q*e-r*(s-r))
 add({i:1 for i in range(N,nv)},h=U)
 rr=[];cc=[];dd=[]
 for j,row in enumerate(rows):
  for i,v in row.items():rr.append(j);cc.append(i);dd.append(v)
 A=coo_matrix((dd,(rr,cc)),shape=(len(rows),nv)).tocsc();c=np.r_[np.zeros(N),-np.ones(nv-N)]
 integrality=np.r_[np.ones(N),np.zeros(nv-N)]
 res=milp(c,integrality=integrality,bounds=Bounds(0,1),constraints=LinearConstraint(A,lo,hi),options={'time_limit':limit,'mip_rel_gap':0.0,'threads':1})
 witness=None; val=None
 if res.x is not None:
  witness=[p for j,p in enumerate(pts) if res.x[j]>.5];val=sum(len({p[(i+1)%3] for p in witness if p[i]==a})*len({p[(i+2)%3] for p in witness if p[i]==a}) for i in range(3) for a in range(q))-3*M
  assert len(witness)==M and all(len({p[i] for p in witness})==q for i in range(3))
 dual=getattr(res,'mip_dual_bound',None);bound=None if dual is None or not np.isfinite(dual) else int(math.floor(-dual+1e-5))-3*M
 out=dict(q=q,M=M,e=e,status=int(res.status),val=val,upper=bound,witness=witness)
 print(json.dumps(out),flush=True);return out
if __name__=='__main__':
 jobs=[(q,M,5) for q in (3,4,5) for M in range(q,q*q+1)]
 with ProcessPoolExecutor(max_workers=6) as pool:list(pool.map(solve,jobs))
```

Aufruf: `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python solve.py > milp.jsonl`. SciPy-Warnung zu `threads`: die Option wird unverändert an HiGHS weitergegeben; sie ist keine mathematische Modellbedingung.

### A2. Formulierung B (`solve_types.py`)

```python
import itertools as it, numpy as np, math, sys, json
from scipy.optimize import milp, Bounds, LinearConstraint
from scipy.sparse import coo_matrix
from concurrent.futures import ProcessPoolExecutor

def solve(arg):
 q,M,limit=arg
 pts=list(it.product(range(q),repeat=3)); pairs=list(it.combinations(range(3),2)); ed=[(i,j,a,b) for i,j in pairs for a in range(q) for b in range(q)]; eid={e:len(pts)+i for i,e in enumerate(ed)}; N=len(pts)+len(ed)
 # each slice has a discrete type (m,a,b); exact rather than continuous McCormick product
 typs=[(m,a,b) for m in range(1,min(q*q,M-q+1)+1) for a in range(1,min(q,m)+1) for b in range(1,min(q,m)+1) if m<=a*b]
 tid={}; v=N
 for i in range(3):
  for a in range(q):
   for tp in typs:tid[i,a,tp]=v;v+=1
 rows=[];lo=[];hi=[]
 def add(d,l=-np.inf,h=np.inf):rows.append(d);lo.append(l);hi.append(h)
 add({i:1 for i in range(len(pts))},M,M)
 c=np.zeros(v)
 for i in range(3):
  js=[j for j in range(3) if j!=i]
  slices=[[j for j,p in enumerate(pts) if p[i]==a] for a in range(q)]
  for a in range(q):
   ts={tp:tid[i,a,tp] for tp in typs}
   add({t:1 for t in ts.values()},1,1)
   add({**{j:1 for j in slices[a]},**{t:-tp[0] for tp,t in ts.items()}},0,0)
   for l,j in enumerate(js,1):
    inds=[]
    for b in range(q):
     e=(i,j,a,b) if i<j else (j,i,b,a);inds.append(eid[e])
    add({**{j:1 for j in inds},**{t:-tp[l] for tp,t in ts.items()}},0,0)
   for tp,t in ts.items():c[t]=-(tp[1]*tp[2]-tp[0])
   if a:add({**{j:1 for j in slices[a-1]},**{j:-1 for j in slices[a]}},0,np.inf)
 for e,y in eid.items():
  i,j,a,b=e; L=[v for v,p in enumerate(pts) if p[i]==a and p[j]==b]
  add({y:-1,**{v:1 for v in L}},0,np.inf)
  for v in L:add({v:1,y:-1},-np.inf,0)
 e=M-q; s=q-1; r=e%s; U=3*(q*e-r*(s-r))
 add({i:-x for i,x in enumerate(c) if x},h=U)
 rr=[];cc=[];dd=[]
 for j,row in enumerate(rows):
  for i,val in row.items():rr.append(j);cc.append(i);dd.append(val)
 A=coo_matrix((dd,(rr,cc)),shape=(len(rows),len(c))).tocsc()
 res=milp(c,integrality=np.ones(len(c)),bounds=Bounds(0,1),constraints=LinearConstraint(A,lo,hi),options={'time_limit':limit,'mip_rel_gap':0.0,'threads':1})
 witness=None;val=None
 if res.x is not None:
  witness=[p for j,p in enumerate(pts) if res.x[j]>.5];val=sum(len({p[(i+1)%3] for p in witness if p[i]==a})*len({p[(i+2)%3] for p in witness if p[i]==a}) for i in range(3) for a in range(q))-3*M
  assert len(witness)==M and all(len({p[i] for p in witness})==q for i in range(3))
 dual=getattr(res,'mip_dual_bound',None);bound=None if dual is None or not np.isfinite(dual) else int(math.floor(-dual+1e-5))
 out=dict(q=q,M=M,e=e,status=int(res.status),val=val,upper=bound,witness=witness)
 print(json.dumps(out),flush=True);return out
if __name__=='__main__':
 old=[json.loads(l) for l in open(sys.argv[1])];jobs=[(a['q'],a['M'],25) for a in old if a['val']!=a['upper']]
 with ProcessPoolExecutor(max_workers=6) as pool:list(pool.map(solve,jobs))
```

Aufruf: `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python solve_types.py milp.jsonl > types.jsonl`.

### A3. Exakte Gradprofil-Prüfung (`check_degrees.cpp`)

```cpp
#include <bits/stdc++.h>
using namespace std;
using V=vector<int>;struct Edge{int i,j,w;};
int main(int argc,char**argv){int q=atoi(argv[1]),M=atoi(argv[2]),L=atoi(argv[3]);vector<V> vs;V cur;function<void(int,int)> gen=[&](int last,int sum){if((int)cur.size()==q){if(sum<=M)vs.push_back(cur);return;}for(int x=last;x>=1;--x)if(sum+x+q-1-(int)cur.size()<=M){cur.push_back(x);gen(x,sum+x);cur.pop_back();}};gen(q,0);int v=vs.size();vector<vector<int>> dots(v,V(v)),ok(v,V(v));vector<Edge> ed;V sq(v),sums(v);for(int i=0;i<v;i++){for(int x:vs[i]){sq[i]+=x*x;sums[i]+=x;}}
for(int i=0;i<v;i++)for(int j=0;j<v;j++){int z=0;for(int h=0;h<q;h++){dots[i][j]+=vs[i][h]*vs[j][h];z+=max(vs[i][h],vs[j][h]);}ok[i][j]=(z<=M);if(sums[i]!=sums[j])continue;bool good=1;int l=0;for(int h=1;h<=q;h++){l+=vs[i][h-1];int r=0;for(int x:vs[j])r+=min(h,x);if(l>r)good=0;}if(good)ed.push_back({i,j,sq[i]+sq[j]});}
sort(ed.begin(),ed.end(),[](auto a,auto b){return a.w>b.w;});int best=L+3*M;long long loops=0;array<int,6> wit;bool improved=false;
// rearranged relaxation; any actual profile with value > L must occur in this search
for(auto [a,b,w1]:ed){if(3*w1<=2*best)break;for(auto [c,d,w2]:ed){if(w2>w1)continue;if(w1+2*w2<=2*best)break;if(!ok[a][c])continue;for(auto [e,f,w3]:ed){if(w3>w2)continue;if(w1+w2+w3<=2*best)break;if(!ok[b][e]||!ok[d][f])continue;loops++;int z=dots[a][c]+dots[b][e]+dots[d][f];if(z>best){best=z;wit={a,b,c,d,e,f};improved=true;}}}}
cout<<q<<","<<M<<","<<L<<","<<best-3*M<<","<<loops<<"\n";if(improved){for(int v:wit){for(int x:vs[v])cout<<x;cout<<" ";}cout<<"\n";}}
```

Aufruf `g++ -O3 -std=c++17 check_degrees.cpp -o check_degrees`, dann `./check_degrees q M L` mit dem direkt geprüften Zeugenwert L. Ausgabe q,M,L,obere Grenze,Anzahl tatsächlich ausgewerteter verbesserungsfähiger Gradprofiltripel. L=120 für (5,15) kommt aus dem Dreieck x+y+z=4. Eine Ausgabe „120,120“ beweist in Verbindung mit dem Zeugen exakt 120; der Algorithmus muss nicht alle Profile mit *Gleichheit* zu L aufzählen. Die Spalte „Grad-Obergrenze“ in §2.4 ist die Ausgabe dieses Programms für alle 41 Instanzen. Für (5,15) wurde zusätzlich einmal die vollständige ungeprunte Schleife ausgeführt (69 Gradvektoren, 522 Paare, oberer Maximalwert 120, 7 geordnete Profile mit diesem Wert); diese ist logisch durch das im Code enthaltene sichere Pruning ersetzt.

### A4. Rohdaten der Solverläufe (kompakt, gerechnet)

Status 0: Solver-Optimum; Status 1: Zeitlimit. `val`: direkt berechneter Wert des ganzzahligen Zeugen, `upper`: aus Dualgrenze abgeleitete ganzzahlige Obergrenze (Anzeige, **kein** rationales Zertifikat). Bei abschließendem Wert aus Gradprofilrechnung ist die Solver-Obergrenze irrelevant. Keine `UNKNOWN`-Instanz als Optimum ausgegeben. Die Status-1-Resultate mit passendem Wert und Bound werden hier nicht zur unabhängigen Zertifizierung gebraucht.

| Modell | q | M | Status | val | upper |
|---|---:|---:|---:|---:|---:|
| milp | 3 | 3 | 0 | 0 | 0 |
| milp | 3 | 4 | 0 | 6 | 6 |
| milp | 3 | 5 | 0 | 16 | 16 |
| milp | 3 | 6 | 0 | 24 | 24 |
| milp | 3 | 7 | 0 | 32 | 32 |
| milp | 3 | 8 | 0 | 42 | 42 |
| milp | 3 | 9 | 0 | 54 | 54 |
| milp | 4 | 4 | 0 | 0 | 0 |
| milp | 4 | 5 | 0 | 6 | 6 |
| milp | 4 | 6 | 0 | 18 | 18 |
| milp | 4 | 7 | 1 | 30 | 36 |
| milp | 4 | 8 | 1 | 36 | 42 |
| milp | 4 | 9 | 1 | 48 | 54 |
| milp | 4 | 10 | 1 | 58 | 72 |
| milp | 4 | 11 | 1 | 68 | 78 |
| milp | 4 | 12 | 1 | 84 | 90 |
| milp | 4 | 13 | 0 | 96 | 96 |
| milp | 4 | 14 | 0 | 110 | 110 |
| milp | 4 | 15 | 0 | 126 | 126 |
| milp | 4 | 16 | 0 | 144 | 144 |
| milp | 5 | 5 | 0 | 0 | 0 |
| milp | 5 | 6 | 0 | 6 | 6 |
| milp | 5 | 7 | 0 | 18 | 18 |
| milp | 5 | 8 | 1 | 26 | 36 |
| milp | 5 | 9 | 1 | 42 | 60 |
| milp | 5 | 10 | 1 | 50 | 66 |
| milp | 5 | 11 | 1 | 58 | 78 |
| milp | 5 | 12 | 1 | 68 | 96 |
| milp | 5 | 13 | 1 | 82 | 120 |
| milp | 5 | 14 | 1 | 90 | 126 |
| milp | 5 | 15 | 1 | 111 | 138 |
| milp | 5 | 16 | 1 | 128 | 156 |
| milp | 5 | 17 | 1 | 142 | 180 |
| milp | 5 | 18 | 1 | 160 | 186 |
| milp | 5 | 19 | 1 | 94 | 198 |
| milp | 5 | 20 | 1 | 194 | 216 |
| milp | 5 | 21 | 1 | 210 | 236 |
| milp | 5 | 22 | 0 | 234 | 234 |
| milp | 5 | 23 | 1 | 254 | 254 |
| milp | 5 | 24 | 0 | 276 | 276 |
| milp | 5 | 25 | 0 | 300 | 300 |
| types | 4 | 7 | 0 | 30 | 30 |
| types | 4 | 8 | 0 | 38 | 38 |
| types | 4 | 9 | 0 | 48 | 48 |
| types | 4 | 10 | 0 | 60 | 60 |
| types | 4 | 11 | 0 | 72 | 72 |
| types | 4 | 12 | 0 | 84 | 84 |
| types | 5 | 8 | 0 | 32 | 32 |
| types | 5 | 9 | 0 | 48 | 48 |
| types | 5 | 10 | 0 | 56 | 56 |
| types | 5 | 11 | 0 | 66 | 66 |
| types | 5 | 12 | 0 | 78 | 78 |
| types | 5 | 13 | 0 | 92 | 92 |
| types | 5 | 14 | 0 | 104 | 104 |
| types | 5 | 15 | 1 | 114 | 135 |
| types | 5 | 16 | 0 | 134 | 134 |
| types | 5 | 17 | 0 | 150 | 150 |
| types | 5 | 18 | 0 | 168 | 168 |
| types | 5 | 19 | 0 | 180 | 180 |
| types | 5 | 20 | 0 | 198 | 198 |
| types | 5 | 21 | 0 | 216 | 216 |

### A5. Konkrete Maximierungszeugen (`witnesses.json`)

Die folgende JSON-Liste enthält für jede Größe einen konkreten direkt nachgezählten Zeugen. `val` ist der Kreuzungswert. Alle enthalten keine doppelte Koordinatengerade. Nur die jeweils relevanten Felder werden wiedergegeben.

```json
[
{"q": 3, "M": 3, "val": 0, "witness": [[0, 0, 2], [1, 1, 1], [2, 2, 0]]},
{"q": 3, "M": 4, "val": 6, "witness": [[0, 0, 1], [0, 2, 0], [1, 0, 0], [2, 1, 2]]},
{"q": 3, "M": 5, "val": 16, "witness": [[0, 0, 2], [0, 1, 0], [0, 2, 1], [1, 0, 0], [2, 0, 1]]},
{"q": 3, "M": 6, "val": 24, "witness": [[0, 0, 2], [0, 1, 1], [0, 2, 0], [1, 0, 1], [1, 1, 0], [2, 0, 0]]},
{"q": 3, "M": 7, "val": 32, "witness": [[0, 0, 2], [0, 1, 1], [0, 2, 0], [1, 0, 1], [1, 1, 0], [2, 0, 0], [2, 1, 2]]},
{"q": 3, "M": 8, "val": 42, "witness": [[0, 0, 0], [0, 1, 2], [0, 2, 1], [1, 0, 2], [1, 1, 1], [1, 2, 0], [2, 0, 1], [2, 1, 0]]},
{"q": 3, "M": 9, "val": 54, "witness": [[0, 0, 1], [0, 1, 0], [0, 2, 2], [1, 0, 0], [1, 1, 2], [1, 2, 1], [2, 0, 2], [2, 1, 1], [2, 2, 0]]},
{"q": 4, "M": 4, "val": 0, "witness": [[0, 3, 3], [1, 2, 0], [2, 0, 1], [3, 1, 2]]},
{"q": 4, "M": 5, "val": 6, "witness": [[0, 0, 3], [0, 3, 2], [1, 2, 0], [2, 0, 1], [3, 1, 0]]},
{"q": 4, "M": 6, "val": 18, "witness": [[0, 0, 2], [0, 2, 0], [0, 3, 3], [1, 0, 1], [2, 1, 0], [3, 0, 0]]},
{"q": 4, "M": 7, "val": 30, "witness": [[0, 0, 2], [0, 1, 0], [1, 0, 3], [1, 2, 0], [2, 0, 1], [2, 3, 0], [3, 0, 0]]},
{"q": 4, "M": 8, "val": 38, "witness": [[0, 0, 1], [0, 1, 2], [0, 3, 0], [1, 0, 3], [1, 1, 1], [1, 2, 0], [2, 1, 0], [3, 0, 0]]},
{"q": 4, "M": 9, "val": 48, "witness": [[0, 0, 3], [0, 1, 1], [0, 2, 0], [0, 3, 2], [1, 0, 2], [1, 1, 0], [1, 2, 1], [2, 0, 1], [3, 0, 0]]},
{"q": 4, "M": 10, "val": 60, "witness": [[0, 0, 3], [0, 1, 2], [0, 2, 1], [0, 3, 0], [1, 0, 2], [1, 1, 1], [1, 2, 0], [2, 0, 1], [2, 1, 0], [3, 0, 0]]},
{"q": 4, "M": 11, "val": 72, "witness": [[0, 0, 3], [0, 1, 1], [0, 2, 2], [0, 3, 0], [1, 0, 2], [1, 1, 0], [1, 2, 1], [2, 0, 1], [2, 1, 2], [2, 2, 0], [3, 0, 0]]},
{"q": 4, "M": 12, "val": 84, "witness": [[0, 0, 2], [0, 1, 3], [0, 2, 0], [0, 3, 1], [1, 0, 3], [1, 1, 2], [1, 2, 1], [1, 3, 0], [2, 0, 0], [2, 1, 1], [3, 0, 1], [3, 1, 0]]},
{"q": 4, "M": 13, "val": 96, "witness": [[0, 0, 1], [0, 1, 2], [0, 2, 3], [0, 3, 0], [1, 0, 3], [1, 1, 0], [1, 2, 1], [2, 0, 2], [2, 1, 3], [2, 2, 0], [3, 0, 0], [3, 1, 1], [3, 2, 2]]},
{"q": 4, "M": 14, "val": 110, "witness": [[0, 0, 1], [0, 1, 2], [0, 2, 3], [0, 3, 0], [1, 0, 0], [1, 1, 3], [1, 2, 2], [1, 3, 1], [2, 0, 3], [2, 1, 0], [2, 2, 1], [3, 0, 2], [3, 1, 1], [3, 2, 0]]},
{"q": 4, "M": 15, "val": 126, "witness": [[0, 0, 3], [0, 1, 0], [0, 2, 2], [0, 3, 1], [1, 0, 1], [1, 1, 2], [1, 2, 3], [1, 3, 0], [2, 0, 0], [2, 1, 3], [2, 2, 1], [2, 3, 2], [3, 0, 2], [3, 1, 1], [3, 2, 0]]},
{"q": 4, "M": 16, "val": 144, "witness": [[0, 0, 2], [0, 1, 1], [0, 2, 3], [0, 3, 0], [1, 0, 0], [1, 1, 2], [1, 2, 1], [1, 3, 3], [2, 0, 3], [2, 1, 0], [2, 2, 2], [2, 3, 1], [3, 0, 1], [3, 1, 3], [3, 2, 0], [3, 3, 2]]},
{"q": 5, "M": 5, "val": 0, "witness": [[0, 1, 3], [1, 2, 0], [2, 4, 2], [3, 3, 1], [4, 0, 4]]},
{"q": 5, "M": 6, "val": 6, "witness": [[0, 3, 4], [0, 4, 2], [1, 2, 0], [2, 0, 1], [3, 0, 0], [4, 1, 3]]},
{"q": 5, "M": 7, "val": 18, "witness": [[0, 0, 3], [0, 1, 4], [0, 4, 0], [1, 2, 0], [2, 3, 0], [3, 0, 1], [4, 0, 2]]},
{"q": 5, "M": 8, "val": 32, "witness": [[0, 0, 4], [0, 2, 3], [0, 3, 0], [0, 4, 1], [1, 0, 1], [2, 0, 0], [3, 0, 2], [4, 1, 0]]},
{"q": 5, "M": 9, "val": 48, "witness": [[0, 0, 2], [0, 3, 0], [1, 0, 1], [1, 1, 0], [2, 0, 3], [2, 4, 0], [3, 0, 4], [3, 2, 0], [4, 0, 0]]},
{"q": 5, "M": 10, "val": 56, "witness": [[0, 0, 4], [0, 1, 1], [0, 2, 0], [1, 0, 3], [1, 1, 0], [2, 0, 2], [2, 3, 0], [3, 0, 1], [3, 4, 0], [4, 0, 0]]},
{"q": 5, "M": 11, "val": 66, "witness": [[0, 0, 3], [0, 1, 2], [0, 2, 0], [1, 0, 1], [1, 1, 4], [1, 3, 0], [2, 0, 2], [2, 1, 1], [2, 4, 0], [3, 0, 0], [4, 1, 0]]},
{"q": 5, "M": 12, "val": 78, "witness": [[0, 0, 2], [0, 1, 0], [0, 2, 1], [1, 0, 4], [1, 1, 1], [1, 4, 0], [2, 0, 3], [2, 2, 0], [2, 3, 1], [3, 0, 1], [3, 3, 0], [4, 0, 0]]},
{"q": 5, "M": 13, "val": 92, "witness": [[0, 0, 3], [0, 1, 4], [0, 2, 1], [0, 3, 2], [0, 4, 0], [1, 0, 2], [1, 1, 1], [1, 3, 0], [2, 0, 1], [2, 1, 2], [2, 2, 0], [3, 0, 0], [4, 1, 0]]},
{"q": 5, "M": 14, "val": 104, "witness": [[0, 0, 4], [0, 1, 1], [0, 2, 2], [0, 3, 0], [1, 0, 3], [1, 1, 2], [1, 2, 1], [1, 4, 0], [2, 0, 1], [2, 1, 3], [2, 2, 0], [3, 0, 2], [3, 1, 0], [4, 0, 0]]},
{"q": 5, "M": 15, "val": 120, "witness": [[0, 0, 4], [0, 1, 3], [0, 2, 2], [0, 3, 1], [0, 4, 0], [1, 0, 3], [1, 1, 2], [1, 2, 1], [1, 3, 0], [2, 0, 2], [2, 1, 1], [2, 2, 0], [3, 0, 1], [3, 1, 0], [4, 0, 0]]},
{"q": 5, "M": 16, "val": 134, "witness": [[0, 0, 4], [0, 1, 1], [0, 2, 3], [0, 3, 2], [0, 4, 0], [1, 0, 2], [1, 1, 3], [1, 2, 1], [1, 3, 0], [2, 0, 3], [2, 1, 2], [2, 2, 0], [2, 3, 1], [3, 0, 1], [3, 1, 0], [4, 0, 0]]},
{"q": 5, "M": 17, "val": 150, "witness": [[0, 0, 4], [0, 1, 1], [0, 2, 3], [0, 3, 2], [0, 4, 0], [1, 0, 2], [1, 1, 3], [1, 2, 0], [1, 3, 1], [2, 0, 3], [2, 1, 2], [2, 2, 1], [2, 3, 0], [3, 0, 1], [3, 1, 0], [3, 2, 2], [4, 0, 0]]},
{"q": 5, "M": 18, "val": 168, "witness": [[0, 0, 4], [0, 1, 1], [0, 2, 3], [0, 3, 2], [0, 4, 0], [1, 0, 2], [1, 1, 3], [1, 2, 0], [1, 3, 1], [2, 0, 1], [2, 1, 0], [2, 2, 2], [2, 3, 3], [3, 0, 3], [3, 1, 2], [3, 2, 1], [3, 3, 0], [4, 0, 0]]},
{"q": 5, "M": 19, "val": 180, "witness": [[0, 0, 4], [0, 1, 3], [0, 2, 0], [0, 3, 2], [0, 4, 1], [1, 0, 3], [1, 1, 2], [1, 2, 4], [1, 3, 1], [1, 4, 0], [2, 0, 2], [2, 1, 4], [2, 2, 1], [2, 3, 0], [2, 4, 3], [3, 0, 0], [3, 1, 1], [4, 0, 1], [4, 1, 0]]},
{"q": 5, "M": 20, "val": 198, "witness": [[0, 0, 4], [0, 1, 2], [0, 2, 3], [0, 3, 0], [0, 4, 1], [1, 0, 2], [1, 1, 4], [1, 2, 1], [1, 3, 3], [1, 4, 0], [2, 0, 1], [2, 1, 3], [2, 2, 0], [2, 3, 2], [3, 0, 3], [3, 1, 0], [3, 2, 2], [3, 3, 1], [4, 0, 0], [4, 1, 1]]},
{"q": 5, "M": 21, "val": 216, "witness": [[0, 0, 2], [0, 1, 0], [0, 2, 1], [0, 3, 4], [0, 4, 3], [1, 0, 1], [1, 1, 3], [1, 2, 4], [1, 3, 2], [1, 4, 0], [2, 0, 4], [2, 1, 1], [2, 2, 3], [2, 3, 0], [2, 4, 2], [3, 0, 3], [3, 1, 2], [3, 2, 0], [3, 3, 1], [3, 4, 4], [4, 0, 0]]},
{"q": 5, "M": 22, "val": 234, "witness": [[0, 0, 4], [0, 1, 1], [0, 2, 3], [0, 3, 2], [0, 4, 0], [1, 0, 3], [1, 1, 0], [1, 2, 4], [1, 3, 1], [1, 4, 2], [2, 0, 0], [2, 1, 4], [2, 2, 2], [2, 3, 3], [2, 4, 1], [3, 0, 2], [3, 1, 3], [3, 2, 1], [3, 3, 0], [4, 0, 1], [4, 1, 2], [4, 2, 0]]},
{"q": 5, "M": 23, "val": 254, "witness": [[0, 0, 2], [0, 1, 3], [0, 2, 4], [0, 3, 1], [0, 4, 0], [1, 0, 4], [1, 1, 0], [1, 2, 1], [1, 3, 3], [1, 4, 2], [2, 0, 3], [2, 1, 4], [2, 2, 2], [2, 3, 0], [2, 4, 1], [3, 0, 0], [3, 1, 1], [3, 2, 3], [3, 3, 2], [4, 0, 1], [4, 1, 2], [4, 2, 0], [4, 4, 3]]},
{"q": 5, "M": 24, "val": 276, "witness": [[0, 0, 4], [0, 1, 1], [0, 2, 0], [0, 3, 2], [0, 4, 3], [1, 0, 0], [1, 1, 3], [1, 2, 4], [1, 3, 1], [1, 4, 2], [2, 0, 3], [2, 1, 4], [2, 2, 2], [2, 3, 0], [2, 4, 1], [3, 0, 1], [3, 1, 2], [3, 2, 3], [3, 3, 4], [3, 4, 0], [4, 0, 2], [4, 1, 0], [4, 2, 1], [4, 3, 3]]},
{"q": 5, "M": 25, "val": 300, "witness": [[0, 0, 4], [0, 1, 1], [0, 2, 3], [0, 3, 2], [0, 4, 0], [1, 0, 1], [1, 1, 2], [1, 2, 0], [1, 3, 3], [1, 4, 4], [2, 0, 3], [2, 1, 4], [2, 2, 2], [2, 3, 0], [2, 4, 1], [3, 0, 0], [3, 1, 3], [3, 2, 1], [3, 3, 4], [3, 4, 2], [4, 0, 2], [4, 1, 0], [4, 2, 4], [4, 3, 1], [4, 4, 3]]}
]
```

## Anhang B – Reproduzierbare Kontrollen und exakte Grenzwertrechnungen

### B1. Kontrollprogramm (`controls.py`)

Im ausgeführten Programm lag `witnesses.json` im temporären Arbeitsverzeichnis. Für die Wiederholung hier nur diese Pfadangabe relativ gesetzt. Die ganzzahligen Kontrollrechnungen verwenden die vorher angegebenen Zeugen. Die Zufallsproben sind nicht mathematisch notwendig und können entfallen. Sie dienen nur als Fehlerdetektion, keine statistische Extrapolation.

```python
from fractions import Fraction as F
from math import comb
from itertools import product,combinations
from collections import Counter
import json, random
K=120

def psi(x):
 h=x.numerator//x.denominator
 return F(h*(h-1),2)+h*(x-h)

def rhs(q,n,d,extra=True):
 B=q**(n-2); z=F(d,B); v=q*q-1-z
 p0=(q-1-z)/v; pmax=(q-1)*(1+z)/v
 L=max(F(0),(q-1-(q+1)*z)/v)
 r=max(F(0),((n-1)*L*L/(1-p0)-pmax)/(n-2)) if n>=3 and q>=3 and extra else F(0)
 return v*psi(n*p0)/comb(n,2)+v*r/K

def bound(q,n,extra=True):
 B=q**(n-2);lo=-1;hi=(q-1)*B
 while hi-lo>1:
  m=(hi+lo)//2
  if F(q*m,B)>=rhs(q,n,m,extra):hi=m
  else:lo=m
 assert F(q*hi,B)>=rhs(q,n,hi,extra)
 if hi:assert F(q*(hi-1),B)<rhs(q,n,hi-1,extra)
 return hi

def glimit(q,z,extra=True):
 v=q*q-1-z
 return (q-1-z)**2/v + (max(F(0),q-1-(q+1)*z)**2/(K*q*(q-1)) if extra and q>=3 else 0)
def ginterval(q,extra=True):
 lo=F(0);hi=F(q-1)
 for _ in range(90):
  m=(lo+hi)/2
  if q*m>=glimit(q,m,extra):hi=m
  else:lo=m
 return lo,hi

print('finite controls (q,t,old,new,control):')
for q in (2,3):
 for t in range(2 if q==2 else 3,13):
  a,b=bound(q,t+2,False),bound(q,t+2,True)
  ctrl=q**t//3 if q==2 else 2*q**(t-2)
  assert a<=b<=ctrl
  print(q,t,a,b,ctrl)
print('limit brackets (q,q*g_D10,q*g_new):')
for q in (3,4,5,7,9,25,101,1001,10001):
 a=ginterval(q,False);b=ginterval(q,True)
 assert b[0]>=a[0]
 print(q,f'{float(q*a[0]):.9f}',f'{float(q*b[0]):.9f}')
print('mixed profiles:')
for q in (3,4,5,7,25,101):
 d=F(2,q);v=q*q-1-d;theta=d/(q-1);p=(q-1)*(1+d)/v;u=q*d/v
 assert p*p<=u<p
 assert p-u==(q-1-d)/v
 print(q,theta,p,u,p-u,'n>',1/(p-u))

def stats(q,s,S):
 # independently count all two-dimensional faces and outside direction sets
 S=set(map(tuple,S));B=q**(s-2);d=len(S)-B;J=comb(s,2)
 proj=[{w[:i]+w[i+1:] for w in S} for i in range(s)]
 C=O=T=0;Dhist=Counter()
 for w in product(range(q),repeat=s):
  if w in S:continue
  D=sum(w[:i]+w[i+1:] in proj[i] for i in range(s));Dhist[D]+=1
  T+=D;C+=comb(D,2);O+=comb(D,2)*(s-D)
 Cf=0
 for i,j in combinations(range(s),2):
  rest=[p for p in range(s) if p not in (i,j)];Fcells={}
  for w in S:
   key=tuple(w[p] for p in rest);Fcells.setdefault(key,[]).append(w)
  assert len(Fcells)==B
  for L in Fcells.values():Cf+=len({w[i] for w in L})*len({w[j] for w in L})-len(L)
 assert C==Cf
 loss=q*J*d-C
 assert loss>=0
 if q>=3:assert O<=K*(s-2)*loss
 if d<= (q-1)*B:
  assert F(q*d,B)>=rhs(q,s,d)
 return len(S),d,C,O,loss,dict(sorted(Dhist.items()))

def check_local(q,S):
 S=set(map(tuple,S));N,d,C,O,loss,hist=stats(q,3,S)
 if q>=4:assert min(d,abs(d-q*(q-1))) * q <= 36*loss
 return N,d,C,O,loss,hist

W=json.load(open('witnesses.json'));print('witness controls:',len(W))
for a in W:
 q=a['q'];S=a['witness'];st=check_local(q,S);assert st[2]==a['val']
# test 300 random 3D supersets of a diagonal, and 60 random 4D supersets of an OA
rng=random.Random(3104)
for q in (3,4,5,7):
 pts=list(product(range(q),repeat=3));diag={(i,i,i) for i in range(q)};rest=list(set(pts)-diag)
 for _ in range(75):check_local(q,diag|set(rng.sample(rest,rng.randint(0,len(rest)))))
# 4D OA and saturated patterns; use prime odd q and GF(4) multiplication by alpha
for q in (3,4,5):
 if q==4:
  mul2=[0,2,3,1];oa={(x,y,x^y,x^mul2[y]) for x,y in product(range(q),repeat=2)}
 else:oa={(x,y,(x+y)%q,(x+2*y)%q) for x,y in product(range(q),repeat=2)}
 latin={p for p in product(range(q),repeat=4) if sum(p)%q==0}
 print('4D OA',q,stats(q,4,oa));print('4D latin',q,stats(q,4,latin))
 rest=list(set(product(range(q),repeat=4))-oa)
 for _ in range(20):
  S=oa|set(rng.sample(rest,rng.randint(0,len(rest))));N,e,C,O,loss,hist=stats(q,4,S)
  if q>=4:
   for p in range(4):
    inds=[i for i in range(4) if i!=p]
    for a in range(q):
     G={tuple(w[i] for i in inds) for w in S if w[p]==a}
     _,eg,cg,og,lg,_=check_local(q,G)
     assert 36*loss>=max(F(0),q*(eg-F(lg,q+1))-2*e)
print('300 random 3D, 60 random 4D, 6 endpoint profiles: OK')
```

Die Ausgabe der endlichen und Grenzwertproben steht in §5.3; die restlichen Kontrollen melden:

```text
mixed profiles:
3 1/3 5/11 3/11 2/11 n> 11/2
4 1/6 9/29 4/29 5/29 n> 29/5
5 1/10 14/59 5/59 9/59 n> 59/9
7 1/21 27/167 7/167 20/167 n> 167/20
25 1/300 324/7799 25/7799 299/7799 n> 7799/299
101 1/5050 5150/515099 101/515099 5049/515099 n> 515099/5049
witness controls: 41
4D OA 3 (9, 0, 0, 0, 0, {1: 72})
4D latin 3 (27, 18, 324, 0, 0, {4: 54})
4D OA 4 (16, 0, 0, 0, 0, {0: 48, 1: 192})
4D latin 4 (64, 48, 1152, 0, 0, {4: 192})
4D OA 5 (25, 0, 0, 0, 0, {0: 200, 1: 400})
4D latin 5 (125, 100, 3000, 0, 0, {4: 500})
300 random 3D, 60 random 4D, 6 endpoint profiles: OK
```

### B2. Reproduzierbarer Zähler für echte ca-tools-Arrays

Die Dateien wurden über die lesende GitHub-Verbindung auf dem oben genannten Commit abgerufen; die Zählung lief in JavaScript. Folgende Funktion ist derselbe Zählalgorithmus mit zusätzlicher gemeinsamer Kontrolle aller t-Projektionen (beide Kontrollen wurden ausgeführt). `raw` ist der Text der betreffenden Tabellen-Datei; `f` ist ihr Dateiname. Auf den hier geprüften Größen sind alle ganzzahligen Werte exakt in JavaScript-Number darstellbar. Für wesentlich größere Dimensionen müsste die Implementierung angepasst werden.

```js
function count(f, raw) {
  const [N0,t,k,q]=f.replace('.txt','').split('_').slice(1).map(Number);
  const rows=raw.trim().split(/\r?\n/).map(s=>s.trim().split(/\s+/).map(Number));
  if(rows.length!==N0 || rows.some(r=>r.length!==k||r.some(a=>a<0||a>=q))) throw Error('format');
  const B=q**t, J=k*(k-1)/2, N=rows.length, d=N-B;
  for(let i=0;i<k;i++) for(let j=i+1;j<k;j++) {
    const v=new Set(rows.map(r=>r.filter((_,h)=>h!==i&&h!==j).join(',')));
    if(v.size!==B) throw Error('coverage');
  }
  const powers=Array.from({length:k},(_,i)=>q**i);
  const code=rows.map(r=>r.reduce((s,x,i)=>s+x*powers[i],0));
  const A=new Set(code);
  if(A.size!==N) throw Error('duplicate');
  const key=(w,p)=>Math.floor(w/(p*q))*p+w%p;
  const occ=powers.map(p=>new Set(code.map(w=>key(w,p))));
  let T=0,C=0,O=0;
  for(let w=0;w<q**k;w++) {
    if(A.has(w)) continue;
    let D=0;
    for(let i=0;i<k;i++) D+=occ[i].has(key(w,powers[i]))?1:0;
    const b=D*(D-1)/2;
    T+=D; C+=b; O+=b*(k-D);
  }
  const L=q*J*d-C;
  if(L<0 || (q>=3&&O>120*(k-2)*L)) throw Error('bound');
  return {f,N,B,d,J,T,C,O,L,eta:C/(J*d),ratio:L?O/((k-2)*L):null};
}
```

Dateinamen (jeweils `table/arrays/` am Commit `35de174ce89b4c3ab5991b08f1dea1a899a9fa0d`): `CA_111_4_6_3.txt`, `CA_340_4_6_4.txt`, `CA_351_5_7_3.txt`, `CA_240_3_5_6.txt`, `CA_1620_4_6_6.txt`, `CA_1365_10_12_2.txt`.

**Ende des einen Durchgangs. Status C; Abnahme Claude; keine Neuheit; keine Änderungen am Repo.**
