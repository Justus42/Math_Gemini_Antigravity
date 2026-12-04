# R3-OBEN – Projektive Rang-Konstruktion für alle Stärken auf der Diagonalen

**Datum:** 04.12.2026 · **Entwickler:** ChatGPT · **Status C**, zur Abnahme durch Claude. Keine Selbstabnahme, kein Neuheitsanspruch. Alle mathematischen Herleitungen sind Kandidaten C, auch wenn sie hier vollständig ausgeschrieben sind. Rechnungen und Verifier-Ergebnisse sind davon getrennt.

**Anzeigetafel:** `docs/fernziel/FERNZIEL.md`, R3 „Obergrenze, alle t“. Auftrag `AUFTRAG_R3_OBEN.md`, PR #141. Repository ausschließlich gelesen; keine Einreichung, kein PR, keine Änderungen der Tafel. Diese lokale Datei ist zur Ablage als `docs/fernziel/R3_OBEN.md` vorgesehen.

## 0. Zuerst §2.1 / Ergebnis / Abbruch

**§2.1 des Auftrags: kein Fehler gefunden.** Die Typenformulierung ist exakt (O1 unten). Für q=2 ist die kleinste Hamminggewicht-Restklasse modulo 3 eine optimale Menge; die bekannte allgemeine binäre Untergrenze liefert die Optimalität auch innerhalb der invarianten Klasse. Alle 19 binären Rechnungen für n=2,…,20 reproduzieren ⌊2^n/3⌋.

**Hauptergebnis (O4–O6, eigene Herleitung, C): Ziel (U) erreicht.** Sei s≥2 eine Primzahlpotenz, q=s+1. Für jedes ganze t≥0 gilt

$$\boxed{CAN(t,t+2,q)\le\left\lfloor q^{t+2}\left(1-\prod_{h=2}^{t+3}(1-s^{-h})\right)\right\rfloor.}\tag{O4}$$

Insbesondere

$$\boxed{\gamma(q)\le q^2\left(1-\prod_{h=2}^{\infty}(1-s^{-h})\right)-1\le\frac{3s+1}{s(s-1)}=\frac{3+O(1/q)}q.}\tag{O5}$$

Zusammen mit der abgenommenen R3-Untergrenze aus K3D folgt auf der unendlichen Folge q=s+1:

$$\boxed{\frac{121/120-o(1)}q\le\gamma(q)\le\frac{3+o(1)}q,\qquad\gamma(q)=\Theta(1/q).}$$

Damit ist die Größenordnung **der Grenzdichte**, nicht die Leitkonstante und nicht die asymptotische Ordnung für alle Parameterpaare, auf dieser Folge bestimmt. Insbesondere ergibt sich für q=8 aus O5 die Schranke γ(8)≤11/21<7/9, also das Teilziel außerhalb der invarianten Klasse. Die beiden Zielsetzungen des Auftrags sind gleichzeitig erfüllt.

**S1-Einschränkung:** Das Typen-ILP wurde für alle q=2,3,4,5 und alle n=2,…,20 ausgeführt. Der numerische MILP-Solver meldet bei q=2 und q=3 alle Optima, bei q=4 bis n=10 und bei q=5 bis n=6. Die größeren Fälle für q=4,5 bleiben offen. Für sämtliche Zellen stehen zulässige Typenmengen und exakt geprüfte untere LP-Schranken im Anhang bzw. in §2.2. Es wurden keine formalen Branch-and-Bound-Zertifikate erzeugt. Eine Solver-Optimalitätsmeldung ist nicht mit einem unabhängig zertifizierten ganzzahligen Optimum zu verwechseln. Die Lösung des Hauptziels O4 ist völlig unabhängig von S1.

**Abbruchentscheidung:** S0–S1 einmal (kurzer Erstlauf und begrenzte Fortsetzung derselben ILP-Rechnung mit bekannten zulässigen Lösungen und Symmetriebedingungen); S2–S3 einmal. Abbruch (ii): U erreicht, S3 nur Einordnung. Keine Optimierung der Konstanten in O5, keine zusätzlichen großen S1-Suchen, keine weiteren Konstruktionsklassen nach Erreichen von U. Alle Rechenläufe innerhalb des Zeitbudgets. Keine Behauptung, alle offenen ILP-Fälle seien nach Ausschöpfung der 30 min prinzipiell schwer.

### Quellenstand / vorher gelesen

- CA-Repo main `f91cec769c865270c27aff5826eb088aacfb2b23` = Merge PR #141. [Auftrag](https://github.com/Justus42/covering-arrays-theory/blob/f91cec769c865270c27aff5826eb088aacfb2b23/docs/fernziel/AUFTRAG_R3_OBEN.md).
- [R3_DIAGONALE.md](https://github.com/Justus42/covering-arrays-theory/blob/f91cec769c865270c27aff5826eb088aacfb2b23/docs/fernziel/R3_DIAGONALE.md), D1 und D4–D8 tatsächlich gelesen: Monotonie/Grenzwert, additive Basis, Achsenmenge, zyklische Basen, Hindernis für wenige lineare Codes, Invarianz-Hindernis.
- [R3_GEGENLESE_CLAUDE.md](https://github.com/Justus42/covering-arrays-theory/blob/f91cec769c865270c27aff5826eb088aacfb2b23/docs/fernziel/R3_GEGENLESE_CLAUDE.md), §2 tatsächlich gelesen, einschließlich Nachtrag zum Original von Wang–Zhang–Feng.
- [FERNZIEL.md](https://github.com/Justus42/covering-arrays-theory/blob/f91cec769c865270c27aff5826eb088aacfb2b23/docs/fernziel/FERNZIEL.md), R3 gelesen; K3D-Untergrenze ist dort Belegart B. K3D wird für den Beweis der neuen Obergrenze nicht gebraucht, nur für die Einordnung am Ende.
- ca-tools main `35de174ce89b4c3ab5991b08f1dea1a899a9fa0d`: [ca_frame.csv](https://github.com/chrispbsmolen/ca-tools/blob/35de174ce89b4c3ab5991b08f1dea1a899a9fa0d/table/ca_frame.csv), vollständig nach t,v,k,N ausgewertet. Für jedes (t,q) Minimum von N über **alle k≥t+2**, nicht nur die Diagonalzelle. Werte aus Tabelle sind obere Schranken; keine Grenzdichte-Obergrenze durch einen einzelnen Tabellenwert.

## 1. S0 – Prüfung der Vorüberlegungen und Literatur

### (O1) Exaktes Typen-ILP (Herleitung C)

Sei n=t+2, Q={0,…,q−1}. Schreibe \(\mathcal C_m=\{c\in\mathbb N_0^q:\sum_i c_i=m\}\). Die Koordinatenpermutationen haben genau die Fasern des Zählvektors als Bahnen. Daher ist eine vollständig permutationsinvariante Menge A exakt eine Vereinigung ganzer Typen R⊆C_n. Jede Typenbahn c hat Größe

$$w(c)=\frac{n!}{\prod_i c_i!}.$$

Eine 2-Fläche entsteht durch Fixieren von n−2 Einträgen. Haben diese Typ c', so sind genau die Typen c'+e_a+e_b (0≤a≤b<q) in der Fläche möglich. Jedes dieser Typen ist dort realisierbar. Weil R eine ganze Bahn auswählt, hängt die Treffereigenschaft allein von c' ab, nicht von Lage oder Reihenfolge der festen Einträge. Somit ist das Optimum der invarianten Klasse exakt

$$\begin{aligned}
\min\ &\sum_{c\in\mathcal C_n}w(c)x_c\\
\text{s.d. } &\sum_{0\le a\le b<q} x_{c'+e_a+e_b}\ge1\quad(c'\in\mathcal C_{n-2}),\\
&x_c\in\{0,1\}.
\end{aligned}\tag{O1}$$

Die q(q+1)/2 Typenerweiterungen einer Zeile sind verschieden. Variablenzahl \(\binom{n+q-1}{q-1}\), Zeilenzahl \(\binom{n+q-3}{q-1}\). Bei q=5,n=20 also 10626 Variablen, 7315 Überdeckungsbedingungen (ohne Symmetriezeilen). „Klein“ im Auftrag ist relativ zum Raum q^n; für exakte ILP-Optimierung ist auch dieses Modell nicht immer klein.

**Binärkontrolle.** Für q=2 sind die drei Erweiterungen eines Gewichts h genau h,h+1,h+2. Wähle eine feste Restklasse des Gewichts modulo 3. Jede Fläche trifft diese Klasse; die kleinste Klasse enthält höchstens ⌊2^n/3⌋ Wörter. Die bekannte allgemeine Untergrenze von Kostochka bzw. Johnson–Entringer (siehe Literatur unten und Tafel R3) beträgt genau ⌊2^n/3⌋. Damit ist das Optimum in O1 für q=2 gleich dieser Zahl. Für n=2,3 ist dies zusätzlich elementar (1 bzw. 2 Wörter). Also δ_t^inv=⌊2^t/3⌋/2^t→1/3, wie in §2.1 und D8 angegeben.

**Monotonie in der invarianten Klasse.** Ein Symbolschnitt einer S_n-invarianten Menge ist S_{n−1}-invariant auf den Restspalten. Deshalb gilt die D1-Argumentation auch für das Optimum M_n^inv von O1: M_n^inv≥qM_{n−1}^inv. Insbesondere ist M_n^inv/q^{n−2} nicht fallend. D8 liefert für den Grenzwert δ^inv≥(q−1)/(q+1), nicht notwendig für jedes endliche n dieselbe Zahl. Die bekannten Summenfasern liefern einheitlich eine endliche obere Schranke für M_n^inv/q^{n−2}. Diese Monotonie wird in der Tabelle zur Fortsetzung exakt nachgeprüfter unterer LP-Schranken verwendet.

### (O2) §2.2 und §2.3 (Präzisierungen, Herleitung C)

D8 benutzt für jede 2-Fläche die Vertauschung ihrer beiden freien Koordinaten, die übrigen bleiben fest. Wenn diese Eigenschaft für alle Paare verlangt wird, erzeugen die Transpositionen S_n; eine kleinere Symmetriegruppe erzwingt sie im Allgemeinen nicht. Eine kleinere Gruppe **allein** garantiert nicht, dass D8 umgangen wird: Enthält die Invarianz für eine Folge von Dimensionen alle Permutationen eines Blocks von b=b(n)→∞ Koordinaten, dann ist jeder Schnitt durch Fixieren der anderen Koordinaten eine S_b-invariante 2-Flächen-Transversale. D8 gilt auf jedem solchen Schnitt. Mittelung über die Schnitte ergibt dieselbe asymptotische untere Dichteschranke (q−1)/(q+1) bei festem q. Insbesondere hilft eine feste Anzahl großer symmetrischer Blöcke nicht für U. Dies schließt weder zyklische Symmetrie noch willkürliche nichtkommutative/positionsabhängige Konstruktionen aus.

Für §2.3 sei p die unabhängige Bernoulli-Aufnahmewahrscheinlichkeit pro Wort. Es gibt J q^{n−2} Flächen, J=binom(n,2), je q² Wörter. Füge für jede nicht getroffene Fläche einen Punkt hinzu; Kollisionen bei der Ergänzung können die Größe nur verringern. Die erwartete Dichte ist höchstens

$$p+\frac{J}{q^2}(1-p)^{q^2}.$$

Mit p=(log J)/q², sofern p≤1, erhält man höchstens (log J+1)/q². Für festes q,n→∞ wird diese Abschätzung trivial; sie ist **keine untere Schranke für sämtliche randomisierten Verfahren**. Gerade O4 verwendet Zufall nur zur Größenabschätzung einer deterministisch immer überdeckenden Struktur und umgeht diese Falle. §2.3 ist daher als Kritik an unabhängiger Punktwahl mit Ausbesserung richtig, nicht als Unmöglichkeit randomisierter Konstruktionen allgemein.

### Literaturkarte S0 (Lesestand, keine Neuheitsentscheidung)

| Quelle | Relevanz | Lesestand |
|---|---|---|
| R. Johnson, R. Entringer, *Largest induced subgraphs of the n-cube that contain no 4-cycles*, JCT B 46 (1989), 346–355, [DOI](https://doi.org/10.1016/0095-8956(89)90054-3) | Binärer Spezialfall: exakte Formel; Gewichtsrestklassen. | Bekannt aus Tafel und aus dem ausdrücklich bestätigenden HTML-Abschnitt bei Ellis–Ivan–Leader; Originalbeweis nicht neu gelesen. |
| J. Torres-Jiménez, I. Izquierdo-Márquez, R. Kacker, D. Kuhn, *Tower of covering arrays*, DAM (2015), [DOI](https://doi.org/10.1016/j.dam.2015.03.010), [NIST](https://www.nist.gov/publications/tower-covering-arrays) | Direkte Relevanz zur Fortsetzung von Stärke und Spaltenzahl um 1. Abstract nennt eine unendliche TCA pro Alphabetgröße, äquivalente Zero/1-Sum/1-Konstruktion, keine Tabellenverbesserung dieser unendlichen TCA. Keine Übernahme eines O(1/q)-Resultats daraus. | NIST-Abstract gelesen; Verlagsvolltext nicht abrufbar. |
| Torres-Jiménez, Izquierdo-Márquez, González-Gómez, Ávila-George, *A Branch & Bound Algorithm to Derive a Direct Construction for Binary Covering Arrays*, 2015, [DOI](https://doi.org/10.1007/978-3-319-27060-9_13) | Optimierung über ganze binäre Gewichtsklassen; direkte Vorarbeit zur Methode O1 im binären Fall. | Abstract und bibliographische Angaben gelesen; kein Volltextbeweis. |
| Wang, Zhang, Feng, *Fault tolerance in k-ary n-cube networks*, TCS 460 (2012), 34–41, [DOI](https://doi.org/10.1016/j.tcs.2012.06.013) | Für ungerades q direkte Transversalformulierung. Laut Claudes Originallektüre: f(n,n−2)=CAN(n−2,n,q), Schranken dort schwächer als D5 in der Diagonale. | R3-Gegenlese §2 vollständig gelesen; Original in diesem Durchgang nicht selbst gelesen. |
| D. Ellis, M. Ivan, I. Leader, *Turán densities for daisies and hypercubes*, BLMS 56 (2024), 3838–3853, [DOI und Volltext](https://doi.org/10.1112/blms.13171) | **Methodisch entscheidend.** Komplementproblem der binären Unterwürfeltransversalen, Theoreme 5,7,10. Konstruktionen über lineare Unabhängigkeit zufällig gelabelter Vektoren; für d≥8 schlagen sie die binäre Schichtenkonstruktion. Deren variabler Parameter ist die freie Dimension d, nicht q. O4 überträgt die Idee der Rangdefizienz auf gruppierte projektive Symbolmengen und einen dreidimensionalen Quotienten. | HTML-Volltext: Abschnitt zu γ_d, Beweis Thm. 5, einschlägige Stellen zu Thm. 10 und Beweis Thm. 7 gelesen. Die neue Herleitung O4 wird unabhängig und ohne einen externen Satz daraus bewiesen. |
| X. Jia, J. Shen, *Extremal Bases for Finite Cyclic Groups*, [DOI](https://doi.org/10.1137/15M1013237) | Abstract: für jedes ε>0 m(2,k)≥(1−ε)k²/3 für große k; D4-Verbindung zu modularen Summenbasen. | Verlagsabstract mit Definition gelesen, Volltext nicht gelesen. Nicht als neue Hauptschranke verwendet. |

Keine vollständige Literaturabgrenzung für die projektive Rang-Konstruktion; insbesondere mögliche Arbeiten zu Matroiden, polychromatischen Färbungen und hochstarken CA-Konstruktionen noch gesondert prüfen. Der Anspruch ist eine mathematische Herleitung, kein Neuheitsurteil.

## 2. S1 – Typenoptimierung

### 2.1. Rechenverfahren und Grenzen

Python, SciPy 1.17.0, `scipy.optimize.milp` (HiGHS). Exaktes binäres Modell O1. Erstlauf mit 2 s Limit pro Instanz; danach innerhalb desselben S1-Durchgangs begrenzte Fortsetzung nicht optimal gemeldeter Fälle (20 s bei q=3 bzw. n≤12, sonst 10 s) mit Cutoff durch die beste bekannte zulässige Typenmenge und Symbolsymmetrie. LP-Relaxation maximal 10 s je Instanz. Keine weitere Runde. q=2,3,4,5 jeweils n=2,…,20. Die Grenzen sind bewusst deutlich unter der Höchstzeit des Auftrags; bei q=4,5 bleiben größere Fälle offen.

Symmetrie: Jede Symbolpermutation permutiert die Typen und Nebenbedingungen. Daher darf nach \(\sum_c c_i x_c\) absteigend sortiert werden. Diese q−1 Ungleichungen schneiden keine Orbitklasse vollständig ab. Als zulässige Fallbacks werden die bereits in D6 gegebenen Summenbasen (q=2: Z3; q=3: Z5; q=4: Z9; q=5: Z13) benutzt. Das Programm prüft jede dieser Basen auf vollständige Zweiersummen. Für jeden einzelnen Zielfunktionswert werden die ausgewählten Typen mit Integerarithmetik auf sämtliche Überdeckungsbedingungen geprüft und ihre Multinomialgewichte exakt addiert.

**Exakte untere Schranke auch bei Timeout:** Schreibe die Überdeckungsmatrix als M. Für den LP-Relaxationsdual \(u\ge0,M^Tu\le w\) gilt \(\sum u\le M_n^{inv}\). Aus einer numerischen LP-Lösung werden die Dualvariablen nichtnegativ abgerundet (Nenner 1000), erforderlichenfalls durch einen exakten rationalen Faktor verkleinert, und alle dualen Ungleichungen mit ganzen Zahlen erneut geprüft. Dann ist \(\lceil\sum u\rceil\) eine exakte untere Schranke; wenn die LP nicht fertig wurde, verwenden wir nur q^{n−2}. Die unten gezeigte Spalte L enthält zusätzlich die Fortsetzung früherer solcher Schranken per Symbolschnitt. Die Dualvektoren wurden im Lauf exakt überprüft, aber nicht archiviert; der Reproduktionscode erzeugt sie neu. Die numerische MIP-Bound ist **nicht** als exakte Schranke übernommen. Nur wenn L=N oder ein externes exaktes Resultat greift, ist hier ein Optimum unabhängig vom MIP-Solver-Urteil abgesichert.

Kennzeichen `O`: Solver meldet optimal (exakte Zulässigkeit und exakte Kosten nachgeprüft, keine rationale B&B-Zertifizierung). `Z`: zusätzlich L=N, exakt abgesicherter Wert innerhalb der Klasse. `?`: Limit erreicht; N ist nur ein tatsächlich zulässiger oberer Wert. In `?`-Zeilen bleibt das Intervall [L,N] offen. Es handelt sich **nicht** um allgemeine CAN-Untergrenzen aus L (L gilt nur für die invariante Klasse, außer der trivialen Schranke).

### 2.2. Rechenwerte für n≤20

Die Tabellen zeigen N, exakte untere Schranke L für die invariante Klasse, δ(N)=N/q^{n−2}−1 (nur Anzeige gerundet), und den kleinsten ca-tools-Oberwert in derselben Stärke und Alphabetgröße mit k≥n, samt k der Quelle. Bei `—` ist kein passender Wert aus diesem Tabellenstand vorhanden. In n=2,3 ist t=0,1; diese beiden Kontrollstärken werden vom abgefragten Tabellenbereich t≥2 nicht umfasst.

#### q = 2 (D8-Grenzwertuntergrenze 1/3 ≈ 0.333333)
| n | L (exakt) | N (zulässig) | δ(N) | Status | ca-tools min N (k) |
|---:|---:|---:|---:|:---:|---:|
| 2 | 1 | 1 | 0.000000 | Z | — |
| 3 | 2 | 2 | 0.000000 | Z | — |
| 4 | 5 | 5 | 0.250000 | Z | 5 (4) |
| 5 | 10 | 10 | 0.250000 | Z | 10 (5) |
| 6 | 21 | 21 | 0.312500 | Z | 21 (6) |
| 7 | 42 | 42 | 0.312500 | Z | 42 (7) |
| 8 | 85 | 85 | 0.328125 | Z | 85 (8) |
| 9 | 170 | 170 | 0.328125 | Z | 170 (9) |
| 10 | 341 | 341 | 0.332031 | Z | 341 (10) |
| 11 | 682 | 682 | 0.332031 | Z | 682 (11) |
| 12 | 1365 | 1365 | 0.333008 | Z | 1365 (12) |
| 13 | 2730 | 2730 | 0.333008 | Z | — |
| 14 | 5461 | 5461 | 0.333252 | Z | — |
| 15 | 10922 | 10922 | 0.333252 | Z | — |
| 16 | 21845 | 21845 | 0.333313 | Z | — |
| 17 | 43690 | 43690 | 0.333313 | Z | — |
| 18 | 87381 | 87381 | 0.333328 | Z | — |
| 19 | 174762 | 174762 | 0.333328 | Z | — |
| 20 | 349525 | 349525 | 0.333332 | Z | — |

#### q = 3 (D8-Grenzwertuntergrenze 2/4 ≈ 0.500000)
| n | L (exakt) | N (zulässig) | δ(N) | Status | ca-tools min N (k) |
|---:|---:|---:|---:|:---:|---:|
| 2 | 1 | 1 | 0.000000 | Z | — |
| 3 | 3 | 3 | 0.000000 | Z | — |
| 4 | 12 | 12 | 0.333333 | Z | 9 (4) |
| 5 | 40 | 40 | 0.481481 | Z | 33 (6) |
| 6 | 120 | 126 | 0.555556 | O | 111 (6) |
| 7 | 363 | 378 | 0.555556 | O | 351 (7) |
| 8 | 1092 | 1177 | 0.614540 | O | 1134 (8) |
| 9 | 3278 | 3573 | 0.633745 | O | — |
| 10 | 9840 | 10770 | 0.641518 | O | — |
| 11 | 29522 | 32857 | 0.669309 | O | — |
| 12 | 88570 | 99265 | 0.681061 | O | — |
| 13 | 265717 | 298158 | 0.683111 | O | — |
| 14 | 797157 | 903855 | 0.700763 | O | — |
| 15 | 2391480 | 2725420 | 0.709453 | O | — |
| 16 | 7174447 | 8176260 | 0.709453 | O | — |
| 17 | 21523353 | 24715315 | 0.722453 | O | — |
| 18 | 64570073 | 74451196 | 0.729544 | O | — |
| 19 | 193710235 | 223353588 | 0.729544 | O | — |
| 20 | 581130723 | 674177040 | 0.740169 | O | — |

#### q = 4 (D8-Grenzwertuntergrenze 3/5 ≈ 0.600000)
| n | L (exakt) | N (zulässig) | δ(N) | Status | ca-tools min N (k) |
|---:|---:|---:|---:|:---:|---:|
| 2 | 1 | 1 | 0.000000 | Z | — |
| 3 | 4 | 4 | 0.000000 | Z | — |
| 4 | 24 | 24 | 0.500000 | Z | 16 (5) |
| 5 | 100 | 100 | 0.562500 | Z | 64 (6) |
| 6 | 405 | 432 | 0.687500 | O | 340 (6) |
| 7 | 1630 | 1754 | 0.712891 | O | 1408 (7) |
| 8 | 6542 | 7165 | 0.749268 | O | 5632 (8) |
| 9 | 26197 | 28800 | 0.757812 | O | — |
| 10 | 104828 | 115767 | 0.766464 | O | — |
| 11 | 419385 | 464156 | 0.770615 | ? | — |
| 12 | 1677650 | 1859785 | 0.773629 | ? | — |
| 13 | 6710775 | 7451655 | 0.776613 | ? | — |
| 14 | 26843366 | 29822976 | 0.777588 | ? | — |
| 15 | 107373878 | 119296000 | 0.777649 | ? | — |
| 16 | 429496259 | 477206405 | 0.777732 | ? | — |
| 17 | 1717985036 | 1908840325 | 0.777746 | ? | — |
| 18 | 6871940144 | 7635450789 | 0.777767 | ? | — |
| 19 | 27487760576 | 30541855653 | 0.777770 | ? | — |
| 20 | 109951042304 | 122167779889 | 0.777775 | ? | — |

#### q = 5 (D8-Grenzwertuntergrenze 4/6 ≈ 0.666667)
| n | L (exakt) | N (zulässig) | δ(N) | Status | ca-tools min N (k) |
|---:|---:|---:|---:|:---:|---:|
| 2 | 1 | 1 | 0.000000 | Z | — |
| 3 | 5 | 5 | 0.000000 | Z | — |
| 4 | 40 | 40 | 0.600000 | Z | 25 (6) |
| 5 | 200 | 200 | 0.600000 | Z | 125 (6) |
| 6 | 1030 | 1125 | 0.800000 | O | 625 (6) |
| 7 | 5192 | 5790 | 0.852800 | ? | 4250 (7) |
| 8 | 26011 | 29842 | 0.909888 | ? | 25000 (8) |
| 9 | 130144 | 149745 | 0.916736 | ? | — |
| 10 | 650959 | 750031 | 0.920079 | ? | — |
| 11 | 3255005 | 3753212 | 0.921645 | ? | — |
| 12 | 16275691 | 18773417 | 0.922398 | ? | — |
| 13 | 81378455 | 93884440 | 0.922753 | ? | — |
| 14 | 406892275 | 469463696 | 0.922923 | ? | — |
| 15 | 2034461375 | 2347416752 | 0.923004 | ? | — |
| 16 | 10172306875 | 11737318017 | 0.923042 | ? | — |
| 17 | 50861534375 | 58687145935 | 0.923060 | ? | — |
| 18 | 254307671875 | 293437052786 | 0.923069 | ? | — |
| 19 | 1271538359375 | 1467188406417 | 0.923073 | ? | — |
| 20 | 6357691796875 | 7335949507142 | 0.923075 | ? | — |

**Auswertung:** q=3: 19/19 numerische Optimalitätsmeldungen bis n=20. q=4: 9/19, n=2,…,10. q=5: 5/19, n=2,…,6. q=2: 19/19 und alle exakt abgesichert. Für q=4,5 ist die vollständige geforderte exakte Lösung der invariant-optimalen Instanzen bis n=20 **nicht** erreicht. Insbesondere sind die großen N-Zahlen keine behaupteten Optima; sie sind exakt zulässige obere Werte. Alle N- und LP-Werte sowie die ausgewählten Typenmengen sind reproduzierbar; Anhang A enthält den Solver-Code, Anhang B die ausgewählten Typenmengen (als Typenindizes) unabhängig vom Solver. Letztere sind die maßgeblichen Zeugen für die Tabellenwerte, falls ein zeitbegrenzter Lauf nicht dasselbe Incumbent findet.

Der Verlauf liegt bei großen n deutlich oberhalb 0 und ist mit D8 vereinbar. Für q=3 ergibt n=20 einen numerisch optimal gemeldeten relativen Überschuss von rund 0,740; q=4,5 haben die bekannten Summenbasen als uniforme obere Schranken (7/9 bzw. 12/13 für δ^inv). Das ist kein Beweis der exakten Grenzwerte der invarianten Klasse. Die kleinen optimal gemeldeten Werte sind meist klar schlechter als die entsprechenden allgemeinen Tabellenwerte. Keine Verbesserung unter ca-tools in diesen geprüften Zellen.

### (O3) Formeln in der invarianten Klasse (Herleitung / bekannte D6-Konstruktion)

Für alle n: D4/D6 mit bekannten Labelmengen L in Z/M, so dass L+L=Z/M, liefert eine invariante Typenmenge (wähle die kleinste Restklasse von \(\sum_a L_a c_a\) modulo M). Im Code geprüft: (q,M,L)=(2,3,{0,1}), (3,5,{0,1,2}), (4,9,{0,1,3,4}), (5,13,{0,1,2,6,9}). Damit δ^inv≤q²/M−1 gleich 1/3,4/5,7/9,12/13. Die Größen der einzelnen Fasern lassen sich über die Multinomialgewichte oder eine q-äre Faltung exakt bestimmen. Dies ist die bereits bekannte uniforme Formel, keine neue Gleichheit für das Optimum von O1. Wegen D8 kann eine noch bessere invariante Formel U nicht erreichen. Nach der neuen Rang-Konstruktion ist weitere Typen-Optimierung keine notwendige Forschungsbaustelle.

## 3. S2 – Projektive Rang-Konstruktion

### 3.1. Warum zunächst die gewöhnlichen Produktansätze nicht genügten

Ein allgemeines nichtkommutatives Analogon von D4 wäre: G eine endliche Gruppe, L⊂G mit |L|=q, und LgL=G für jedes g∈G. Dann ist jede Produktfaser \(\{(a_1,…,a_n)\in L^n:a_1\cdots a_n=h\}\) eine 2-Flächen-Transversale: Fixiere die Wörter vor, zwischen und nach den beiden freien Stellen, dann bleibt die Gleichung a g b=h' für zwei freie Buchstaben a,b. Die kleinste Faser hat höchstens ⌊q^n/|G|⌋ Wörter. Der Ansatz wäre außerhalb der invarianten Klasse, wenn L nicht kommutiert.

Ein kurzer exakter Suchlauf über ausgewählte Gruppen und dihedrale Permutationswirkungen für q=3,4,5 (einige zusätzliche q=6-Kontrollen) fand keinen Zeugen mit mehr als q(q+1)/2 Zuständen. Das ist keine Exhaustion aller Gruppen/Automaten. Ein echtes Hindernis gilt für ungerade |G|: Die Quadratabbildung x↦x² ist bijektiv (Gruppenexponent ungerade). Für jedes g muss es a,b∈L mit a g b=g^{-1} geben. Mit x=g b ist dies gleichwertig zu x²=a^{-1}b. Für ein geordnetes Paar (a,b) gibt es daher höchstens ein g. Wenn (a g)(b g)=1, gilt auch (b g)(a g)=1; die Paare (a,b),(b,a) liefern dasselbe g. Die q(q+1)/2 ungeordneten Paare mit Wiederholung müssen alle g abdecken. Also |G|≤q(q+1)/2 für ungerade |G|. Diese Produktklassen-Beobachtung ist getrennt von O4; sie wird für das Hauptergebnis nicht gebraucht. Die frühere Gruppenrechnung ist im Anhang dokumentiert. Keine weitere Optimierung der Produktklasse.

### (O4) Satz – universelle 2-Flächen-Transversale aus projektiven Symbolmengen (Herleitung C)

**Voraussetzungen.** s≥2 Primzahlpotenz, Q eine Symbolmenge mit q=s+1 Elementen, n=t+2≥2. Arbeite über K=F_s. Der Alphabetparameter q ist **nicht** die Körperordnung; er ist um eins größer. Identifiziere die Symbole bijektiv mit den eindimensionalen Unterräumen von K², wähle für jedes Symbol a einen festen von null verschiedenen Repräsentanten u_a∈K². Es gibt genau s+1 solcher Unterräume, denn (s²−1)/(s−1)=s+1. Explizit: u_a=(1,a) für a∈K und u_∞=(0,1).

Wähle für jede Koordinate i∈[n] eine lineare Abbildung

$$T_i:K^2\longrightarrow K^{n+1}.$$

Die Abbildungen sind **beliebig**, nicht notwendig injektiv und nicht notwendig gleich. Setze für ein Wort a=(a_1,…,a_n) die n Spaltenvektoren v_i=T_i(u_{a_i}) und definiere die Menge

$$A(T_1,…,T_n)=\{a\in Q^n:\operatorname{rank}_K(v_1,…,v_n)<n\}.\tag{O4a}$$

Die Bedingung hängt nicht von der Wahl der von null verschiedenen Repräsentanten ab, da jede Änderung eines Repräsentanten nur mit einem invertierbaren Skalar multipliziert. Wörter werden als verschiedene Elemente von Q^n gezählt; keine Mehrfachzählung.

**Behauptung 1.** Für jede Wahl der T_i trifft A jede Koordinaten-2-Fläche.

**Beweis.** Fixiere zwei freie Koordinaten i,j, i≠j, sowie beliebige Symbole in den übrigen n−2 Stellen. Sei W der Spann der dadurch festgelegten n−2 Vektoren in K^{n+1}.

Fall I: dim W<n−2. Dann erhöhen die beiden zusätzlichen Spalten den Rang zusammen höchstens um zwei; der Gesamtrang bleibt <n. Jedes der q² Wörter dieser Fläche gehört zu A.

Fall II: dim W=n−2. Der Quotient V=K^{n+1}/W hat Dimension 3. Die beiden Abbildungen nach Quotientierung seien

$$\bar T_i,\bar T_j:K^2\longrightarrow V.$$

- Ist etwa \(\bar T_i\) nicht injektiv, so enthält ihr Kern einen eindimensionalen Unterraum. Unter den q verfügbaren Symbolen gibt es den zugehörigen Repräsentanten u_a. Damit liegt T_i(u_a) in W. Der Gesamtrang ist höchstens dim W+1=n−1, unabhängig von der Wahl des zweiten freien Symbols. Dasselbe gilt, wenn \(\bar T_j\) nicht injektiv ist. Nullabbildungen sind eingeschlossen.
- Sind beide injektiv, so sind ihre Bilder zweidimensionale Unterräume U_i,U_j von V. Weil dim V=3,

$$\dim(U_i\cap U_j)\ge\dim U_i+\dim U_j-\dim V=1.$$

Wähle z≠0 in U_i∩U_j. Für jedes der beiden Bilder besitzt z ein Urbild ungleich null in K². Die beiden eindimensionalen Urbildräume sind unter den Symbolen verfügbar; wähle genau diese beiden Symbole a,b. Ihre Bilder im Quotienten sind nicht null und jeweils skalare Vielfache von z, somit linear abhängig. Die n Spalten haben Gesamtrang höchstens dim W+1=n−1. Also gehört das so vervollständigte Wort zu A.

Die Fälle sind vollständig. Jede 2-Fläche hat mindestens einen Zeugen. Es wurden keine Zufallsannahmen, keine Annahme über die Lage der freien Stellen und keine Annahme über die gegenseitige Stellung der T_i verwendet. ∎ (Herleitung C, Abnahme ausstehend)

**Geometrischer Kern:** Für q=s+1 liefert jede freie Koordinate **sämtliche projektiven Richtungen eines 2-dimensionalen Raums**. In der 3-dimensionalen Quotientengeometrie müssen sich die beiden projektiven Geraden schneiden (oder ein Bild hat Kern). Die Aufnahmebedingung ist lineare Abhängigkeit der n gewählten Vektoren, nicht eine lineare Code-Gleichung auf den q-ären Symbolen. Die Methode fällt daher nicht unter D7 (Vereinigung weniger affiner Rang-2-Codes über F_q) und setzt keinen Körper F_q voraus.

**Behauptung 2 (Größe).** Es existieren T_i mit

$$|A(T_1,…,T_n)|\le\left\lfloor q^n p_n(s)\right\rfloor,\qquad p_n(s)=1-\prod_{h=2}^{n+1}(1-s^{-h}).\tag{O4b}$$

**Beweis.** Ziehe die T_i unabhängig und gleichverteilt aus allen linearen Abbildungen K²→K^{n+1}, also wähle die Einträge jeder (n+1)×2-Matrix unabhängig und uniform in K. Für ein festes Wort a ist u_{a_i}≠0. Die Auswertungsabbildung \(T\mapsto T(u_{a_i})\) auf K^{n+1} ist surjektiv und linear; jede Faser hat dieselbe Größe s^{n+1}. Folglich sind v_i=T_i(u_{a_i}) für dieses feste Wort unabhängige gleichverteilte Vektoren in K^{n+1}, einschließlich der Nullvektoren. Es werden **keine** nicht vorhandenen Unabhängigkeiten zwischen verschiedenen Wörtern vorausgesetzt.

Die Wahrscheinlichkeit, dass n solche Vektoren linear unabhängig sind, ist

$$\prod_{r=0}^{n-1}\frac{s^{n+1}-s^r}{s^{n+1}}=\prod_{r=0}^{n-1}(1-s^{r-n-1})=\prod_{h=2}^{n+1}(1-s^{-h}).$$

Erklärung des Produkts: Bedingt auf Unabhängigkeit der ersten r Vektoren hat deren Spann s^r Elemente. Der nächste Vektor ist uniform auf s^{n+1} Elementen, trifft den Spann daher mit Wahrscheinlichkeit s^{r-n-1}. Subtraktion von 1 ergibt p_n(s), die Wahrscheinlichkeit, dass das feste Wort zu A gehört. Linearität des Erwartungswertes über alle q^n Wörter ergibt

$$\mathbb E|A(T_1,…,T_n)|=q^n p_n(s).$$

Mindestens eine Wahl der T_i hat |A| höchstens den Erwartungswert; wegen Ganzzahligkeit höchstens dessen Abrundung. Behauptung 1 garantiert unabhängig von dieser Wahl die Überdeckung. Damit folgt O4 für alle n=t+2. ∎

**Wichtig:** Das ist ein Existenzsatz mit expliziter Bauart und universeller Überdeckungsgarantie, kein probabilistischer Satz, der möglicherweise Überdeckungslücken lässt. Er behauptet keinen polynomiellen Algorithmus, der die günstigste Wahl der T_i findet, und keine verschachtelte Wahl desselben T über alle Dimensionen. Für jedes einzelne n genügt die Mittelung. Exhaustion der endlich vielen Matrizen wäre ein (teurer) deterministischer Algorithmus; für die beiden Beispiele genügte eine feste Seed-Wahl. D1 erlaubt dann den Grenzübergang; eine rekursive Tower-Struktur ist nicht nötig.

### (O5) Folgerung für γ und das Teilziel (Herleitung C)

Für Zahlen x_h∈[0,1] gilt elementar 1−∏(1−x_h)≤∑x_h, etwa per Induktion oder Vereinigungsabschätzung. Hier

$$p_n(s)\le\sum_{h=2}^{n+1}s^{-h}\le\sum_{h=2}^{\infty}s^{-h}=\frac1{s(s-1)}.$$

Damit aus O4, nach Division durch q^{n−2}=q^t,

$$\frac{CAN(t,t+2,q)-q^t}{q^t}\le q^2 p_{t+2}(s)-1\le\frac{(s+1)^2}{s(s-1)}-1=\frac{3s+1}{s(s-1)}.$$

Die Schranke ist unabhängig von n. Die Produkte konvergieren (und sind positiv, da die Summen konvergieren; für die Ungleichung genügt ihre monotone Konvergenz). D1 liefert den existierenden Grenzwert δ_t→γ(q). Also

$$\gamma(q)\le(s+1)^2\left(1-\prod_{h=2}^{\infty}(1-s^{-h})\right)-1\le\frac{3s+1}{s(s-1)}.$$

Für q=s+1 gilt \((3s+1)/(s(s-1))=3/q+O(1/q^2)\) (z. B. aus rationaler Division). Sogar die endliche Produktform hat diese führende obere Konstante; wir optimieren sie in diesem Auftrag nicht. Für unendlich viele q, etwa q=2^m+1 oder q=p+1 mit p prim, folgt O(1/q). Äquivalent: für diese q und **jedes** t ist Δ(t,t+2,q)=O(q^{t−1}) mit absoluter Konstante. Dies ist genau U des Auftrags.

**Teilziel:** Für den Primkörper F_7 ist s=7, q=8. Dann

$$\gamma(8)\le\frac{3\cdot7+1}{7\cdot6}=\frac{11}{21}<\frac79=\frac{q-1}{q+1}.$$

Die rechte Seite ist die D8-Untergrenze für die vollständig invariante Klasse. Es gibt folglich außerhalb jener Klasse eine für beliebige t gültige bessere Obergrenze. Das beweist nicht, dass jedes einzelne A(T) nicht invariant ist; für hinreichend große t muss aber jede Wahl, die die O5-Dichte erreicht, die D8-Schranke für invariante Mengen unterschreiten. Die tatsächlichen beiden Beispiele zeigen die Nichtinvarianz zudem durch konkrete Vertauschungszeugen (§4).

### (O6) Qualitative Folgerung für alle Alphabete (Herleitung C; kein weiterer Konstruktionsangriff)

Dieselbe Bauart funktioniert sogar für jedes q≥s+1: Man wähle eine surjektive Zuordnung der q Symbole auf alle s+1 projektiven Punkte von K², mit ggf. mehreren Symbolen pro Punkt. Alle zugeordneten Repräsentanten sind weiterhin ≠0. Die Überdeckung im Beweis O4a bleibt erhalten, weil jedes benötigte Symbolurbild mindestens ein verfügbares Symbol besitzt. Für jedes feste q-äre Wort ist die Verteilung seiner n Vektoren unverändert uniform und unabhängig; die Anzahl der Wörter ist jetzt q^n. Somit

$$\gamma(q)\le q^2 p_\infty(s)-1\le\frac{q^2}{s(s-1)}-1\qquad (s+1\le q).\tag{O6}$$

Dies ist keine Fusion eines CA mit größerem Alphabet und kein Vergleich der Zeilenzahlen unter Alphabetverkleinerung: es ist eine direkte Konstruktion auf q Symbolen mit wiederholten Labels. Wähle für q≥3 den größten Primzahlwert s≤q−1. Der Primzahlsatz impliziert s/q→1: für jedes feste ε>0 liegen bei genügend großem q Primzahlen zwischen (1−ε)q und q−1, da die Differenz der entsprechenden Primzahlzählfunktionen asymptotisch positiv und unbeschränkt ist. Daher liefert O6 γ(q)≤o(1), und γ(q)≥0 ist trivial. Folglich γ(q)→0 für **alle** ganzzahligen q→∞. Die Aussage verwendet den klassischen Primzahlsatz, nicht eine neue Primzahllückenabschätzung. U mit O(1/q) für alle q folgt daraus nicht. Kein weiterer Exponentenangriff in O6.

## 4. Rechnungen, unabhängige Kontrollen, Tabellenvergleich

### 4.1. Numerische Größenordnung aus der exakten Produktform

Für die Anzeige kann p_∞ durch die Teilprodukte bis h=20 rational eingeschlossen werden. Setze p^{(20)}=1−∏_{h=2}^{20}(1−s^{-h}). Dann

$$p^{(20)}\le p_\infty(s)\le p^{(20)}+\frac{s^{-20}}{s-1}.$$

Beide Grenzen rational, mit dem Produktargument oben. Die Dezimalanzeige der rechten Grenze ist nur gerundet; die maßgebliche rigorose einfache Schranke ist die letzte Spalte.

| s | q=s+1 | q²·p_∞(s)−1 (obere Produktabschätzung, gerundet) | D8-Untergrenze der invarianten Klasse | einfache Obergrenze O5 |
|---:|---:|---:|---:|---:|
| 2 | 3 | 2.801817914 | 0.500000 | 7/2 = 3.500000 |
| 3 | 4 | 1.556974130 | 0.600000 | 5/3 = 1.666667 |
| 4 | 5 | 1.048748763 | 0.666667 | 13/12 = 1.083333 |
| 5 | 6 | 0.785024186 | 0.714286 | 4/5 = 0.800000 |
| 7 | 8 | 0.519276271 | 0.777778 | 11/21 = 0.523810 |
| 8 | 9 | 0.443559375 | 0.800000 | 25/56 = 0.446429 |
| 9 | 10 | 0.386960171 | 0.818182 | 7/18 = 0.388889 |
| 11 | 12 | 0.308099241 | 0.846154 | 17/55 = 0.309091 |
| 13 | 14 | 0.255834997 | 0.866667 | 10/39 = 0.256410 |
| 16 | 17 | 0.203871532 | 0.888889 | 49/240 = 0.204167 |
| 19 | 20 | 0.169419652 | 0.904762 | 29/171 = 0.169591 |
| 25 | 26 | 0.126594445 | 0.925926 | 19/150 = 0.126667 |
| 31 | 32 | 0.101038270 | 0.939394 | 47/465 = 0.101075 |
| 101 | 102 | 0.030098010 | 0.980583 | 76/2525 = 0.030099 |

Für kleine q kann die neue Konstruktion schlechter sein als D6/D5 oder die Tabelle. Der Durchbruch ist der uniforme q→∞-Verlauf, nicht die Qualität bei q=3,4,5. Die Zeile q=2 ist keine Instanz des Feldparameters s=q−1; dort bleibt die bekannte exakte γ(2)=1/3. q=3: keine behauptete Verbesserung über die Literaturuntergrenze 2/9 durch diese Obergrenze. Es entsteht kein Konflikt mit den Positivkontrollen.

### 4.2. Tatsächlich erzeugte Rang-Arrays (Rechnung)

Primkörper F_7, q=8. Die q Symbole sind 0,…,7; die ersten sieben entsprechen (1,a), das letzte (0,1). Python `random.Random(1000)` liefert die Einträge der n Paare von Spaltenvektoren in der im Code festgelegten Reihenfolge. Für beide n war bereits Seed 1000 unter der exakten Erwartungswert-Abrundung. Die Auswahl der aufgenommenen Wörter erfolgte durch inkrementelle modulare Gauß-Elimination mit Präfix-Abbruch: Sobald ausgewählte Vektoren abhängig sind, sind alle Erweiterungen abhängig. Zusätzlich wurde der Rang jedes ausgegebenen Wortes durch eine getrennte gewöhnliche Gauß-Elimination nachgeprüft. Eine unabhängige Vollständigkeitsprüfung des Generators als *exakt dieselbe* Rangmenge auf allen ausgeschlossenen Wörtern ist nicht notwendig für Überdeckung oder Größe; diese werden vollständig geprüft.

Die zwei **unabhängigen Überdeckungsprüfungen**:

1. Python: für jede Menge der n−2 festen Koordinaten bilde die Menge der tatsächlich vorkommenden Tupel; ihre Größe muss q^{n−2} sein. Wortlängen, Wertebereich und Eindeutigkeit geprüft.
2. Separates C++17-Programm: lese die ausgegebenen Wörter, markiere ihre Positionen im vollständigen q-ären Würfel und durchlaufe **jede** 2-Fläche mit allen q² möglichen Punkten. Kein Aufruf der Rang- oder Python-Projektionsroutine. Prüft Wertebereich und Eindeutigkeit nochmals.

Beide Vollprüfungen bestanden. Textformat SHA: Dezimalzahlen, ein Leerzeichen zwischen Symbolen, LF nach jeder Zeile, ASCII, lexikographische Reihenfolge. Die folgenden Prüfsummen gehören zu den tatsächlich im Lauf geschriebenen Dateien (nicht zu einer angenommenen künftigen Datei).

| (t,k,q) | N konkret | O4-Erwartungsgrenze | D5-Obergrenze | ca-tools min N (k der Quelle) | geprüfte Flächen |
|---|---:|---:|---:|---:|---:|
| (3,5,8) | 680 | 777 | 1638 | 512 (10) | 5120 |
| (4,6,8) | 5916 | 6222 | 13107 | 4096 (9) | 61440 |

- `(t,k,q)=(3,5,8)`, SHA-256 `11742ac222013b5ad6e90c54e8df95607087419fb49d3565b92d67b5c72805a4`. Seed `1000`. Vertauschungszeuge (0-basierte Spalten): `[0, 0, 0, 0, 6]` ist enthalten; nach Tausch von Spalten 0 und 4 entsteht `[6, 0, 0, 0, 0]`, nicht enthalten. Damit nicht S_n-invariant.

- `(t,k,q)=(4,6,8)`, SHA-256 `278cba3f7a8d85556da6179d616c66922c28588459f4d46550f65ebb7324ead6`. Seed `1000`. Vertauschungszeuge (0-basierte Spalten): `[0, 0, 0, 0, 6, 6]` ist enthalten; nach Tausch von Spalten 0 und 4 entsteht `[6, 0, 0, 0, 0, 6]`, nicht enthalten. Damit nicht S_n-invariant.

Die exakten Matrix-Spaltenpaare aus dem Lauf (Reproduktion auch unabhängig von der RNG-Implementierung):

```json
{"s":7,"n":5,"maps":[[[6,3,5,6,0,3],[2,0,3,1,4,3]],[[1,1,5,1,2,5],[3,1,5,5,2,1]],[[6,3,1,0,5,5],[3,1,3,5,5,3]],[[5,1,0,6,6,4],[3,5,6,6,1,4]],[[1,5,5,0,2,1],[2,0,0,2,6,0]]]}
{"s":7,"n":6,"maps":[[[6,3,5,6,0,3,2],[0,3,1,4,3,1,1]],[[5,1,2,5,3,1,5],[5,2,1,6,3,1,0]],[[5,5,3,1,3,5,5],[3,5,1,0,6,6,4]],[[3,5,6,6,1,4,1],[5,5,0,2,1,2,0]],[[0,2,6,0,5,6,2],[2,4,6,6,4,0,1]],[[2,3,2,5,1,1,2],[4,3,6,0,2,3,3]]]}
```

**Negativkontrolle** am ersten Rang-Array: entferne genau das Wort (0,0,1,3,3), dessen Projektion auf die letzten drei Stellen nur einmal vorkam. Python verwirft mit fehlender Projektion bei freien Spalten (0,1); C++ meldet `MISS 0 1 13888`, Exit-Code 5. Dadurch ist auch ein absichtlich beschädigter Zeuge nicht durch die Prüfer gelangt. Keine Aussage über die Größe eines minimalen Arrays in diesen Zellen.

### 4.3. Tatsächlich erzeugte Typen-Arrays (Rechnung)

Zusätzlich je zwei Typenlösungen für q=2,3,4,5 vollständig ausgerollt. Sie stammen aus den in §2.2 angegebenen Solver-Ergebnissen. Dieselben voneinander getrennten Python-Projektions- und C++-Flächenverifikatoren: alle bestanden. N exakt, Größe aus der Summe der Multinomialgewichte und aus der Zahl tatsächlich erzeugter Wörter abgeglichen. Der folgende Typensatz enthält sämtliche gewählten Typen und bestimmt das Array ohne Solver eindeutig.

| (t,k,q) | N | D5 | ca-tools min N (k) | SHA-256 | geprüfte Flächen |
|---|---:|---:|---:|---|---:|
| (2,4,2) | 5 | 8 | 5 (4) | `86fae041a12b8bf51cd436064017765e8759c20639d73fecf12d20a5b87f758f` | 24 |
| (3,5,2) | 10 | 16 | 10 (5) | `fa048d2c03b1d181c322b11504b2d612c70f97ea6ffd95369bb7dfd5684cc8d1` | 80 |
| (3,5,3) | 40 | 60 | 33 (6) | `f270b4d9a063f5a35874f348e22eb7a921707ce56551eec017e816a6c295b024` | 270 |
| (4,6,3) | 126 | 182 | 111 (6) | `404d394720bc9ac005c4be289e3d32bb238ea2b6fe228e744f9200d9dc867a16` | 1215 |
| (3,5,4) | 100 | 170 | 64 (6) | `dd88e5c84946a7c5c598bac01883785b848a93bb3b55ffc822321e4f10b5b6c0` | 640 |
| (4,6,4) | 432 | 682 | 340 (6) | `772a23e1b9e23598eb8bc116809a0b6b37de0638c75bd9c56003803a3a2e991b` | 3840 |
| (3,5,5) | 200 | 347 | 125 (6) | `2feca989d8cd8b2db4aa7572a097b7b76a95ef507f4ed66b9bd487facd8d194a` | 1250 |
| (4,6,5) | 1125 | 1736 | 625 (6) | `938c61ec60dc069c7b67840e482042e14cf2300246406e255bb92e7d7b710984` | 9375 |

Exakte Typenlisten der ausgerollten Zeugen:

```json
{"q":2,"n":4,"types":[[0,4],[3,1]]}
{"q":2,"n":5,"types":[[1,4],[4,1]]}
{"q":3,"n":5,"types":[[0,4,1],[1,1,3],[1,4,0],[4,0,1],[4,1,0]]}
{"q":3,"n":6,"types":[[0,1,5],[1,3,2],[2,0,4],[2,4,0],[4,1,1]]}
{"q":4,"n":5,"types":[[0,0,2,3],[0,3,1,1],[1,1,0,3],[1,1,3,0],[2,3,0,0],[3,0,1,1]]}
{"q":4,"n":6,"types":[[0,0,4,2],[0,2,1,3],[0,2,4,0],[1,0,1,4],[1,0,5,0],[1,3,0,2],[1,4,1,0],[2,1,2,1],[4,0,0,2],[4,2,0,0],[5,0,1,0]]}
{"q":5,"n":5,"types":[[0,0,1,1,3],[0,1,1,3,0],[0,1,3,0,1],[0,3,0,1,1],[1,0,0,3,1],[1,0,3,1,0],[1,1,0,0,3],[1,3,1,0,0],[3,0,1,0,1],[3,1,0,1,0]]}
{"q":5,"n":6,"types":[[0,0,0,4,2],[0,0,4,0,2],[0,1,1,0,4],[0,1,2,2,1],[0,2,0,4,0],[0,4,1,0,1],[0,4,1,1,0],[1,0,1,1,3],[1,0,4,0,1],[1,1,1,3,0],[1,2,0,1,2],[1,2,3,0,0],[2,0,3,1,0],[2,4,0,0,0],[3,0,0,2,1],[3,1,1,0,1],[4,0,0,0,2],[4,1,0,1,0]]}
```

### 4.4. Meldung unter ca-tools / keine Einreichung

Keine der tatsächlich erzeugten Zellen liegt unter dem jeweils besten Tabellenwert (einschließlich Spaltenstreichung aus größerem k). Die beiden Rang-Arrays für q=8 sind klar größer als die bekannten orthogonalen Arrays bei diesen kleinen Stärken; sie dienen ausschließlich als prüfbare Instanzen des uniformen Satzes. Auch bei den 57 Typenlösungen für q=3,4,5 liegt keine der 15 Instanzen mit passenden Tabellenvergleichswerten unter der Tabelle. Für die übrigen 42 Instanzen fehlt ein solcher Vergleichswert. Gleichstand bei den binären Kontrollen ist erwartungsgemäß.

Zusätzlich exakter Abgleich von O4 mit **allen 65** in `ca_frame.csv` am fixierten Commit vorhandenen Paaren (t,q) mit t≥2, q−1 Primzahlpotenz und mindestens einem Eintrag k≥t+2 (nur Zeilenzahlen, die als ganze Zahlen sicher dargestellt sind): kein O4-Wert liegt strikt unter dem Minimum der zugehörigen Tabellenwerte. Diese Aussage betrifft diesen Tabellenstand und diese Formel, nicht jede mögliche Wahl der T_i. O4 ist eine Existenzschranke, kein Verifier-Nachweis für alle 65 Zellen. Keine neuen Meldungen nach außen, auch keine Meldung von noch ungesicherten Kandidaten. Der genaue Vergleichscode steht im Anhang.

## 5. S3 – kurze Einordnung nach Erreichen von U (Einschätzung D)

- R3 große t: Für unendlich viele q (q−1 Primzahlpotenz) ist jetzt die **wahre Ordnung der Grenzdichte** aus den beiden Seiten bestimmt, sofern O4 die Gegenlese besteht. Untergrenze K3D (B): (121/120−o(1))/q, Obergrenze O5 (C): (3+o(1))/q. Die verbleibende Lücke ist auf dieser Folge ein konstanter Faktor, nicht mehr ein Faktor q. Für Folgen t=t(q) mit t/q→∞ gilt aus D9/D10 bereits die Untergrenze (1−o(1))q^{t−1}, während O4 die obere Ordnung q^{t−1} für alle t liefert. Daher dieselbe Ordnung für diesen gemeinsamen Grenzübergang entlang q=s+1. Bei t=q (B2) ist die untere Ordnung weiterhin q^{t−2}; keine Gleichheit bei jeder Stärke behauptet.
- Für alle q folgt mit Primzahlsatz aus O6 zumindest γ(q)→0. Damit ist die alternative Vermutung einer positiven von q unabhängigen unteren Konstante für alle hinreichend großen q ausgeschlossen, nicht nur durch eine einzelne kleine Ordnung widerlegt. Offen bleibt die uniforme obere Ordnung O(1/q) für q, die nicht s+1 sind. Ebenso offen bleiben genaue Leitkonstanten, explizite effiziente Auswahl der T_i, endliche Zelloptima und die Neuheit.
- Die Schranke benutzt die zufällige lineare Rangdefizienz als globales strukturelles Ereignis, nicht voneinander unabhängige zufällige Punkte. Dies erklärt, warum die unabhängige Punktwahl aus §2.3 und die vollständig invariante Summenklasse nicht ausreichen. Eine künftige untere Schranke muss gegen diese echte Bauart getestet werden. Insbesondere kann eine angestrebte allgemeine γ(q)≫1/q nicht mehr stimmen, sofern O4 abgenommen wird.
- Keine Übertragung auf R1/R2 behauptet. Keine Jagd nach einem besseren Vorfaktor. Das Hauptziel des Auftrags ist erreicht; offener S1-Rechenbestand ist dem Hauptziel untergeordnet.

### Vorschlag zur Tafel (erst nach Claude-Abnahme)

| R3-Zeile | einzutragender Kandidat | Beleg bis Abnahme |
|---|---|---|
| Obergrenze, alle t | q=s+1, s Primzahlpotenz: `CAN(t,t+2,q) ≤ floor(q^(t+2) [1−∏_{h=2}^{t+3}(1−s^(−h))])`, `γ(q) ≤ (3s+1)/(s(s−1))` | C, O4/O5 |
| Ordnung der Grenzdichte | entlang q=s+1: `γ(q)=Θ(1/q)`, mit K3D-Untergrenze B | C für neue Oberseite |
| Außerhalb der invarianten Klasse | `γ(8) ≤ 11/21 < 7/9` | C |
| Allgemeine Alphabete | O6 mit s≤q−1; Primzahlsatz ⇒ `γ(q)→0`, O(1/q) für alle q offen | C |

## 6. Prüfliste für Claude (Abnahme getrennt)

1. O1: Orbitargument (ganze Typen), alle q(q+1)/2 Erweiterungen, Multinomialgewicht, n=2,3, binäre Formel und Symbolschnittmonotonie für die invariante Klasse. Unterschied zwischen exaktem ILP-Modell und numerisch bestätigtem Optimum. Kein globaler CAN-Bound aus einem nur invarianten Optimum.
2. S1: Typenindex-Rekonstruktion aus Anhang B, exakte Überdeckungsprüfung, alle 19 binären Werte; LP-Dualprüfung mit Rundungsrichtung und Faktor; Symmetriezeilen schneiden nur Symbolorbitrepräsentanten ab. q=4,5: offene Fälle nicht als exakte Optima eintragen. Prüfsummen der acht ausgerollten Typen-Arrays. Keine rationalen B&B-Zertifikate vorhanden.
3. **O4a (entscheidend):** Für jede feste 2-Fläche ist W entweder schon abhängig oder dim W=n−2; im zweiten Fall Quotientdimension genau 3. Bei nichtinjektiver Quotientenabbildung ist ein nichtnuller Kernvektor als Symbolrichtung vorhanden. Bei beiden injektiven Abbildungen liegt eine nichtnuller Schnittvektor der zweidimensionalen Bildräume vor, dessen Urbildrichtungen beide als Symbole verfügbar sind. Der Gesamtrang muss <n (nicht <n+1) sein. Dies funktioniert für alle n und beliebige Positionen. q=s+1, nicht F_q. Keine versteckte Annahme an T_i, keine Verwechslung von festen und freien Symbolen.
4. **O4b (entscheidend):** Bei uniformen Matrizen und einem fest gewählten nichtnullen u ist T_i(u) uniform in F_s^{n+1}, einschließlich Null. Unabhängigkeit nur über i, nicht über Wörter; Linearität des Erwartungswertes genügt. Produkt der n bedingten Unabhängigkeitswahrscheinlichkeiten beginnt bei Exponent n+1 und endet bei 2. Existenz einer ganzzahligen Größe ≤ floor(Erwartungswert). Kein Zufallsfehler in der Überdeckung.
5. O5: Index n=t+2, Produkt bis h=t+3; Division durch q^t erzeugt genau q²; Summe h≥2 =1/[s(s−1)]; δ≤(3s+1)/(s(s−1)); γ-Grenzwert aus D1; Beispiel q=8 exakt 11/21<7/9. Quantoren: jede Stärke einzeln, gleiche Bauart, keine Forderung einer einzigen verschachtelten Matrizenfolge. Abgleich mit K3D und Unterscheidung Grenzdichte / endliche Stärke.
6. O6: Surjektive Symbolzuordnung mit wiederholten Labels beeinträchtigt nicht die Überdeckung; jedes feste Wort weiterhin uniform. Primzahlsatz liefert nur relative Primzahlannäherung, kein uniformes O(1/q) für beliebiges q. Diese Zusatzfolgerung separat prüfen.
7. Code: beide Rang-Beispiele mit SHA, vollständige Überdeckung auf beiden Wegen, NEG; die Generator- und Prüfroutinen getrennt ansehen. Rang-Konstruktion mathematisch unabhängig von allen numerischen ILPs und Gruppensuchen. D5- und Tabellenvergleiche aus genauem Commit. Keine Einreichung.
8. Neuheit: Ellis–Ivan–Leader als tatsächliche methodische Anregung, relevante HTML-Abschnitte gelesen. Weitere Abgrenzung zu Literatur über Vektor-/Matroid-Konstruktionen und hochstarke CAs vor jeder Veröffentlichung. Volltextliteratur nicht vollständig gelesen. Kein Neuheitsurteil durch den Entwickler.

**Status bleibt C.** Kein weiterer Durchgang. Die offenen ILPs und die Literaturabgrenzung dürfen nicht mit einem Fehler im eigentlichen Satz O4 gleichgesetzt werden; sie sind getrennte offene Aufgaben.

---

## Anhang A – ausgeführter Python-Code für S1

SciPy-Version im Lauf 1.17.0. Der erste Lauf (`typ.py`) wurde je q mit `python typ.py q 2 > q{q}.jsonl` gestartet, q=2,3,4,5. Danach `refine.py` je q, gleiche ILP-Instanzen. Der ursprüngliche absolute Arbeitsordner `/mnt/data/r3oben_work` ist im Code der Reproduktion durch den eigenen Arbeitsordner ersetzbar. Die Rechenzeitlimits können solver-/hardwareabhängig zu anderen Incumbents führen; Anhang B enthält die **tatsächlich erhaltenen Zeugen**. Die Richtigkeit der oberen Werte hängt nicht von einer Wiederholung der numerischen Suche ab.

### `typ.py`
```python
import math,sys,json
import numpy as np
from scipy.optimize import milp,Bounds,LinearConstraint
from scipy.sparse import coo_matrix

def types(n,q):
 if q==1:
  yield (n,);return
 for a in range(n+1):
  for b in types(n-a,q-1):yield (a,)+b

def solve(q,n,seconds):
 cs=list(types(n,q)); ids={c:i for i,c in enumerate(cs)}; ws=[math.factorial(n)//math.prod(math.factorial(x) for x in c) for c in cs]; ps=list(types(n-2,q)); steps=list(types(2,q)); I=[];J=[]
 for i,p in enumerate(ps):
  for s in steps:I.append(i);J.append(ids[tuple(x+y for x,y in zip(p,s))])
 M=coo_matrix((np.ones(len(I)),(I,J)),shape=(len(ps),len(cs))).tocsc()
 best=min((sum(ws[i] for i in sel),sel) for g in range(2*q-1) for sel in [[i for i,c in enumerate(cs) if sum(a*x for a,x in enumerate(c))%(2*q-1)==g]])
 scale=max(1,max(ws)/1e9);c=np.array(ws,dtype=float)/scale
 res=milp(c,integrality=np.ones(len(cs)),bounds=Bounds(0,1),constraints=LinearConstraint(M,1,np.inf),options={'time_limit':seconds,'mip_rel_gap':0.0})
 if res.x is not None:
  sel=np.flatnonzero(res.x>0.5).tolist();z=np.zeros(len(cs));z[sel]=1
  if np.min(M@z)>=1:
   v=sum(ws[i] for i in sel)
   if v<best[0]:best=v,sel
 return dict(q=q,n=n,nt=len(cs),nc=len(ps),scale=scale,status=int(res.status),message=res.message,lb_scaled=(None if getattr(res,'mip_dual_bound',None) is None else res.mip_dual_bound*scale),N=best[0],selected=[cs[i] for i in best[1]],gap=getattr(res,'mip_gap',None))
if __name__=='__main__':
 q=int(sys.argv[1]);secs=float(sys.argv[2]);ns=list(map(int,sys.argv[3:])) or list(range(2,21))
 for n in ns:print(json.dumps(solve(q,n,secs)),flush=True)
```

### `refine.py`
```python
import json,sys,math
import numpy as np
from scipy.optimize import milp,linprog,Bounds,LinearConstraint
from scipy.sparse import coo_matrix,vstack,csr_matrix
from typ import types
from fractions import Fraction
BASE={2:(3,(0,1)),3:(5,(0,1,2)),4:(9,(0,1,3,4)),5:(13,(0,1,2,6,9))}

def solve(old,seconds):
 q,n=old['q'],old['n'];cs=list(types(n,q));ids={c:i for i,c in enumerate(cs)};ws=[math.factorial(n)//math.prod(math.factorial(x) for x in c) for c in cs];ps=list(types(n-2,q));steps=list(types(2,q));neighbors=[[ids[tuple(x+y for x,y in zip(p,s))] for s in steps] for p in ps];I=[i for i,row in enumerate(neighbors) for j in row];J=[j for row in neighbors for j in row];M=coo_matrix((np.ones(len(I)),(I,J)),shape=(len(ps),len(cs))).tocsc()
 assert sum(ws)==q**n
 def valid(sel):
  S=set(sel);return all(any(j in S for j in row) for row in neighbors)
 best=(old['N'],[ids[tuple(c)] for c in old['selected']]);assert valid(best[1]) and best[0]==sum(ws[i] for i in best[1]);mod,L=BASE[q];assert len({(a+b)%mod for a in L for b in L})==mod
 for g in range(mod):
  sel=[i for i,c in enumerate(cs) if sum(a*x for a,x in zip(L,c))%mod==g];assert valid(sel);v=sum(ws[i] for i in sel)
  if v<best[0]:best=v,sel
 scale=max(1,max(ws)/1e9);c=np.array(ws,dtype=float)/scale
 # Exact dual certificate for LP relaxation with denominator 1000. No upper bounds needed.
 lp=linprog(c,A_ub=-M,b_ub=-np.ones(len(ps)),bounds=(0,None),method='highs',options={'time_limit':min(10,seconds if seconds else 10)})
 dual_lb=q**(n-2);den=1000;cert=None
 if lp.success:
  us=[max(0,math.floor(float(-u)*scale*den)) for u in lp.ineqlin.marginals]
  sums=[0]*len(cs)
  for i,row in enumerate(neighbors):
   for j in row:sums[j]+=us[i]
  # uniform exact shrinking if a floating rounding overshoots a dual constraint
  fac=min([Fraction(1)]+[Fraction(w*den,a) for w,a in zip(ws,sums) if a>w*den]);us=[int(u*fac) for u in us]
  sums=[0]*len(cs)
  for i,row in enumerate(neighbors):
   for j in row:sums[j]+=us[i]
  assert all(a<=w*den for w,a in zip(ws,sums));dual_lb=max(dual_lb,(sum(us)+den-1)//den);cert=[sum(us),den]
 # keep old result if proven by solver; otherwise continue within same stage with an objective cutoff and symmetry-breaking scores
 status=old['status'];lb=old['lb_scaled'];gap=old['gap'];message=old['message']
 if status!=0 and seconds:
  sym=csr_matrix(np.array([[cc[i]-cc[i+1] for cc in cs] for i in range(q-1)],float));mat=vstack([M,sym,csr_matrix(c.reshape(1,-1))]).tocsc();low=np.r_[np.ones(len(ps)),np.zeros(q-1),-np.inf];up=np.r_[np.full(len(ps)+q-1,np.inf),best[0]/scale]
  res=milp(c,integrality=np.ones(len(cs)),bounds=Bounds(0,1),constraints=LinearConstraint(mat,low,up),options={'time_limit':seconds,'mip_rel_gap':0.0})
  status=int(res.status);message=res.message;gap=getattr(res,'mip_gap',None);lb=getattr(res,'mip_dual_bound',None);lb=None if lb is None else lb*scale
  if res.x is not None:
   sel=np.flatnonzero(res.x>0.5).tolist();v=sum(ws[i] for i in sel)
   if valid(sel) and v<=best[0]:best=v,sel
  if status==0 and (res.x is None or abs(best[0]/scale-res.fun)>1e-3):status=99
 # independently verify exact chosen types and objective
 assert valid(best[1]) and best[0]==sum(ws[i] for i in best[1]);assert best[0]>=dual_lb
 return dict(q=q,n=n,N=best[0],selected=[cs[i] for i in best[1]],status=status,message=message,lb_scaled=lb,gap=gap,lp_cert_lb=dual_lb,lp_cert_sum=cert,scale=scale)
if __name__=='__main__':
 q=int(sys.argv[1]);old=[json.loads(l) for l in open(f'/mnt/data/r3oben_work/q{q}.jsonl')]
 for r in old:
  sec=20 if q==3 or r['n']<=12 else 10
  print(json.dumps(solve(r,sec)),flush=True)
```

## Anhang B – tatsächlich erhaltene Typenzeugen aller 76 Instanzen

Zeilenformat JSON: `[q,n,N,status,lp_cert_lb,indices]`. `status=0`: numerische MILP-Optimalitätsmeldung; `status=1`: Zeitlimit (kein Optimum behauptet). `lp_cert_lb` ist die im Lauf exakt geprüfte untere LP-Schranke **vor** Fortsetzung von kleineren n. Die Indizes beziehen sich auf die Enumeration `list(types(n,q))` in `typ.py` (0-basiert). Die gewählten Indizes sind sortiert. Zur Prüfung ohne Solver genügt der nachfolgende Code: exakte Gewichte und sämtliche Typenüberdeckungsbedingungen. Die LP-Zertifikate selbst müssen mit Anhang A neu gerechnet werden. Dies sind keine tatsächlichen großen ausgerollten CAs, sondern kompakte exakte Typenzeugen.

```jsonl
[2,2,1,0,1,[0]]
[2,3,2,0,2,[0,3]]
[2,4,5,0,5,[0,3]]
[2,5,10,0,10,[1,4]]
[2,6,21,0,21,[1,4]]
[2,7,42,0,42,[2,5]]
[2,8,85,0,85,[0,3,6]]
[2,9,170,0,170,[0,3,6,9]]
[2,10,341,0,341,[0,3,6,9]]
[2,11,682,0,682,[1,4,7,10]]
[2,12,1365,0,1365,[1,4,7,10]]
[2,13,2730,0,2730,[2,5,8,11]]
[2,14,5461,0,5461,[0,3,6,9,12]]
[2,15,10922,0,10922,[0,3,6,9,12,15]]
[2,16,21845,0,21845,[0,3,6,9,12,15]]
[2,17,43690,0,43690,[1,4,7,10,13,16]]
[2,18,87381,0,87381,[1,4,7,10,13,16]]
[2,19,174762,0,174762,[2,5,8,11,14,17]]
[2,20,349525,0,349525,[0,3,6,9,12,15,18]]
[3,2,1,0,1,[0]]
[3,3,3,0,3,[0,3,9]]
[3,4,12,0,12,[1,8,12]]
[3,5,40,0,40,[4,7,10,18,19]]
[3,6,126,0,120,[1,10,13,17,23]]
[3,7,378,0,363,[5,10,15,19,27,32]]
[3,8,1177,0,1092,[3,8,10,14,17,22,26,38,39,40]]
[3,9,3573,0,3278,[0,4,9,12,16,20,25,30,34,39,46,47,54]]
[3,10,10770,0,9840,[1,4,9,11,17,20,24,31,35,44,47,51,54,63,64]]
[3,11,32857,0,29522,[1,4,8,12,15,21,28,35,39,42,49,53,58,61,72,73,74]]
[3,12,99265,0,88570,[2,7,12,14,17,21,25,28,34,41,48,52,55,62,66,71,74,85,86,87]]
[3,13,298158,0,265717,[0,3,8,13,16,19,24,28,34,37,43,49,52,56,60,67,72,78,81,89,95,96,97,104]]
[3,14,903855,0,797157,[0,3,8,13,17,20,25,28,30,36,39,46,52,56,60,65,72,78,83,85,88,97,105,106,107,113,117]]
[3,15,2725420,0,2391480,[4,9,14,17,22,27,30,31,34,39,42,47,50,56,59,65,74,78,83,90,91,96,103,106,109,123,124,125,126,134]]
[3,16,8176260,0,7174447,[2,7,12,18,21,26,31,36,39,44,47,50,56,59,62,67,73,78,82,88,95,102,107,110,113,117,123,133,134,135,142,147,148]]
[3,17,24715315,0,21523353,[0,5,10,15,20,25,30,33,36,39,44,47,54,57,63,68,74,79,80,85,89,96,103,106,111,120,123,128,134,135,146,147,148,151,163,164,165]]
[3,18,74451196,0,64570073,[2,7,12,17,23,28,33,38,43,48,51,54,57,62,65,69,72,75,81,86,92,97,103,107,114,121,124,129,134,138,141,146,152,164,165,166,169,174,181,182,189]]
[3,19,223353588,0,193710235,[3,8,13,18,20,25,30,35,41,46,51,54,58,61,66,69,73,77,80,86,92,98,103,105,110,114,122,129,133,138,143,148,151,157,163,165,177,178,179,183,188,197,198,200,208]]
[3,20,674177040,0,581130723,[4,9,14,19,22,27,32,37,44,49,54,57,62,65,70,73,77,78,82,85,91,98,104,109,112,117,121,130,137,142,147,152,153,158,161,168,174,177,190,191,192,197,202,203,213,214,217,227,228]]
[4,2,1,0,1,[0]]
[4,3,4,0,4,[0,3,9,19]]
[4,4,24,0,24,[3,13,19,32]]
[4,5,100,0,100,[2,16,26,29,45,47]]
[4,6,432,0,405,[4,14,17,29,33,43,47,56,74,79,81]]
[4,7,1754,0,1630,[0,7,18,26,35,44,47,59,66,81,89,94,105,119]]
[4,8,7165,0,6542,[13,18,22,35,38,45,48,52,68,80,89,92,104,120,123,132,150,154,164]]
[4,9,28800,0,26197,[1,5,8,18,27,30,44,45,53,55,66,77,87,99,112,116,131,139,142,154,157,164,177,191,199,203,216,218]]
[4,10,115767,0,104828,[4,7,12,20,34,39,50,61,62,67,75,88,91,106,108,120,132,135,138,154,160,166,170,188,191,200,208,217,231,236,239,248,264,276,277,278,279]]
[4,11,464156,1,419385,[4,7,13,22,37,40,43,61,63,69,78,87,102,105,116,125,128,140,141,156,159,163,170,181,189,198,200,203,224,227,239,250,258,261,276,287,290,302,309,322,324,333,346,348,358,359]]
[4,12,1859785,1,1677650,[15,18,22,47,50,53,71,74,90,92,97,101,114,117,120,123,141,144,147,159,162,164,169,172,176,179,201,204,222,232,233,246,249,252,270,273,307,310,313,325,328,330,337,340,358,370,379,382,410,413,417,418,422,430,451,452,453]]
[4,13,7451655,1,6710775,[0,3,6,10,26,36,41,44,66,71,87,99,103,104,115,119,125,128,133,155,158,160,176,179,191,195,206,212,219,225,237,239,249,258,264,270,276,279,284,306,309,327,347,351,357,362,378,380,390,408,412,418,426,433,439,442,463,481,484,492,501,507,514,515,523,545,550,552,555,559]]
[4,14,29822976,1,26843366,[6,18,27,29,38,48,57,65,74,81,87,92,108,110,119,122,131,142,152,161,178,185,191,209,212,232,242,251,260,268,275,281,299,302,314,319,328,337,345,352,358,372,376,379,391,402,410,417,437,441,456,464,471,486,491,495,510,515,530,535,539,553,554,565,570,588,597,613,615,633,635,644,647,668,673]]
[4,15,119296000,1,107373878,[6,15,19,28,31,40,51,61,70,79,87,94,100,114,118,121,133,138,147,159,170,180,189,198,206,213,233,237,252,263,274,284,293,302,310,317,332,337,341,356,364,373,374,383,392,400,407,422,427,431,445,446,460,469,477,493,499,504,522,534,542,558,564,569,585,587,596,605,612,618,623,639,641,650,656,662,680,683,697,715,718,730,738,742,745,757,762,777,791,799,800,815]]
[4,16,477206405,1,429496259,[1,10,24,37,46,49,58,69,79,88,97,105,112,118,136,139,151,159,168,172,181,184,193,204,214,223,232,240,247,253,267,271,274,286,291,300,312,323,333,342,351,359,366,386,390,405,416,427,437,446,455,463,470,485,490,494,509,517,526,527,536,545,553,560,575,580,584,598,599,613,622,630,646,652,657,675,687,695,711,717,722,738,740,749,758,765,771,776,792,794,803,809,815,833,836,850,868,871,883,891,895,898,910,915,930,944,952,953,968]]
[4,17,1908840325,1,1073741824,[4,13,19,28,42,55,64,67,76,87,97,106,115,123,130,136,154,157,169,171,180,194,203,207,216,219,228,239,249,258,267,275,282,288,302,306,309,321,329,338,342,351,363,374,384,393,402,410,417,437,441,456,461,470,482,493,503,512,521,529,536,551,556,560,575,586,597,606,607,616,625,633,640,655,660,664,678,679,687,696,706,715,723,739,745,750,768,783,792,800,816,822,827,843,845,857,865,874,881,887,892,908,910,919,928,935,941,959,962,979,985,1003,1006,1018,1020,1034,1038,1041,1053,1061,1065,1080,1085,1100,1113,1114,1122,1138]]
[4,18,7635450789,1,4294967296,[5,14,21,30,45,59,68,72,81,93,104,114,123,132,140,147,167,171,186,191,200,215,224,229,238,242,251,263,274,284,293,302,310,317,332,337,341,356,367,376,381,390,394,403,415,426,435,436,445,454,462,469,484,489,493,507,508,516,525,538,550,561,570,580,589,597,613,619,624,642,657,669,678,680,689,699,708,716,732,738,743,759,761,773,782,784,793,803,812,820,829,836,842,847,863,865,874,883,893,902,919,926,932,950,953,970,979,988,996,1003,1009,1027,1030,1042,1044,1053,1061,1068,1074,1088,1092,1095,1107,1115,1122,1142,1146,1161,1166,1181,1186,1190,1205,1216,1221,1225,1239,1240,1248,1266,1284,1286,1298,1300,1309,1324,1326]]
[4,19,30541855653,1,17179869184,[8,17,25,34,41,50,65,79,88,92,101,113,124,134,143,152,160,167,187,191,206,214,223,230,239,254,263,268,277,281,290,302,313,323,332,341,349,356,371,376,380,395,400,409,424,433,438,447,451,460,472,483,492,493,502,511,519,526,541,546,550,564,565,576,585,590,599,612,624,635,644,654,663,671,687,693,698,716,725,734,747,759,768,770,779,789,798,806,822,828,833,849,851,866,878,887,889,898,908,917,925,934,941,947,952,968,970,979,982,991,1002,1012,1021,1038,1045,1051,1069,1072,1092,1102,1111,1120,1128,1135,1141,1159,1162,1174,1179,1188,1197,1205,1212,1218,1232,1236,1239,1251,1262,1270,1277,1297,1301,1316,1324,1331,1346,1351,1355,1370,1375,1390,1395,1399,1413,1414,1425,1430,1448,1457,1473,1475,1493,1495,1504,1507,1528,1533]]
[4,20,122167779889,1,68719476736,[8,17,26,35,43,52,68,77,83,92,97,106,119,131,142,151,161,170,178,194,200,205,223,235,244,252,261,277,286,292,301,306,315,328,340,349,351,360,370,379,387,403,409,414,430,432,441,450,459,466,475,481,490,495,504,517,529,538,540,549,559,568,576,585,592,598,603,619,621,630,636,645,651,660,674,687,696,699,708,719,729,738,755,762,768,786,789,803,812,826,839,848,851,860,871,881,890,899,907,914,920,938,941,953,961,970,974,983,986,995,1006,1016,1025,1034,1042,1049,1055,1069,1073,1076,1088,1093,1102,1114,1125,1135,1144,1153,1161,1168,1188,1192,1207,1218,1229,1239,1248,1257,1265,1272,1287,1292,1296,1311,1319,1328,1329,1338,1347,1355,1362,1377,1382,1386,1400,1401,1415,1424,1432,1448,1454,1459,1477,1489,1497,1513,1519,1524,1540,1542,1551,1560,1567,1573,1578,1594,1596,1605,1611,1617,1635,1638,1652,1670,1673,1685,1693,1697,1700,1712,1717,1732,1746,1754,1755,1770]]
[5,2,1,0,1,[0]]
[5,3,5,0,5,[0,3,9,19,34]]
[5,4,40,0,40,[10,31,33,35,47,67]]
[5,5,200,0,200,[7,29,33,47,59,69,71,89,114,118]]
[5,6,1125,0,1030,[4,22,34,41,53,77,78,91,102,113,121,129,153,174,177,188,195,202]]
[5,7,5790,1,5192,[4,25,30,51,65,82,83,88,104,106,119,128,131,143,158,159,167,194,196,199,204,209,222,227,245,271,299,310,314,316,321,322]]
[5,8,29842,1,26011,[5,16,30,37,53,62,70,85,107,121,133,152,157,167,177,199,220,230,238,262,265,271,293,301,318,331,339,345,380,386,392,416,424,445,458,463,475,480]]
[5,9,149745,1,130144,[11,22,32,49,60,71,85,92,108,117,125,140,162,176,188,207,212,237,246,254,267,277,299,320,330,338,362,365,371,391,412,429,437,454,467,475,481,508,517,530,544,550,556,580,588,589,597,630,643,655,663,675,689,690,711]]
[5,10,750031,1,650959,[4,17,29,46,54,86,96,105,118,124,135,156,162,181,189,204,213,246,252,259,275,276,287,299,310,331,337,348,365,373,386,396,405,428,445,457,464,485,490,515,525,534,555,565,582,601,608,618,635,645,653,668,693,700,708,717,734,750,756,763,785,796,813,825,832,844,863,877,885,909,912,927,937,959,973,978,1000]]
[5,11,3753212,1,3255005,[7,21,33,44,54,76,78,91,103,114,135,150,162,179,187,209,219,228,241,249,270,276,287,295,312,339,347,359,368,381,393,410,418,450,460,469,482,488,499,520,526,545,553,568,577,610,616,623,639,640,651,663,674,695,701,712,729,737,750,760,769,792,809,821,828,849,854,879,889,898,919,929,946,965,972,982,999,1009,1017,1032,1057,1064,1072,1081,1098,1114,1120,1127,1149,1160,1177,1189,1196,1208,1227,1241,1249,1273,1276,1291,1301,1323,1337,1342,1364]]
[5,12,18773417,1,16275691,[1,16,30,43,63,72,80,98,112,124,135,145,167,169,182,194,205,226,241,253,270,278,300,310,319,332,340,361,367,378,386,403,430,438,450,466,467,480,492,503,524,537,550,562,579,587,619,629,638,651,657,668,689,695,714,722,737,746,779,785,792,808,809,827,850,860,869,882,886,898,909,930,936,947,964,972,985,995,1004,1027,1044,1056,1063,1084,1089,1110,1122,1139,1147,1169,1179,1188,1209,1219,1236,1255,1262,1272,1289,1299,1307,1322,1327,1338,1348,1365,1392,1399,1407,1416,1433,1449,1455,1462,1484,1499,1508,1525,1531,1548,1560,1567,1579,1598,1623,1630,1640,1648,1672,1675,1690,1713,1721,1743,1753,1772,1777,1785,1791,1818]]
[5,13,93884440,1,48828125,[8,24,40,53,65,76,90,97,106,121,135,148,168,177,185,203,217,229,240,250,272,274,287,299,310,331,346,358,375,383,405,415,424,437,445,466,472,483,491,508,535,543,555,565,580,594,606,617,627,649,662,663,676,688,699,720,733,746,758,775,783,815,825,834,847,853,864,885,891,910,918,933,942,975,981,988,1004,1005,1017,1031,1044,1056,1073,1081,1101,1124,1134,1143,1156,1160,1172,1183,1204,1210,1221,1238,1246,1259,1269,1278,1301,1318,1330,1337,1358,1363,1391,1403,1414,1435,1441,1450,1462,1479,1487,1509,1519,1528,1549,1559,1576,1595,1602,1612,1629,1639,1647,1662,1674,1684,1694,1703,1722,1733,1743,1760,1787,1794,1802,1811,1828,1844,1850,1857,1879,1891,1916,1923,1939,1948,1965,1971,1988,2000,2007,2019,2038,2053,2063,2080,2099,2106,2116,2124,2148,2151,2166,2170,2179,2187,2217,2225,2247,2266,2278,2297,2302,2322,2325,2331,2366,2374,2377]]
[5,14,469463696,1,244140625,[2,19,35,50,64,76,87,97,114,128,144,160,173,185,196,210,217,226,241,255,268,288,297,305,323,337,349,360,370,392,394,407,419,430,451,466,478,495,503,525,535,544,557,565,586,592,603,611,628,655,663,675,692,695,710,724,737,757,766,774,790,805,819,831,842,852,874,887,888,901,913,924,945,958,971,983,1000,1008,1040,1050,1059,1072,1078,1089,1110,1116,1135,1143,1158,1167,1200,1206,1213,1229,1230,1249,1264,1265,1278,1290,1301,1322,1333,1347,1360,1372,1389,1397,1417,1440,1450,1459,1472,1476,1488,1499,1520,1526,1537,1554,1562,1575,1585,1594,1617,1634,1646,1653,1674,1679,1701,1715,1738,1748,1757,1770,1785,1797,1808,1829,1835,1844,1856,1873,1881,1903,1913,1922,1943,1953,1970,1989,1996,2006,2023,2033,2041,2056,2062,2075,2087,2104,2112,2134,2144,2154,2163,2182,2193,2203,2220,2247,2254,2262,2271,2288,2304,2310,2317,2339,2345,2357,2368,2378,2395,2406,2431,2438,2454,2463,2480,2486,2503,2515,2522,2534,2553,2583,2592,2609,2613,2623,2640,2659,2666,2676,2684,2708,2711,2726,2737,2751,2758,2766,2775,2783,2813,2821,2843,2854,2876,2890,2902,2921,2926,2935,2943,2967,2970,2976,2995,3001,3036,3044,3053]]
[5,15,2347416752,1,1220703125,[6,24,41,57,59,73,86,98,115,123,148,152,168,183,197,210,220,230,239,261,277,292,306,318,329,339,356,372,374,388,401,413,438,445,456,470,483,503,512,529,540,552,563,573,590,599,611,622,636,643,668,677,685,698,708,730,751,761,769,793,796,802,819,836,852,867,881,893,904,914,931,945,961,963,977,990,1002,1027,1034,1043,1058,1072,1085,1105,1114,1131,1140,1154,1166,1177,1187,1204,1211,1224,1236,1247,1261,1268,1283,1303,1312,1320,1331,1342,1352,1374,1382,1403,1420,1428,1445,1458,1466,1472,1496,1509,1512,1527,1541,1554,1574,1583,1600,1607,1622,1636,1648,1659,1669,1686,1705,1718,1730,1741,1755,1762,1775,1788,1808,1817,1825,1846,1857,1867,1889,1895,1906,1927,1952,1960,1975,1984,1997,2011,2017,2023,2047,2055,2066,2082,2095,2107,2118,2132,2139,2150,2164,2177,2197,2206,2214,2234,2246,2257,2267,2289,2293,2305,2316,2337,2354,2371,2379,2392,2402,2411,2424,2445,2451,2455,2463,2496,2509,2518,2532,2544,2555,2565,2587,2589,2602,2614,2625,2646,2661,2673,2690,2698,2720,2730,2739,2752,2760,2781,2787,2798,2806,2823,2850,2858,2870,2879,2892,2904,2921,2929,2961,2971,2980,2993,2999,3010,3031,3037,3056,3064,3079,3088,3121,3127,3134,3150,3151,3162,3174,3185,3206,3212,3223,3240,3248,3261,3271,3280,3303,3320,3332,3339,3360,3365,3390,3400,3409,3430,3440,3457,3476,3483,3493,3510,3520,3528,3543,3568,3575,3583,3592,3609,3625,3631,3638,3660,3671,3688,3700,3707,3719,3738,3752,3760,3784,3787,3802,3812,3834,3848,3853,3875]]
[5,16,11737318017,1,6103515625,[9,28,33,46,50,66,81,95,118,128,137,150,155,168,173,190,206,221,235,247,258,279,285,297,314,330,332,346,359,371,388,396,410,426,441,455,468,478,488,497,521,536,550,562,573,583,600,605,619,632,644,669,676,689,702,722,731,748,760,771,781,798,809,820,834,841,857,866,874,889,911,925,937,956,961,975,993,1010,1026,1028,1042,1055,1067,1084,1092,1117,1121,1137,1152,1166,1179,1189,1199,1208,1230,1246,1261,1275,1287,1298,1308,1325,1341,1343,1357,1370,1382,1407,1414,1425,1439,1452,1472,1481,1498,1509,1521,1532,1542,1559,1568,1580,1591,1605,1612,1637,1646,1654,1667,1677,1699,1720,1730,1738,1762,1765,1771,1788,1805,1821,1836,1850,1862,1873,1883,1900,1914,1930,1932,1946,1959,1971,1996,2003,2012,2027,2041,2054,2074,2083,2100,2109,2123,2135,2146,2156,2173,2180,2193,2205,2216,2230,2237,2252,2272,2281,2289,2300,2311,2321,2343,2351,2372,2389,2397,2414,2427,2435,2441,2465,2478,2481,2496,2510,2523,2543,2552,2569,2576,2591,2605,2617,2628,2638,2655,2674,2687,2699,2710,2724,2731,2744,2757,2777,2786,2794,2815,2826,2836,2858,2864,2875,2896,2921,2929,2944,2953,2966,2980,2986,2992,3016,3024,3035,3051,3064,3076,3087,3101,3108,3119,3133,3146,3166,3175,3183,3203,3215,3226,3236,3258,3262,3274,3285,3306,3323,3340,3348,3361,3371,3380,3393,3414,3420,3424,3432,3465,3478,3487,3501,3513,3524,3534,3556,3558,3571,3583,3594,3615,3630,3642,3659,3667,3689,3699,3708,3721,3729,3750,3756,3767,3775,3792,3819,3827,3839,3848,3861,3873,3890,3898,3930,3940,3949,3962,3968,3979,4000,4006,4025,4033,4048,4057,4090,4096,4103,4119,4120,4131,4143,4154,4175,4181,4192,4209,4217,4230,4240,4249,4272,4289,4301,4308,4329,4334,4359,4369,4378,4399,4409,4426,4445,4452,4462,4479,4489,4497,4512,4537,4544,4552,4561,4578,4594,4600,4607,4629,4640,4657,4669,4676,4688,4707,4721,4729,4753,4756,4771,4781,4803,4817,4822,4844]]
[5,17,58687145935,1,30517578125,[3,16,23,42,60,77,80,95,109,122,134,151,159,180,199,204,217,221,237,252,266,289,299,308,321,326,339,344,361,377,392,406,418,429,450,456,468,485,501,503,517,530,542,559,567,581,597,612,626,639,649,659,668,692,707,721,733,744,754,771,776,790,803,815,840,847,860,873,893,902,919,931,942,952,969,980,991,1005,1012,1028,1037,1045,1060,1082,1096,1108,1127,1132,1140,1153,1159,1172,1177,1194,1210,1225,1239,1251,1262,1283,1289,1299,1317,1334,1350,1352,1366,1379,1391,1408,1416,1441,1445,1461,1476,1490,1503,1513,1523,1532,1554,1570,1585,1599,1611,1622,1632,1649,1665,1667,1681,1694,1706,1731,1738,1749,1763,1776,1796,1805,1822,1833,1845,1856,1866,1883,1892,1904,1915,1929,1936,1961,1970,1978,1991,2001,2023,2044,2054,2062,2086,2089,2095,2119,2137,2141,2157,2172,2186,2199,2209,2219,2228,2248,2265,2281,2296,2310,2322,2333,2343,2360,2374,2390,2392,2406,2419,2431,2456,2463,2472,2487,2501,2514,2534,2543,2560,2569,2583,2595,2606,2616,2633,2640,2653,2665,2676,2690,2697,2712,2732,2741,2749,2760,2771,2781,2803,2811,2832,2849,2857,2874,2887,2895,2901,2932,2949,2965,2967,2981,2994,3006,3031,3038,3045,3058,3061,3076,3090,3103,3123,3132,3149,3156,3171,3185,3197,3208,3218,3235,3254,3267,3279,3290,3304,3311,3324,3337,3357,3366,3374,3395,3406,3416,3438,3444,3455,3476,3501,3509,3524,3533,3546,3560,3566,3572,3596,3604,3609,3625,3640,3654,3666,3677,3687,3704,3720,3736,3749,3761,3772,3786,3793,3804,3818,3831,3851,3860,3868,3888,3900,3911,3921,3943,3947,3959,3970,3991,4008,4025,4033,4046,4056,4065,4078,4099,4105,4109,4117,4150,4163,4166,4181,4195,4208,4228,4237,4245,4263,4277,4289,4300,4310,4332,4334,4347,4359,4370,4391,4406,4418,4435,4443,4465,4475,4484,4497,4505,4526,4532,4543,4551,4568,4595,4603,4615,4631,4632,4645,4657,4668,4689,4702,4715,4727,4744,4752,4784,4794,4803,4816,4822,4833,4854,4860,4879,4887,4902,4911,4944,4950,4957,4973,4974,4992,5015,5025,5034,5047,5051,5063,5074,5095,5101,5112,5129,5137,5150,5160,5169,5192,5209,5221,5228,5249,5254,5275,5287,5304,5312,5334,5344,5353,5374,5384,5401,5420,5427,5437,5454,5464,5472,5487,5492,5503,5513,5530,5557,5564,5572,5581,5598,5614,5620,5627,5649,5664,5673,5690,5696,5713,5725,5732,5744,5763,5788,5795,5805,5813,5837,5840,5855,5878,5886,5908,5918,5937,5942,5950,5956,5983]]
[5,18,293437052786,1,152587890625,[10,31,38,51,57,75,92,108,123,124,137,149,160,181,193,206,213,232,250,267,270,285,299,312,324,341,349,370,389,394,407,411,427,442,456,479,489,498,511,516,529,534,551,567,582,596,608,619,640,646,658,675,691,693,707,720,732,749,757,771,787,802,816,829,839,849,858,882,897,911,923,934,944,961,966,980,993,1005,1030,1037,1050,1063,1083,1092,1109,1121,1132,1142,1159,1170,1181,1195,1202,1218,1227,1235,1250,1272,1286,1298,1317,1322,1337,1357,1376,1381,1394,1398,1414,1429,1443,1466,1476,1485,1498,1501,1514,1520,1533,1538,1555,1571,1586,1600,1612,1623,1644,1650,1660,1678,1695,1711,1713,1727,1740,1752,1769,1777,1802,1806,1822,1837,1851,1864,1874,1884,1893,1915,1931,1946,1960,1972,1983,1993,2010,2026,2028,2042,2055,2067,2092,2099,2110,2124,2137,2157,2166,2183,2194,2206,2217,2227,2244,2253,2265,2276,2290,2297,2322,2331,2339,2352,2362,2384,2405,2415,2423,2447,2450,2456,2474,2493,2511,2528,2544,2546,2560,2573,2585,2602,2610,2633,2651,2655,2671,2686,2700,2713,2723,2733,2742,2762,2779,2795,2810,2824,2836,2847,2857,2874,2888,2904,2906,2920,2933,2945,2970,2977,2986,3001,3015,3028,3048,3057,3074,3083,3097,3109,3120,3130,3147,3154,3167,3179,3190,3204,3211,3226,3246,3255,3263,3274,3285,3295,3317,3325,3346,3363,3371,3388,3401,3409,3415,3440,3453,3458,3475,3491,3506,3520,3532,3543,3553,3570,3582,3599,3615,3617,3631,3644,3656,3681,3688,3695,3708,3711,3726,3740,3753,3773,3782,3799,3806,3821,3835,3847,3858,3868,3885,3904,3917,3929,3940,3954,3961,3974,3987,4007,4016,4024,4045,4056,4066,4088,4094,4105,4126,4151,4159,4174,4183,4196,4210,4216,4222,4246,4254,4266,4270,4283,4286,4301,4315,4328,4348,4357,4374,4379,4395,4410,4424,4436,4447,4457,4474,4490,4506,4519,4531,4542,4556,4563,4574,4588,4601,4621,4630,4638,4658,4670,4681,4691,4713,4717,4729,4740,4761,4778,4795,4803,4816,4826,4835,4848,4869,4875,4879,4887,4920,4933,4943,4959,4975,4988,5000,5011,5025,5032,5041,5056,5070,5083,5103,5112,5120,5138,5152,5164,5175,5185,5207,5209,5222,5234,5245,5266,5281,5293,5310,5318,5340,5350,5359,5372,5380,5401,5407,5418,5426,5443,5470,5478,5490,5500,5515,5529,5541,5552,5562,5584,5597,5598,5611,5623,5634,5655,5668,5681,5693,5710,5718,5750,5760,5769,5782,5788,5799,5820,5826,5845,5853,5868,5877,5910,5916,5923,5939,5940,5952,5966,5979,5991,6008,6016,6036,6059,6069,6078,6091,6095,6107,6118,6139,6145,6156,6173,6181,6194,6204,6213,6236,6253,6265,6272,6293,6298,6326,6338,6349,6370,6376,6385,6397,6414,6422,6444,6454,6463,6484,6494,6511,6530,6537,6547,6564,6574,6582,6597,6609,6619,6629,6638,6657,6668,6678,6695,6722,6729,6737,6746,6763,6779,6785,6792,6814,6826,6851,6858,6874,6883,6900,6906,6923,6935,6942,6954,6973,6988,6998,7015,7034,7041,7051,7059,7083,7086,7101,7105,7114,7122,7152,7160,7182,7201,7213,7232,7237,7257,7260,7266,7301,7309,7312]]
[5,19,1467188406417,1,762939453125,[4,17,26,47,67,86,91,104,108,124,139,153,165,176,186,208,220,241,248,261,267,285,302,318,333,334,347,359,370,391,403,416,423,442,460,477,480,495,509,522,534,551,559,580,599,604,617,621,637,652,666,689,699,708,721,726,739,744,761,777,792,806,818,829,850,856,868,885,901,903,917,930,942,959,967,981,997,1012,1026,1039,1049,1059,1068,1092,1107,1121,1133,1144,1154,1171,1176,1190,1203,1215,1240,1247,1260,1273,1293,1302,1319,1331,1342,1352,1369,1380,1391,1405,1412,1428,1437,1445,1460,1482,1496,1508,1527,1532,1541,1554,1562,1575,1582,1601,1619,1636,1639,1654,1668,1681,1693,1710,1718,1737,1757,1776,1781,1794,1798,1814,1829,1843,1866,1876,1885,1898,1901,1914,1920,1933,1938,1955,1971,1986,2000,2012,2023,2044,2050,2060,2078,2095,2111,2113,2127,2140,2152,2169,2177,2202,2206,2222,2237,2251,2264,2274,2284,2293,2315,2331,2346,2360,2372,2383,2393,2410,2426,2428,2442,2455,2467,2492,2499,2510,2524,2537,2557,2566,2583,2594,2606,2617,2627,2644,2653,2665,2676,2690,2697,2722,2731,2739,2752,2762,2784,2805,2815,2823,2847,2850,2856,2881,2888,2901,2907,2920,2925,2942,2958,2973,2987,2999,3010,3031,3037,3045,3064,3082,3099,3115,3117,3131,3144,3156,3173,3181,3204,3222,3226,3242,3257,3271,3284,3294,3304,3313,3333,3350,3366,3381,3395,3407,3418,3428,3445,3459,3475,3477,3491,3504,3516,3541,3548,3557,3572,3586,3599,3619,3628,3645,3654,3668,3680,3691,3701,3718,3725,3738,3750,3761,3775,3782,3797,3817,3826,3834,3845,3856,3866,3888,3896,3917,3934,3942,3959,3972,3980,3986,4018,4037,4055,4059,4075,4090,4104,4117,4127,4137,4146,4164,4177,4182,4199,4215,4230,4244,4256,4267,4277,4294,4306,4323,4339,4341,4355,4368,4380,4405,4412,4419,4432,4435,4450,4464,4477,4497,4506,4523,4530,4545,4559,4571,4582,4592,4609,4628,4641,4653,4664,4678,4685,4698,4711,4731,4740,4748,4769,4780,4790,4812,4818,4829,4850,4875,4883,4898,4907,4920,4934,4940,4946,4970,4978,4984,5002,5019,5035,5037,5051,5064,5076,5101,5108,5126,5130,5143,5146,5161,5175,5188,5208,5217,5234,5239,5255,5270,5284,5296,5307,5317,5334,5350,5366,5379,5391,5402,5416,5423,5434,5448,5461,5481,5490,5498,5518,5530,5541,5551,5573,5577,5589,5600,5621,5638,5655,5663,5676,5686,5695,5708,5729,5735,5739,5747,5780,5793,5797,5814,5830,5845,5859,5871,5882,5892,5909,5923,5939,5955,5968,5980,5991,6005,6012,6021,6036,6050,6063,6083,6092,6100,6118,6132,6144,6155,6165,6187,6189,6202,6214,6225,6246,6261,6273,6290,6298,6320,6330,6339,6352,6360,6381,6387,6398,6406,6423,6450,6458,6470,6487,6490,6505,6519,6532,6552,6561,6569,6585,6600,6614,6626,6637,6647,6669,6682,6683,6696,6708,6719,6740,6753,6766,6778,6795,6803,6835,6845,6854,6867,6873,6884,6905,6911,6930,6938,6953,6962,6995,7001,7008,7024,7025,7044,7059,7060,7073,7085,7096,7117,7128,7142,7155,7167,7184,7192,7212,7235,7245,7254,7267,7271,7283,7294,7315,7321,7332,7349,7357,7370,7380,7389,7412,7429,7441,7448,7469,7474,7496,7510,7533,7543,7552,7565,7580,7592,7603,7624,7630,7639,7651,7668,7676,7698,7708,7717,7738,7748,7765,7784,7791,7801,7818,7828,7836,7851,7857,7870,7882,7899,7907,7929,7939,7949,7958,7977,7988,7998,8015,8042,8049,8057,8066,8083,8099,8105,8112,8134,8140,8152,8163,8173,8190,8201,8226,8233,8249,8258,8275,8281,8298,8310,8317,8329,8348,8378,8387,8404,8408,8418,8435,8454,8461,8471,8479,8503,8506,8521,8532,8546,8553,8561,8570,8578,8608,8616,8638,8649,8671,8685,8697,8716,8721,8730,8738,8762,8765,8771,8790,8796,8831,8839,8848]]
[5,20,7335949507142,1,3814697265625,[11,21,34,43,56,64,77,84,103,121,138,141,156,170,183,203,212,220,235,248,257,278,298,317,322,335,339,355,370,384,396,407,417,439,451,472,479,492,498,516,533,549,564,565,578,590,601,622,634,647,654,673,691,708,711,726,740,753,765,782,790,811,830,835,848,852,868,883,897,920,930,939,952,957,970,975,992,1008,1023,1037,1049,1060,1081,1087,1099,1116,1132,1134,1148,1161,1173,1190,1198,1212,1228,1243,1257,1270,1280,1290,1299,1323,1338,1352,1364,1375,1385,1402,1407,1421,1434,1446,1471,1478,1491,1504,1524,1533,1550,1562,1573,1583,1600,1611,1622,1636,1643,1659,1668,1676,1691,1713,1727,1739,1758,1763,1779,1801,1822,1829,1842,1848,1866,1883,1899,1914,1915,1928,1940,1951,1972,1982,1995,2003,2016,2023,2042,2060,2077,2080,2095,2109,2122,2134,2151,2159,2178,2198,2217,2222,2235,2239,2255,2270,2284,2307,2317,2326,2339,2342,2355,2361,2374,2379,2396,2412,2427,2441,2453,2464,2485,2491,2501,2519,2536,2552,2554,2568,2581,2593,2610,2618,2643,2647,2663,2678,2692,2705,2715,2725,2734,2756,2772,2787,2801,2813,2824,2834,2851,2867,2869,2883,2896,2908,2933,2940,2951,2965,2978,2998,3007,3024,3035,3047,3058,3068,3085,3094,3106,3117,3131,3138,3163,3172,3180,3193,3203,3225,3246,3256,3264,3288,3291,3297,3316,3329,3337,3357,3376,3381,3394,3398,3414,3429,3443,3466,3476,3485,3498,3512,3519,3532,3538,3551,3556,3573,3589,3604,3618,3630,3641,3662,3668,3676,3695,3713,3730,3746,3748,3762,3775,3787,3804,3812,3835,3853,3857,3873,3888,3902,3915,3925,3935,3944,3964,3981,3997,4012,4026,4038,4049,4059,4076,4090,4106,4108,4122,4135,4147,4172,4179,4188,4203,4217,4230,4250,4259,4276,4285,4299,4311,4322,4332,4349,4356,4369,4381,4392,4406,4413,4428,4448,4457,4465,4476,4487,4497,4519,4527,4548,4565,4573,4590,4603,4611,4617,4643,4656,4663,4682,4700,4717,4733,4735,4749,4762,4774,4791,4799,4820,4839,4857,4861,4877,4892,4906,4919,4929,4939,4948,4966,4979,4984,5001,5017,5032,5046,5058,5069,5079,5096,5108,5125,5141,5143,5157,5170,5182,5207,5214,5221,5234,5237,5252,5266,5279,5299,5308,5325,5332,5347,5361,5373,5384,5394,5411,5430,5443,5455,5466,5480,5487,5500,5513,5533,5542,5550,5571,5582,5592,5614,5620,5631,5652,5677,5685,5700,5709,5722,5736,5742,5748,5772,5780,5793,5799,5812,5817,5834,5850,5865,5879,5891,5902,5912,5929,5939,5957,5974,5990,5992,6006,6019,6031,6056,6063,6081,6085,6098,6101,6116,6130,6143,6163,6172,6189,6194,6210,6225,6239,6251,6262,6272,6289,6305,6321,6334,6346,6357,6371,6378,6389,6403,6416,6436,6445,6453,6473,6485,6496,6506,6528,6532,6544,6555,6576,6593,6610,6618,6631,6641,6650,6663,6684,6690,6694,6702,6735,6748,6759,6777,6781,6794,6797,6812,6826,6839,6859,6868,6885,6888,6905,6921,6936,6950,6962,6973,6983,7000,7014,7030,7046,7059,7071,7082,7096,7103,7112,7127,7141,7154,7174,7183,7191,7209,7223,7235,7246,7256,7278,7280,7293,7305,7316,7337,7352,7364,7381,7389,7411,7421,7430,7443,7451,7472,7478,7489,7497,7514,7541,7549,7561,7572,7589,7605,7621,7634,7646,7657,7671,7678,7698,7701,7716,7730,7743,7763,7772,7780,7796,7811,7825,7837,7848,7858,7880,7893,7894,7907,7919,7930,7951,7964,7977,7989,8006,8014,8046,8056,8065,8078,8084,8095,8116,8122,8141,8149,8164,8173,8206,8212,8219,8235,8236,8249,8265,8280,8294,8306,8317,8327,8349,8360,8375,8376,8389,8401,8412,8433,8444,8458,8471,8483,8500,8508,8528,8551,8561,8570,8583,8587,8599,8610,8631,8637,8648,8665,8673,8686,8696,8705,8728,8745,8757,8764,8785,8790,8806,8821,8835,8848,8860,8877,8885,8903,8917,8940,8950,8959,8972,8987,8999,9010,9031,9037,9046,9058,9075,9083,9105,9115,9124,9145,9155,9172,9191,9198,9208,9225,9235,9243,9258,9271,9285,9297,9308,9329,9335,9342,9355,9367,9384,9392,9414,9424,9434,9443,9462,9473,9483,9500,9527,9534,9542,9551,9568,9584,9590,9597,9619,9632,9645,9655,9665,9674,9691,9703,9714,9724,9741,9752,9777,9784,9800,9809,9826,9832,9849,9861,9868,9880,9899,9915,9927,9952,9959,9984,9993,10010,10014,10024,10041,10060,10067,10077,10085,10109,10112,10127,10132,10143,10153,10170,10183,10197,10204,10212,10221,10229,10259,10267,10289,10304,10313,10321,10336,10358,10372,10384,10403,10408,10435,10445,10453,10477,10480,10486,10505,10518,10526,10532,10558,10582,10590,10596,10609,10616]]
```

### Exakte Zeugenprüfung (ohne MILP)

Kopiere den obigen JSONL-Block nach `witnesses.jsonl`. Verwende `types` aus `typ.py` (oder kopiere die kurze Rekursion, falls SciPy nicht installiert ist).

```python
import json, math
from typ import types
for line in open('witnesses.jsonl'):
    q,n,N,status,L,indices=json.loads(line)
    cs=list(types(n,q))
    assert len(indices)==len(set(indices))
    S={cs[i] for i in indices}
    assert sum(math.factorial(n)//math.prod(math.factorial(x) for x in c) for c in S)==N
    for p in types(n-2,q):
        assert any(tuple(x+y for x,y in zip(p,s)) in S for s in types(2,q))
    if q==2: assert N==2**n//3
    print(q,n,N,'OK')
```

## Anhang C – Rang-Generator, unabhängige Verifikatoren, SHA

Der Generator wurde im Lauf `python rank.py` ausgeführt, beide Seeds 1000. Der Code arbeitet für die ausgerollten Primkörperbeispiele mit modularer Arithmetik modulo s; die mathematische Aussage gilt auch über Erweiterungskörpern. Für Erweiterungskörper wäre eine echte F_s-Implementierung nötig, nicht einfach Ganzzahlrechnung modulo einer zusammengesetzten Primzahlpotenz.

### `rank.py` (inklusive Python-Projektionsprüfung)
```python
"""Projective line rank construction (prime fields for finite examples)."""
from itertools import product,combinations
from fractions import Fraction
from math import prod
import random,hashlib,pathlib,json

def expected(s,n):
 return (s+1)**n*(1-prod(Fraction(s**h-1,s**h) for h in range(2,n+2)))

def vectors(s,n,seed):
 rng=random.Random(seed)
 # each map [column u_i, column v_i] with entries independently uniform.
 maps=[([rng.randrange(s) for _ in range(n+1)],[rng.randrange(s) for _ in range(n+1)]) for _ in range(n)]
 return maps,[[tuple((a+x*b)%s for a,b in zip(u,v)) for x in range(s)]+[tuple(v)] for u,v in maps]

def insert(basis,v,s):
 v=list(v)
 for p,row in basis:
  a=v[p]
  if a:v=[(x-a*y)%s for x,y in zip(v,row)]
 for p,a in enumerate(v):
  if a:
   inv=pow(a,-1,s);row=tuple((x*inv)%s for x in v)
   # order by pivot. Earlier rows need not be reduced at later pivots.
   return tuple(sorted(basis+((p,row),)))
 return None

def make(s,n,seed):
 q=s+1;maps,V=vectors(s,n,seed);A=[]
 def dfs(prefix,basis):
  i=len(prefix)
  if i==n:return
  for a,v in enumerate(V[i]):
   b=insert(basis,v,s);p=prefix+(a,)
   if b is None:A.extend(p+suffix for suffix in product(range(q),repeat=n-i-1))
   else:dfs(p,b)
 dfs((),())
 return maps,A

def verify_projection(q,n,A):
 assert len(A)==len(set(A)) and all(len(w)==n and all(0<=a<q for a in w) for w in A)
 for i,j in combinations(range(n),2):
  rest=[k for k in range(n) if k not in (i,j)]
  assert len({tuple(w[k] for k in rest) for w in A})==q**(n-2),(i,j)
 return True

def independent_rank(s,vecs):
 # Separate straightforward Gaussian elimination of matrix, not the incremental basis routine.
 M=[list(r) for r in zip(*vecs)];r=0
 for j in range(len(vecs)):
  i=next((i for i in range(r,len(M)) if M[i][j]%s),None)
  if i is None:continue
  M[i],M[r]=M[r],M[i];u=pow(M[r][j],-1,s)
  M[r]=[(x*u)%s for x in M[r]]
  for i in range(r+1,len(M)):
   a=M[i][j];M[i]=[(x-a*y)%s for x,y in zip(M[i],M[r])]
  r+=1
 return r

def sha_write(path,A):
 data=''.join(' '.join(map(str,w))+'\n' for w in A).encode('ascii');path.write_bytes(data);return hashlib.sha256(data).hexdigest()

if __name__=='__main__':
 base=pathlib.Path(__file__).parent
 for s,n in [(7,5),(7,6)]:
  q=s+1;bound=int(expected(s,n))
  for seed in range(1000,1020):
   maps,A=make(s,n,seed)
   if len(A)<=bound:break
  assert len(A)<=bound
  verify_projection(q,n,A)
  _,V=vectors(s,n,seed)
  # Direct independent rank test on all accepted words (coverage separately checked).
  assert all(independent_rank(s,[V[i][a] for i,a in enumerate(w)])<n for w in A)
  Aset=set(A); witness=None
  for w in A:
   for i,j in combinations(range(n),2):
    ww=list(w);ww[i],ww[j]=ww[j],ww[i];ww=tuple(ww)
    if ww not in Aset:witness=[w,i,j,ww];break
   if witness:break
  assert witness is not None
  p=base/f'CA_rank_{s}_{n}.txt';sha=sha_write(p,A)
  print(json.dumps(dict(s=s,q=q,n=n,seed=seed,N=len(A),bound=bound,sha256=sha,maps=maps,witness=witness,projection='OK',rank='OK')),flush=True)
```

### `verify_faces.cpp` (unabhängiger direkter Vollprüfer)

```cpp
#include <iostream>
#include <fstream>
#include <vector>
#include <string>
#include <cstdint>
using namespace std;
int main(int argc,char**argv){
 if(argc!=4)return 2; int q=stoi(argv[1]),n=stoi(argv[2]);ifstream in(argv[3]);if(!in)return 2;
 vector<size_t> p(n+1,1);for(int i=1;i<=n;++i)p[i]=p[i-1]*q;
 vector<unsigned char> hit(p[n],0);size_t N=0;int x;
 while(in>>x){if(x<0||x>=q)return 3;size_t w=x;
 for(int i=1;i<n;++i){if(!(in>>x)||x<0||x>=q)return 3;w+=x*p[i];}
 if(hit[w])return 4;hit[w]=1;++N;}
 if(!in.eof())return 3;
 size_t count=0;
 for(int i=0;i<n;++i)for(int j=i+1;j<n;++j){
  for(size_t w=0;w<p[n];++w)if((w/p[i])%q==0&&(w/p[j])%q==0){
   bool ok=false;for(int a=0;a<q;++a)for(int b=0;b<q;++b)ok|=hit[w+a*p[i]+b*p[j]];
   if(!ok){cerr<<"MISS "<<i<<" "<<j<<" "<<w<<"\n";return 5;}++count;}}
 cout<<"OK N="<<N<<" faces="<<count<<"\n";
}
```

Reproduktion:

```sh
g++ -O2 -std=c++17 verify_faces.cpp -o verify_faces
python rank.py
./verify_faces 8 5 CA_rank_7_5.txt
./verify_faces 8 6 CA_rank_7_6.txt
sha256sum CA_rank_7_5.txt CA_rank_7_6.txt
```

Tatsächliche Ausgabe des C++-Prüfers:

```text
OK N=680 faces=5120
OK N=5916 faces=61440
11742ac222013b5ad6e90c54e8df95607087419fb49d3565b92d67b5c72805a4  CA_rank_7_5.txt
278cba3f7a8d85556da6179d616c66922c28588459f4d46550f65ebb7324ead6  CA_rank_7_6.txt
```

### Ausrollen der Typenzeugen (`check_types.py`)
```python
import json, pathlib
from itertools import product
from collections import Counter
from rank import verify_projection,sha_write
root=pathlib.Path(__file__).parent
for q,n in [(2,4),(2,5),(3,5),(3,6),(4,5),(4,6),(5,5),(5,6)]:
 data=next(json.loads(l) for l in (root/f'ref{q}.jsonl').read_text().splitlines() if json.loads(l)['n']==n)
 S={tuple(c) for c in data['selected']};A=[w for w in product(range(q),repeat=n) if tuple(w.count(a) for a in range(q)) in S]
 assert len(A)==data['N'];verify_projection(q,n,A)
 f=root/f'CA_type_{q}_{n}.txt';sha=sha_write(f,A)
 print(json.dumps(dict(q=q,n=n,N=len(A),sha256=sha,types=sorted(S),projection='OK')),flush=True)
```

```sh
python check_types.py
for f in CA_type_*.txt; do
  x=${f%.txt}; n=${x##*_}; x=${x%_*}; q=${x##*_}
  echo "$f $(./verify_faces "$q" "$n" "$f")"
done
```

Falls die Solver-Läufe andere Typenmengen gleicher Größe auswählen, nutze für identische SHA die ausdrücklich angegebenen Typenlisten aus §4.3 anstelle der neu ausgewählten Typenmengen. Ausgabe im tatsächlich ausgeführten Lauf:

```text
CA_type_2_4.txt OK N=5 faces=24
CA_type_2_5.txt OK N=10 faces=80
CA_type_3_5.txt OK N=40 faces=270
CA_type_3_6.txt OK N=126 faces=1215
CA_type_4_5.txt OK N=100 faces=640
CA_type_4_6.txt OK N=432 faces=3840
CA_type_5_5.txt OK N=200 faces=1250
CA_type_5_6.txt OK N=1125 faces=9375
```

### Negativkontrolle (ausgeführt)

```python
from rank import verify_projection,sha_write
from pathlib import Path
from collections import Counter
A=[tuple(map(int,l.split())) for l in Path('CA_rank_7_5.txt').read_text().splitlines()]
c=Counter(w[2:] for w in A)
idx=next(i for i,w in enumerate(A) if c[w[2:]]==1)
print('negative removed',A[idx])
B=A[:idx]+A[idx+1:]
sha_write(Path('NEG.txt'),B)
try: verify_projection(8,5,B)
except AssertionError as e: print('Python NEG rejected',e)
else: raise Exception('negative control failed')
```

`./verify_faces 8 5 NEG.txt` meldete `MISS 0 1 13888`, Exit-Code 5. Python meldete `(0,1)` als fehlende Projektion. Das absichtlich entfernte Wort war (0,0,1,3,3).

## Anhang D – Tabellenabgleich und Größenformeln

Python-Äquivalent des tatsächlich auf dem GitHub-CSV ausgeführten ganzzahligen Vergleichs (dort JavaScript/BigInt mit denselben Formeln; hier für einfache Reproduktion als Python). `ca_frame.csv` muss der oben genannte Commit sein. Der ausgeführte CSV-Abgleich ergab 65 untersuchte Paare und 0 Treffer. N ist eine obere Schranke aus der Tabelle, min über k≥t+2.

```python
import csv
from fractions import Fraction as F
from math import prod

def prime_power(s):
    if s<2: return False
    p=2
    while p*p<=s and s%p: p+=1
    if p*p>s: return True
    while s%p==0: s//=p
    return s==1

def O4(q,t):
    s=q-1; n=t+2
    p=1-prod(F(s**h-1,s**h) for h in range(2,n+2))
    return int(q**n*p)

mins={}
with open('ca_frame.csv',newline='') as f:
    for r in csv.DictReader(f):
        t,q,k,N=map(int,(r['t'],r['v'],r['k'],r['N']))
        if t<2 or k<t+2 or not prime_power(q-1) or N>2**53-1: continue
        key=(t,q)
        if key not in mins or N<mins[key][0]: mins[key]=(N,k)
hits=[]
for (t,q),(N,k) in mins.items():
    U=O4(q,t)
    if U<N: hits.append((t,t+2,q,U,N,k))
print('pairs',len(mins),'hits',hits)
# Produktgrenzen für γ:
for s in (2,3,4,5,7,8,9,11,13,16,19,25,31,101):
    q=s+1
    p=1-prod(F(s**h-1,s**h) for h in range(2,21))
    U=q*q*(p+F(1,s**20*(s-1)))-1
    print(s,q,float(U),F(3*s+1,s*(s-1)))
```

## Anhang E – begrenzte erfolglose Gruppen-/Automatenprobe vor O4 (Rechnung)

Nicht Bestandteil des Beweises O4; keine Exhaustion aller Gruppen oder aller Automata. Exakter Test von LgL für alle g in den angegebenen Gruppen. Normalisierung e∈L per Linkstranslation ist zulässig: für L'=a^{-1}L gilt L'gL'=a^{-1}L(g a^{-1})L, somit ist die Eigenschaft für alle g unverändert. Die folgenden Gruppen waren erfolglose Versuche, bevor die Rang-Konstruktion gefunden wurde.

### `groups.py`
```python
from itertools import permutations,combinations,product
import numpy as np

def cyclic_semidirect(m,n,a):
 return [(x,y) for x in range(m) for y in range(n)], lambda u,v:((u[0]+pow(a,u[1],m)*v[0])%m,(u[1]+v[1])%n)
def dicyclic(m):
 return [(x,y) for x in range(2*m) for y in range(2)],lambda u,v:((u[0]+(-1)**u[1]*v[0]+m*(u[1]*v[1]))%(2*m),(u[1]+v[1])%2)
def alternating(n):
 E=[p for p in permutations(range(n)) if sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))%2==0]
 return E,lambda u,v:tuple(u[i] for i in v)
def direct(G,H):
 E,f=G; F,g=H
 return list(product(E,F)),lambda u,v:(f(u[0],v[0]),g(u[1],v[1]))
def search(name,q,G):
 E,mul=G;M=len(E);ids={g:i for i,g in enumerate(E)};T=np.array([[ids[mul(a,b)] for b in E] for a in E]); assert np.all(T[0]==np.arange(M))
 # normalize e in L by left translation (property invariant). first middle e test
 tried=0;good1=0
 for L0 in combinations(range(1,M),q-1):
  L=np.array((0,)+L0);tried+=1
  if len(set(T[np.ix_(L,L)].ravel()))!=M:continue
  good1+=1
  if all(len(set(T[np.ix_(T[L,g],L)].ravel()))==M for g in range(1,M)):
   print(name,q,M,'YES',L.tolist(),[E[i] for i in L],tried,good1,flush=True);return (E,T,L)
 print(name,q,M,'NO',tried,good1,flush=True)
if __name__=='__main__':
 for name,q,G in [('A4',4,alternating(4)),('D12',4,cyclic_semidirect(6,2,5)),('Dic12',4,dicyclic(3)),('D16',5,cyclic_semidirect(8,2,7)),('Q16',5,dicyclic(4)),('SD16',5,cyclic_semidirect(8,2,3)),('M16',5,cyclic_semidirect(8,2,5)),('D8xC2',5,direct(cyclic_semidirect(4,2,3),cyclic_semidirect(2,1,1))),('Q8xC2',5,direct(dicyclic(2),cyclic_semidirect(2,1,1))),('D18',5,cyclic_semidirect(9,2,8)),('S3xC3',5,direct(cyclic_semidirect(3,2,2),cyclic_semidirect(3,1,1))),('D20',5,cyclic_semidirect(10,2,9)),('Dic20',5,dicyclic(5)),('F20',5,cyclic_semidirect(5,4,2)),('F21',5,cyclic_semidirect(7,3,2))]:
  search(name,q,G)
```

Ausgabe des Hauptlaufs (Spalten: Gruppe, q, |G|, Ergebnis, geprüfte normalisierte Labelmengen, darunter L²=G):

```text
A4 4 12 NO 165 12
D12 4 12 NO 165 0
Dic12 4 12 NO 165 0
D16 5 16 NO 1365 32
Q16 5 16 NO 1365 0
SD16 5 16 NO 1365 0
M16 5 16 NO 1365 0
D8xC2 5 16 NO 1365 0
Q8xC2 5 16 NO 1365 0
D18 5 18 NO 2380 0
S3xC3 5 18 NO 2380 24
D20 5 20 NO 3876 0
Dic20 5 20 NO 3876 0
F20 5 20 NO 3876 20
F21 5 21 NO 4845 0
```

Zusätzlich einige kleine semidirekte Produkte für q=3,4,5,6 mit denselben Routinen erfolglos getestet (kein Anspruch auf Vollständigkeit; mathematisch irrelevant nach O4).

### `actions.py` (dihedrale Permutationswirkung)

Die hier getestete hinreichende Bedingung: für alle Startzustände x und alle mittleren Gruppenwirkungen g müssen die q² Wörter a(g(b(x))) mit a,b aus L alle M Zustände erreichen. Dann trifft jede Zustandsfaser alle 2-Flächen (beliebige Präfix-/Suffix-Permutationen). Normalisierung durch Linksmultiplikation einer gemeinsamen Permutation ist bei Allquantifizierung über die mittleren Gruppenwirkungen zulässig. Keine gefundene Lösung mit M>q(q+1)/2 für q=3,4,5 und M≤q² in dieser Wirkungsklasse.
```python
import itertools, numpy as np
# q letter maps in dihedral action on Z/M; if all pairs of free maps with any intermediate affine isometry cover all states, uniform CA coloring.
def test(M,q):
 P=np.array([[(s*x+a)%M for x in range(M)] for s in (1,-1) for a in range(M)])
 # normalize includes identity by left multiplication, property invariant; enumeration q<=5
 best=0;good=0
 for ids0 in itertools.combinations(range(1,2*M),q-1):
  L=P[[0]+list(ids0)]
  # for x=0, g=identity
  if len(set(L[:,L[:,0]].ravel()))<M:continue
  # all x and g (shift and sign)
  ok=True
  for g in P:
   # array shape q,q,M, distinct per x
   a=L[:,g[L]].reshape(q*q,M)
   if np.any(np.sum(np.diff(np.sort(a,axis=0),axis=0)>0,axis=0)<M-1):ok=False;break
  if ok:
   print('YES',q,M,(0,)+ids0,flush=True);return True
 print('NO',q,M,flush=True);return False
if __name__=='__main__':
 for q in (3,4,5):
  for M in range(q*q,q*(q+1)//2,-1):
   if test(M,q):break
```

**Ende des Berichts. Status C.**
