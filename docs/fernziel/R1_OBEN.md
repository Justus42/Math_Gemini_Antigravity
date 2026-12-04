# R1-OBEN – Konstruktionen und Grenzen eines vollständigen OA-Kerns

**Datum:** 04.12.2026 · **Entwickler:** ChatGPT · **Status C**, Abnahme ausschließlich Claude. Repo nur gelesen. Kein Neuheitsanspruch, keine Einreichung, keine Änderung der Anzeigetafel. Zielzeile: R1 „Obergrenze“ in `docs/fernziel/FERNZIEL.md`.

## 0. Fehler zuerst, Ergebnis, Abbruch

**§2.1 des Auftrags:** Das geometrische Überdeckungsargument trägt. In der dort genannten Dichte fehlt jedoch ein Faktor `s`: Statt `s^(m−1−k)/(s−1)` ist bei festen `m` und wachsendem `s` die führende Ordnung `s^(m−1−k)`, genauer das Produkt in (U1). Die abschließende Einschätzung `N ∼ exp(1)·q³` für `m=4`, `k=q+2`, `q=s+1` stimmt für die zufälligen Abbildungen. Aus diesem Erwartungswert folgt **kein** Unmöglichkeitssatz für optimal gewählte Abbildungen. Auch die Angabe „für gerade q gibt es ein OA über Hyperovale“ in §1 ist hier auf gerade Primzahlpotenzen (Potenzen von 2) zu beschränken; nicht jede gerade ganze Zahl ist eine Körperordnung.

**Hauptergebnis des Durchgangs (negative Konstruktionsrichtung, Herleitung C):** Für ungerade Primzahlpotenzen `q` betrachten wir beliebige Ergänzungen eines *vollständig erhaltenen* Reed–Solomon-OA mit `q+1` Spalten und `q³` Zeilen. Die neue Spalte darf eine beliebige, insbesondere nichtlineare, Funktion der drei Koeffizienten sein. Alle Korrekturzeilen dürfen beliebige Wörter sein (nicht auf den RS-Code beschränkt). Dann gilt zwingend

$$oxed{d=N-q^3\ge \left\lceil\frac{q(q-1)^2}{q+1}\right\rceil.}\tag{U5}$$

Das schließt `o(q²)` in genau der in §2.2 vorgeschlagenen vollständigen RS-Kern-Klasse aus. Der Beweis beruht auf dem Spektrum des Graphen der Koeffizientenwörter, die in genau zwei alten Spalten übereinstimmen, und den fehlenden Tripeln. Für eine Zusatzspalte, die durch einen 2-dimensionalen linearen Quotienten der Koeffizienten faktorisiert, folgt sogar

$$\boxed{d\ge q\left\lceil\frac q2\left(\sqrt{1+\frac{4q(q-1)}{q+1}}-1\right)\right\rceil=(1+o(1))q^{5/2}.}\tag{U6}$$

Auch (U6) ist ein **Klassensatz**, keine allgemeine CAN-Untergrenze. Er betrifft z. B. eine einwertige Zusatzspalte, die nur von der Evaluation des Polynoms an einem festen quadratischen Erweiterungselement abhängt. Bei einer mehrwertigen Erweiterung gilt er, wenn man je Evaluationswert eine feste Grundfarbe wählen und so den ganzen RS-Kern im Array wiederfinden kann. Das Vorhandensein eines Kerns ist jeweils eine ausdrückliche Voraussetzung.

**Obere Seite:** Die bekannte Symbolfusion eines Hyperoval-OA liefert entlang `q=2^h−1` (h≥2) die allgemeine Familie `N≤(q+1)³−1`, somit `Δ≤3q²+3q`. Innerhalb reiner Fusion plus Zeilenstreichung ist diese führende Konstante 3 nicht unterschreitbar (U2b). Dies ist kein neuer asymptotischer Obergrenzen-Durchbruch. Die Familie ist an `q=7,15` schlechter als die Tabelle; bei `q=31` gibt es im festgelegten Tabellenstand keinen Vergleichseintrag. Die direkte Rangübertragung, eine einfache lineare RS-Ergänzung und die nachgebauten bekannten Coset-/LIN-2D-Familien liefern ebenfalls keine Zelle unter der Tabelle. Für unendlich viele ungerade `q` ist `O(q²)` schon durch die Standardfusion bekannt; `o(q²)` und eine verbesserte asymptotische obere Konstante wurden **nicht** erreicht.

**Abbruch:** S0–S1 einmal (Lesung, Rechnung, Rang/Fusion/Kern-Ansatz); S2–S3 einmal (Ausrollen, Gegenprobe, präzises Hindernis für Kern und Quotient). Kein weiterer Konstruktionsdurchgang. Die Analyse von (U5)/(U6) ersetzt den nicht gefundenen subquadratischen Bau. Kein SAT-/LP-Großlauf. Der mathematisch relevante Befund ist eine Abgrenzung des Konstruktionsraums, nicht ein neuer Rekord. Status bleibt C; die nachgerechneten endlichen Kontrollwerte sind getrennt von den Satzkandidaten.

### Quellenstand / vorgeschriebene Lesung

- CA-Repo [PR #149](https://github.com/Justus42/covering-arrays-theory/pull/149) gemergt; `main @ a368aae0889d591bc99d9d2199f66b86bf18b371`. In diesem Commit gelesen: `docs/fernziel/AUFTRAG_R1_OBEN.md` vollständig; `FERNZIEL.md` R1 alle Zeilen; `R3_OBEN.md` O4a/O4b; `R1_GEGENLESE_K_CLAUDE.md` §2; `R1_C_STREUUNG.md` §3; `R1_D_Q5_EXAKT.md` §0. Links jeweils [docs/fernziel/ am fixierten Commit](https://github.com/Justus42/covering-arrays-theory/tree/a368aae0889d591bc99d9d2199f66b86bf18b371/docs/fernziel).
- Zusätzlich gelesen: `docs/PHASE7_T2_REDUCTION.md` §§2–3, 5, 8–10 (Aussage A, Phase-6A, Werte); `docs/extern/LIN2D_BEWEIS_codex.md` vollständig; `docs/THEOREMS.md` §0–1 einschl. U/C.1/C.2 und 1.4; `docs/BAI2026D_TAB3_ABGLEICH.md` Kopf und Ergebnis; `docs/LITERATURE.md` Zeilen CKRS2010/Bai2026c,d,Singer; `docs/LITERATURE_CHECK_CAN_QPLUS2.md` relevante Einleitung/§1–3. Fixierter [docs-Stand](https://github.com/Justus42/covering-arrays-theory/tree/a368aae0889d591bc99d9d2199f66b86bf18b371/docs).
- ca-tools `main @ e08563eb8946c613ab6bdf99d4b573356550823f`: [table/ca_frame.csv](https://github.com/chrispbsmolen/ca-tools/blob/e08563eb8946c613ab6bdf99d4b573356550823f/table/ca_frame.csv). Abruf der ganzen CSV; Auswertung in §1. Keine Änderungen an einem Repo. Die Spaltenzahl einer stärkeren Tabellenzeile darf auf die Zielspaltenzahl reduziert werden; nur gleiche Stärke und **gleiche** Alphabetgröße verglichen. Kein Vergleich mit bloß vermuteten oder offenen PR-Werten.
- Externe Quellen: Lesestände in §1. Keine Behauptung vollständiger Literaturabdeckung. Insbesondere keine Abnahme von Neuheit für (U5)/(U6), selbst wenn die Herleitung trägt.

## 1. S0 – obere Familien und Tabellenstand (Literatur/Recherche/Rechnung)

### 1.1. Familien

In allen folgenden Formeln ist `t=3`, `k=q+2`, `Δ=N−q³`. `q` ist die Zielalphabetgröße, nicht automatisch eine Primzahlpotenz. Aussagen mit Körpern sind entsprechend eingeschränkt.

| Familie, Quelle | Voraussetzungen | obere Schranke für Δ | Lesestand / Einschränkung |
|---|---|---:|---|
| Hyperoval-OA | q gerade Primzahlpotenz | 0 | Eigenständige Konstruktion unten; nicht alle geraden ganzen q |
| CKRS (2010), Lemma 3.3, Preprint S. 7 | Primzahlpotenz q≥3 | q³−q²−q | Originalseitenbild und Satz gelesen; DOI [10.1016/j.dam.2010.03.008](https://doi.org/10.1016/j.dam.2010.03.008), [Preprint](https://old.sztaki.hu/~keri/arrays/Colbourn_Keri_Rivas-Soriano_Schlage-Puchta.pdf). Keine unabhängige vollständige Neuheitsprüfung. |
| Bai2026c, Geradenfärbung mit c Farben | Primzahlpotenz q, zulässige polychromatische Färbung | (q−c)q² | [Abstract](https://www.alphaxiv.org/abs/2610.covering-arrays-affine-plane-colourings), DOI [10.5281/zenodo.23787051](https://doi.org/10.5281/zenodo.23787051); dort c≤⌊q/2⌋; nicht für alle q maximale Färbung behauptet. Volltext in Teilen laut Repo gelesen, nicht in diesem Durchgang vollständig gelesen. |
| Bai2026c, überlappende Geradenpaare | q ungerade Primzahlpotenz | (q³−q)/2 | Formel im Abstract für allgemeines t; t=3,v=q eingesetzt. |
| IRSI, *Strength-3 covering arrays one column past the arc bound*, 15.10.2026 | q ungerade Primzahlpotenz | (q³−q)/2 | [Theorem 1/Corollary 2 der Webseite](https://irsi.ai/notes/ca-strength3-note/) gelesen; unbegutachtet, eigener Vollbeweis nicht geprüft; eng verwandte Quotientenfärbung, nicht mit Bais Arbeit gleichgesetzt. |
| Bai2026d, zwei Blöcke | je nach Kurve | **keine t=3-Schranke hier übernommen** | `docs/BAI2026D_TAB3_ABGLEICH.md`: Tab. 3 enthält t=4,5,6, keine t=3-Zeile. Die englische alphaXiv-Fassung ließ sich in diesem Durchgang nicht öffnen. DOI laut Register [10.5281/zenodo.24055371](https://doi.org/10.5281/zenodo.24055371). Die dortigen elliptischen/genus-2-Größen sind 2q^t−q^(t−1) bzw. 2q^t−q^(t−2) **für die geprüften Parameter**, kein Übertrag auf t=3 ohne Hypothesenprüfung. |
| Coset-Lift, Phase-6A | Primzahlpotenz q | q·C(q,2)=(q³−q²)/2 | `PHASE7_T2_REDUCTION.md` §§2–3; direkt in §2.3 nachgebaut und dual verifiziert. |
| Coset-Lift, Primzahlbauart 1.4 | ungerade Primzahlpotenzen in den dortigen Bereichen | (5/12)q³+O(q²) explizit; (2/5)q³+O(q^{5/2}) existentiell | `THEOREMS.md` §1, Aussage 1.4(a) und Obergrenze; notwendige Modelluntergrenzen sind **keine** CAN-Untergrenzen. |
| LIN-2D | q=s², s Primzahlpotenz | q^{5/2}−q^{3/2} | Repo-Originalbeweis gelesen, q=9,25 in diesem Durchgang nachgebaut. |
| Standardfusion, Hyperoval der Ordnung q+1 | q=2^h−1, h≥2 | 3q²+3q | U2a unten; ein deduplizierter Zeuge garantiert; führende Konstante 3, bereits bekannte Bauart. |
| Zweiblock-/LFSR-Familien | Primzahlpotenz q, geeignete Länge | O(q³) | [*New Families of Strength-3 Covering Arrays Using Linear Feedback Shift Register Sequences*](https://doi.org/10.1002/jcd.21963), Suchvorschau zu Thm. 4.6 mit 2q³−1 Zeilen gelesen. Kein eigenständiger Volltextcheck; nur Kontext, nicht als neue stärkere Schranke benutzt. |

Die CKRS-Schranke folgt durch Einsetzen `CAN(3,q+1,q)=q³`, `CAN(1,q,q)=q` in Lemma 3.3. In der Bai/IRSI-Formel entstehen bei `t=3` aus `(q−1)/2` Zusatzfarbenblöcken und `(q−1)/2` linearen Überlappungen die Terme `((q−1)/2)q² + ((q−1)/2)q=(q³−q)/2`. Der einfache Phase-6A-Lift liegt darunter; beide bleiben kubisch. Die Untergrenze von U für den konkreten Zwei-Nullspalten-Lift (siehe `THEOREMS.md`, U/U') erzwingt bereits im Modell Δ=Ω(q^{5/2}); dies schließt subquadratische Verbesserung in **diesem** Lift aus. Es ist nicht dasselbe Modell wie ein vollständiger q+1-spaltiger RS-Kern.

### 1.2. Tabellenwerte, alle ungeraden q≤49

Pro q wurde die kleinste Zeilenzahl in `ca_frame.csv` mit `t=3, v=q, k≥q+2` gewählt. `k_Quelle` ist die Spaltenzahl der tatsächlich ausgewählten Zeile. Damit ist die Zeilenzahl eine gültige obere Schranke für die Zielzelle, auch wenn sie nicht direkt eingetragen ist. Bei Gleichstand ist die zuerst vorkommende Zeile benutzt. Der Quotient ist gerundet, N und Δ sind ganze Zahlen. Dies sind **Tabellenobergrenzen**, keine Aussagen über asymptotische Ordnung der wahren CAN-Zahlen.

| q | k_Quelle | N | Δ | Δ/q² |
|---:|---:|---:|---:|---:|
| 3 | 6 | 33 | 6 | 0.666667 |
| 5 | 8 | 165 | 40 | 1.600000 |
| 7 | 9 | 470 | 127 | 2.591837 |
| 9 | 11 | 945 | 216 | 2.666667 |
| 11 | 13 | 1870 | 539 | 4.454545 |
| 13 | 15 | 3094 | 897 | 5.307692 |
| 15 | 18 | 4087 | 712 | 3.164444 |
| 17 | 19 | 6778 | 1865 | 6.453287 |
| 19 | 21 | 9747 | 2888 | 8.000000 |
| 21 | 23 | 12117 | 2856 | 6.476190 |
| 23 | 25 | 15612 | 3445 | 6.512287 |
| 25 | 27 | 18625 | 3000 | 4.800000 |
| 27 | – | – | – | kein Eintrag |
| 29 | – | – | – | kein Eintrag |
| 31 | – | – | – | kein Eintrag |
| 33 | – | – | – | kein Eintrag |
| 35 | – | – | – | kein Eintrag |
| 37 | – | – | – | kein Eintrag |
| 39 | – | – | – | kein Eintrag |
| 41 | – | – | – | kein Eintrag |
| 43 | – | – | – | kein Eintrag |
| 45 | – | – | – | kein Eintrag |
| 47 | – | – | – | kein Eintrag |
| 49 | – | – | – | kein Eintrag |

Die pauschale Beschreibung „5q² bis 7q²“ trifft nicht auf alle betrachteten Zellen zu: q=7 und 9 liegen bei etwa 2,59 bzw. 2,67; q=19 bei 8. Eine bloße Fortsetzung der beobachteten Quotienten ist kein asymptotischer Satz. Für q=27,…,49 keine passende Zeile im fixierten Frame; „kein Eintrag“ bedeutet weder einen Rekord noch Nichtexistenz.

### 1.3. (U1) Rangübertragung aus O4 – korrekte Wahrscheinlichkeit (Herleitung C)

Sei K=F_s, q=s+1, 2≤m≤k. Die Symbole bezeichnen die q eindimensionalen Unterräume von K²; wähle nichtnull Repräsentanten u_a. Für jedes i wähle eine beliebige lineare Abbildung T_i:K²→K^m. Aufnahme eines Worts a genau dann, wenn die k Vektoren T_i(u_{a_i}) **nicht den ganzen K^m aufspannen**.

Fixiere m−1 Spalten und deren Symbole. Ihre Bilder liegen in einem Unterraum der Dimension höchstens m−1; wähle eine Hyperebene H, die ihn enthält. Schreibe H=ker(ℓ) für ein nichtnull lineares Funktional ℓ. Für jede freie Spalte hat ℓ∘T_i auf K² einen nichttrivialen Kern (auch bei der Nullabbildung). Wähle das entsprechende Symbol; sein Bild liegt in H. Damit bleibt der Gesamtrang kleiner m, und die vorgegebene (m−1)-Projektion ist überdeckt. Das gilt für alle T_i, auch nichtinjizierende.

Für die Größenabschätzung seien die Matrizen der T_i unabhängig und uniform. Bei festem Wort sind die k Bildvektoren unabhängig und uniform in K^m, weil die Auswertung an einem nichtnull u_a eine surjektive lineare Abbildung ist. Die so entstehende m×k-Zufallsmatrix hat genau dann Rang m, wenn ihre m Zeilen in K^k unabhängig sind. Daher

$$p_{m,k}(s)=1-\prod_{j=0}^{m-1}(1-s^{j-k}),\qquad
\mathbb E N=q^k p_{m,k}(s).\tag{U1}$$

Mit `m=4, k=q+2=s+3` ist `p=s^{3−k}(1+O(1/s))`: setze u=s^{3−k}, dann ist die Summe der vier Terme `u(1+1/s+1/s²+1/s³)`, und die Produkte mindestens zweier Terme sind O(u²). Also

$$\frac{\mathbb E N}{q^3}=(q/s)^{k-3}(1+O(1/s))=(1+1/s)^s(1+O(1/s))\longrightarrow \mathrm e.$$

Der Faktor `(s−1)` im Auftrag gehört nicht zusätzlich in den Nenner. Die Erwartungsabschätzung liefert nur eine garantierte obere Schranke `floor(q^k p)`, nicht die beste Matrixwahl. Sie liefert keinen Zugang zu `q³+o(q²)`. Für R1 ungerade q verlangt q=s+1 in diesem Ansatz s=2^h. Die Rollouts in §3 prüfen die tatsächliche Rangregel an q=3,5,9.

## 2. S1 – Konstruktionen und erste Konstruktionsgrenze

### 2.1. (U2a) Hyperoval-Fusion (Herleitung C; Standardbauart)

Sei Q=2^h, h≥2, q=Q−1. Über F_Q nimm alle Q³ Polynome

$$P(x)=c+bx+ax^2$$

und Spalten P(x) für alle x∈F_Q, gefolgt von a und b. Jede Dreierprojektion ist bijektiv: drei endliche Auswertungen bestimmen das Polynom per Vandermonde; zwei Auswertungen plus a bestimmen b,c; zwei Auswertungen plus b bestimmen a,c, denn x↦x² ist in Charakteristik 2 bijektiv und x²≠y² für x≠y; eine Auswertung plus a,b bestimmt c. Das liefert explizit das Hyperoval-OA auf Q+2 Spalten. Streiche die b-Spalte. Verbleibend sind Q+1=q+2 Spalten, Stärke 3 unverändert.

Wende in jeder Spalte die gleiche surjektive Symbolabbildung π:F_Q→{0,…,q−1} an, in den festgelegten Körperlabels `π(0)=π(1)=0`, `π(x)=x−1` sonst. Für jedes Zieltripel wähle drei Urbilder; sie kommen im OA vor. Überdeckung bleibt also erhalten. Die zwei verschiedenen Polynome 0 und 1 werden nach Fusion zu identischen Nullwörtern (auch in der a-Spalte). Eine Kopie kann gestrichen werden; alle weiteren Duplikate ebenfalls. Daraus

$$N\le Q^3-1=(q+1)^3-1,\qquad \Delta\le3q^2+3q.\tag{U2a}$$

Das ist eine unendliche Familie **ohne** Voraussetzung, dass q selbst Körperordnung ist. Sie erklärt die quadratische obere Ordnung entlang q=3,7,15,31,63,…, nicht für alle ungeraden q. Die existierende Tabellenfusion (teilweise mit zusätzlicher Postoptimierung) ist als Vorarbeit anzuerkennen. Die Verbesserung des trivialen Fusionszählers um eine Zeile ist kein Neuheitsanspruch und kein Forschungsziel.

### 2.2. (U2b) Reine Fusion kann den Koeffizienten 3 nicht verbessern (Herleitung C)

Sogar bei unabhängig gewählten Symbolabbildungen π_i:Q→q in den k=q+2 Spalten gilt für ein *beliebiges* OA(Q³;3,k,Q) und jedes anschließend erhaltene CA, das ausschließlich durch Streichen von Quellzeilen entsteht:

$$N\ge (q+1)^3-2\quad\text{für }k>12.\tag{U2b}$$

Beweis: Jede surjektive Abbildung Q=q+1→q hat genau eine zweielementige Faser, alle übrigen Fasern sind Singletons. Nenne in Spalte i die beiden Urbildsymbole der Doppelfaser „gemischt“. Ist eine Quellzeile in mindestens drei Spalten nicht gemischt, hat das entsprechende Zieltripel genau ein Quelltripel als Urbild. Weil das OA Index 1 hat, ist diese Zeile der einzige Zeuge für das Zieltripel und darf nicht gestrichen werden. Jede gestrichene Quellzeile muss also in mindestens k−2 Spalten gemischt sein.

Gäbe es drei verschiedene solche Quellzeilen, wären sie in mindestens k−6 Spalten gleichzeitig gemischt (Vereinigungsabschätzung). In jeder dieser Spalten stimmen zwei der drei Zeilen überein, da nur zwei Urbildsymbole zur Verfügung stehen. Zwei verschiedene OA-Zeilen stimmen in höchstens zwei Spalten überein. Für die drei Zeilenpaare sind somit insgesamt höchstens 6 paarweise Übereinstimmungen möglich. Also k−6≤6, im Widerspruch zu k>12. Es gibt höchstens zwei streichbare Quellzeilen, einschließlich aller durch Fusion entstehenden Duplikate. Die Argumentation benötigt keine Linearität und gilt auch, wenn vor Fusion Spalten gestrichen wurden, solange das verbleibende OA Stärke 3 und Index 1 hat.

Für kleinere k≥5 gibt es außerdem das einfache Budget

$$r\binom{k-2}{3}\le8\binom k3\tag{U2c}$$

für die Zahl r der gestrichenen Quellzeilen: Je Spaltentripel gibt es genau 8 Quellzeilen mit drei gemischten Symbolen, und jede streichbare Zeile trägt zu mindestens C(k−2,3) solchen Tripeln bei. (U2b) ist für k>12 schärfer. Bei q=3 war der in §3 gezählte Fusionszeuge wesentlich kürzer als Q³−1; das widerspricht (U2b) nicht.

Folgerung: Für q=2^h−1, h≥4, liefert reine Fusion aus Q=q+1 und Streichung **genau die führende Ordnung** Δ=(3+o(1))q² innerhalb dieser Klasse. Tabellenwerte mit mehr gestrichener Masse, etwa q=15,N=4087 bei mindestens 17 Spalten (Q³−2=4094), können nicht durch reine Fusion eines Q=16-OA mit anschließender Streichung allein erreicht werden. Das passt zum Tabellenhinweis auf Postoptimierung. Andere Quellalphabete, Änderung von Zeileneinträgen nach der Fusion, andere Kerne oder nicht-feste Symbolabbildungen sind nicht ausgeschlossen.

### 2.3. (U3) Kontrollkonstruktionen: einfacher Coset-Lift und LIN-2D (Herleitung aus bekannten Resultaten)

Diese Bauten sind keine neuen Ergebnisse; sie dienen als Referenz für alle vier verlangten ungeraden Körperordnungen. Für einen Vertreter (c,d,a,b)∈F_q⁴ liefere q Zeilen

$$((z+cx+dx^2)_{x\in F_q},a,b),\quad z\in F_q.$$

Hinreichend für Stärke 3:
(i) jeder (c,d) tritt auf;
(ii) für jede affine Gerade c+αd=u treten alle Symbole jeweils in a und b auf;
(iii) alle Paare (a,b) treten auf.

Beweis: drei Auswertungsspalten durch Interpolation; zwei endliche Auswertungen an x,y lassen c+(x+y)d fest und z zu jedem d eindeutig bestimmbar; eine Auswertung plus a,b lässt z frei bestimmbar. Die Fälle sind vollständig. Dies ist genau Aussage A des Repo-Lifts für t=3.

Phase-6A: Identifiziere die Symbole mit einer beliebig festen totalen Ordnung der Körperlabels. Setze

$$R=\{(c,d,d,\min(c,d)):c,d\in F_q\}\cup\{(c,d,c,d):c<d\}.$$

Für jedes (c,d) gibt es einen Vertreter; in a ist für jede Gerade und jeden d die erste Zeile ein Zeuge, in b ist es die erste bei c≥d und die zweite bei c<d. Jedes Symbolpaar (a,b) erscheint auf (c,d)=(a,b) in geeigneter Orientierung oder auf (b,a), gleiches Paar auf der Diagonalen. Somit alle Bedingungen erfüllt. `|R|=q²+C(q,2)`, `N=q|R|` (verschiedene Zeilen, da das Polynom aus ≥3 Auswertungen eindeutig zurückgewonnen wird). Für q≥3 gilt `Δ=q C(q,2)`.

LIN-2D: Sei q=s², K=F_s⊂F=F_q und w∈F\K. Aus dem gelesenen Repo-Beweis:

$$U=\{(x_0+x_1w,y,y+x_0w,y+x_1w):x_0,x_1,y\in K\},\quad R=F^\times U\cup\{0\}.$$

Die benötigten 2-dimensionalen F-Projektionen (c,d), (c+αd,a), (c+αd,b), (a,b) sind auf U injektiv: jede Nullbedingung setzt nach linearer Unabhängigkeit von 1,w zunächst y und einen der x-Koeffizienten auf 0, anschließend den verbleibenden; für (c,d) ist dies unmittelbar. Das Bild ist K-dreidimensional im K-vierdimensionalen F². Jede F-Gerade durch 0 ist K-zweidimensional und trifft das Bild nichttrivial. F-Skalierung und 0 liefern dann die ganze Zielprojektion. Die drei K-Basisvektoren von U sind auch F-unabhängig (zweite, dritte und vierte Koordinate), also erzeugen die (s³−1)/(s−1)=s²+s+1 K-Richtungen verschiedene F-Richtungen. Damit `|R|=1+(q−1)(q+s+1)=q²+qs−s`, `N=q³+q^{5/2}−q^{3/2}`. Rollout für q=9,25 (w=s in der verwendeten Polynomnummerierung).

### 2.4. (U4) Lineare Zusatzspalte als Kontrollfall (Herleitung C)

Über ungeradem F_q nimm die vollständigen RS-Zeilen

$$C(c,b,a)=((c+bx+ax^2)_{x\in F_q},a)$$

und hänge b als neue Spalte an. Eine Paarprojektion alter Spalten plus b ist bijektiv, außer wenn die beiden endlichen Stellen x,y verschieden sind und x+y=0. Für ein Paar (endlich,∞) bestimmen Auswertung, a,b eindeutig c; für zwei endliche Stellen ist das 2×2-System in c,a genau dann invertierbar, wenn x²≠y². Im Ausnahmefall x≠0, y=−x bestimmt die alte Paarprojektion eindeutig b, während a und c gekoppelt frei bleiben. Dann fehlen genau q²(q−1) Tripel. Keine kleinere Zahl zusätzlicher Zeilen kann diese **eine** Dreierprojektion reparieren.

Füge für alle c,b∈F_q und r∈F_q\{0} die Wörter

$$((c+bx)_{x\in F_q},0,b+r)$$

hinzu. Für jedes defekte Paar x,−x lassen sich mit a=0 alle alten Paarwerte eindeutig durch c,b erzeugen (2x≠0). Die q−1 Verschiebungen der Zusatzspalte liefern alle fehlenden Werte. Die anderen Tripel waren bereits überdeckt. Somit genau

$$N=q^3+q^2(q-1)=2q^3-q^2.$$

Dies ist keine Verbesserung von CKRS, sondern ein transparentes Konstruktions-/Negativbeispiel, an dem die Durchschnittsschranke aus (U5) sogar scharf ist (s. §4.3), während die echte Reparatur kubisch bleibt. Ausgerollt an q=7,9,11,13.

## 3. S2 – Ausrollen und Prüfung (Rechnung)

### 3.1. Verfahren und Ergebnisse

Zwei getrennte Programme: `run.py` erzeugt die Arrays und prüft mit NumPy-Ganzzahlhistogrammen alle Dreierprojektionen. `check.cpp` liest unabhängig die tatsächlich serialisierten Dateien, prüft Symbolbereich, Zeilenlänge und Duplikatfreiheit und für jedes Spaltentripel die vollständige Menge der q³ Tripel mittels Markierungsarray mit anderer Indexreihenfolge. Beide zählen **alle** Tripel, keine Stichproben. Python-Generator benutzt Polynomkörperarithmetik mit angegebenen Moduli; Assoziativität, Distributivität und multiplikative Inversen für alle verwendeten kleinen Körper überprüft. Zweiter Verifier benötigt keinerlei Körperarithmetik oder Beweise. Repräsentation für SHA-256: lexikographisch sortierte verschiedene Zeilen, dezimale 0-basierte Labels, je ein ASCII-Leerzeichen zwischen Symbolen, LF nach jeder Zeile, keine Kopfzeile. SHA-256 der Textdatei, nicht der Zip-Datei.

Die Rangregel wird nicht durch Durchlaufen von q^k Wörtern erzeugt: Jede nicht aufspannende Wortwahl liegt in einer Hyperebene; wir laufen alle normierten nichtnull linearen Funktionale auf F_s⁴ durch und bilden je Spalte die erlaubten Symbole im Kern. Vereinigung (Menge) liefert genau die Rangregel. Seeds 149+s, einmal je s. Keine Optimierung der Matrizen. Die überdeckende Eigenschaft wurde direkt nachgezählt; keine Annahme aus dem Erwartungswert.

Der abschließende Python-Durchlauf brauchte 3,28 s (gemessene Wandzeit; inklusive sämtlicher Erzeugungen, Spektralkontrollen und erster Verifikation); der zweite C++-Durchlauf endete erfolgreich im 45-s-Toollimit. Der vorherige Durchlauf ohne Zusatzkontrollen war ebenfalls innerhalb desselben Toollimits; das sind Programm-/Kontrollschritte desselben Stufenpaares, keine neuen Forschungsschleifen. Keine 30-min-Grenze erreicht. Eine erste Ausführungsanfrage im Streaming-Modus war von der Umgebung abgewiesen, bevor Dateien erstellt wurden; anschließend normal ausgeführt. Code, vollständige Rohausgabe und SHA-256 unten.

| Bauart | (t,k,q) | N | Δ | Tabelle (gleiches v, k≥q+2) | SHA-256 |
|---|---|---:|---:|---:|---|
| phase6 | (3,5,3) | 36 | 9 | 33 | `afb0831a61ea67df0622403a6e55903a6957e6df2071c9f70409cc51a63aea53` |
| phase6 | (3,7,5) | 175 | 50 | 165 | `1ebab09ed59094ae4b7d5b2e37146aa7dd858dcbbb70162d6018ec12f66f9b50` |
| phase6 | (3,9,7) | 490 | 147 | 470 | `2d3baf6aeb3a3ea40ccb121933a8f445daff1292bdf5157ae053c5697e55b11e` |
| linearrepair | (3,9,7) | 637 | 294 | 470 | `c8e35be6ddf6bd236c3f6b78a29a1651f9ea9366f39d72968328cb1cb3584cb0` |
| phase6 | (3,11,9) | 1053 | 324 | 945 | `0dd899924a4fba5dad97253199defdb053f827e5e85d7409370d53a39fdf678e` |
| linearrepair | (3,11,9) | 1377 | 648 | 945 | `69e3bc289edbb1e878c287b3133c2493b0362d78ac363650bec085600725e5b6` |
| phase6 | (3,13,11) | 1936 | 605 | 1870 | `4928084dc56e81e3dfb2e48fd7857b5f432e698cd6b9b5bf17f1484542fda9d7` |
| linearrepair | (3,13,11) | 2541 | 1210 | 1870 | `bc1a0459623761e092bb4766be986c857796e8b7cd1f64d5a1c6b34b0aecd647` |
| phase6 | (3,15,13) | 3211 | 1014 | 3094 | `6133bed480ded2f1409da32b03ac0f7ab9ebf1d623d1f535b48647fd21a6c034` |
| linearrepair | (3,15,13) | 4225 | 2028 | 3094 | `76c740466228e83497b9255b311281b1a924cbec4786671e3b0f5df3541cc5d7` |
| lin2d | (3,11,9) | 945 | 216 | 945 | `9ca8be847e028358ee63fccdc6544ec143070d5779f8cf97e842d0e16253b891` |
| lin2d | (3,27,25) | 18625 | 3000 | 18625 | `177ace91822a12f29dbf0930d259fb6cc5264940beebae5c4de837f3dc81181a` |
| hyperoval | (3,6,4) | 64 | 0 | 64 | `6fd71475bc98f94b6eec25d7421ba9c9f767d1ce6f3206dca8c470925dc96d1b` |
| fusion | (3,5,3) | 55 | 28 | 33 | `a3cff84cf1eba2ffd0712cefbb4907c05b4c5238f0887c3d65f0fe6d39c5b2d8` |
| hyperoval | (3,10,8) | 512 | 0 | 512 | `5bdf20217df77304416133db1d5b937fe232617203bf232c9595d6f613aa0ea9` |
| fusion | (3,9,7) | 511 | 168 | 470 | `ed9a65f3debc10dca47eb7b4dc49b4e20a53ce2594d37f30fbf38dbc04031013` |
| fusion | (3,17,15) | 4095 | 720 | 4087 | `1b1e48cd6500680f8071cef00ee510cc9495c9ba7d53b1e277c86d0d91239a76` |
| fusion | (3,33,31) | 32767 | 2976 | kein Eintrag | `ec38ef81b33d29fdafffdd9c3022653e9b906a075555793843c5e0ddfe051ea1` |
| rank | (3,5,3) | 103 | 76 | 33 | `1060bcfa5c31afd8fa4ebf93c9b1078574f2b150afe089679af2a3f06eba0b65` |
| rank | (3,7,5) | 321 | 196 | 165 | `1e2f9dae5ff324e76755901248101d13dc46c75dcef79b0af2e98c3f3b7995dc` |
| rank | (3,11,9) | 1953 | 1224 | 945 | `2731b34cc080746d7f397411862356e2d8154bdc1389e3f5e5455f121c6ab577` |

**Ergebnis aller 21 positiven Rollouts:** null fehlende Tripel in beiden Programmen. Negativkontrolle: beim q=3-Phase-6A-Zeugen eine Zeile mit einem privaten Tripel entfernt; beide Verifikatoren finden exakt 5 fehlende Tripel (C++ Exit-Code 1, Python expliziter Negativtest). q=3: alle Größen ≥33; q=5: alle Größen ≥135. Gerade Körperordnungen q=4,8: Hyperoval exakt q³, jede Tripelmultiplizität genau 1. Für LIN-2D stimmen N=945,18625 mit den bekannten Tabellenwerten, nicht als neue Tabellenrekorde gewertet. Die q=31-Fusion (N=32767) hat keinen Vergleichseintrag, ist ein Kontrollzeugnis einer bekannten Familie, **keine** Meldung als unter der Tabelle liegende Zelle. Die Tabelle enthält keine Zelle unter dem aktuellen Vergleichswert. Keine Einreichung.

### 3.2. Spektral-/Kernkontrollen (Rechnung, nicht Beweis)

Im Anhang werden für q=3,5,7,9,11,13 sämtliche q³ Normalen und alle C(q+1,2) Sekantenrichtungen direkt durchlaufen. Alle Richtungen verschieden; kleinster Charaktereigenwert stets −q (vgl. §4.1). Für drei fest definierte Beschriftungen f werden die vollständigen q³ Kernzeilen erzeugt. Lineare Beschriftung b; Quotienten-Pencil (einfarbige Richtungen, zwei Richtungen zusammengelegt, **nicht** das überlappende Geradenpaarmodell von Bai); ein zufälliges Labeling, Seed 149+q. Je Beschriftung für **jedes** alte Spaltenpaar die q³ Multiplikitäten einschließlich neuer Spalte gezählt. Prüfe `2E≤qH`, den Spektralbound mit tatsächlichen Farbklassengrößen und die Korrekturbudgets aus §4. Diese Beschriftungen allein sind keine CAs; nur die tatsächlichen Ergänzungsarrays in §3.1 wurden als solche bezeichnet. Die Rohwerte stehen im Anhang.

## 4. S3 – Hindernis für vollständige RS-Kerne

### 4.1. (U5a) Spektrum des Graphen (Herleitung C)

Ab hier q ungerade Primzahlpotenz, V=F_q³, `v=|V|=q³`; Koordinaten eines Zeilenparameters in der Reihenfolge (c,b,a). Die q+1 alten Spalten entsprechen den Punkten der projektiven Kegelschnittmenge

$$\mathcal C=\{[1:x:x^2]:x\in F_q\}\cup\{[0:0:1]\}\subset PG(2,q).$$

Kein Tripel der Punkte ist kollinear, denn drei endliche Punkte liefern die Vandermonde-Determinante, zwei endliche und ∞ eine 2×2-Determinante mit x−y≠0. Für jedes ungeordnete Paar i,j alter Spalten ist die Menge der Koeffizientendifferenzen, auf denen beide Auswertungen unverändert bleiben, eine eindimensionale F_q-Gerade L_ij in V. Die L_ij sind paarweise verschieden: Ein gemeinsamer Nichtnullvektor wäre ein lineares Funktional, das auf mindestens drei verschiedenen Kegelschnittpunkten 0 ist. Das ist unmöglich. Setze J=C(q+1,2). Für zwei verschiedene Koeffizientenwörter u,w gilt genau dann Übereinstimmung in zwei alten Spalten, wenn u−w∈L_ij\{0} für genau ein Paar i,j. (Mehr als zwei Übereinstimmungen sind wegen der OA-Eigenschaft ausgeschlossen.)

Definiere den ungerichteten einfachen Cayley-Graphen auf V mit Verbindungsmenge

$$S=\bigcup_{i<j}(L_{ij}\setminus\{0\}),\qquad D=|S|=(q-1)J.$$

Er ist D-regulär. Für jeden y∈V ist χ_y(u)=χ(y·u), wobei χ ein fester nichttrivialer additiver Charakter von F_q ist, ein Eigenvektor der Adjazenzmatrix. Die Charaktere sind eine vollständige orthogonale Basis: für y≠0 ist y·u surjektiv, die Summe von χ über F_q ist null; daher Orthogonalität und genau v Charaktere. Die Summe über Nichtnullvektoren einer F_q-Geraden L ist q−1, falls y auf ganz L verschwindet, und −1 sonst. (Im zweiten Fall ist t↦t(y·d) bijektiv für einen Nichtnullrichtungsvektor d der Geraden.) Damit

$$\lambda_y=q\,s_y-J,\quad s_y=\#\{i<j:y\perp L_{ij}\}.\tag{4.1}$$

Für y=0 ist λ_y=D. Für y≠0 ist s_y die Zahl der Sekanten des Kegelschnitts durch den projektiven Punkt [y], da L_ij genau das annihilierende Funktional der zweidimensionalen Aufspannung der alten Spaltenvektoren ist.

- Auf dem Kegelschnitt liegt [y] auf genau q Sekanten, einer durch jeden anderen Punkt.
- Außerhalb des Kegelschnitts sei τ die Anzahl der Tangenten durch [y]. Jede der q+1 Kegelschnittstellen bestimmt eine Gerade durch [y], und diese Geraden schneiden den Kegelschnitt in einem (Tangente) oder zwei Punkten (Sekante). Folglich `2s_y+τ=q+1`. In ungerader Charakteristik sind die Tangenten an endlichen Stellen x durch die Gleichung `y_2−2xy_1+x²y_0=0` parametrisiert; die Tangente in ∞ hat Gleichung y_0=0. Diese Tangentenformel folgt entweder durch die Ableitung der Kegelschnittgleichung X_0 X_2−X_1²=0 oder indem man die Gerade durch den Kegelschnittpunkt mit doppelter Schnittwurzel berechnet. Für y_0≠0 hat die Gleichung höchstens zwei Lösungen, ∞ zählt nicht. Für y_0=0 ist y_1≠0, da [y] sonst der Kegelschnittpunkt ∞ wäre; es gibt genau eine endliche Lösung plus die Tangente in ∞. Somit τ≤2 und `s_y≥(q−1)/2`.

In allen Fällen folgt

$$\lambda_y\ge q(q-1)/2-J=-q.\tag{4.2}$$

Der Eigenwert −q wird beispielsweise am Punkt [0:1:0] erreicht: Tangenten bei 0 und ∞. Die exakten endlichen Eigenwert-Histogramme stehen im Anhang. Der Beweis der Spektralabschätzung ist unabhängig von diesen Rechnungen und gilt über beliebigen ungeraden endlichen Körpern.

### 4.2. (U5) Beliebige vollständige Kernbeschriftung erzwingt Ω(q²) Zusatzzeilen (Herleitung C)

**Geltungsbereich:** Ein CA der Stärke 3 auf q+2 Spalten enthalte auf q+1 fest gewählten alten Spalten (nach eventueller Spalten-/Symbolumbenennung) alle q³ RS-Wörter. Wähle für jedes dieser Wörter genau einen Zeilenindex im CA. Die Zusatzspalte dieser q³ Zeilen definiert eine beliebige Funktion f:V→F_q. Alle übrigen d=N−q³ Zeilen heißen Korrekturzeilen und sind vollständig beliebig, einschließlich Wiederholungen und Wörtern außerhalb der RS-Menge. Der Satz behauptet nicht, jedes CA enthalte diesen Kern.

Schreibe `A_a=f^{-1}(a)`, `m_a=|A_a|`, Summe m_a=v. Sei E die Zahl ungeordneter Graphkanten mit beiden Enden gleicher Farbe. Für den Indikator x_a von A_a zerlege

$$x_a=(m_a/v)\mathbf1+z_a,\quad z_a\perp\mathbf1,\quad \|z_a\|^2=m_a-m_a^2/v.$$

Die Graphadjazenzmatrix M hat M1=D1 und alle Eigenwerte ≥−q. Also

$$2E=\sum_a x_a^T M x_a\ge\sum_a[D m_a^2/v-q(m_a-m_a^2/v)]
=\frac{D+q}{v}\sum_a m_a^2-qv.$$

Cauchy–Schwarz liefert ∑m_a²≥v²/q; der Koeffizient davor ist positiv. Einsetzen von D=(q³−q)/2 ergibt

$$\boxed{E\ge\frac{q^3(q-1)^2}{4}.}\tag{4.3}$$

Nun die entscheidende Übertragung in fehlende Tripel. Für jedes alte Spaltenpaar i,j und jeden seiner q² Symbolwerte u entsteht ein Kernfaser aus genau q Koeffizientenwörtern (OA). Sei `m_{ij,u,a}` deren Anzahl mit Zusatzsymbol a. Es gilt `0≤m≤q` und ∑_a m=q. In dieser Faser ist die Anzahl fehlender neuer Symbole exakt

$$h_{ij,u}=\#\{a:m_{ij,u,a}=0\}=\sum_a(m_{ij,u,a}-1)_+.$$

Setze H=∑_{i<j,u}h_{ij,u}. Dies ist genau die Gesamtzahl fehlender Tripel in den J Projektionen, die die Zusatzspalte und zwei alte Spalten enthalten. Jedes gleichfarbige Graphkantenpaar wird in genau einer alten Paarprojektion gezählt. Deshalb

$$E=\sum_{i<j,u,a}\binom{m_{ij,u,a}}{2}\le\frac q2\sum_{i<j,u,a}(m_{ij,u,a}-1)_+=\frac q2 H.$$

Hier ist die Schranke `m≤q` entscheidend und folgt nur für den gewählten vollständigen Kern, nicht für das ganze CA. Für m=0,1 sind beide Seiten 0; für m≥2 ist m(m−1)≤q(m−1). Eine zusätzliche Zeile kann in jeder der J Projektionen höchstens eines der vorher fehlenden Tripel liefern. Egal wie die Korrekturzeilen gewählt werden, gilt somit Jd≥H. Kombination:

$$d\ge\frac HJ\ge\frac{2E}{qJ}\ge\frac{q(q-1)^2}{q+1}.$$

Mit ganzzahligem Aufrunden ist dies (U5). Insbesondere `d≥(1−o(1))q²`. Keine Annahme über Gleichverteilung der Farben, Linearität der Zusatzspalte, Lage der Korrekturzeilen, verbotene Wiederholungen oder Charakteristiken außer q ungerade Primzahlpotenz.

**Robustheit gegen kleine Löschung des Kerns:** Enthält ein CA nur q³−r verschiedene der RS-Wörter auf den alten Spalten, füge die r fehlenden Kernwörter (mit beliebigem neuen Symbol) hinzu. Überdeckung bleibt erhalten; Größe N+r. (U5) gilt deshalb für d+r. Eine subquadratische Schranke mit r=o(q²) ist unmöglich. Anders gesagt: Ein Kandidat mit d=o(q²) muss von jedem solchen festgehaltenen RS-Kern mindestens (1−o(1))q² projizierte Wörter tatsächlich entfernen bzw. ersetzen. Dies sagt nichts darüber, ob eine solche größere Änderung genügt.

### 4.3. Methodengrenze der Durchschnittszählung und Farbbudget (Herleitung C, Rechnung)

Die beiden Schritte (4.3) und `2E≤qH` sind simultan scharf für f(c,b,a)=b aus (U4): die q Farbklassen haben exakt q² Punkte, und auf den (q−1)/2 Paaren x,−x kollabiert jede Faser auf ein einziges Symbol. Auf allen anderen Paaren ist f bijektiv in der Faser. Folglich

$$H=\frac{q^2(q-1)^2}2,\quad E=\frac{q^3(q-1)^2}4.$$

Genau die benötigte durchschnittliche Fehlerzahl ist also erreicht. Trotzdem erfordert auch nur eine der kollabierenden Projektionen q²(q−1) Korrekturzeilen. Dies zeigt, was in der globalen Summe H/J verloren geht. Eine bessere allgemeine Kernschranke müsste **mehr** als den Durchschnitt berücksichtigen.

Sei `h_{ij,a}` die Zahl alter Paarwerte, für die das neue Symbol a fehlt. Jede Korrekturzeile mit neuem Symbol a kann für jedes Paar i,j genau einen dieser Werte liefern. Wenn d_a die Zahl der Korrekturzeilen mit Symbol a ist, so gilt

$$d_a\ge\max_{i<j} h_{ij,a},\qquad d\ge M_f:=\sum_a\max_{i<j}h_{ij,a}.\tag{4.4}$$

Diese einfache notwendige Ungleichung kann wesentlich schärfer sein als der größte Paar-Gesamtdefekt und als H/J, da das am stärksten betroffene Paar von a abhängen darf. Keine Aussage, dass M_f als Korrekturzahl stets hinreichend ist.

### 4.4. (U6) Stärkeres Hindernis für lineare 2D-Quotienten (Herleitung C)

**Zusatzvoraussetzung zu (U5):** Die Grundbeschriftung faktorisiert über einen surjektiven linearen Quotienten `π:V→F_q²` mit eindimensionalem Kern L, also `f=g∘π` mit einer beliebigen Funktion g:F_q²→F_q. Keine weiteren Einschränkungen an g. Insbesondere nicht vorausgesetzt, dass irgendeine Gerade alle Farben trifft. Es genügt auch eine affine π (Translation in g absorbieren).

Fall I: L ist eine der Sekantenrichtungen L_ij. Dann ist f in jeder i,j-Faser konstant, und allein diese Projektion erzwingt d≥q²(q−1). Dies ist mindestens die in (U6) genannte Schranke (deren gerundeter Faktor ist ≤q(q−1), vgl. g(q) unten).

Fall II: L ist keine Sekantenrichtung. Jede Richtung ℓ im Quotienten F_q² entsteht als Bild einer Sekantenrichtung: Die zweidimensionale Ebene W=π^(-1)(ℓ) hat einen nichtnull Normalenvektor y. Nach §4.1 enthält W wenigstens (q−1)/2 der Richtungen L_ij, denn die Anzahl ist s_y. Mindestens eine ist vorhanden, und keine davon ist L. Somit bildet π die betreffende L_ij bijektiv auf ℓ ab.

Für Farbe a sei `S_a=g^{-1}(a)⊂F_q²`, `r_a=|S_a|`, ∑_a r_a=q². Für eine Richtung ℓ schreibe `p_ℓ(S_a)` für die Anzahl der q parallelen affinen Geraden in dieser Richtung, die S_a treffen. Ist ein altes Paar i,j wie oben mit π(L_ij)=ℓ gewählt, dann entsprechen seine q² Kernfasern genau den q² affinen Geraden der Richtung L_ij im Raum V. Jede Quotientengerade der Richtung ℓ hat genau q solche Urbildgeraden: π^{-1} einer Geraden ist eine affine Ebene aus q² Punkten; die L_ij-Parallelen darin zerlegen diese Ebene in q Geraden, jede projiziert bijektiv auf die gewählte Quotientengerade. Daher

$$h_{ij,a}=q(q-p_\ell(S_a)).$$

Alle Quotientenrichtungen sind verfügbar. Setze `h_a=max_ℓ(q−p_ℓ(S_a))`, `e_a=r_a−q` (kann negativ sein). Durch (4.4)

$$d\ge q\sum_a h_a.\tag{4.5}$$

Für eine feste Richtung ℓ verteile die r_a Punkte auf ihre q parallelen Geraden. Ist p davon besetzt und sind die Belegungen m_j, dann ist der Überschuss über eine Belegung 1 je besetzter Gerade `u=r_a−p=e_a+q−p≥0`. Die Zahl kollinearer ungeordneter Punktpaare in dieser Richtung ist höchstens `C(u+1,2)`: Schreibe m_j=1+z_j für besetzte Geraden, Summe z_j=u, und benutze `∑ z_j²≤u²`. Weil `u≤e_a+h_a`, gilt die Abschätzung auch mit `u_a=e_a+h_a≥0`.

Jedes ungeordnete Paar verschiedener Punkte der Ebene bestimmt **genau eine** der q+1 Richtungen. Summation liefert deshalb

$$\binom{r_a}{2}\le (q+1)\binom{u_a+1}{2}.$$

Die Formel gilt auch für leere Farbklassen (r_a=0,u_a=0,h_a=q). Invertiere die monoton steigende quadratische Funktion für u_a≥0:

$$u_a\ge F(r_a):=\frac{\sqrt{1+4r_a(r_a-1)/(q+1)}-1}{2}.$$

Auf [0,∞) ist F konvex: Schreibe die Wurzel vor Abzug von 1/2 als

$$\sqrt{\frac{(r-1/2)^2}{q+1}+\frac{q}{4(q+1)}}.$$

Eine positive Wurzel aus quadratischem Term plus strikt positiver Konstante ist konvex (zweite Ableitung positiv oder euklidische Norm eines affinen Vektors). Die Summe ∑e_a=q²−q·q=0, also ∑h_a=∑u_a. Jensen und ∑r_a/q=q geben

$$\sum_a h_a\ge\sum_a F(r_a)\ge qF(q).$$

Da ∑h_a eine ganze Zahl ist, folgt aus (4.5)

$$\boxed{d\ge q\lceil qF(q)\rceil
=q\left\lceil\frac q2\left(\sqrt{1+\frac{4q(q-1)}{q+1}}-1\right)\right\rceil.}\tag{U6}$$

Fall I deckt diese Formel ebenfalls ab, da F(q)≤q−1 (aus F(q)(F(q)+1)=q(q−1)/(q+1)). Für q→∞ ist F(q)=(1+o(1))√q. Somit `(1+o(1))q^{5/2}` als untere Ordnung für d in der Quotienten-Klasse. Das Argument kombiniert den Farbbudget-Schritt mit einer elementaren endlichen Geometrie, nicht mit einer angenommenen polychromatischen Färbung oder einer Annahme gleich großer Farbklassen.

**Bezug zu Bai/IRSI:** Die Evaluation P(α) bei festem α∈F_{q²}\F_q ist als F_q-lineare Abbildung V→F_{q²}≅F_q² surjektiv (die Konstanten und linearen Koeffizienten liefern Basis 1,α). Ihr Kern ist die Gerade der Vielfachen des irreduziblen quadratischen Minimalpolynoms, hat also keine zwei verschiedenen projektiven Nullstellen über F_q. Es gilt Fall II. Eine einwertige Grundbeschriftung nur über P(α) kann folglich in dieser vollständigen Kernklasse nicht einmal die Ordnung q² für den Zusatzaufwand erreichen. Im Fall einer mehrwertigen Bauart muss ausdrücklich geprüft werden, dass jeder Grundzeile eine feste Farbe abhängig allein von P(α) zugeordnet werden kann, die tatsächlich im Array vorkommt; unter dieser Voraussetzung ist die Auswahl zulässig, und alle restlichen Zeilen zählen zum Budget d. Die bekannten kubischen Obergrenzen stehen nicht im Widerspruch dazu. Dies ist keine Widerlegung anderer Bai-Konstruktionen oder der LIN-2D-Bauart.

**Teilweiser Kern:** Wie nach (U5), falls r Grundwörter fehlen, deren noch vorhandene Beschriftung aber aus einer gemeinsamen Funktion g∘π stammt, ergänze die fehlenden mit derselben Funktion. Dann gilt (U6) für d+r. Keine Verallgemeinerung auf beliebige nichtlineare Quotienten, mehrere unabhängig gewählte Evaluationskarten oder eine vollständige Auflösung der Kernstruktur.

### 4.5. Numerische Auswertung der notwendigen Kernbudgets (Rechnung)

Alle Werte in der folgenden Tabelle sind Zusatzzeilenzahlen, **nicht** Gesamt-CAN-Schranken. (U5) per ganzzahliger Aufrundung; (U6) ohne Gleitkomma: Für h≥0 ist h≥qF(q) äquivalent zu

`h(h+q)(q+1) ≥ q³(q−1)`.

Der kleinste Treffer h per Bisektion, dann q·h. `M_f` aus (4.4) ist eine notwendige Korrekturzahl für die konkrete Beschriftung, nicht zwingend erreichbar. Bei der linearen Beschriftung ist sie nach (U4) exakt erreichbar.

| q | U5 | U6 | M_f linear | M_f Pencil | M_f Zufall | Tabellen-Δ (allgemein) |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | 3 | 9 | 18 | 12 | 11 | 6 |
| 5 | 14 | 35 | 100 | 80 | 56 | 40 |
| 7 | 32 | 91 | 294 | 252 | 151 | 127 |
| 9 | 58 | 189 | 648 | 576 | 313 | 216 |
| 11 | 92 | 319 | 1210 | 1100 | 553 | 539 |
| 13 | 134 | 494 | 2028 | 1872 | 893 | 897 |
| 25 | 554 | 2725 | – | – | – | 3000 |

Die Tabelle liefert keine neue allgemeine Untergrenze und keinen Widerspruch zum q=3-Optimum 33. Bei q=3 liegt die spezielle U6-Schranke (9) über dem tatsächlichen allgemeinen Überschuss 6. Folglich kann ein optimales q=3-Array nicht die in U6 vorausgesetzte vollständige Grundkonstruktion enthalten. Für q=7,…,13 liegen die U5- und U6-Zahlen unter den derzeitigen Tabellenüberschüssen; auch hier wird daraus keine Realisierbarkeit abgeleitet. Die Rechnungen mit den Pencil-/Zufallsbeschriftungen zeigen die zusätzliche Konzentration in einzelnen Farben, die das Mittel (4.3) nicht kontrolliert. Nicht geprüft: Optimum von `M_f` über alle f, Optimalität der Schranke U6 in ihrer Klasse, Existenz einer Reparatur mit O(q²) für ein geeignetes vollständiges RS-Labeling. Kein weiterer Suchlauf.

## 5. Einordnung für das Fernziel / Abbruch (Einschätzung D)

- **S0:** §2.1 korrigiert, bekannte obere Familien und vollständiger Tabellenvergleich für ungerade q≤49 (fehlende Einträge ausdrücklich markiert). Die direkte Rangübertragung hat weiterhin eine kubische Erwartung; kein Beweis, dass jede mögliche optimierte Matrixwahl schlecht ist.
- **S1:** Eine allgemeine subquadratische Konstruktion ist nicht gefunden. Bekannte quadratische Fusion entlang q=2^h−1 bleibt; sogar deren führender Koeffizient 3 ist innerhalb unveränderter Fusion und Zeilenstreichung asymptotisch fest. Lineare Ergänzung und Coset-Referenzen nachgebaut, kein neuer besserer Oberwert.
- **S2:** Alle verlangten q=7,9,11,13 ausgerollt (Phase-6A und lineare Ergänzung; q=7 zusätzlich Fusion, q=9 LIN-2D und Rang). Weitere kleine und größere Kontrollen, zwei vollständige Verifikatoren und SHA-256. Keine Zelle strikt unter dem fixierten Frame.
- **S3:** Zwei substantielle Klassenschranken U5/U6 zur Gegenlese. Der in §2.2 des Auftrags genannte vollständige RS-Kern mit beliebig wenigen Korrekturen ist für das gewünschte `o(q²)` ungeeignet, selbst wenn man die Zusatzspalte frei wählen darf. Die speziellere Quotientenfärbung (Bai-artig) erzwingt noch größere Reparatur. Dies erklärt, warum eine neue Bauart den Kern tatsächlich ändern oder verlassen muss.

Falls U5 trägt, muss ein subquadratischer Bau auf ungeraden Körperordnungen mindestens quadratisch viele RS-Kernwörter ersetzen (nicht bloß wenige Zusatzzeilen anhängen). Das widerspricht nicht dem fraktionalen Zeugen: dessen ganzzahlige globale Realisierung ist gerade offen, und er behauptet nicht, einen RS-Kern zu enthalten. Eine geeignete neue Bauart müsste die Tripel-Multiplizitäten gleichzeitig in vielen Projektionen verändern. Mögliche Richtungen wären echte Änderungen mehrerer Grundspalten, eine Nicht-RS-Struktur oder ein expliziter Umbau einer gefusten geraden OA-Konstruktion. Das sind **Einschätzungen**, keine vorgeschlagenen garantierten Verfahren. Ich empfehle keine weitere lokale Korrektursuche am vollständigen Kern. Ob der tatsächliche allgemeine Exponent zwischen 7/5 und 2 liegt, bleibt offen. Der Auftrag endet nach den vereinbarten Stufen; keine Ausweitung auf andere Forschungsziele.

**Vorschlag für die Tafel nach unabhängiger Abnahme:** keine Veränderung der allgemeinen Ober- oder Untergrenze. Bei „Obergrenze / Konstruktionsgrenze“ ergänzen: „Vollständig erhaltener RS-Kern q+1 Spalten + beliebige Zusatzspalte erfordert Ω(q²) Zusatzzeilen (U5); bei linearer 2D-Quotientenbeschriftung Ω(q^{5/2}) (U6); reine Ein-Symbol-Fusion aus q+1 plus Streichung erreicht asymptotisch nicht unter 3q² (U2b).“ Bis Claudes Abnahme Status C. Keine Neuheitsbehauptung.

## 6. Prüfliste für Claude

1. U1: Überdeckung mit m−1 fixierten Spalten auch bei nichtinjizierenden T_i; Matrixwahrscheinlichkeit über **Zeilen** der m×k-Matrix; korrekte s-Potenz und Grenzwert e. Nicht von der Erwartung auf ein Unmöglichkeitsresultat schließen.
2. S0: CKRS Lemma 3.3 Preprint S. 7, Bai-Abstract mit t=3,v=q, IRSI-Webtheorem, unterschiedliche Lesestände; Tabellenauswahl `t=3,v=q,k≥q+2` (q=3/5/15 aus größeren k), fehlende Einträge q>25. Keine Gleichsetzung von Modellsätzen und allgemeinen CAN-Sätzen. Hyperovale nur über geraden Körperordnungen hier verwendet.
3. U2a: 4 Arten von Spaltentripeln des Hyperoval-OA, x↦x² bijektiv, korrekte Spaltenzahl nach Punktierung, surjektive Fusion und kollabierende Polynome 0,1. U2b: private Tripel bei mindestens drei Singletons, drei Quellzeilen, gemeinsame gemischte Koordinaten ≥k−6, Summe paarweiser Übereinstimmungen ≤6. Prüfe, dass die Schranke **nur** unveränderte feste Fusion mit Zeilenstreichung betrifft. U2c: Faktor 8.
4. U3/U4: Coset-Überdeckung in drei Fällen, Auswahl c,d mit totaler Labelordnung (keine Körperordnung benötigt), LIN-2D-Skalierung und genaue Vertreterzahl, lineare Ergänzung b, defekte Paare x,−x, Verschiebungen. Nicht als neue bessere Familie einstufen.
5. U5a: Verschiedenheit der J Richtungen, Kanten genau bei zwei Übereinstimmungen, Charaktere über nichtprimen Körpern (Surjektivität des F_q-linearen Funktionals), Sekantenanzahl s_y und max. zwei Tangenten an ungeradem Kegelschnitt, λ_min≥−q. Spektralrechnung für das ganze Cayley-Objekt, keine unzulässige Schlussfolgerung auf beliebige nichtlineare OA-Kerne.
6. U5: Wahl genau eines Grundzeugen je altem RS-Wort; Indikatorzerlegung, Vorzeichen des negativen Eigenwerts, Cauchy, Faktor 1/4 in (4.3); jede alte Paarfaser hat q Grundzeilen, nicht q+d; Paarzählung ohne Mehrfachzählung; `H/J` als notwendiges Reparaturbudget, keine Hinreichendkeitsbehauptung. Nach r Löschungen muss d+r eingesetzt werden. Gegenbeispiel linear zeigt Schärfe nur des Durchschnittsschritts.
7. U6: getrennte Behandlung L=L_ij und L≠L_ij; jede Quotientenrichtung durch eine Sekantenrichtung repräsentiert; genau q Urbildgeraden je Quotientengerade; farbweises Maximum (4.4), nicht vertauschbare Farben; u_a=e_a+h_a≥0 auch bei leeren Farben; Paarzählung über q+1 Richtungen, Konvexität von F für r≥0, Jensen mit ∑r_a=q², Rundung (q * ceil statt ceil des Produkts). Bei Bai/mehrwertigen Varianten die Grundauswahl als Voraussetzung kontrollieren. Keine Verwendung von U6 für beliebige CAs.
8. Reproduktion: beide Verifikatoren anhand des Anhangs ausführen, alle SHA-256 und N vergleichen, q=3/5/gerade Positivkontrollen und Negativkontrolle; Spektral-Histogramme, Gleichheit bei linearer f, ganzzahlige Bisektion für U6. Kontrollläufe sind keine unabhängige mathematische Gegenlese.
9. Status/Abbruch: Hauptziel nicht erreicht, kein Neuheitsanspruch, keine neuen Zellen unter Tabelle, kein Repo-Eingriff. Keine erneute Suche nach besseren Konstanten in dieser Runde.

## Anhang A – vollständiger ausgeführter Python-Code

Aufruf in einem Arbeitsverzeichnis: `python run.py data` (Python 3, NumPy). Alle Ausgaben werden deterministisch erzeugt. Die gemessene Zeit betrifft den abschließenden Lauf, nicht eine Laufzeitgarantie für andere Rechner.

```python
#!/usr/bin/env python3
# Self-contained generator + first verifier, exact graph/projection controls.
from itertools import product, combinations
from fractions import Fraction
from math import comb, ceil
import random, hashlib, sys, pathlib
import numpy as np
OUT=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else 'out'); OUT.mkdir(exist_ok=True,parents=True)
class GF:
    # Polynomial basis, integer labels little endian. Moduli monic, low coefficients first.
    mods={4:(2,[1,1]),8:(2,[1,1,0]),9:(3,[1,0]),25:(5,[3,0]),16:(2,[1,1,0,0]),32:(2,[1,0,1,0,0])}
    def __init__(self,q):
        self.q=q
        if q in self.mods: self.p,self.mod=self.mods[q]; self.h=len(self.mod)
        else:
            assert q>=2 and all(q%p for p in range(2,int(q**.5)+1)),q
            self.p,self.h,self.mod=q,1,[0]
        p,h=self.p,self.h
        def digits(x):return [(x//p**i)%p for i in range(h)]
        def encode(a):return sum(x*p**i for i,x in enumerate(a))
        self.A=[[encode([(x+y)%p for x,y in zip(digits(a),digits(b))]) for b in range(q)] for a in range(q)]
        self.M=[]
        for a in range(q):
            row=[]
            for b in range(q):
                c=[0]*(2*h-1)
                for i,x in enumerate(digits(a)):
                    for j,y in enumerate(digits(b)): c[i+j]=(c[i+j]+x*y)%p
                for i in range(2*h-2,h-1,-1):
                    for j,v in enumerate(self.mod):c[i-h+j]=(c[i-h+j]-c[i]*v)%p
                row.append(encode(c[:h]))
            self.M.append(row)
        self.neg=[next(b for b in range(q) if self.A[a][b]==0) for a in range(q)]
        self.inv=[None]+[next(b for b in range(1,q) if self.M[a][b]==1) for a in range(1,q)]
        for a,b,c in product(range(q),repeat=3):
            assert self.A[self.A[a][b]][c]==self.A[a][self.A[b][c]]
            assert self.M[self.M[a][b]][c]==self.M[a][self.M[b][c]]
            assert self.M[a][self.A[b][c]]==self.A[self.M[a][b]][self.M[a][c]]
    def add(self,*a):
        z=0
        for x in a:z=self.A[z][x]
        return z
    def mul(self,a,b):return self.M[a][b]
    def sub(self,a,b):return self.A[a][self.neg[b]]
    def div(self,a,b):return self.M[a][self.inv[b]]
    def dot(self,a,b):return self.add(*(self.mul(x,y) for x,y in zip(a,b)))

def polyrows(f):
    q=f.q; A,M=f.A,f.M
    for c,b,a in product(range(q),repeat=3):
        yield (c,b,a),tuple(A[c][A[M[b][x]][M[a][M[x][x]]]] for x in range(q))

def lift(f,R):
    q=f.q; A,M=f.A,f.M
    return sorted({tuple(A[z][A[M[c][x]][M[d][M[x][x]]]] for x in range(q))+(a,b)
                   for c,d,a,b in R for z in range(q)})
def phase6(f):
    q=f.q
    return lift(f,{(c,d,d,min(c,d)) for c,d in product(range(q),repeat=2)}|
                  {(c,d,c,d) for c,d in product(range(q),repeat=2) if c<d})
def lin2d(f,s):
    assert f.q==s*s and f.h==2 and f.p==s
    A,M=f.A,f.M; w=s
    U={(A[x][M[z][w]],y,A[y][M[x][w]],A[y][M[z][w]]) for x,z,y in product(range(s),repeat=3)}
    R={tuple(M[lam][x] for x in u) for lam in range(f.q) for u in U}
    assert len(R)==f.q*f.q+f.q*s-s
    return lift(f,R)
def hyperoval(f):
    assert f.p==2
    return [v+(a,b) for (c,b,a),v in polyrows(f)]
def fuse(f):
    # Puncture the last column of hyperoval OA, merge symbols 0 and 1.
    # Zero and constant polynomial 1 become identical, hence >=1 deletion.
    A=hyperoval(f); assert (1,)*f.q+(0,0) in A
    return sorted({tuple(0 if x<=1 else x-1 for x in r[:-1]) for r in A})
def rank_rule(f,seed):
    # Projective input alphabet: s+1 points. All rows whose chosen vectors
    # span a proper subspace of F_s^4. Enumerate via dual projective points.
    s=f.q; q=s+1; k=q+2; rng=random.Random(seed)
    reps=[(1,x) for x in range(s)]+[(0,1)]
    maps=[(tuple(rng.randrange(s) for _ in range(4)),tuple(rng.randrange(s) for _ in range(4))) for _ in range(k)]
    result=set()
    for i in range(4):
        for tail in product(range(s),repeat=3-i):
            h=(0,)*i+(1,)+tail
            allowed=[]
            for u,v in maps:
                x,y=f.dot(h,u),f.dot(h,v)
                allowed.append([a for a,r in enumerate(reps) if f.dot((x,y),r)==0])
            result.update(product(*allowed))
    return sorted(result)
def check_np(rows,q,k):
    a=np.asarray(rows,dtype=np.int64)
    assert a.ndim==2 and a.shape[1]==k and a.min()>=0 and a.max()<q
    missing=0;mincount=len(rows);maxcount=0
    for i,j,l in combinations(range(k),3):
        hist=np.bincount((a[:,i]*q+a[:,j])*q+a[:,l],minlength=q**3)
        missing+=int((hist==0).sum());mincount=min(mincount,int(hist.min()));maxcount=max(maxcount,int(hist.max()))
    return missing,mincount,maxcount

def save(name,q,rows):
    k=q+2;rows=sorted(set(rows));assert all(len(r)==k for r in rows)
    missing,lo,hi=check_np(rows,q,k)
    assert missing==0,(name,q,missing)
    path=OUT/f'{name}_{q}.txt'; data=''.join(' '.join(map(str,r))+'\n' for r in rows).encode('ascii');path.write_bytes(data)
    assert len(rows)>=q**3 and (q!=3 or len(rows)>=33) and (q!=5 or len(rows)>=135)
    print('ARRAY',name,q,len(rows),len(rows)-q**3,comb(k,3),lo,hi,hashlib.sha256(data).hexdigest(),flush=True)
    return path

def quotient_bound(q):
    # smallest integer h >= q*g(q), exact quadratic test:
    # h(h+q)(q+1) >= q^3(q-1)
    lo,hi=-1,q*(q-1)
    while hi-lo>1:
        m=(lo+hi)//2
        if m*(m+q)*(q+1)>=q**3*(q-1):hi=m
        else:lo=m
    return q*hi

def linear_extension(f):
    q=f.q;A,M=f.A,f.M
    core=[v+(a,b) for (c,b,a),v in polyrows(f)]
    repair=[tuple(A[c][M[b][x]] for x in range(q))+(0,A[b][r])
            for c,b in product(range(q),repeat=2) for r in range(1,q)]
    return sorted(set(core+repair))

def core_profile(f,mode):
    q=f.q; J=comb(q+1,2)
    core=list(polyrows(f)); C=[v+(a,) for (c,b,a),v in core]
    rng=random.Random(149+q)
    nonsq=next(x for x in range(1,q) if x not in {f.mul(y,y) for y in range(q)})
    if mode=='linear':labels=[b for (c,b,a),_ in core]
    elif mode=='pencil':
        # quotient along (-nu,0,1): coordinates (b,c+nu*a), colour by slope, merge vertical with slope 0.
        labels=[f.div(f.add(c,f.mul(nonsq,a)),b) if b else 0 for (c,b,a),_ in core]
    else:labels=[rng.randrange(q) for _ in core]
    A=np.asarray(C,dtype=np.int64); z=np.asarray(labels,dtype=np.int64)
    sizes=np.bincount(z,minlength=q); E=0; H=0; deficits=[]
    for i,j in combinations(range(q+1),2):
        counts=np.bincount((A[:,i]*q+A[:,j])*q+z,minlength=q**3).reshape(q*q,q)
        assert counts.max()<=q and np.all(counts.sum(axis=1)==q)
        E+=int((counts*(counts-1)//2).sum()); h=(counts==0).sum(axis=0);deficits.append(h)
        H+=int(h.sum())
    deficit=np.asarray(deficits); M=int(deficit.sum(axis=1).max()); maxcolors=int(deficit.max(axis=0).sum())
    deg=(q-1)*J; v=q**3
    spec=Fraction(deg+q,2*v)*int((sizes*sizes).sum())-Fraction(q*v,2)
    assert E>=spec and 2*E<=q*H
    assert maxcolors>=M and maxcolors*J>=H
    if mode=='pencil':assert maxcolors>=quotient_bound(q)
    print('CORE',q,mode,'E',E,'spec',str(spec),'H',H,'avg',str(Fraction(H,J)),'maxpair',M,'maxcolors',maxcolors,'univ',ceil(Fraction(q*(q-1)**2,q+1)),flush=True)

def eigencheck(f):
    # Direct character eigenvalue via incidence of normals with secants.
    q=f.q; conic=[(1,x,f.mul(x,x)) for x in range(q)]+[(0,0,1)]
    def cross(a,b):
        return tuple(f.sub(f.mul(a[j],b[l]),f.mul(a[l],b[j])) for j,l in [(1,2),(2,0),(0,1)])
    dirs=[cross(a,b) for a,b in combinations(conic,2)]
    def norm(a):return tuple(f.div(x,next(y for y in a if y)) for x in a)
    assert len(set(map(norm,dirs)))==comb(q+1,2)
    hist={}
    for y in product(range(q),repeat=3):
        s=sum(f.dot(y,d)==0 for d in dirs);lam=q*s-len(dirs);hist[lam]=hist.get(lam,0)+1
    assert min(hist)==-q and max(hist)==(q-1)*comb(q+1,2)
    print('EIGEN',q,sorted(hist.items()),flush=True)

if __name__=='__main__':
    fs={q:GF(q) for q in [2,3,4,5,7,8,9,11,13,16,25,32]}
    for q in [3,5,7,9,11,13]:
        f=fs[q];save('phase6',q,phase6(f));eigencheck(f)
        for mode in ['linear','pencil','random']:core_profile(f,mode)
        if q in [7,9,11,13]:save('linearrepair',q,linear_extension(f))
        print('QUOTIENT',q,quotient_bound(q),flush=True)
    save('lin2d',9,lin2d(fs[9],3))
    save('lin2d',25,lin2d(fs[25],5));print('QUOTIENT',25,quotient_bound(25),flush=True)
    for s in [4,8,16,32]:
        if s<=8:save('hyperoval',s,hyperoval(fs[s]))
        save('fusion',s-1,fuse(fs[s]))
    for s in [2,4,8]:save('rank',s+1,rank_rule(fs[s],149+s))
    # Negative control: delete a unique witness.
    A=phase6(fs[3]);q=3;k=5
    a=np.asarray(A); counts=np.bincount((a[:,0]*q+a[:,1])*q+a[:,2],minlength=q**3)
    i=next(i for i,r in enumerate(A) if counts[(r[0]*q+r[1])*q+r[2]]==1)
    bad=A[:i]+A[i+1:];assert check_np(bad,q,k)[0]>0
    (OUT/'negative_3.txt').write_text(''.join(' '.join(map(str,r))+'\n' for r in bad),encoding='ascii')
    print('NEGATIVE',check_np(bad,q,k),flush=True)
```

## Anhang B – unabhängiger ausgeführter C++-Verifier

```cpp
// Independent verifier: enumerate all triples of positions, set bits in a q^3 array.
#include <iostream>
#include <fstream>
#include <sstream>
#include <vector>
#include <string>
#include <set>
using namespace std;
int main(int argc,char**argv){
 if(argc!=4)return 2;
 int q=stoi(argv[1]), k=stoi(argv[2]);ifstream in(argv[3]);if(!in)return 2;
 vector<vector<int>> rows;set<vector<int>> seen;string line;
 while(getline(in,line)){istringstream ss(line);vector<int> row;int x;
   while(ss>>x){if(x<0||x>=q)return 2;row.push_back(x);}
   if(!ss.eof()||int(row.size())!=k||!seen.insert(row).second)return 2;
   rows.push_back(row);
 }
 long long missing=0;int triples=0;
 for(int l=2;l<k;l++)for(int j=1;j<l;j++)for(int i=0;i<j;i++){
   vector<unsigned char> hit(q*q*q,0);for(auto &r:rows)hit[r[i]+q*r[j]+q*q*r[l]]=1;
   for(auto b:hit)missing+=!b;triples++;
 }
 cout<<argv[3]<<" N="<<rows.size()<<" triples="<<triples<<" missing="<<missing<<"\n";
 return missing?1:0;
}
```

Ausgeführte Kompilier- und Prüfsequenz:

```bash
g++ -O3 -std=c++17 check.cpp -o check
for f in data/*.txt; do
  q=${f##*_}; q=${q%.txt}
  if [[ $f == *negative* ]]; then
    ./check "$q" "$((q+2))" "$f"; test $? -eq 1 || exit 1
  else
    ./check "$q" "$((q+2))" "$f" || exit 1
  fi
done
```

## Anhang C – vollständige Rohausgabe der letzten Rechenrunde

Python (ARRAY: Bauart q N d Zahl_Spaltentripel min_Mult max_Mult SHA-256; CORE: Beschriftung und notwendige Korrekturbudgets; QUOTIENT: U6; EIGEN: (Eigenwert, Zahl der Charaktere)).

```text
ARRAY phase6 3 36 9 10 1 3 afb0831a61ea67df0622403a6e55903a6957e6df2071c9f70409cc51a63aea53
EIGEN 3 [(-3, 12), (0, 6), (3, 8), (12, 1)]
CORE 3 linear E 27 spec 27 H 18 avg 3 maxpair 18 maxcolors 18 univ 3
CORE 3 pencil E 54 spec 42 H 48 avg 8 maxpair 9 maxcolors 12 univ 3
CORE 3 random E 53 spec 32 H 48 avg 8 maxpair 9 maxcolors 11 univ 3
QUOTIENT 3 9
ARRAY phase6 5 175 50 35 1 5 1ebab09ed59094ae4b7d5b2e37146aa7dd858dcbbb70162d6018ec12f66f9b50
EIGEN 5 [(-5, 60), (0, 40), (10, 24), (60, 1)]
CORE 5 linear E 500 spec 500 H 200 avg 40/3 maxpair 100 maxcolors 100 univ 14
CORE 5 pencil E 750 spec 630 H 450 avg 30 maxpair 35 maxcolors 80 univ 14
CORE 5 random E 748 spec 12851/25 H 607 avg 607/15 maxpair 46 maxcolors 56 univ 14
QUOTIENT 5 35
ARRAY phase6 7 490 147 84 1 7 2d3baf6aeb3a3ea40ccb121933a8f445daff1292bdf5157ae053c5697e55b11e
EIGEN 7 [(-7, 168), (0, 126), (21, 48), (168, 1)]
CORE 7 linear E 3087 spec 3087 H 882 avg 63/2 maxpair 294 maxcolors 294 univ 32
CORE 7 pencil E 4116 spec 3612 H 1946 avg 139/2 maxpair 77 maxcolors 252 univ 32
CORE 7 random E 4070 spec 21909/7 H 3257 avg 3257/28 maxpair 129 maxcolors 151 univ 32
ARRAY linearrepair 7 637 294 84 1 7 c8e35be6ddf6bd236c3f6b78a29a1651f9ea9366f39d72968328cb1cb3584cb0
QUOTIENT 7 91
ARRAY phase6 9 1053 324 165 1 9 0dd899924a4fba5dad97253199defdb053f827e5e85d7409370d53a39fdf678e
EIGEN 9 [(-9, 360), (0, 288), (36, 80), (360, 1)]
CORE 9 linear E 11664 spec 11664 H 2592 avg 288/5 maxpair 648 maxcolors 648 univ 58
CORE 9 pencil E 14580 spec 13140 H 5508 avg 612/5 maxpair 135 maxcolors 576 univ 58
CORE 9 random E 14582 spec 318700/27 H 11391 avg 3797/15 maxpair 273 maxcolors 313 univ 58
ARRAY linearrepair 9 1377 648 165 1 9 69e3bc289edbb1e878c287b3133c2493b0362d78ac363650bec085600725e5b6
QUOTIENT 9 189
ARRAY phase6 11 1936 605 286 1 11 4928084dc56e81e3dfb2e48fd7857b5f432e698cd6b9b5bf17f1484542fda9d7
EIGEN 11 [(-11, 660), (0, 550), (55, 120), (660, 1)]
CORE 11 linear E 33275 spec 33275 H 6050 avg 275/3 maxpair 1210 maxcolors 1210 univ 92
CORE 11 pencil E 39930 spec 36630 H 12804 avg 194 maxpair 209 maxcolors 1100 univ 92
CORE 11 random E 40139 spec 4078552/121 H 30846 avg 5141/11 maxpair 489 maxcolors 553 univ 92
ARRAY linearrepair 11 2541 1210 286 1 11 bc1a0459623761e092bb4766be986c857796e8b7cd1f64d5a1c6b34b0aecd647
QUOTIENT 11 319
ARRAY phase6 13 3211 1014 455 1 13 6133bed480ded2f1409da32b03ac0f7ab9ebf1d623d1f535b48647fd21a6c034
EIGEN 13 [(-13, 1092), (0, 936), (78, 168), (1092, 1)]
CORE 13 linear E 79092 spec 79092 H 12168 avg 936/7 maxpair 2028 maxcolors 2028 univ 134
CORE 13 pencil E 92274 spec 85722 H 25350 avg 1950/7 maxpair 299 maxcolors 1872 univ 134
CORE 13 random E 92365 spec 1035421/13 H 70798 avg 778 maxpair 815 maxcolors 893 univ 134
ARRAY linearrepair 13 4225 2028 455 1 13 76c740466228e83497b9255b311281b1a924cbec4786671e3b0f5df3541cc5d7
QUOTIENT 13 494
ARRAY lin2d 9 945 216 165 1 4 9ca8be847e028358ee63fccdc6544ec143070d5779f8cf97e842d0e16253b891
ARRAY lin2d 25 18625 3000 2925 1 6 177ace91822a12f29dbf0930d259fb6cc5264940beebae5c4de837f3dc81181a
QUOTIENT 25 2725
ARRAY hyperoval 4 64 0 20 1 1 6fd71475bc98f94b6eec25d7421ba9c9f767d1ce6f3206dca8c470925dc96d1b
ARRAY fusion 3 55 28 10 1 5 a3cff84cf1eba2ffd0712cefbb4907c05b4c5238f0887c3d65f0fe6d39c5b2d8
ARRAY hyperoval 8 512 0 120 1 1 5bdf20217df77304416133db1d5b937fe232617203bf232c9595d6f613aa0ea9
ARRAY fusion 7 511 168 84 1 7 ed9a65f3debc10dca47eb7b4dc49b4e20a53ce2594d37f30fbf38dbc04031013
ARRAY fusion 15 4095 720 680 1 7 1b1e48cd6500680f8071cef00ee510cc9495c9ba7d53b1e277c86d0d91239a76
ARRAY fusion 31 32767 2976 5456 1 7 ec38ef81b33d29fdafffdd9c3022653e9b906a075555793843c5e0ddfe051ea1
ARRAY rank 3 103 76 10 1 9 1060bcfa5c31afd8fa4ebf93c9b1078574f2b150afe089679af2a3f06eba0b65
ARRAY rank 5 321 196 35 1 29 1e2f9dae5ff324e76755901248101d13dc46c75dcef79b0af2e98c3f3b7995dc
ARRAY rank 9 1953 1224 165 1 169 2731b34cc080746d7f397411862356e2d8154bdc1389e3f5e5455f121c6ab577
NEGATIVE (5, 0, 3)
```

C++ (negative Kontrolle absichtlich mit missing=5):

```text
data/fusion_15.txt N=4095 triples=680 missing=0
data/fusion_3.txt N=55 triples=10 missing=0
data/fusion_31.txt N=32767 triples=5456 missing=0
data/fusion_7.txt N=511 triples=84 missing=0
data/hyperoval_4.txt N=64 triples=20 missing=0
data/hyperoval_8.txt N=512 triples=120 missing=0
data/lin2d_25.txt N=18625 triples=2925 missing=0
data/lin2d_9.txt N=945 triples=165 missing=0
data/linearrepair_11.txt N=2541 triples=286 missing=0
data/linearrepair_13.txt N=4225 triples=455 missing=0
data/linearrepair_7.txt N=637 triples=84 missing=0
data/linearrepair_9.txt N=1377 triples=165 missing=0
data/negative_3.txt N=35 triples=10 missing=5
data/phase6_11.txt N=1936 triples=286 missing=0
data/phase6_13.txt N=3211 triples=455 missing=0
data/phase6_3.txt N=36 triples=10 missing=0
data/phase6_5.txt N=175 triples=35 missing=0
data/phase6_7.txt N=490 triples=84 missing=0
data/phase6_9.txt N=1053 triples=165 missing=0
data/rank_3.txt N=103 triples=10 missing=0
data/rank_5.txt N=321 triples=35 missing=0
data/rank_9.txt N=1953 triples=165 missing=0
```

## Anhang D – Tabellenabfrage (reproduzierbare Auswertung)

Die CSV wurde direkt mit dem GitHub-Lesekonnektor am fixierten Commit abgerufen; die im selben Aufruf ausgeführte Auswahl entspricht folgendem Python-Code. Der Netzwerkabruf muss durch den Prüfer separat erfolgen; hier wurde kein zweiter externer Zugriff über den Container ausgeführt. Der Code behandelt quoted CSV-Felder korrekt und nutzt nur die ersten vier Spalten.

```python
import csv
from fractions import Fraction
from pathlib import Path
# CSV from https://github.com/chrispbsmolen/ca-tools/blob/e08563eb8946c613ab6bdf99d4b573356550823f/table/ca_frame.csv
with Path('ca_frame.csv').open(newline='',encoding='utf-8') as fp:
    rows=list(csv.DictReader(fp))
for q in range(3,50,2):
    possible=[r for r in rows if int(r['t'])==3 and int(r['v'])==q
              and int(r['k'])>=q+2]
    if not possible:
        print(q,'kein Eintrag');continue
    r=min(possible,key=lambda r:int(r['N']))
    N=int(r['N']);d=N-q**3
    print(q,int(r['k']),N,d,Fraction(d,q*q))
```

**Schlussvermerk:** Nur diese eine Markdown-Datei ist die Lieferung; die lokalen Arraydateien sind durch den vollständigen Code reproduzierbar. Keine externe Ablage oder Änderung am Repo. Status C bis unabhängiger Abnahme. Kein Neuheitsanspruch.
