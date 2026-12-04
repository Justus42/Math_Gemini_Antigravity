# R3 – Diagonale k = t + 2: Grenzdichte, Konstruktionen und Kreuzungsbudget

**Status C – ungeprüft.** ChatGPT, 04.12.2026. Abnahme durch Claude, keine Selbstabnahme, kein Neuheitsanspruch. Auftrag S0–S3 aus PR #136. Repo nur gelesen. Keine Änderung der Anzeigetafel, kein PR, kein zweiter Forschungsdurchgang.

## 0. Fehler zuerst, Ergebnis und Abbruch

**S0: §2.2 des Auftrags trägt.** Die lineare B2-Fortsetzung gilt für jedes t ≥ q; ihr exaktes reellwertiges Maximum auf den ganzzahligen Stärken liegt bei t = 2q−2 und t = 2q−1. Die asymptotische Konstante 1/2 stimmt. Zwei Präzisierungen zu §2.1/§3:

1. „γ(q) ≤ 1 nach der trivialen Konstruktion mit zwei Kopien“ ist keine hergeleitete allgemeine Obergrenze. Zwei Kopien eines Arrays erzeugen keine fehlende Überdeckung; eine andere Konstruktion wäre nötig. Die Existenz des Grenzwerts folgt bereits aus einer expliziten Summenkonstruktion mit γ(q) ≤ q−1. S2 verbessert das auf eine von q unabhängige Konstante. Damit wird nicht behauptet, γ(q) > 1.
2. Tabellen-Obergrenzen bei einer einzelnen Stärke, insbesondere t=q, sind **keine Obergrenzen für γ(q)**. Die Monotonie geht in die andere Richtung: Der tatsächliche Minimalwert δ_t ist ≤ γ(q). Eine obere Schranke für δ_t alleine ist keine obere Schranke für γ(q).
3. §2.3 ist für minimale Arrays bzw. nach Entdoppeln richtig. Ein beliebiges CA mit Wiederholungen ist nicht ohne Weiteres eine Menge aus genau N verschiedenen Wörtern. Die Optimierungsprobleme sind gleichwertig.

**Hauptergebnis (C, Herleitung in §4):** Eine andere Mittelung als in B2, über Kreuzungen besetzter Koordinatengeraden, ergibt

$$
\boxed{\gamma(q)\ge
\frac{2(q-1)}{q(q+1)+2+\sqrt{[q(q+1)+2]^2-4(q+1)}}}
$$

und damit γ(q) ≥ (1−o(1))/q für q→∞. Das verbessert den führenden Faktor 1/2 der B2-Fortsetzung auf 1. Für t=t(q) mit t/q→∞ folgt ebenfalls Δ(t,t+2,q) ≥ (1−o(1))q^{t−1}. Die Grenzwertbehauptung ist nicht mit einer Schranke derselben Stärke bereits bei t=q zu verwechseln.

**S2 (C, Herleitung in §3):** Für alle ganzzahligen q≥2 und alle t≥0 gibt es eine Konstruktion

$$
CAN(t,t+2,q)\le \left\lfloor\frac{q^{t+2}}{\lfloor(q+1)^2/4\rfloor}\right\rfloor.
$$

Folglich γ(q) ≤ q²/⌊(q+1)²/4⌋−1 < 3. Diese uniforme obere Ordnung ist nicht (U). Die gefundenen endlichen Beispiele sind überwiegend schlechter als die vorhandenen Tabellen-Obergrenzen. Ein zusätzliches Hindernis gilt für permutationsinvariante Konstruktionen: Ihr Grenzüberschuss ist mindestens (q−1)/(q+1); die hier benutzte einfache Summenklasse kann (U) nicht erreichen.

**Abbruchentscheidung:** S0–S1 einmal, S2–S3 einmal bearbeitet. (L) und (U) sind nicht erreicht. Die beiden Schranken grenzen γ(q) jetzt zwischen Größenordnungen 1/q und 1 ein. Ein lokales, exakt berechnetes Gegenprofil zeigt, weshalb die neue Kreuzungsrechnung alleine nicht über 1/q kommt. Eine gemeinsame 3D-Realisierung fehlt; siehe §4.4–4.5. Nach dem vereinbarten Abbruch (iii) kein weiterer Durchgang, keine Exponentenjagd, keine große Flag-Algebra-Rechnung. Der positive Teilbefund ist unabhängig davon prüfbar.

### Quellenstand / vorher gelesen

- CA-Repo: PR #136, Head `31565bb0bfca43c1a31f334cf3983c2ff4b83eab`, Merge `209b78df41105634f5b51d26451f9df1cf6ead85`. [Auftrag](https://github.com/Justus42/covering-arrays-theory/blob/31565bb0bfca43c1a31f334cf3983c2ff4b83eab/docs/fernziel/AUFTRAG_R3_DIAGONALE.md), [FERNZIEL](https://github.com/Justus42/covering-arrays-theory/blob/209b78df41105634f5b51d26451f9df1cf6ead85/docs/fernziel/FERNZIEL.md), [R2_R3_KOPPLUNG.md](https://github.com/Justus42/covering-arrays-theory/blob/209b78df41105634f5b51d26451f9df1cf6ead85/docs/fernziel/R2_R3_KOPPLUNG.md) §§2.1, 5, 6.2 gelesen; [R1_C_GEGENLESE_CLAUDE.md](https://github.com/Justus42/covering-arrays-theory/blob/209b78df41105634f5b51d26451f9df1cf6ead85/docs/fernziel/R1_C_GEGENLESE_CLAUDE.md) §2 gelesen. [r3_b2_symbolschnitt.py](https://github.com/Justus42/covering-arrays-theory/blob/209b78df41105634f5b51d26451f9df1cf6ead85/scripts/pruefer/r3_b2_symbolschnitt.py) gelesen und unabhängig nachgerechnet.
- open-conjecture-targets @ `43088a648c708d989f61e1ba1e69155bb6b29ab5`: [Solution.lean](https://github.com/Justus42/open-conjecture-targets/blob/43088a648c708d989f61e1ba1e69155bb6b29ab5/ziele/can-464/lean/Can464/Solution.lean), `Can464.Solution.b2_bound`, `lhsB2_strictMonoOn`, `x0_bound` und konkrete Zelltheoreme gelesen. Abhängigkeit ist die dort bewiesene Fassung, nicht das `sorry`-Statement der Challenge-Datei. Lean nicht erneut gestartet; die Vorarbeit ist nach Repo-Status formal geprüft.
- ca-tools @ `35de174ce89b4c3ab5991b08f1dea1a899a9fa0d`: [ca_frame.csv](https://github.com/chrispbsmolen/ca-tools/blob/35de174ce89b4c3ab5991b08f1dea1a899a9fa0d/table/ca_frame.csv), [lower_bounds.csv](https://github.com/chrispbsmolen/ca-tools/blob/35de174ce89b4c3ab5991b08f1dea1a899a9fa0d/table/lower_bounds.csv). Tabellenwerte aus diesem Stand, keine behauptete Neuheit oder Einreichung.

Im Folgenden bedeutet „Herleitung“ eine ausgeschriebene eigene mathematische Argumentation zur Gegenlese, nicht Status B. Rechenbelege beziehen sich ausschließlich auf die ausgeführten endlichen Kontrollen.

## 1. S0 – Monotonie, exakte B2-Fortsetzung

### (D1) Symbolschnitt und Grenzwert (Herleitung)

Schreibe $N_t=CAN(t,t+2,q)$, $d_t=N_t-q^t$, $\delta_t=d_t/q^t$. Fixiere eine Spalte eines CA und ein Symbol. Nach Streichung dieser Spalte erhält man auf dem zugehörigen Symbolschnitten ein CA der Stärke t−1 mit t+1 Spalten: Jedes (t−1)-Tupel ist im ursprünglichen Array zusammen mit dem fixierten Symbol überdeckt. Alle q Schnitte zerlegen die Zeilenindizes. Daher

$$N_t\ge qN_{t-1},\qquad d_t\ge qd_{t-1},\qquad \delta_t\ge\delta_{t-1}.$$

Diese Argumentation benötigt weder eindeutige Zeilen noch lineare Strukturen. Die Folge ist nichtnegativ. Ein Array aus allen Wörtern mit Koordinatensumme 0 in Z/qZ hat q^{t+1} verschiedene Zeilen und überdeckt jede t-Projektion: Nach Festlegung von t Koordinaten kann man eine der beiden übrigen frei wählen und die letzte durch die Summengleichung bestimmen. Also δ_t≤q−1. Damit existiert der endliche Grenzwert γ(q)=sup_t δ_t. S2 gibt eine bessere uniforme Obergrenze.

Für ein optimales Array dürfen identische Zeilen gelöscht werden. Dann ist das Array eine Teilmenge A von [q]^n, n=t+2, die jede Koordinaten-2-Fläche trifft: n−2 feste Koordinaten, zwei freie. Umgekehrt ist jede solche Teilmenge ein CA. Mit $h_n=|A|/q^n=(1+\delta_t)/q²$ ist γ(q) der Grenzüberschuss über die elementare Dichte 1/q². Einschränken auf jede Koordinatenunterfläche der Dimension n₀≥2 ergibt dort wieder ein 2-Flächen-treffendes Array. Mittelung über die q^{n−n₀} parallelen Unterflächen reproduziert genau (D1).

### (D2) B2 linear und exaktes Maximum (Herleitung, Rechnung)

In diesem Abschnitt sei u=t+1, also eine Spalte weniger als die volle Länge. Setze s=q−1, J=binom(u,2), x=N−q^t, y=⌊x/q⌋, r=y mod s und D=q^t s(u−q). B2 lautet

$$q\{tx+(qJ-us)y-Jr(s-r)\}\ge D,$$

für t≥q≥2. Der Koeffizient qJ−us ist positiv: u≥q+1 und q(u−1)/2≥q²/2>q−1. Daher darf y durch x/q ersetzt und der nichtpositive Restterm weggelassen werden. Alternativ folgt dieselbe Ungleichung aus (5.1) der R2/R3-Datei nach Weglassen der Restterme. Damit

$$\frac{x}{q^t}\ge f_q(t):=\frac{(q-1)(u-q)}{q\binom u2+u-q}.$$

Die Vereinfachung benutzt qt−u(q−1)=u−q. Sei D₀=2q²−q+1. Für jedes ganze u≥q+1 gilt

$$q\binom u2+u-q-(u-q)D_0=\frac q2(u-(2q-1))(u-2q)\ge0.$$

Die letzten beiden Faktoren sind für ganze u entweder beide nichtnegativ, beide nichtpositiv oder einer ist null. Der Nenner ist positiv. Also gilt exakt

$$\max_{t\ge q,\ t\in\mathbb Z} f_q(t)=\frac{q-1}{2q^2-q+1},\qquad t\in\{2q-2,2q-1\}.$$

Mit (D1) folgt für jedes t≥2q−2

$$\boxed{d_t\ge \left\lceil q^t\frac{q-1}{2q^2-q+1}\right\rceil = (1/2-o(1))q^{t-1}\ \text{als untere Größenordnung}.}$$

Bei t=q ist f_q(q)=(q−1)/(q²(q+1)/2+1)∼2/q². Die Verbesserung des linearen Vorfaktors durch Fortsetzung beträgt asymptotisch q/4. Das Ergebnis gilt nicht für t zwischen q und 2q−3 in derselben Form. Die Gleichheit der beiden Maximierer betrifft die ungerundete lineare Funktion; bei ganzzahligem Aufrunden oder der exakten B2-Form können kleine Abweichungen entstehen.

### (D3) Exakte Auswertung von B2 (Rechnung)

Die kleinste zulässige ganze Zahl x wird für jedes t=q,…,3q per Bisektion der streng monotonen linken B2-Seite bestimmt. Prüfen des Vorgängers und des Treffers mit Ganzzahlarithmetik. Die Maximumsuche vergleicht rationale Quotienten x/q^t. Die nachstehende Tabelle ist **nur das Maximum innerhalb des verlangten Fensters**, kein Beweis des globalen Maximums der gerundeten exakten B2-Schranke.

| q | beste Stärke t₀ im Fenster | exakter Überschuss x bei t₀ | x/q^t₀ | q·x/q^t₀ |
|---:|---:|---:|---:|---:|
| 3 | 3 | 5 | 5/27 | 0,555556 |
| 4 | 6 | 428 | 107/1024 | 0,417969 |
| 5 | 8 | 33 975 | 1359/15625 | 0,434880 |
| 7 | 12 | 902 692 644 | 128956092/1977326743 | 0,456522 |
| 7 | 13 | 6 318 848 508 | derselbe Quotient | 0,456522 |

Die B2-Werte bei t=q sind x=22 (q=4), 170 (q=5), 25095 (q=7). Reproduktion der linearen gerundeten Werte des Auftrags: q·δ ≥ 0,407407 (q=3), 0,414063 (4), 0,434790 (5), 0,456522 (7), 0,467532 (9), 0,489396 (25), 0,497488 (101). Für q=3 beträgt das ungerundete Maximum qf*=0,375; das Aufrunden verändert bei kleinen q sichtbar den Wert. Die bekannten stärkeren binären/ternären Schranken werden nicht ersetzt. Alle Einzelwerte und der ausgeführte Code stehen im Anhang.

## 2. S1 – Literatur: 2-Flächen-Transversalen und Hammingräume

Die Komplementaufgabe lautet: maximale Teilmenge von [q]^n, die keine ganze Koordinaten-2-Fläche enthält. Dies ist eine **Vertex**-Turán-/Transversal-Aufgabe; nicht die übliche Kanten-Turán-Aufgabe. Die Grenzdichte des Komplements ist 1−(1+γ(q))/q². Für q=2 ist jede Viererzyklus-Kopie im Würfel eine Koordinaten-2-Fläche; bei q>2 muss man die verwendeten Untergraphen und insbesondere vollständige q×q-Koordinatenflächen unterscheiden. Der q-äre Hamminggraph (kartesisches Produkt vollständiger Graphen) ist für q>3 nicht derselbe Graph wie ein Produkt von Zyklen im k-ary n-cube der Netzwerkliteratur. Vollständige Koordinatenteilwürfel können dennoch dieselben Knotenmengen haben.

### Literaturkarte dieses Durchgangs (Lesestand ausdrücklich)

| Quelle | Relevanz, tatsächlich verwendete Aussage | Lesestand |
|---|---|---|
| R. Johnson, R. Entringer, *Largest induced subgraphs of the n-cube that contain no 4-cycles*, JCT B 46 (1989), 346–355. [DOI](https://doi.org/10.1016/0095-8956(89)90054-3) | Binärer Spezialfall. Die bekannte exakte Formel CAN(t,t+2,2)=⌊(4/3)2^t⌋ liefert γ(2)=1/3. | Verlagsabstract, Sekundärabgleich unten und Repo/Tabelle; Originalbeweis nicht gelesen. |
| D. Ellis, M. Ivan, I. Leader, *Turán densities of hypercubes*, Bull. Lond. Math. Soc. 56 (2024), 3838–3853. [DOI](https://doi.org/10.1112/blms.13171) | Im Abschnitt zu den Hyperwürfel-Turán-Dichten wird der exakte C4-freie binäre Fall (Kostochka sowie Johnson–Entringer), maximale asymptotische Dichte 2/3, beschrieben. Das entspricht unserer Trefferdichte 1/3; unsere relative Überschussgröße ist 4·(1/3)−1. Die dort variierte Unterwürfeldimension ist nicht unser Alphabetparameter q. | Relevanter HTML-Abschnitt gelesen, nicht sämtliche Beweise. |
| S. Wang et al., *Fault tolerance in k-ary n-cube networks*, Theor. Comput. Sci. 460 (2012), 34–41. [DOI](https://doi.org/10.1016/j.tcs.2012.06.013) | **Direktester q-ärer Literaturhinweis.** Das Abstract behandelt die Mindestzahl fehlerhafter Knoten, die jeden (n−m)-dimensionalen Unterwürfel treffen. Unter der üblichen Koordinaten-Unterwürfeldefinition entspricht f(n,n−2) genau CAN(n−2,n,q). Dort werden allgemeine Schranken angegeben; die Darstellung der Formeln im verfügbaren Abstract ist mehrdeutig (Potenzen/Brüche). | Abstract gelesen, Volltext nicht verfügbar. Definition und genaue Schranken vor jeder Übernahme im Original prüfen; kein numerischer γ-Wert daraus übernommen. |
| R. Graham, F. Harary, M. Livingston, Q. Stout, *Subcube Fault-Tolerance in Hypercubes*, Information and Computation 102 (1993), 280–314. [Autorenabstract](https://web.eecs.umich.edu/~qstout/abs/subcubeft.html) | Binäre Teilwürfel-Transversalen über fehlerhafte Knoten, rekursive und asymptotische Schranken. Brücke zur Netzwerkliteratur. | Abstract, keine Volltextauswertung und kein zusätzlicher numerischer q-ärer Bound. |
| X.-C. Li, R.-X. Hao, *The vertex Turán density in 3-ary n-cubes*, Discrete Appl. Math. 311 (2022), 129–141. [DOI](https://doi.org/10.1016/j.dam.2022.01.015) | Ternäre Vertex-Turán-Probleme; dort betrachtete verbotene Muster müssen erst mit unserer vollständigen 2-Fläche verglichen werden. | Abstract/Suchvorschau, Volltext nicht gelesen. Kein γ(3)-Wert übernommen. |
| R. Baber, *Turán densities of hypercubes*, [arXiv:1201.3587](https://arxiv.org/abs/1201.3587) (2012) | Flag-Algebra-Ansatz für binäre Vertex-/Kantendichten, methodische Inspiration für gemeinsame Unterflächenmuster. | Abstract/Suchvorschau, kein übertragener q-ärer Satz. |
| N. Alon, A. Krech, T. Szabó, *Turán's theorem in the hypercube*, [DOI](https://doi.org/10.1137/060649422) | Binärer Würfel, Turán- und Färbungsmethoden. Nicht automatisch unsere q-äre Vertex-Aufgabe. | Abstract, kein numerischer q-ärer Bound übernommen. |

Ternäre Kontrolle: In der fixierten `lower_bounds.csv` ist für (3,5,3) die Schranke 33 eingetragen (R5; Verweis auf SBA balca bzw. Chateauneuf–Colbourn–Kreher 1999). Zusammen mit (D1) folgt d_t≥(2/9)3^t für t≥3; der Artikelbeweis hinter diesem Tabellenwert wurde hier nicht separat geprüft. Der Tabellen-Oberwert 33 bei (3,6,3) liefert durch Streichung einer Spalte ebenfalls 33 für (3,5,3).

**Einordnung:** Der q-äre Transversalbezug ist ein wesentlicher Literaturfund, den die Prüfung vor einer Publikation verfolgen sollte, gerade Wang et al. Die Suche liefert keine belastbare Entscheidung, ob die nachfolgenden Formeln dort oder anderswo bereits bewiesen sind. Das Ergebnis dieses Durchgangs ist kein Neuheits- oder Vollständigkeitsurteil. Die verschiedenen graphentheoretischen Turán-Dichten dürfen nicht ohne Prüfung der verbotenen Muster auf γ(q) übertragen werden.

## 3. S2 – obere Seite: dimensionsunabhängige Summenkonstruktion

### (D4) Allgemeines additives Basislemma (Herleitung)

Sei G eine endliche abelsche Gruppe und L⊆G eine Menge von genau q verschiedenen Elementen, für die L+L=G gilt. Wiederholung desselben Elements in einer Summe ist erlaubt. Identifiziere die Symbole bijektiv mit L. Für jedes g∈G bilde

$$A_g=\{(a_1,\ldots,a_n)\in L^n: \sum_i a_i=g\}.$$

Fixiere beliebige n−2 Koordinaten. Deren Summe sei s. Da L+L=G, gibt es a,b∈L mit a+b=g−s. Einsetzen in die beiden freien Koordinaten liefert einen Punkt in A_g. Damit trifft **jede** Faser A_g jede 2-Fläche. Die Fasern zerlegen L^n; mindestens eine hat Größe ≤⌊q^n/|G|⌋. Also

$$CAN(t,t+2,q)\le\lfloor q^{t+2}/|G|\rfloor,\qquad \gamma(q)\le q^2/|G|-1.$$

Gültigkeit für alle n≥2 und beliebige q, unabhängig von Körpern. Insbesondere keine ungeprüfte Fortsetzung endlicher Tabellenwerte.

### (D5) Explizite universelle Basis (Herleitung)

Setze a=⌊(q+1)/2⌋, b=q+1−a, G=(Z/aZ)×(Z/bZ) (Z/1Z trivial), und

$$L=(\mathbb Z/a\mathbb Z\times\{0\})\cup(\{0\}\times\mathbb Z/b\mathbb Z).$$

Die beiden Achsen schneiden sich im Ursprung; |L|=a+b−1=q. Jedes (x,y)=(x,0)+(0,y) liegt in L+L. |G|=ab=⌊(q+1)²/4⌋. Einsetzen in (D4) beweist die in §0 genannte obere Schranke und γ(q)<3 (denn ab>q²/4 für q≥2). Insbesondere ist die obere Ordnung Δ=O(q^t) für alle t≥q uniform. Dies ist **nicht** das Ziel (U), das O(q^{t−1}) verlangt.

### (D6) Konkrete zyklische Basen und Tabellenprobe (Rechnung)

Für kleine q wurde innerhalb der eingeschränkten Klasse G=Z/MZ mit demselben Labelsatz an allen Koordinaten eine vollständige Suche nach dem größten M ausgeführt. Es genügt M≤q(q+1)/2, da es nur so viele ungeordnete Summandenpaare mit Wiederholung gibt. Durch Translation kann jede additive Basis so gewählt werden, dass 0 enthalten ist. Absteigende Suche ab dieser Schranke; M=2q−1 ist durch das Intervall {0,…,q−1} möglich. Die Vollständigkeit bezieht sich ausschließlich auf diese zyklische Klasse und diese kleinen q.

| q | M | Labels L | obere Schranke für γ(q) |
|---:|---:|---|---:|
| 2 | 3 | 0,1 | 1/3 |
| 3 | 5 | 0,1,2 | 4/5 |
| 4 | 9 | 0,1,3,4 | 7/9 |
| 5 | 13 | 0,1,2,6,9 | 12/13 |
| 7 | 21 | 0,1,2,3,4,10,15 | 4/3 |

Die Zahl q(q+1)/2 zeigt auch: Innerhalb der gemeinsamen Label-Basis-Klasse ist die via minimaler Faser gewonnene asymptotische Dichteschranke grundsätzlich nicht nahe 1/q². §3.5 beweist ein stärkeres, echtes Hindernis für alle permutationsinvarianten Arrays, ohne die konkrete Faserverteilung vorauszusetzen.

Die Größe der kleinsten Faser wird durch ganzzahlige Faltung der Summenverteilung berechnet. Für die ersten vier q und die allgemeine Achsenkonstruktion bei q=4 wurden tatsächlich alle Wörter der kleinen Instanz durchlaufen, die Faser erzeugt und die Überdeckung sowohl durch Projektionen als auch durch direktes Durchlaufen aller 2-Flächen geprüft. Zusätzlich wurde ein getrenntes C++-Prüfprogramm kompiliert und auf die konkreten erzeugten Zeilen angewandt. Alle fünf Instanzen bestanden; vollständiger Code im Anhang.

| q | t | Tabellen-Oberwert N | konstruierter N (zyklisch) | Beleg |
|---:|---:|---:|---:|---|
| 2 | 2 | 5 | 5 | ausgerollt, geprüft |
| 3 | 3 | 33 | 45 | ausgerollt, geprüft; Tabelle durch Streichung einer Spalte aus k=6 |
| 3 | 4 | 111 | 140 | exakte Faltung, Basislemma |
| 3 | 5 | 351 | 428 | dito |
| 3 | 6 | 1134 | 1297 | dito |
| 4 | 4 | 340 | 441 | ausgerollt, geprüft |
| 4 | 5 | 1408 | 1785 | exakte Faltung, Basislemma |
| 4 | 6 | 5632 | 7226 | dito |
| 5 | 5 | 4250 | 5922 | ausgerollt, geprüft |
| 5 | 6 | 25000 | 29842 | exakte Faltung, Basislemma |
| 7 | 7 | kein Eintrag | 1913256 | dito; keine Tabellenverbesserung behauptet |

Die allgemeine Achsenkonstruktion liefert N=672 bei (t,k,q)=(4,6,4), ebenfalls ausgerollt und geprüft. Die zyklischen Konstruktionen sind hier besser, aber (außer dem binären Kontrollwert) schlechter als die vorhandenen endlichen Tabellenwerte. Ihr Zweck ist eine **für unbeschränkte t gültige Schranke**, nicht Rekorde in kleinen Zellen. Für q=7 war im geprüften Tabellenbereich t≥7 keine solche Zelle vorhanden.

### (D7) Hindernis für eine feste kleine Zahl linearer Codes (Herleitung)

Beschränke q hier auf Primzahlpotenzen. Versuche, A als Vereinigung von m<q affinen linearen Codes der Länge n und Dimension n−2 über F_q zu konstruieren. Jede Codekomponente wird durch eine volle Rang-2-Prüfmatrix mit n Spalten und eine rechte Seite beschrieben. Der Typ einer Prüfmatrixspalte ist entweder null oder einer der q+1 projektiven Punkte von PG(1,q). Es gibt also je Matrix q+2 Typen.

Falls n>(q+2)^m, haben nach dem Schubfachprinzip zwei Positionen i,j in sämtlichen m Matrizen denselben Typ. In jeder Komponente haben die zwei zugehörigen Spalten Rang r≤1. Nach Fixierung der anderen n−2 Koordinaten ist das zweidimensionale Gleichungssystem in den beiden freien Koordinaten entweder unlösbar oder besitzt q^{2−r} Lösungen. Somit umfasst die Projektion einer Komponente auf die n−2 festen Koordinaten höchstens q^{n−2}/q^{2−r}=q^{n−4+r}≤q^{n−3} Wörter. Die Projektion der gesamten Vereinigung hat höchstens m q^{n−3}<q^{n−2} Wörter, kann also nicht surjektiv sein.

Dies schließt eine Vereinigung einer festen Anzahl m<q solcher Rang-2-Codes für alle hinreichend großen n aus. Nicht ausgeschlossen sind allgemeinere nichtlineare Konstruktionen, Codes mit anderen Parametern oder mehr Komponenten. Insbesondere ist „zwei Kopien“ für q>2 kein allgemeines Fortsetzungsverfahren in dieser Klasse. Auch das bloße Stapeln eines CA in q identischen Symbolschnitten garantiert keine Überdeckung der Projektionen, in denen die neue Koordinate selbst frei bleibt. Die Standard-Symbolschnittreduktion ist eine notwendige Bedingung, keine Umkehrkonstruktion.

### (D8) Hindernis für vollständig permutationsinvariante Arrays (Herleitung)

Dieser Satz ist **eine Untergrenze innerhalb einer Bauartklasse**, nicht für alle CAs. Sei A⊆[q]^n eine unter sämtlichen Koordinatenpermutationen invariante treffende Menge. In jeder 2-Fläche F erscheinen die Punkte mit unterschiedlichen Werten in den beiden freien Koordinaten paarweise zusammen mit ihren Vertauschungen. Sei m_F die Anzahl der A-Punkte in F und z_F die Anzahl der Punkte mit gleichen Werten in den freien Koordinaten. Dann m_F≥2−z_F: falls z_F=0, gibt es wegen der Treffereigenschaft mindestens zwei Punkte; sonst folgt die Ungleichung aus m_F≥1.

Schreibe J=binom(n,2), B=q^{n−2}, δ=|A|/B−1, und für ein Wort w

$$Z(w)=J^{-1}\sum_{i<j}\mathbf1_{w_i=w_j}.$$

Doppeltzählung über sämtliche JB Flächen liefert

$$1+\delta\ge 2-(1+\delta)\mathbb E[Z\mid w\in A].$$

Bei uniformem w sind die J Gleichheitsindikatoren paarweise unabhängig: Für zwei Paare mit gemeinsamer Position sind beide Gleichheiten genau dann erfüllt, wenn die drei Symbole gleich sind (Wahrscheinlichkeit 1/q²). Für disjunkte Paare gilt dies durch Unabhängigkeit. Folglich E Z=1/q und Var Z=(1/q)(1−1/q)/J. Da P(w∈A)=|A|/q^n≥1/q², ergibt Cauchy–Schwarz

$$\mathbb E[Z\mid A]\le 1/q+\sqrt{\operatorname{Var}(Z)/P(A)}\le 1/q+\sqrt{(q-1)/J}.$$

Damit

$$1+\delta\ge\frac{2}{1+1/q+\sqrt{(q-1)/J}}.$$

Für festes q und n→∞ ist der liminf von δ mindestens (q−1)/(q+1), also für q→∞ mindestens 1−o(1). Alle gemeinsamen Label-Summenfasern aus (D4) sind permutationsinvariant. Damit scheitert das Ziel (U) in dieser gesamten Klasse, nicht nur für die konkret getesteten Basen. Eine künstliche Symmetrisierung der Verteilung beliebiger CAs darf nicht mit einer tatsächlich permutationsinvarianten Menge verwechselt werden; (D8) setzt die stärkere reale Mengeneigenschaft voraus.

## 4. S3 – untere Seite: Kreuzungen besetzter Koordinatengeraden

### (D9) Endliche Ungleichung (Herleitung)

Sei A ein tatsächliches CA als Teilmenge von [q]^n, n=t+2. Setze B=q^{n−2}, N=|A|=B+d, J=binom(n,2), V=q^n−N=(q²−1)B−d. Für eine untere Schranke dürfen wir uns auf eine minimale, also entdoppelte Menge A beschränken. Die elementare Nullsummenkonstruktion garantiert d≤(q−1)B für ein Optimum. Ist d größer, sind die unten gefundenen Schranken ohnehin erfüllt.

**Schritt 1 – besetzte Geraden.** Für Richtung i sei B_i die Anzahl der Koordinatengeraden in Richtung i, die A treffen. Sie ist gleich der Größe der Projektion auf die übrigen n−1 Stellen. Für jedes j≠i ist deren weitere Projektion auf n−2 Stellen surjektiv, also B_i≥B. Sei D(w) die Anzahl der besetzten Geraden durch w, eine je Richtung. Jede besetzte Gerade hat q Punkte, und für w∈A gilt D(w)=n. Daher

$$T:=\sum_{w\notin A}D(w)=q\sum_i B_i-nN\ge n((q-1)B-d)=:T_0\ge0.$$

**Schritt 2 – exakte gemeinsame Kreuzungszahl.** Für eine 2-Fläche F mit freien Stellen i,j sei m_F=|A∩F|≥1 und a_F,b_F die Zahl der darin besetzten Werte der beiden freien Koordinaten. Besetzte i- und j-Geraden im F kreuzen sich an genau a_F b_F Punkten, davon sind genau m_F in A. Also

$$C:=\sum_{w\notin A}\binom{D(w)}2=\sum_F(a_F b_F-m_F).$$

Die Summe rechts läuft über alle J Orientierungen und jeweils B Flächen. Diese Gleichheit zählt **gemeinsame** Kreuzungen derselben Geraden am selben Wort. Sie setzt nicht voraus, dass die Überschussmasse breit oder gleichmäßig verteilt ist. Vgl. Warnung in `R1_C_GEGENLESE_CLAUDE.md` §2.

**Schritt 3 – gekapptes Flächenbudget.** Weil a_F,b_F≤min(m_F,q), gilt

$$a_F b_F-m_F\le q(m_F-1).$$

Für 1≤m≤q folgt dies aus m²−m=m(m−1)≤q(m−1). Für m≥q folgt es aus q²−m≤q(m−1), äquivalent zu (q+1)m≥q(q+1). Die Fälle m=1 und m=q (Permutation in der Fläche) sind scharf. In jeder Orientierung summieren sich die m_F−1 zu d. Somit

$$C\le qJd.\tag{D9a}$$

**Schritt 4 – Jensen mit Ganzzahligkeit.** Definiere die konvexe, nicht fallende stückweise lineare Funktion ψ auf [0,∞) durch

$$\psi(v)=\binom{\lfloor v\rfloor}{2}+\lfloor v\rfloor(v-\lfloor v\rfloor).$$

Ihre Steigung auf [h,h+1] ist h; auf ganzzahligen Argumenten stimmt sie mit binom(v,2) überein. Daher

$$C=\sum_{w\notin A}\psi(D(w))\ge V\psi(T/V)\ge V\psi(T_0/V).$$

**Endliche notwendige Bedingung (Kreuzungsbound Kross):**

$$\boxed{q\binom n2 d\ge ((q^2-1)B-d)\,\psi\left(\frac{n((q-1)B-d)}{(q^2-1)B-d}\right).}\tag{D9b}$$

Sie gilt für d≤(q−1)B; der minimale ganzzahlige Treffer ist somit eine allgemeine CAN-Untergrenze auch bei erlaubten Wiederholungen. Die linke Seite steigt; der positive Faktor V und das nichtnegative Argument T₀/V rechts fallen mit d. Für letzteres ist die Ableitung proportional zu −q(q−1)B<0. Weil ψ≥0 und monoton ist, fällt die rechte Seite. Das erlaubt Bisektion in exakter Brucharithmetik. Bei d=(q−1)B ist das Argument null, die Bedingung sicher erfüllt. Die Schranke benutzt keine geometrische oder Linearitätsannahme und ist von B2 als Argument unabhängig.

### (D10) Grenzwert und asymptotische Auswertung (Herleitung)

Setze δ=d/B. Verwende ψ(v)=(v²−v)/2+O(1) (stückweise lineare Interpolation der quadratischen Funktion; der Fehler liegt zwischen 0 und 1/8). Für festes q und n→∞, dividiert durch JB, ergibt (D9b), unter Benutzung von (D1),

$$q\gamma\ge\frac{(q-1-\gamma)^2}{q²-1-\gamma}.$$

Hier ist 0≤γ≤q−1, der Nenner also mindestens q(q−1)>0. Ausmultiplizieren ergibt

$$(q+1)\gamma²-(q-1)[q(q+1)+2]\gamma+(q-1)^2\le0.$$

Der kleinere Nullstellenwert ist eine untere Schranke. Rationalisieren der üblichen Wurzelformel liefert

$$\gamma(q)\ge g(q):=\frac{2(q-1)}{q(q+1)+2+\sqrt{[q(q+1)+2]^2-4(q+1)}}\sim\frac1q.$$

Gegenüber (D2) verdoppelt sich asymptotisch der Vorfaktor. Für feste kleine q sind die bekannten binären und ternären Schranken stärker; dies ist keine Behauptung, alle bisherigen endlichen B2-Werte zu verbessern.

**Gemeinsamer Grenzübergang:** ψ(v)≥(v²−v)/2, daher unmittelbar aus (D9b)

$$q\delta\ge\frac{n}{n-1}\frac{(q-1-\delta)^2}{q²-1-\delta}-\frac{q-1-\delta}{n-1}.$$

Für ein optimales Array ist δ<3 uniform nach (D5). Für q→∞ und n/q→∞ geht die rechte Seite gegen 1. Somit gilt der in §0 genannte joint limit. Bei n/q→λ>1 erhält man wenigstens den Faktor 1−1/λ im unteren qδ-Grenzwert. Insbesondere darf der Fehlerterm für t=q nicht einfach verschwinden; dort liefern (D2) und B2 die relevanten Vergleiche. Zusammen mit S2 lautet der neue Kandidat für die Grenzgröße

$$\boxed{(1-o(1))/q\le\gamma(q)\le q²/\lfloor(q+1)^2/4\rfloor-1<3.}$$

### (D11) Zahlenprobe und Positivkontrolle (Rechnung)

Die folgende Tabelle zeigt q·(d_Kross/q^t) für ausgewählte Stärken (direkte Werte, noch ohne Maximum über kleinere Stärken). B2-Fortsetzung bezeichnet das in S0 ausgewertete Maximum der exakten B2-Form für q=4,5,7, sonst das analytische lineare Maximum. Die Kreuzungswerte werden mit exakten Brüchen bestimmt; nur die Anzeige ist gerundet.

| q | t=q | t=2q−2 | t=3q | t=min(q²,1000) | B2-Fortsetzung q·δ |
|---:|---:|---:|---:|---:|---:|
| 4 | 0,187500 | 0,302734 | 0,401028 | 0,436364 | 0,417969 |
| 5 | 0,180800 | 0,341888 | 0,450070 | 0,518079 | 0,434880 |
| 7 | 0,161540 | 0,387692 | 0,509372 | 0,629316 | 0,456522 |
| 9 | 0,142574 | 0,413199 | 0,543543 | 0,700304 | 0,467532 |
| 25 | 0,068174 | 0,469453 | 0,622092 | 0,883719 | 0,489396 |
| 101 | 0,019033 | 0,492538 | 0,655653 | 0,882793 | 0,497488 |

Der Gewinn tritt wie erwartet für größere t auf, z.B. bei q=7,t=21. Für endliche Anwendungen nimmt man das Maximum der fortgesetzten B2- und Kreuzungsschranken sowie der Literaturwerte; hier keine neuen Tabellenmeldungen.

**Pflichtkontrolle:** Für q=2, t=2,…,12 und q=3, t=3,…,12 wurden B2 und (D9b) einschließlich sämtlicher Fortsetzungen von kleineren t gegen ⌊2^t/3⌋ bzw. (2/9)3^t geprüft. Alle Vergleiche bestanden. Bei den ausgerollten Arrays aus §3 wurden zudem T, C, die Flächensumme und die Jensen-Schranke unabhängig direkt gezählt und exakt abgeglichen. Der Anhang enthält sämtliche Werte. Kein Widerspruch zu den Kontrollwerten; die Kontrollen ersetzen nicht die Gegenlese.

### (D12) Genau definierte Grenze der Kreuzungsrelaxation (Herleitung, Rechnung)

Die neue Rechnung verliert genau die Information, wie verschiedene 2-Flächen als Ausschnitte derselben 3- und höherdimensionalen Unterfläche zusammenpassen. Es gibt ein lokales Gegenprofil, das die bisher benutzten Flächenstatistiken und sogar eine gemeinsame exchangeable Folge von Richtungsindikatoren erfüllt, mit δ=2/q. Es ist **kein CA**, und erfüllt nicht notwendig alle höherdimensionalen Musterbedingungen. Die folgende Konstruktion dient ausschließlich zur Lokalisierung des fehlenden Schritts.

Setze q≥3, δ=2/q und θ=δ/(q−1). Wähle für eine zufällige 2-Fläche mit Wahrscheinlichkeit 1−θ einen uniformen Einzelpunkt, mit Wahrscheinlichkeit θ eine uniform zufällige Permutationsmatrix aus q Punkten. Das sind gültige lokale Treffermuster, alle besetzten Geraden innerhalb der Fläche haben genau einen A-Punkt. Dann E m_F=1+δ, und a_F b_F−m_F=q(m_F−1) identisch. Die Gleichheit in (D9a) ist also auf solchen Mustern realisierbar.

Wähle einen uniformen markierten Punkt in der Fläche. Er liegt mit Wahrscheinlichkeit (1+δ)/q² in A. An einem A-Punkt sind beide Richtungsindikatoren 1. Bedingt auf einen Außenpunkt ist die Wahrscheinlichkeit p, dass eine vorgegebene Richtung besetzt ist, und die Wahrscheinlichkeit p₂, dass beide besetzt sind,

$$p=\frac{(q-1)(1+\delta)}{q²-1-\delta},\qquad p_2=\frac{q\delta}{q²-1-\delta}.$$

Denn je Muster gibt es (q−1)m_F Außenpunkte auf den besetzten Geraden einer Richtung und a_Fb_F−m_F gemeinsame Außenpunkte. Die mittlere Zahl der Außenpunkte in einer Fläche ist q²−1−δ. Es gilt 0<p²≤p₂<p<1 für q≥3: p₂<p folgt aus δ<q−1; p²≤p₂ ist äquivalent zu

$$(q-1)^2(1+2/q)^2\le 2(q²-1-2/q),$$

und die Differenz rechts minus links ist (q−1)²−4/q²>0.

Damit gibt es für beliebig viele Richtungen eine gemeinsame Verteilung der Trefferindikatoren: Bedingt auf Außenpunkt wähle den latenten Parameter z=p₂/p mit Wahrscheinlichkeit λ=p²/p₂, sonst z=0. Bedingt auf z seien alle Richtungsindikatoren unabhängig Bernoulli(z). Dann E I_i=p, E I_iI_j=p₂. Die 2-Flächenmuster können für jedes Richtungspaar bedingt auf Markierung und die beiden Indikatoren aus der oben definierten Musterverteilung gezogen werden. Die vorgeschriebenen lokalen Marginalien stimmen exakt; an A-Punkten werden alle Indikatoren 1 gesetzt. Dies verlangt **nicht**, dass die Muster verschiedener Paare dieselben Punkte einer gemeinsamen 3-Fläche erzeugen. Das Profil hat E[D|außen]=np und E[binom(D,2)|außen]=Jp₂. Alle in (D9) benutzten Mittelwerte (einschließlich der Kreuzungsobergrenze und Jensen) sind erfüllt; sogar die Richtungsindikatoren haben eine gemeinsame Verteilung.

| q | θ | p | p₂ |
|---:|---:|---:|---:|
| 3 | 1/3 | 5/11 | 3/11 |
| 4 | 1/6 | 9/29 | 4/29 |
| 5 | 1/10 | 14/59 | 5/59 |
| 7 | 1/21 | 27/167 | 7/167 |
| 9 | 1/36 | 44/359 | 9/359 |

Alle Werte wurden einschließlich der Konsistenzidentitäten für λ,z exakt nachgerechnet, bis q=1001. Damit ist eine Untergrenze ω(1/q) aus **nur diesen 2-Flächen- und Richtungsstatistiken** nicht möglich. Das ist keine Grenze eines vollständigen Flag-Algebra-Systems auf echten mehrdimensionalen Unterflächen. Auch kein Gegenprofil gegen jede denkbare Kombination mit sonstigen Budgets der Repos.

### (D13) Konkretes Hindernis zur nächsten Stufe: 3D-Verträglichkeit (Herleitung)

Die folgende Beobachtung identifiziert, warum das lokale Gegenprofil nicht schon ein konsistentes Muster echter Unterflächen darstellt. Nehme in [q]^3, q≥3, an, jede Koordinaten-2-Fläche enthält entweder einen Einzelpunkt oder eine Permutationsmatrix von q Punkten, wie in (D12). Sei r_i die Anzahl der q Punkt-Flächen in der Orientierung senkrecht zur Richtung i. Die Gesamtpunktzahl ist q+(q−1)r_i für jede i, daher r_1=r_2=r_3=r. Jede Koordinatengerade enthält höchstens einen Punkt (sie ist Teil einer der beschriebenen Flächen).

- Falls r≥2, treffen zwei reiche parallele Flächen jede senkrechte 2-Fläche jeweils in einem Punkt, weil jede reiche Fläche eine Permutation ist. Die senkrechten Flächen enthalten mindestens zwei Punkte und sind damit alle reich. Also r=q.
- Falls r=1, nehme je eine reiche Fläche zweier verschiedener Orientierungen. In jeder der q Flächen der dritten Orientierung haben beide je einen Punkt; diese beiden Punkte können höchstens einmal zusammenfallen, weil ihre Schnittgerade höchstens einen Punkt enthält. Also sind mindestens q−1≥2 Flächen der dritten Orientierung reich – Widerspruch zu r=1.
- Falls r=0, hat die Teilmenge genau q Punkte, deren Koordinatenwerte in jeder Richtung paarweise verschieden sind. Falls r=q, enthält jede Fläche eine Permutation, also jede Gerade genau einen Punkt.

Folglich sind nur r=0 (diagonales Muster mit q Punkten) und r=q (lateinisches Muster mit q² Punkten) möglich. Im ersten Fall kann ein Außenpunkt in höchstens einer Richtung auf einer besetzten Gerade liegen: Zwei besetzte Richtungen würden bei verschiedenen A-Punkten eine gemeinsame feste Koordinate erzwingen; bei demselben A-Punkt wäre der Außenpunkt selbst in A. Im zweiten Fall sind alle drei Richtungen besetzt. Daher gibt es kein Außenpunktmuster mit genau zwei besetzten Richtungen.

Das konkrete Bernoulli-Mischprofil in (D12) hat dagegen positive bedingte Wahrscheinlichkeit λz²(1−z) für I_i=I_j=1,I_l=0, da 0<z<1. Es lässt sich daher **nicht** als gemeinsame Verteilung echter 3D-Unterflächen mit genau den postulierten 2-Flächen-Mustern realisieren. Noch stärker: In einer kohärenten Verteilung beliebig vieler Richtungen mit diesen Mustern wären am Außenpunkt nur 0,1 oder n besetzte Richtungen möglich. Dann ist die Differenz p−p₂≤1/n (der Fall genau eine Richtung; Austauschbarkeit vorausgesetzt). Für festes q ist im lokalen Profil p−p₂>0, also scheitert eine solche Erweiterung für n→∞.

Dies ist eine qualitative Inkompatibilität des speziell gewählten **exakt saturierenden** Gegenprofils, noch keine quantitative Aussage über echte Arrays, deren Flächen auch Zwischenbelegungen aufweisen. Für eine Verbesserung der Ordnung wäre beispielsweise ausreichend, die tatsächliche Kreuzungseffizienz

$$\eta(A)=\frac{\sum_F(a_F b_F-m_F)}{Jd}$$

in der hypothetischen kritischen Größenordnung δ=O(1/q), t/q→∞, als o(q) zu beschränken. Denn die Jensen-Untergrenze gibt in diesem Regime C/(JB)≥1−o(1), somit ηδ≥1−o(1). (D9a) gibt bislang nur η≤q. Es fehlt ein **quantitativer Stabilitäts-/Kompatibilitätssatz**, der die schweren Flächenbeiträge über gemeinsame Unterflächen kontrolliert. Der Ausschluss exakt saturierender Muster allein beweist weder η=o(q) noch (L); näherungsweise saturierende, anders gewichtete Muster bleiben offen. Keine vollständige Flag-Algebra-Enumeration gestartet. Das ist der benannte Abbruchpunkt nach einem Durchgang S3.

## 5. Prüfliste für Claude / Stand und Entscheidungen

1. (D1): Richtung der Monotonie, Unterschied tatsächliche δ_t / obere Tabellenwerte / Grenzwert. Entdoppeln nur bei minimalen Arrays bzw. als Untergrenzenreduktion.
2. (D2): B2-Faktoren, Positivität von qJ−us, ganzzahliges Maximum (Produkt zweier aufeinanderfolgender ganzer Faktoren), Rundung getrennt prüfen. (D3) exakte Vorgänger-/Trefferprüfungen und alle t=q,…,3q.
3. S1: insbesondere Wang et al. DOI 10.1016/j.tcs.2012.06.013 im Original besorgen und Definition der Unterwürfel, Formel bei m=n−2 und Grenzübergänge prüfen. Nicht aus garbled Abstract eine numerische Schranke rekonstruieren. Literaturstand ist unvollständig, Neuheit ausdrücklich offen.
4. (D4)–(D5): L+L statt Differenzmenge, zwei freie Koordinaten, Gruppenprodukt für zusammengesetztes q, minimale Faser. Rechenanhang D6 ausführen; Vergleich mit fixierter Tabelle, Zeilen der fünf kleinen Instanzen mit unabhängigem C++-Programm prüfen. Die beiden Bauarten sind keine Tabellenrekorde und keine Lösung (U).
5. (D7): nur feste Anzahl m<q und Komponenten der Dimension n−2; gemeinsamer Prüfmatrixtyp pro Position, Projektion jeder Komponente. (D8): echte Invarianz, nicht bloß symmetrisierte Verteilung; Paarunabhängigkeit bei gemeinsamer Koordinate und Cauchy-Faktor prüfen.
6. (D9): V,T,T₀, exakte Kreuzungszählung über alle Orientierungen; a_Fb_F−m_F≤q(m_F−1) in beiden Bereichen; Jensen mit stückweise linearer ψ, Monotonie der Trefferbedingung. Doppelte Zeilen nicht als verschiedene Punkte zählen.
7. (D10): zuerst t→∞ bei festem q, dann q→∞; kleinere Wurzel und uniformer gemeinsamer Grenzübergang. Vergleich (D2) gilt für große t, nicht schon t=q.
8. (D11): alle binären/ternären Pflichtkontrollen und Fortsetzungen. (D12): Gegenprofil erfüllt nur ausdrücklich benannte 2D-Marginalien/Richtungsstatistiken, nicht die tatsächliche globale Flächenrealisierung. (D13): Fall r=1, Schnittgerade, genau-zwei-Richtungen-Verbot. Schluss ηδ≥1−o(1) ist nur ein Wegweiser; kein behaupteter η=o(q)-Satz.

**Anzeigetafelvorschlag, erst nach unabhängiger Abnahme:** R3: B2-Fortsetzung korrekt; Kreuzungsbound (D9b) und γ-Untergrenze (D10); allgemeine uniforme obere Schranke (D5); Lücke der Ordnungen 1/q bis 1 bleibt. Geometrisches 3D-Kompatibilitätsproblem als offene mögliche Erweiterung, keine Freigabe weiterer Arbeit.

**Budget/Abweichungen:** Repos nur gelesen. S0–S1 und S2–S3 je ein Durchgang; endliche Rechnung einschließlich kleiner zyklischer Basissuche, Ausrollung, Kontrollen und separater C++-Prüfung. Ein erster lokaler Skriptversuch hatte einen Syntaxfehler; ein nachfolgender Lauf mit sehr großer exakter Teststärke q² für q=101 lief in das 30-Sekunden-Ausführungslimit. Im erfolgreichen Lauf wurde der illustrative letzte Kreuzungstest auf min(q²,1000) begrenzt; dies betrifft ausschließlich die Auswahl der Zusatzrechenwerte, nicht eine vorgegebene Pflichtkontrolle, keine Formel und keinen Grenzbeweis. Alle geforderten S0-Fenster und kleinen Kontrollen sind vollständig. Das erfolgreiche Skript und seine Originalausgabe folgen unten. Literaturvolltexte zum q-ären Netzwerkkontext waren nicht zugänglich; nicht als gelesen ausgegeben. Kein LP-/SDP-Auftrag aus R18 wieder geöffnet. Keine Statusänderung, kein Neuheitsanspruch. Alle neuen Aussagen Status C.

## Anhang A – ausgeführter Python-Code (S0–S3)

```python
from fractions import Fraction as F
from math import comb
from itertools import product, combinations
from collections import Counter
from time import perf_counter

def first_true(lo,hi,ok):
    assert ok(hi)
    while lo < hi:
        m=(lo+hi)//2
        if ok(m): hi=m
        else: lo=m+1
    return lo

def b2_lhs(q,t,x):
    y=x//q; s=q-1; r=y%s; J=comb(t+1,2)
    return t*x+(q*J-(t+1)*s)*y-J*r*(s-r)

def b2(q,t):
    D=q**t*(q-1)*(t+1-q)
    x=first_true(0,(q-1)*q**t,lambda x:q*b2_lhs(q,t,x)>=D)
    assert q*b2_lhs(q,t,x-1)<D<=q*b2_lhs(q,t,x)
    return x

def linear(q,t):
    return F((q-1)*(t+1-q),q*comb(t+1,2)+t+1-q)

def lin_round(q,t):
    f=linear(q,t)*q**t
    return -(-f.numerator//f.denominator)

def psi(u):
    z=u.numerator//u.denominator
    return F(z*(z-1),2)+z*(u-z)

def cross_ok(q,t,d):
    d=F(d); n=t+2; A=q**t; V=(q*q-1)*A-d
    if d>=(q-1)*A: return True
    T0=n*((q-1)*A-d)
    return q*comb(n,2)*d>=V*psi(T0/V)

def cross_bound(q,t):
    d=first_true(0,(q-1)*q**t,lambda d:cross_ok(q,t,d))
    if d: assert not cross_ok(q,t,d-1)
    assert cross_ok(q,t,d)
    return d

def best(q,tf):
    opts=[(F(b2(q,t),q**t),t,b2(q,t)) for t in range(q,tf+1)]
    m=max(x[0] for x in opts)
    return [(t,x) for z,t,x in opts if z==m],m

# S0: all exact B2 values, maxima, optimum of unrounded expression
for q in (3,4,5,7):
    vals=[(t,b2(q,t)) for t in range(q,3*q+1)]
    z,m=best(q,3*q)
    print('B2',q,'all',vals,'best',z,str(m), 'q*ratio',float(q*m))
for q in (2,3,4,5,7,9,25,101):
    assert linear(q,2*q-2)==linear(q,2*q-1)==F(q-1,2*q*q-q+1)
    # reproduce Claude's rounded scan, separate from the real-valued optimum
    a=max((F(lin_round(q,t),q**t),-t) for t in range(q,8*q+8))
    print('linear',q,'t0',-a[1], 'q*rounded',float(q*a[0]),'q*unrounded',float(q*linear(q,2*q-2)))

# S2: explicit cyclic additive bases. Exhaustive search only small q,
# any translated basis contains 0. No claim for noncyclic groups.
cyclic={}
for q in (2,3,4,5,7):
    start=perf_counter(); found=None
    for M in range(q*(q+1)//2,2*q-2,-1):
        for rest in combinations(range(1,M),q-1):
            A=(0,)+rest
            if len({(a+b)%M for a in A for b in A})==M:
                found=(M,A);break
        if found: break
    assert found is not None
    cyclic[q]=found
    print('cyclic',q,*found,'gamma upper',F(q*q,found[0])-1,'time',round(perf_counter()-start,3))

def smallest_residue(n,M,A):
    counts=[1]+[0]*(M-1)
    for _ in range(n): counts=[sum(counts[(r-a)%M] for a in A) for r in range(M)]
    assert sum(counts)==len(A)**n
    return min((v,r) for r,v in enumerate(counts))

# First verifier: project actual rows onto all n-2 coordinates.
def verify_projection(rows,q,n):
    assert len(set(rows))==len(rows)
    assert all(len(r)==n and all(0<=a<q for a in r) for r in rows)
    for I in combinations(range(n),n-2):
        assert len({tuple(r[i] for i in I) for r in rows})==q**(n-2)

# Independent second verifier: explicitly enumerate each coordinate 2-face
# and test membership, not projection counts. Also check crossed line identity.
def verify_faces(rows,q,n):
    R=set(rows); count=0; d=len(rows)-q**(n-2)
    cross=0
    for i,j in combinations(range(n),2):
        I=[l for l in range(n) if l not in (i,j)]
        zsum=0
        for w in product(range(q),repeat=n-2):
            r=[0]*n
            for l,a in zip(I,w):r[l]=a
            pts=[]
            for a,b in product(range(q),repeat=2):
                r[i]=a;r[j]=b
                if tuple(r) in R:pts.append((a,b))
            assert pts
            m=len(pts); a=len({a for a,b in pts});b=len({b for a,b in pts})
            assert a*b-m<=q*(m-1)
            cross+=a*b-m;zsum+=m-1;count+=1
        assert zsum==d
    # independent evaluation of T, cross using occupied axes through words
    lines=[{r[:i]+r[i+1:] for r in R} for i in range(n)]
    T=0; pairs=0;V=q**n-len(R)
    for r in product(range(q),repeat=n):
        if r in R: continue
        D=sum(r[:i]+r[i+1:] in lines[i] for i in range(n))
        T+=D;pairs+=comb(D,2)
    assert T==q*sum(map(len,lines))-n*len(R)
    assert pairs==cross<=q*comb(n,2)*d
    assert T>=n*((q-1)*q**(n-2)-d)
    assert pairs>=V*psi(F(T,V))
    assert cross_ok(q,n-2,d)
    return count,T,pairs

for q,t in ((2,2),(3,3),(4,4),(5,5)):
    M,A=cyclic[q]; n=t+2; N,r=smallest_residue(n,M,A)
    rows=[w for w in product(range(q),repeat=n) if sum(A[a] for a in w)%M==r]
    assert len(rows)==N
    verify_projection(rows,q,n)
    print('verified',q,t,N,r,verify_faces(rows,q,n))

# General axes construction: independent small roll-out (q=4; a=2,b=3).
def axes(q,t):
    a=(q+1)//2;b=q+1-a;n=t+2
    labels=[(i,0) for i in range(a)]+[(0,j) for j in range(1,b)]
    buckets=Counter()
    for w in product(range(q),repeat=n):
        buckets[sum(labels[x][0] for x in w)%a,sum(labels[x][1] for x in w)%b]+=1
    key=min(product(range(a),range(b)),key=lambda z:buckets[z])
    R=[w for w in product(range(q),repeat=n) if (sum(labels[x][0] for x in w)%a,sum(labels[x][1] for x in w)%b)==key]
    return R,key
R,key=axes(4,4);verify_projection(R,4,6);print('axes verified',4,4,len(R),key,verify_faces(R,4,6))

# Compare the finite upper construction against the actual table cells.
for q,t,Ntab in ((2,2,5),(3,3,33),(3,4,111),(3,5,351),(3,6,1134),(4,4,340),(4,5,1408),(4,6,5632),(5,5,4250),(5,6,25000),(7,7,None)):
    M,A=cyclic[q];N,r=smallest_residue(t+2,M,A)
    assert N<=q**(t+2)//M
    print('table',q,t,Ntab,'basis',N,'residue',r,'d/q^t',str(F(N-q**t,q**t)))

# S3 comparison and controls
for q in (2,3):
    for t in range(q,13):
        old=q**t//3 if q==2 else F(2*q**t,9)
        z,_=best(q,t)
        assert all(F(b2(q,u),q**u)*q**t<=old for u in range(q,t+1))
        assert all(F(cross_bound(q,u),q**u)*q**t<=old for u in range(q,t+1))
        print('control',q,t,'B2',b2(q,t),'cross',cross_bound(q,t),'literature',old)
for q in (4,5,7,9,25,101):
    for t in (q,2*q-2,3*q,min(q*q,1000)):
        x=cross_bound(q,t)
        print('cross',q,t,'q*ratio',float(F(q*x,q**t)))
# Local consistency counterprofile: random singleton or permutation matrix,
# conditional on outside, exchangeable Bernoulli indicators with p,p2.
for q in (3,4,5,7,9,25,101,1001):
    delta=F(2,q); V=q*q-1-delta
    theta=delta/(q-1)
    p=(q-1)*(1+delta)/V; p2=q*delta/V
    assert 0<theta<=1 and 0<p*p<=p2<=p<1
    z=p2/p; lam=p*p/p2
    assert 0<=z<=1 and 0<=lam<=1
    assert lam*z==p and lam*z*z==p2
    print('profile',q,'theta',theta,'p',p,'p2',p2,'Bernoulli',z,'mix',lam)

```

### Originalausgabe

```text
B2 3 all [(3, 5), (4, 12), (5, 32), (6, 90), (7, 246), (8, 693), (9, 1944)] best [(3, 5)] 5/27 q*ratio 0.5555555555555556
B2 4 all [(4, 22), (5, 104), (6, 428), (7, 1700), (8, 6600), (9, 25372), (10, 97008), (11, 370088), (12, 1411172)] best [(6, 428)] 107/1024 q*ratio 0.41796875
B2 5 all [(5, 170), (6, 1175), (7, 6560), (8, 33975), (9, 169840), (10, 834080), (11, 4056940), (12, 19629400), (13, 94709730), (14, 456337620), (15, 2197665204)] best [(8, 33975)] 1359/15625 q*ratio 0.43488
B2 7 all [(7, 25095), (8, 272363), (9, 2284170), (10, 17427788), (11, 127023141), (12, 902692644), (13, 6318848508), (14, 43815218706), (15, 301965043044), (16, 2072739952374), (17, 14190031352280), (18, 96977484739086), (19, 662035610170606), (20, 4516543375336538), (21, 30802161622239938)] best [(12, 902692644), (13, 6318848508)] 128956092/1977326743 q*ratio 0.456521739361313
linear 2 t0 2 q*rounded 0.5 q*unrounded 0.2857142857142857
linear 3 t0 4 q*rounded 0.4074074074074074 q*unrounded 0.375
linear 4 t0 6 q*rounded 0.4140625 q*unrounded 0.41379310344827586
linear 5 t0 8 q*rounded 0.4347904 q*unrounded 0.43478260869565216
linear 7 t0 12 q*rounded 0.456521739361313 q*unrounded 0.45652173913043476
linear 9 t0 16 q*rounded 0.46753246753247013 q*unrounded 0.4675324675324675
linear 25 t0 48 q*rounded 0.4893964110929853 q*unrounded 0.4893964110929853
linear 101 t0 200 q*rounded 0.49748793222342624 q*unrounded 0.49748793222342624
cyclic 2 3 (0, 1) gamma upper 1/3 time 0.0
cyclic 3 5 (0, 1, 2) gamma upper 4/5 time 0.0
cyclic 4 9 (0, 1, 3, 4) gamma upper 7/9 time 0.0
cyclic 5 13 (0, 1, 2, 6, 9) gamma upper 12/13 time 0.002
cyclic 7 21 (0, 1, 2, 3, 4, 10, 15) gamma upper 4/3 time 2.316
verified 2 2 5 0 (24, 20, 12)
verified 3 3 45 2 (270, 450, 440)
verified 4 4 441 7 (3840, 7938, 7800)
verified 5 5 5922 4 (65625, 165816, 174174)
axes verified 4 4 672 (1, 0) (3840, 12096, 18480)
table 2 2 5 basis 5 residue 0 d/q^t 1/4
table 3 3 33 basis 45 residue 2 d/q^t 2/3
table 3 4 111 basis 140 residue 3 d/q^t 59/81
table 3 5 351 basis 428 residue 0 d/q^t 185/243
table 3 6 1134 basis 1297 residue 0 d/q^t 568/729
table 4 4 340 basis 441 residue 7 d/q^t 185/256
table 4 5 1408 basis 1785 residue 2 d/q^t 761/1024
table 4 6 5632 basis 7226 residue 2 d/q^t 1565/2048
table 5 5 4250 basis 5922 residue 4 d/q^t 2797/3125
table 5 6 25000 basis 29842 residue 5 d/q^t 14217/15625
table 7 7 None basis 1913256 residue 2 d/q^t 1089713/823543
control 2 2 B2 1 cross 1 literature 1
control 2 3 B2 2 cross 1 literature 2
control 2 4 B2 3 cross 2 literature 5
control 2 5 B2 4 cross 4 literature 10
control 2 6 B2 8 cross 7 literature 21
control 2 7 B2 14 cross 14 literature 42
control 2 8 B2 24 cross 27 literature 85
control 2 9 B2 42 cross 57 literature 170
control 2 10 B2 78 cross 114 literature 341
control 2 11 B2 146 cross 228 literature 682
control 2 12 B2 270 cross 468 literature 1365
control 3 3 B2 5 cross 2 literature 6
control 3 4 B2 12 cross 7 literature 18
control 3 5 B2 32 cross 22 literature 54
control 3 6 B2 90 cross 65 literature 162
control 3 7 B2 246 cross 214 literature 486
control 3 8 B2 693 cross 691 literature 1458
control 3 9 B2 1944 cross 2140 literature 4374
control 3 10 B2 5463 cross 6472 literature 13122
control 3 11 B2 15406 cross 19905 literature 39366
control 3 12 B2 43563 cross 61916 literature 118098
cross 4 4 q*ratio 0.1875
cross 4 6 q*ratio 0.302734375
cross 4 12 q*ratio 0.4010283946990967
cross 4 16 q*ratio 0.4363636365160346
cross 5 5 q*ratio 0.1808
cross 5 8 q*ratio 0.341888
cross 5 15 q*ratio 0.45007032352768
cross 5 25 q*ratio 0.5180787911494873
cross 7 7 q*ratio 0.16153983459272922
cross 7 12 q*ratio 0.38769230817003114
cross 7 21 q*ratio 0.5093715545755237
cross 7 49 q*ratio 0.6293159609120521
cross 9 9 q*ratio 0.14257427412415455
cross 9 16 q*ratio 0.4131994261119128
cross 9 27 q*ratio 0.5435427338905365
cross 9 81 q*ratio 0.7003039513677811
cross 25 25 q*ratio 0.06817407112828087
cross 25 48 q*ratio 0.4694529569016105
cross 25 75 q*ratio 0.6220924680427279
cross 25 625 q*ratio 0.883718690199172
cross 101 101 q*ratio 0.019033081757450696
cross 101 200 q*ratio 0.4925382887561799
cross 101 303 q*ratio 0.6556527090624384
cross 101 1000 q*ratio 0.8827929979632683
profile 3 theta 1/3 p 5/11 p2 3/11 Bernoulli 3/5 mix 25/33
profile 4 theta 1/6 p 9/29 p2 4/29 Bernoulli 4/9 mix 81/116
profile 5 theta 1/10 p 14/59 p2 5/59 Bernoulli 5/14 mix 196/295
profile 7 theta 1/21 p 27/167 p2 7/167 Bernoulli 7/27 mix 729/1169
profile 9 theta 1/36 p 44/359 p2 9/359 Bernoulli 9/44 mix 1936/3231
profile 25 theta 1/300 p 324/7799 p2 25/7799 Bernoulli 25/324 mix 104976/194975
profile 101 theta 1/5050 p 5150/515099 p2 101/515099 Bernoulli 101/5150 mix 26522500/52024999
profile 1001 theta 1/500500 p 501500/501500999 p2 1001/501500999 Bernoulli 1001/501500 mix 251502250000/502002499999

```

## Anhang B – separate Ausrollung und unabhängiger C++-Prüfer

Python-Generator (Labels und Residuen aus Anhang A; erzeugt konkrete Zeilen und übergibt sie dem getrennten Prüfer über stdin):

```python
from itertools import product
for q,t,M,A,r in [(2,2,3,(0,1),0),(3,3,5,(0,1,2),2),(4,4,9,(0,1,3,4),7),(5,5,13,(0,1,2,6,9),4)]:
    n=t+2
    rows=[w for w in product(range(q),repeat=n) if sum(A[x] for x in w)%M==r]
    print(q,n,len(rows))
    for w in rows: print(*w)
q,t,a,b=4,4,2,3
labels=[(0,0),(1,0),(0,1),(0,2)]
rows=[w for w in product(range(q),repeat=t+2) if (sum(labels[x][0] for x in w)%a,sum(labels[x][1] for x in w)%b)==(1,0)]
print(q,t+2,len(rows))
for w in rows: print(*w)

```

C++-Prüfer (Basis-q-Kodierung der Projektionen, keine Verwendung der Summeneigenschaft der Konstruktion):

```cpp
#include <iostream>
#include <vector>
#include <set>
using namespace std;
int main(){
 int q,n,N;
 while(cin>>q>>n>>N){
  vector<vector<int>> A(N,vector<int>(n));
  for(auto &r:A)for(int &x:r){if(!(cin>>x)||x<0||x>=q)return 1;}
  if(set<vector<int>>(A.begin(),A.end()).size()!=size_t(N))return 2;
  size_t B=1;for(int i=0;i<n-2;++i)B*=q;
  for(int i=0;i<n;++i)for(int j=i+1;j<n;++j){
   vector<bool> seen(B,false);
   for(auto &r:A){size_t u=0;for(int l=0;l<n;++l)if(l!=i&&l!=j)u=u*q+r[l];seen[u]=true;}
   for(bool x:seen)if(!x)return 3;
  }
  cout<<"C++ OK q="<<q<<" t="<<n-2<<" N="<<N<<"\n";
 }
}

```

Ausführung: `g++ -std=c++17 -O2 verify.cpp -o verify && python roll.py | ./verify`

```text
C++ OK q=2 t=2 N=5
C++ OK q=3 t=3 N=45
C++ OK q=4 t=4 N=441
C++ OK q=5 t=5 N=5922
C++ OK q=4 t=4 N=672

```
