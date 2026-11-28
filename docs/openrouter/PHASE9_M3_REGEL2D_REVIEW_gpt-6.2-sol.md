> **OpenRouter-Antwort**
>
> - Modell: openai/gpt-6.2-sol
> - Betreiber: OpenAI (laut OpenRouter)
> - Datum: 28.11.2026, 20:51
> - Batch: Auftrag openrouter:batch-1795890706-gW0rE5xQVmBa3MzOP7aV, abgegeben 28.11.2026, 19:31, fertig 28.11.2026, 19:42
> - Eingelesene Dateien: speichert OpenRouter nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 35.432 · Ausgabe 16.666 (davon Denken 8.462) · gesamt 52.098
> - Kosten laut OpenRouter: 0,12 US-$
> - Datenregel: Batch: laut OpenRouter kein Training (Konto-Regel und Betreiber aus provider.only); kein ZDR, 30 Tage gespeichert, USA
> - Denkstufe: high
> - finish_reason: stop

---

# Regel-2d-Gutachten

**Prüfumfang:** Geprüft sind die vier eingefügten Dateien. Der Commit `a5fff87`, die Skripte, Seeds, Solverausgaben und Verifier-Logs lagen nicht vor. Ich unterscheide daher zwischen einem nachrechenbaren mathematischen Zertifikat und einem im Text berichteten Prüflauf. Keine Literaturprüfung.

**Dateikürzel:** **BRIEF** = `M3_REGEL2D_BRIEF.md`, **A** = `M3_DETERMINISTIC_CONSTRUCTION_PROOF.md`, **B** = `M3_46_27_IMPROVEMENT_REPORT.md`, **C** = `M3_H2PLHH_OBSTRUCTION_REPORT.md`.

## A. Satz 1–4

### A1 — Satz 1, Übersetzungssatz — **TRAGFÄHIG** (A §1.1–1.2)

Für eine Auswahl von \(t\) Spalten sei \(j\) die Anzahl ausgewählter Zusatzspalten. Die Auswertung auf den \(t-j\) verschiedenen Körperstellen entspricht dem Rest modulo ihrem Knotenpolynom. In jeder festen Symbolfaser durchläuft \(g\) genau die unteren \(t-3\) Restkoeffizienten; die darüber verbleibenden Koeffizienten sind:

| \(j\) | Verbleibende Koeffizienten | Prüfung |
|---:|---|---|
| 0 | \(c_0,c_1,c_2\) | Auswertung von Polynomen vom Grad \(<t\) an \(t\) Stellen ist bijektiv. |
| 1 | \(c_0-e_2(S)c_2,\ c_1+e_1(S)c_2\) | Folgt aus der Reduktion von \(X^{t-1}\); die Vorzeichen in \(D_1^{(t)}\) stimmen. |
| 2 | \(c_0+e_1(U)c_1+(e_1(U)^2-e_2(U))c_2\) | Zweimalige Reduktion liefert genau diesen Koeffizienten. |
| 3 | Keine | Für jedes vorhandene Symboltripel werden alle Auswertungen auf den \(t-3\) Körperstellen getroffen. |

Das beweist beide Richtungen. Für \(t=3\) ist \(g=0\); bei Typ 2 ist der Rest schlicht \(c_0+x_0c_1+x_0^2c_2\). Der im allgemeinen Ansatz auftauchende Term \(e_2(U)X^{t-4}\) ist dann wegzulassen, nicht als negativer Exponent zu lesen. Bei \(t=4\) ist \(g\) konstant, bei \(t=q\) sind weiterhin alle Interpolationsstellen verschieden. Auch die Zeilenzahl stimmt: Verschiedene Polynome vom Grad \(<t\le q\) können nicht auf allen \(q\) Stellen übereinstimmen; verschiedene Zusatzsymbole unterscheiden die Zeilen ohnehin.

Es wird weder durch 2 noch durch 3 dividiert. Der Beweis gilt in beiden Charakteristiken und für Primzahlpotenzen. `full-bg3` impliziert alle `tspec`-Bedingungen durch Mengeninklusion; eine Umkehrung wird nicht benötigt.

### A2 — Lemma 1, `suff = 0` — **TRAGFÄHIG** (A §1.3)

Auf einer horizontalen Ebene ist die Typ-1-Abbildung eine Translation in zwei Koordinaten; auf einer \(x\)-Geraden ist die Typ-2-Abbildung eine Translation in einer Koordinate. S0 und S3 sind unmittelbar die entsprechenden Typbedingungen. Das gilt für jede Körperbeschriftung der kombinatorisch definierten Punkte. Insbesondere ist **kein** Ringisomorphismus \(\mathbb Z_q\cong\mathbb F_q\) vorausgesetzt.

### A3 — Satz 2, Zählung und Minimum — **FALSCH in der angegebenen Allgemeinheit** (A §2.4; BRIEF §1 A)

**Bijektion und beide Rohzählformeln: TRAGFÄHIG.** Die Umkehrung von \(\Phi\) liest \(a,d=a-b,s=2a+c\) ab; die dritte Differenz ist \(2d-s\). In der Beweiszeile „\((a,b,c)\in T\iff a+b+c=0\)“ muss allerdings \(d\in D\) vorausgesetzt werden. Im betrachteten Definitionsbereich ist das erfüllt. In der Inklusion–Exklusion haben die drei Einzelereignisse je \(qe\) Elemente. Zwei Paarüberschneidungen haben je \(e^2\) Elemente; die dritte hat bei ungeradem \(q\) ebenfalls \(e^2\), bei geradem \(q\) dagegen \(e^2+(e\bmod 2)\). Nach Translation von \(E\) nach \([0,e-1]\) ist die Dreifachüberschneidung wegen \(2e\le q-1\) ohne modularen Überlauf zählbar und hat \(\lceil e^2/2\rceil\) Elemente. Nach Abzug der \(q-e\) Diagonalfälle folgt die angegebene Formel.

**Konkrete Nachrechnung für gerades \(q\):** Für \(q=8,e=1\) ist \(D=\{0,\ldots,6\}\). Für \(d=0,\ldots,6\) gibt es der Reihe nach \(5,5,5,6,5,5,5\) zulässige \(s\ne d\). Also \(\mathrm{AP3}=36,\ |U|=288\) und \(m_{\rm raw}=8\cdot80+288=928\). Die geschlossene Formel ergibt ebenfalls \(64-24+3-8+1=36\).

**Kleinstes Gegenbeispiel zur Optimiererangabe:** Bei \(q=3\) ist \(e^*=\lfloor4/5\rfloor=0\) nicht zulässig. Das einzige zulässige \(e\) ist 1, mit \(m_{\rm raw}=45\). Für \(q\ge4\) ist das angegebene \(e^*\) ein Minimierer; das folgt aus
\[
\frac{m_{\rm raw}(e+1)-m_{\rm raw}(e)}q
=5e+\frac72-q+\frac{\sigma_q}{2}\big((e+1\bmod2)-(e\bmod2)\big),
\]
wobei \(\sigma_q=1\) für gerades und \(-1\) für ungerades \(q\) ist. Es gibt Bindungen in den Restklassen \(q\equiv3,4\pmod5\), sofern beide Nachbarwerte zulässig sind. Beispielsweise liefern bei \(q=9\) sowohl \(e=1\) als auch \(e=2\) genau 1323. Die Asymptotik \(19q^3/10-4q^2/5+O(q)\) stimmt **für die Rohgröße**. Im ausgeschriebenen Fehlerterm fehlt beim Beitrag \(\pm\tfrac12\) der Faktor \(e^*\bmod2\).

**Tatsächliche Listengröße: LÜCKE als Aussage über den Builder im gesamten Bereich von Satz 2.** Die Summe `m_raw + pad_light + exh` ist richtig, wenn alle angegebenen Vertreter ohne 6-Tupel-Duplikate emittiert werden. Das Zählargument allein beweist diese Voraussetzung nicht. Satz 3 behandelt zudem einen engeren Parameterbereich. Es fehlt entweder ein Platzierungslemma für die übrigen Parameter oder eine entsprechende Einschränkung der Größenaussage.

### A4 — Satz 3, Hall und Vollabdeckung — **LÜCKE für die Implementierung; mathematisches Platzierungsargument tragfähig** (A §2.3, §3)

1. **Leichte Ebenen und `3P`:** Einmalige Belegung jeder leichten Zelle und feste Owner-Koordinate liefern S0/S1 dort. Auf \(z^*\) können die verschiedenen `3P`-Tripel nicht untereinander kollidieren.
2. **Hall für `1P`:** Für `1P_ab` stimmen beide Gradabschätzungen: Jeder freie Buchstabe verliert höchstens zwei Positionen, und pro Position können höchstens \(2e\) Buchstaben verboten sein. Das „o. B. d. A.“ ist für gerades \(q\) aber nicht gerechtfertigt. Bei `1P_ac` beispielsweise kann die Zahl komplementärer `bc`-Paare bei festem \(c\) gleich \(e+1\) statt \(e\) sein. **Fehlender Zwischenschritt:** Die beiden Mengen *potenziell* verbotener \(b\)-Symbole haben mindestens das Symbol \(b=-a-c\) gemeinsam: Bei diesem Tripel sind alle drei Differenzen gleich und liegen wegen des ausstehenden `ac`-Paars in \(E\). Deshalb umfasst ihre Vereinigung trotzdem höchstens \(e+(e+1)-1=2e\) Symbole. Für `1P_bc` gilt dasselbe mit freiem \(a\). Die Abschätzung auf der Symbolseite bleibt in beiden Fällen \(q-2\). Damit stimmt der Zweifallbeweis von Hall für alle drei Paartypen. Die Rechnung läuft in \(\mathbb Z_q\), nicht in der Charakteristik des Liftkörpers.
3. **`U`, Auffüllung, S0–S3:** `U` ist von sämtlichen Geradentripeln disjunkt; Verschieben eines jeweils einmal platzierten `U`-Tripels erzeugt deshalb keine Kollision. Bei der Heavy-Auffüllung verhindert eine noch fehlende Koordinate ein Duplikat. S2 folgt aus den festen Paaren der Geraden, S3 aus \(T\), den komplementären Paaren und \(U\). „Exakt gedeckt“ in S3 darf nicht „global genau einmal“ heißen: Bei mehreren komplementären Paaren kann ein Tripel auf mehreren `1P`-Geraden vorkommen.
4. **Fehlendes Implementierungslemma:** Hall garantiert eine perfekte Zuordnung in `valid_adj`, nicht, dass `_max_bijection_gain` sie tatsächlich findet. Insbesondere ist ein maximales oder größtes Matching in `gain_adj` nicht automatisch zu einem perfekten Matching erweiterbar, wenn seine Kanten festgehalten werden. Für die behauptete Fehlerfreiheit des konkreten Builders muss dessen Routine entweder eine perfekte gültige Zuordnung nachweisen oder einen entsprechenden Rückfallpfad haben. Ebenso muss die Implementierung die beschriebenen Platzierungs- und Auffüllinvarianten einhalten. Die vorliegenden Texte reichen für diese Codeaussage nicht aus.

Der kleinste beanspruchte Fall \(q=5,e=1\) erfüllt \(2<3\). A §3 `[OFFEN 3]` behauptet zunächst das Gegenteil und korrigiert es dann in derselben Tabellenzeile. Der Fall \(2e=q-2\) bei geradem \(q\) ist von Satz 3 nicht erfasst; die Rohzählung ist davon unabhängig.

### A5 — Satz 4, LP-Optima — **TRAGFÄHIG für die ausgeschriebenen LPs** (A §4.1; B §1.1)

Die neun Dualgewichte für \(46/27\) sind nichtnegativ, ihr Skalarprodukt mit der rechten Seite ist \(46/27\), und alle 19 Spaltenschranken stimmen. Insbesondere ergeben sich für \(q_{LH},r_{LH},r_{HH}\) die Dualbelastungen \(6,11/2,3\) bei Kosten \(6,6,3\). Das Fünf-Term-Dual für \(49/27\) ist nach Entfernen der vier verbotenen Spalten zulässig; ohne das Verbot wäre es das nicht, etwa bei \(y_3\) mit Belastung \(3>1\).

Die folgende Nachrechnung der in B **aggregiert** angegebenen Primallösungen, in die Variablen von A zurückübersetzt, liefert die jeweils passende obere Schranke. Nicht genannte Variablen sind null.

| LP | Nichtnullvariablen in der Notation von A | Zielfunktionswert |
|---|---|---:|
| Frei | \(y_2=7/81,\ y_1=11/243,\ q_{LL}=2/81,\ q_{LH}=7/81,\ u_{L3}=1/81,\ z_1=1/243,\ z_0=8/27,\ r_{HH}=8/81,\ u_{H0}=8/81\) | \(46/27\) |
| Ohne `3P` in `LLL/LLH` | \(y_1=10/81,\ q_{LL}=1/9,\ u_{L1}=8/81,\ z_1=8/81,\ z_0=2/27,\ r_{HH}=4/27\) | \(49/27\) |

In der ersten Lösung sind alle neun Schranken scharf; in der zweiten sind `LightMass`, `HeavyCov`, alle Paarbedingungen und `T_LLH`, `T_LHH`, `T_HHH` scharf. Auch das in B §1.1 genannte `LP_49b` hat Wert \(49/27\): Dieselbe Primallösung ist zulässig, und in der Zeilenreihenfolge von A ist \((0,0,1,2,1,0,3,3,1/2)\) nach Entfernen von \(q_{LH},r_{LH}\) dual zulässig. Die Nebenwerte \(16/9\) ohne Heavy-`1P` und \(139/81\) ohne `0P` stimmen ebenfalls für die angegebenen Restriktionen.

**Geltungsbereich:** Das sind exakte Optima eines **asymptotischen** LPs, keine exakten endlichen CA-Untergrenzen. Endlich ist `LightMass` zunächst \(1-1/q\); auch Rundungen der Light-Größen und der Beitrag der `3P`-Tripel zur Typ-3-Abdeckung erzeugen Terme niedrigerer Ordnung. Es müssen außerdem die LP-Annahmen über Owner, Geradentypen, Bijektionen und getrennte Kostenrechnung gelten. Volle \(x\)-Geraden und horizontale Ebenen allein reichen nicht. A §4.2 grenzt allgemeine \(R_3\) zu Recht aus, formuliert den positiven Geltungsbereich mit „alle … \(x\)-Geraden-Bauarten“ aber zu weit. Ein endliches \(m<49q^3/27\) ist für sich kein Gegenbeispiel zu Satz 4.

## B. Verbesserungsbericht

| Aussage der Prüfliste | Urteil und Befund |
|---|---|
| **\(k\)-Block-Formel** | **TRAGFÄHIG als Rohzählung**, B §2.1. Vorausgesetzt ist, dass in jedem Off-Diagonalblock ein vollständiger interner lateinischer Block verwendet wird, nicht die Menge aller Tripel des Blocks. Bei \(n=q/k\) werden dann \(|T|=(1-1/k)q^2\) Tripel gewählt. Die drei Paarprojektionen bestehen jeweils genau aus den Off-Diagonalblöcken. Es gibt somit \((1+2/k)q^2\) Geraden und \(k(k-1)(k-2)n^3-|T|\) Resttripel. Das ergibt die behauptete Formel, insbesondere \(15q^3/8-3q^2/4\) und \(47q^3/25-4q^2/5\). Für \(q=8,k=4\) ergibt sich \(960-48=912\). **LÜCKE** für \(k\nmid q\) und für die behauptete tatsächliche Führungskonstante: Es fehlen eine Zähl- und Platzierungsschranke für die ungleichen Blöcke sowie eine Kontrolle der Zusatzpunkte nach Platzierung und Splitting. \(4\mid q\) deckt unter Primzahlpotenzen nur Zweierpotenzen ab. |
| **`3P`-Splitting erhält `suff = 0` und spart einen Punkt** | **FALSCH ohne Zusatzbedingungen**, B §1.1, §2.1–2.2. Das Ersetzen eines vorhandenen Punkts durch drei neue Punkte allein kostet \(3-1=2\) zusätzliche Punkte. Die Einsparung ist \(4-3=1\), wenn zugleich drei **bereits vorhandene** `U`-Vertreter an ihren Quellzellen entfernt werden. Eine ungesplittete Spalte erhält das ursprüngliche Typ-3-Tripel; die drei Ersatzpunkte erhalten die drei Zielpaare. Diese Bedingungen schützen aber nicht die Quellzellen: Ist etwa ein verschobener `U`-Punkt der einzige Träger eines erforderlichen Heavy-Symbols in seiner Quellzelle, geht dort S1 verloren. Es fehlt ein **Quellredundanzlemma** für S0–S2, einschließlich der gemeinsamen Wirkung mehrerer Entnahmen. Die in §2.1 genannte Heavy-Redundanz muss dafür konkret geprüft werden. Der feste Verlustterm \(2\sum 1_H\) folgt nicht für distinkte Heavy-Abdeckung: An der Zielzelle bleiben alle drei alten Symbole erhalten; der Verlust an den Quellen hängt von der Belegung ab. \(1319<1323\), `0/243` Nicht-\(x\)-Paare und `27/27` Owner sind miteinander vereinbare berichtete Messwerte. Sie beweisen nicht, dass die Einsparung **ausschließlich** auf Splitting zurückgeht. |
| **`B1_full`-Nichtübertragbarkeit** | **LÜCKE**, B §1.2. Unter den behaupteten Voraussetzungen stimmt die Rechnung: \((q-1)c_2q^2+(20/27)q^3+O(q^2)=(c_2+20/27)q^3+O(q^2)\) für beschränktes \(c_2\). Die Schwellen sind \(29/27\) bzw. \(34/27\), und \(91/68+20/27=3817/1836=2+145/1836\). Es fehlen zwei Anschlusslemmata: **(i)** Welche 2D-`M(R)`-Listen erhalten beim Einsetzen tatsächlich die benötigte 3D-Paar- und Tripelabdeckung? **(ii)** Gilt die zitierte Phase-8-Untergrenze für *genau diese* zulässigen Ersatzlisten? Satz C.1 liegt nicht bei. Selbst bei beiden Voraussetzungen ist nur bewiesen, dass **diese unveränderte Substitution** asymptotisch keine Verbesserung gegenüber \(2q^3\) liefert, nicht dass eine gültige Übertragung oder eine andere primzahlgeeignete Bauart unmöglich ist. |
| **Aggregatwerte `1885/1107` und `143/81` widerlegt** | **LÜCKE als Zertifikatsaussage; FALSCH bei wörtlicher Lesart**, B §1.1, C §1–2. Ein engeres LP widerlegt nicht das Optimum des ursprünglichen LPs. Es kann dessen Lösung als geometrisch nicht realisierbar oder für die engere Relaxation unzulässig ausweisen. Für eine exakte Prüfung fehlen das vollständige erweiterte Aggregat-LP und die zeilen-gekoppelten Matrizen samt Zertifikaten. Der lokale Dualtest in B ist dagegen nachvollziehbar: Die optimistische `2P`-Spalte hat unter \(y^*\) bei \(s=2/3\) Belastung \((3/4)(2/3)+(5/4)(2/6)+(3/4)(s/3)=13/12>1\). Das zeigt, dass **dieses** alte Dual nicht für die erweiterte Aggregatmatrix gilt; es zertifiziert kein neues Optimum. |

**Zur \(\Omega(q^3)\)-Aussage in A §4.2 und B §1.1:** Die Dreiecksargumentation betrifft die Paarprojektionen eines partiellen lateinischen Quadrats \(T\) von Dichte **gleichmäßig** mindestens \(\rho>0\). Die \(T\)-Dreiecke sind kantendisjunkt; unter dem verwendeten Dreiecks-Entfernungssatz folgt daraus die behauptete Größenordnung für zusätzliche Projektionsdreiecke \(U(T)\). Das ist keine Schranke für allgemeine \(R_3\). Zudem beweist \(|U(T)|=\Omega(q^3)\) **allein** keine Überlappung der komplementären Zylinder: Selbst bei disjunkten Zylindern der Dichte \(s=1/4\) bliebe ein positiver Anteil ungedeckt. Für echte PLS-Komplemente lässt sich die Überlappung direkt begründen: Bei festem \(a\) sind die Anzahlen fehlender `ab`- und `ac`-Paare gleich, etwa \(d_a\); der entsprechende Zylinderschnitt hat Größe \(\sum_a d_a^2\ge s^2q^3\). Dieses Argument lässt sich nicht ohne Weiteres auf die auf `HHH` beschränkten Teilzylinder in C übertragen.

## C. Zeilenkopplung und Obstruktionen

### C1 — Obstruktion 1 und \(46/27,\ 1879/1053,\ 49/27\) — **LÜCKE für die Optima; Zeilenungleichung TRAGFÄHIG** (C §1–2)

Für eine feste Zeile ist \(u_b+u_c+w\ge |A_H|\) eine notwendige Bedingung, wenn \(A_H\) dort vollständig abgedeckt werden muss. Bei Größen **pro Spalte** lautet die rechte Seite im balancierten Modell \(2q/3\); nach zusätzlicher Division durch \(q\) lautet sie \(2/3\). BRIEF und C wechseln zwischen den Einheiten. Die zyklischen Bedingungen stimmen. Die Grenze \(s\le1/3\) folgt für **gleich breite, überlappungsfrei gekoppelte** Blöcke auf derselben Zeile, nicht für einen isolierten Block. Auch die Zählung bei ein, zwei oder drei vollen Blöcken ist als Aussage über die beschriebenen Zeilenmuster richtig: Ein Einzelblock lässt eine ganze Heavy-Koordinate offen; zwei bzw. drei volle Blöcke liefern nur \(3/2\) bzw. \(1\) verschiedene Heavy-Inzidenzen pro Punkt.

Aus diesen Ungleichungen allein folgen die Solverwerte nicht. Es fehlen die Koeffizienten aller Zeilenmuster, ihre Kopplung an Paar- und Tripelbedingungen und je Variante ein zulässiger primaler und dualer Vektor mit gleichem Wert. Insbesondere ist das Neun-Term-Dual aus A **kein** Zertifikat für das neue LP, solange seine neuen Spalten nicht geprüft sind. \(1879/1053-143/81=20/1053\) stimmt; die Optimalität ist damit nicht nachgewiesen. Bei \(s=1/3\) berichtet C selbst eine optimale Lösung mit positivem `H_2P_vol`; „nutzlos“ kann dort nur „kein niedrigerer Zielfunktionswert“ bedeuten, nicht „in jedem Optimum null“.

### C2 — Obstruktion 2, Zylinderüberlappung und Cap \(1/2\) — **FALSCH als allgemeines Zylinderargument; LÜCKE für das geänderte LP** (C §2; behaupteter Verweis auf B §1.1)

Die behauptete Eindeutigkeit der degenerierten Partition ist falsch. **Kleinstes Gegenbeispiel:** Für drei Heavy-Mengen \(A,B,C\) der Größe 2 zerlege \(A=A_1\sqcup A_2\) in zwei Einermengen. Die Zylinder zu \(E_{ab}=A_1\times B,\ E_{ac}=A_2\times C,\ E_{bc}=\varnothing\) partitionieren \(A\times B\times C\) überlappungsfrei, obwohl zwei Familien nichtleer sind und keine \(H^2\) umfasst. Der angegebene Beweis in B §1.1 steht dort nicht.

Auch **gleiche Anzahlen** von Paaren in allen drei Familien begründen den Cap \(1/2\) nicht. Als Gegenrechnung im abstrakten Zylindermodell: Bei Heavy-Mengen der Größe 6 zerlege jede in zwei Hälften. Die drei Paarrechtecke \(A_1B_1,A_2C_1,B_2C_2\) liefern disjunkte Zylinder, die \(3/4\) des Produkts decken. Ergänzt man jede Paarfamilie von 9 auf 12 Paare, davon in der ersten drei Paare aus \(A_1B_2\), werden allein durch diese drei mindestens neun weitere Tripel neu gedeckt. Die Union deckt mindestens \(19/24\) des Produkts. Bei Gesamtpaarzahl \(|H|^2\) entspricht das einer Typ-3-Quote pro Geradenpunkt von mindestens \((2/3)(19/24)=19/36>1/2\). Das Gegenbeispiel betrifft die behauptete Zylinderfolgerung, nicht die Realisierung des ganzen Light+Heavy-Skeletts.

Soll der Cap dennoch aus zusätzlichen PLS-, Symmetrie- oder Platzierungsbedingungen folgen, fehlt genau dieses **quantitative Überlappungslemma**. Für die Zahl \(38/81\) fehlt ebenfalls eine Herleitung. Ob das LP **nach Einfügen** eines bestimmten Caps den Wert \(49/27\) hat, ist eine getrennte Frage; dafür fehlen Matrix und Zertifikate.

### C3 — Obstruktion 3, Light-Starvation und verteilte Blöcke — **LÜCKE; die Aussage pro festem Paar ist FALSCH** (C §2–3)

- **Padding:** Ein voller Block auf \(z^*\) deckt die genannten Paare und Tripel dort ab; er *verbietet* ihre erneute Verwendung auf \(z(a_0)\) nicht. Die Schranke \(q^2/3\) gilt als **Bilanz für das beschriebene Geradeninventar**, wenn bereits anderweitig verbuchte Vertreter nicht erneut zur Verfügung stehen, keine `3P` mit mindestens zwei Light-Symbolen zugelassen sind und außer den höchstens \(2q/3\) `1P_LL`-Zeilen kein weiteres budgetiertes Material für diese Ebene vorhanden ist. Dann fehlen \(q^2-(2q/3)q\) Punkte. Es fehlt ein **Inventar- und Kostenlemma**, das diese Voraussetzungen für die beanspruchte Familie herleitet und unbeabsichtigte Doppelverrechnung mit anderen Auffüllungen ausschließt. Ein einzelner solcher Block erzwingt nach dieser Rechnung \(\Omega(q^2)\), nicht \(\Omega(q^3)\); Letzteres setzt \(\Omega(q)\) betroffene Owner voraus. Der LP-Wert \(49/27\) mit `H_2P_vol = 0` ist ohne das entsprechende Zertifikat offen.
- **Verteilung über \(y=u\):** Für ein festes Paar \((a_0,c_v)\) erhält man einen Punkt je \(x\). Bei nichtkonstantem \(y(x)\) kollidieren zwei Punkte für mindestens ein \(\alpha\ne0\), da man \(\alpha=(x'-x)/(y-y')\) wählen kann. Das beweist aber nicht, dass **jedes** \(\alpha\ne0\) für dieses Paar ausfällt. Schon bei \(q=7\), Blockbreite 5 und \(v=0\) ist \(y(x)=(0,4,3,2,1,0,4)\). Für \(\alpha=-1\) ergibt \(x-y(x)\) modulo 7 die Permutation \((0,4,6,1,3,5,2)\); Typ 2 ist für diese Normale und dieses Paar erfüllt. Falls der Text stattdessen über **alle** \(c_v\) aggregiert, widerlegt dieses Beispiel die aggregierte Messung nicht. Dann muss die Aussage so bezeichnet werden; für Primzahlpotenzen allgemein fehlt ein Beweis, zumal die Restklassenbeschriftung nicht mit Körperarithmetik gleichgesetzt werden darf. Bei festem \(z\) ist \(\beta\) nur eine Translation. Ein `tspec`-Ausfall folgt erst, wenn eine fehlerhafte Normale tatsächlich in \(N_2^{(t)}\) liegt.

**Reichweite der drei Obstruktionen:** C benennt zwar die `H_2P_L_HH`-Familie und die LP-Varianten, formuliert im Kopf und in der Schlussbilanz aber zu stark. Nachgewiesen sind einzelne notwendige Zeilenbedingungen und bedingte Kosten für bestimmte Blockmuster. Weder drei unabhängige, additive \(\Omega(q^3)\)-Mehrkosten noch eine allgemeine Obstruktion für \(R_3\), für alle `suff = 0`-Listen oder auch für beliebiges Zeilen-Sharing folgen daraus.

## P1–P5 und Konsistenz

| Punkt | Urteil | Befund |
|---|---|---|
| **P1** | **FALSCH in der behaupteten Folgerung**, BRIEF §2; A §2.4, §3 | Aus `exh + pad_light = o(q³)` und der Band-Rohgröße folgt höchstens ein **eventueller** Gewinn gegenüber \(2q^3-q^2\), nicht einer für jedes \(q\ge7\). Gegenüber \(15q^3/8\) folgt für die Bandfamilie das Gegenteil: Schon der Rohwert hat die größere Führungskonstante \(19/10\). In der Tabelle von A ist \(q=19\) der erste aufgeführte Fall über \(15q^3/8\): \(12928>12860{,}625\). Für den Blockansatz braucht man eine getrennte Nettofehlerrechnung; selbst \(o(q^3)\) garantiert bei identischem Leitkoeffizienten kein striktes endliches Unterschreiten. |
| **P2** | **LÜCKE**, BRIEF §2; A §3 `[OFFEN 2]` | Korrekt als offen markiert. Es fehlt eine Schranke für die **nach konkurrierenden Entnahmen noch verfügbaren** `U`-Tripel pro Owner gegenüber \(q\) mal der Zahl seiner ungematchten Slots. Die endliche Nullserie reicht nicht. |
| **P3** | **LÜCKE**, BRIEF §2; A §3 `[OFFEN 3]`, B §2.1 | Korrekt als offen markiert, aber zu eng: Außer Rundung und Suchreduktion fehlen die Blockbilanz und Platzierungsinvarianten für \(k\nmid q\) sowie der Nachweis, welche Qualität die reduzierte Parametersuche überhaupt sichern soll. Die Gleichstände beim Rohminimum und der schon zulässige Fall \(q=5,e=1\) sollten ausdrücklich von offenen Fällen getrennt werden. |
| **P4** | **TRAGFÄHIG als Angabe der berichteten Prüfgrenzen**, BRIEF §2; A §2.4, C §3 | A berichtet direkten `full-bg3`-Check bis 17 für die dortigen acht Ordnungen, C für seinen anderen Prototyp nur bis 13. Ein korrekt ausgeführter `suff`-Check impliziert nach Lemma 1 bereits die mathematische Gültigkeit; ein zusätzlicher direkter Check ist eine Implementierungskontrolle. In BRIEF fehlt bei P4 diese Trennung nach Erzeuger und Prüflauf. |
| **P5** | **TRAGFÄHIG als Statusangabe**, BRIEF §2 | Dieses Gutachten prüft die eingefügten Texte, nicht die Arrays oder Governance-Nachweise. Es erledigt weder die unabhängige Arrayprüfung noch Regel 2c. |

**Versions- und Zahlendifferenzen:**

- BRIEF nennt `159dfa4`, A `0d6e9f5`, B `00c3653`, C `0686d85`; der Auftrag nennt `a5fff87`. Das kann eine Folge historischer Basen sein, ist aber ohne Zuordnung der Dateiversionen und Läufe nicht als einheitlicher Prüfstand nachvollziehbar. Satznummern und Hauptabschnitte der Checkliste stimmen; der oben beanstandete Beweisverweis C §2 → B §1.1 nicht.
- BRIEF §3 und B §3.2 stimmen bei den zehn gemeinsamen \(N\)- und Delta-Werten überein; auch die fünf vorliegenden \(t=4\)-Hashpräfixe passen. Die zugehörigen Vergleichs-\(k'\) weichen für \((q,t)=(7,4),(7,5),(7,6),(8,5),(9,5),(11,5)\) ab. B meldet für \(t>4\) noch „nicht ausgerollt“, BRIEF für fünf solcher Zellen Dual-Verify. Das ist als späterer Lauf plausibel, aber durch B §3 nicht belegt. Die angegebenen CLI-Optionen unterscheiden sich ebenfalls; ob es Aliasse sind, ist ohne Skripte nicht feststellbar.
- A §2.4 und B §2.1 nennen für die alten `m_det` bei \(q=19,23,25\) unterschiedliche Werte: \(12928/12899,\ 22978/23036,\ 29618/29705\). Die Läufe oder Parameter müssen gekennzeichnet werden. In B §2.1 ergibt für \(q=23\) die sichtbare Bilanz \(22701+199-53=22847\), nicht 22849; zwei zusätzliche Punkte fehlen in der Tabelle oder eine Zahl ist falsch.
- B §1.3 nennt \(m_{\rm raw}/q^3=2-s+\tfrac52s^2\) **exakt**. Das ist nur der führende Ausdruck; die endlichen Terme stehen in A §2.4. Bei \(q=9,e=1\) ist der exakte Wert \(1323/729=49/27\), nicht \(2-1/9+5/(2\cdot81)\).
- C §3 nennt \(27525\) „exakt“ den LP-Wert bei \(q=25\); \(143\cdot25^3/81=27584{,}8765\ldots\). Auch die additive Schlussbilanz ist nicht nachvollziehbar: In der `pair2`-Zeile sind \(27525+4214+398=32137\), nicht 31373, selbst ohne nochmalige Addition von `pad`. Wenn sich die Spalten überschneiden oder spätere Schritte Punkte entfernen, muss das ausgewiesen werden; als Beleg für drei additive Zusatzkosten taugt die Tabelle so nicht.

## Als bewiesen formuliert, aber nur numerisch berichtet oder nicht zertifiziert

1. **A §2.4, §4.2:** Die tatsächliche Bandführungskonstante \(19/10\) und die monotone Annäherung von `m_det/q³` sind nicht bewiesen. Algebraisch gesichert ist die Rohasymptotik; die tatsächliche Größe hängt an P1.
2. **A §3:** Die universelle Terminierung des konkreten Builders ist ohne Implementierungsnachweis nicht aus dem Hall-Argument ableitbar. Die dokumentierten Läufe ersetzen das fehlende Lemma nicht.
3. **B §1.3, §2.1:** Die Intervalloptimalität unter beliebigen zyklischen Differenzmengen ist nur bis \(q=13\) berichtet. Die allgemeine `suff=0`-Skalierung und die tatsächliche Führungskonstante \(\le15/8\) sind nicht aus der Rohformel und der Tabelle bewiesen.
4. **B §2.2:** Die ausschließliche Zuschreibung des \(q=9\)-Gewinns an Splitting und die behauptete Notwendigkeit großskaliger Umbauten folgen weder aus der Seed-Anatomie noch aus der lokalen Stopp-Signatur.
5. **C §2–3:** Für die zeilen-gekoppelten exakten Optima stehen Solverresultate, aber keine prüfbaren Zertifikate im Text. Der Cap \(1/2\), die allgemeine Zahl fehlerhafter Normalen und die drei unabhängigen additiven \(\Omega(q^3)\)-Kosten sind nicht allgemein bewiesen. Teilweise sind sie, wie oben gezeigt, in der angegebenen Form falsch.

## Gesamturteil

Satz 1, Lemma 1, die Rohzählungen und die beiden zentralen LP-Optima aus A sind tragfähig.  
Satz 2 braucht die Korrektur bei \(q=3\), eine Aussage zu Gleichständen und eine Trennung von Roh- und tatsächlicher Größe.  
Hall trägt auch für gerades \(q\), sobald der fehlende zyklische Zwischenschritt ergänzt ist; die Builder-Garantie bleibt ungeprüft.  
Bei `3P`-Splitting fehlen Quellinvarianten; bei `B1_full` fehlen die Anschlusslemmata zur 2D-Ersatzliste.  
Die Obstruktionen in C sind nicht als allgemeine oder additive Untergrenzen belegt; das Zylinderargument enthält ein Gegenbeispiel.  
P1–P5 sind damit nicht vollständig. Die mathematische Drittprüfung fällt für die vorliegende Fassung **mit Beanstandungen** aus.
