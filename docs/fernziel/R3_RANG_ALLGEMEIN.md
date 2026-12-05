# RANG-ALLGEMEIN – Projektive Rang-Konstruktion für k = t + r

**Status C – Herleitung zur unabhängigen Abnahme durch Claude.** ChatGPT, 05.12.2026. Ein Durchgang. Keine Selbstabnahme, kein Neuheitsanspruch, keine Repository- oder Tafeländerung.

## 0. Quellenstand, Ergebnis und Abbruch

Gelesen im Repo `Justus42/covering-arrays-theory`, `main @ c025be0fa5b0c4ea13f5d949b1647b3bf11a0d16` (Merge PR #161):

- [R3_OBEN.md §3, O4–O6](https://github.com/Justus42/covering-arrays-theory/blob/c025be0fa5b0c4ea13f5d949b1647b3bf11a0d16/docs/fernziel/R3_OBEN.md): Ausgangskonstruktion und Erwartungswert.
- [R3_OBEN_GEGENLESE_CLAUDE.md](https://github.com/Justus42/covering-arrays-theory/blob/c025be0fa5b0c4ea13f5d949b1647b3bf11a0d16/docs/fernziel/R3_OBEN_GEGENLESE_CLAUDE.md): O4a/b, O5, O6 abgenommen (B).
- [FERNZIEL.md, §2 R2–R4](https://github.com/Justus42/covering-arrays-theory/blob/c025be0fa5b0c4ea13f5d949b1647b3bf11a0d16/docs/fernziel/FERNZIEL.md), RULES.md (§4 Vorab-Prüfregel, §5 Handover), einschlägige Zeilen des Ansatzregisters und Schluss von RUN_LOG.md.

**Ergebnis:** Die beauftragten Sätze (R1), (R2) tragen nach der folgenden vollständigen Herleitung. Um die Satznummern nicht mit den Tafelzeilen R1/R2 zu verwechseln, werden sie im Bericht als (RA1), (RA2) bezeichnet. Für festes r und q=s+1 gilt eine gleichmäßig in t gültige obere Schranke Δ≤(r+1+O_r(1/q))q^{t−1}. In R2 folgt für q=2^h+1 eine Obergrenze der Ordnung q^{q−2}. Keine neue Untergrenze und insbesondere keine Behauptung, dass Δ diese obere Ordnung tatsächlich erreicht.

**Abbruch:** Ein vollständiger Durchgang; danach Schluss. Kein Gegenbeispiel zu RA1 gefunden (der universelle Beweis steht unten); keine Konstantenoptimierung, kein Solver, keine Array-Ausrollung, keine Literaturrecherche. Tabellenvergleich 30 Ziele (davon 14 mit direkten Roh-Tabellenzeilen), keine Unterschreitung. Die mathematische Aussage ist unabhängig von der Tabellenrechnung.

Belegarten: **Herleitung C** = vollständig ausgeschrieben, noch nicht unabhängig abgenommen. **Rechnung** = tatsächlich ausgeführte Ganzzahl-/Bruchrechnung, kein Verifier eines Arrays. **D** = Einordnung bzw. offene Frage. Bereits abgenommene Eingänge bleiben B.

## 1. (RA1) Universelle Überdeckung (Herleitung C)

Seien s≥2 eine Primzahlpotenz, K=F_s, q=s+1, t≥0 und r≥1 ganze Zahlen. Setze n=t+r und D=t+2r−1=n+r−1. Eine t-Festlegung (im Auftrag „t-Fläche“) bedeutet: t beliebige verschiedene Koordinaten und ihre Symbole sind fixiert, die übrigen r Koordinaten sind frei; geometrisch ist das eine r-dimensionale Koordinatenfläche. Stärke 0 bedeutet, dass mindestens ein Wort existiert (die leere Projektion muss getroffen werden). Wir verwenden diese Konvention auch für CAN(0,n,q)=1.

Die Symbolmenge Q besteht aus den eindimensionalen Unterräumen von K², also q=(s²−1)/(s−1)=s+1 Punkten von PG(1,s). Wähle je Symbol a einen Repräsentanten u_a≠0; z. B. (1,a) für a∈K und (0,1) für ∞. Wähle beliebige lineare Abbildungen T_i:K²→K^D, i=1,…,n. Setze

$$A(T_1,\ldots,T_n)=\{a\in Q^n:\operatorname{rank}_K(T_1u_{a_1},\ldots,T_nu_{a_n})<n\}.$$

Diese Menge ist unabhängig von der konkreten Wahl der Repräsentanten: Multiplikation einer einzelnen Spalte mit einem Nichtnullskalar ändert den Rang nicht. Jedes Wort wird höchstens einmal gezählt.

**(RA1)** Für **jede** Wahl der Abbildungen T_i trifft A jede t-Festlegung, d. h. A ist ein CA der Stärke t (als Menge, ohne Wiederholungen).

**Beweis.** Fixiere eine t-elementige Indexmenge F⊆[n] und beliebige Symbole a_i für i∈F. Sei I=[n]∖F die r-elementige Menge freier Indizes. Sei W⊆K^D der Spann der t festgelegten Bildvektoren.

Fall I: dim W<t. Für jede Wahl der r freien Symbole ist der Rang höchstens dim W+r<t+r=n. Also liegt die ganze Fläche in A.

Fall II: dim W=t. Die festgelegten Vektoren sind unabhängig. Der Quotient V=K^D/W hat Dimension D−t=2r−1. Für i∈I sei T̄_i:K²→V die Komposition von T_i mit der Quotientenabbildung.

IIa: Mindestens eine T̄_i ist nicht injektiv. Wähle 0≠x∈ker T̄_i und das Symbol a_i zur Geraden Kx. Dann ist T_i(u_{a_i})∈W. Die r−1 anderen freien Symbole sind beliebig; sie erhöhen die Dimension höchstens um r−1. Der Gesamtrang ist höchstens t+r−1<n.

IIb: Alle T̄_i sind injektiv. Betrachte die lineare Abbildung

$$L:\bigoplus_{i\in I}K^2\longrightarrow V,\qquad (x_i)\longmapsto\sum_{i\in I}\bar T_i(x_i).$$

Der Definitionsraum hat Dimension 2r, der Zielraum 2r−1, also ist ker L≠0. Wähle (x_i)∈ker L, nicht den Nullvektor. Für jede Nichtnullkomponente x_i wähle das Symbol a_i zur Geraden Kx_i. Schreibe x_i=λ_i u_{a_i}, λ_i∈K^×. Für Nullkomponenten wähle ein beliebiges Symbol und setze λ_i=0. Dann

$$\sum_{i\in I}\lambda_i\bar T_i(u_{a_i})=0,$$

wobei mindestens ein λ_i≠0. Diese echte lineare Relation im Quotienten hebt sich zu einer Relation zwischen freien und fixierten Vektoren in K^D: die Summe der freien Vektoren mit den Koeffizienten λ_i liegt in W und lässt sich als Linearkombination der fixierten Vektoren schreiben. Die resultierende Relation ist nichttrivial, da wenigstens ein freier Koeffizient ungleich null ist. Also ist der Gesamtrang <n. Das vervollständigte Wort liegt in A.

Damit sind alle Fälle abgedeckt. Die Fixierung und die T_i waren beliebig. Der Beweis setzt keine gegenseitige Lage der Bilder, keine Injektivität der ursprünglichen T_i, keine Zufallsannahmen und keine Linearität über einem Körper der Ordnung q voraus. Insbesondere funktionieren auch Nullabbildungen. □

### 1.1. (RA1-max) Warum die Dimension maximal ist (Herleitung C)

Für die universelle Garantie der **genau hier definierten** Rangverlustmenge ist D=t+2r−1 die größte zulässige Dimension. Bei D'=t+2r hat der Quotient bereits Dimension 2r, sodass eine Summe freier Bilder direkt sein kann. Das ist nicht bloß eine Lücke der Methode, sondern liefert ein konkretes Gegenbeispiel zur universellen Aussage bei höherer Dimension.

Für beliebiges D'≥t+2r wähle linear unabhängige Basisvektoren e_1,…,e_{t+2r} in K^{D'}. Fixiere F={1,…,t}. Setze T_i(x,y)=x e_i für i∈F und fixiere das Symbol mit Repräsentant (1,0) (oder dessen skalares Vielfaches). Für die r freien Koordinaten i=t+j, j=1,…,r, setze

$$T_{t+j}(x,y)=x e_{t+2j-1}+y e_{t+2j}.$$

Jede freie Symbolwahl liefert einen Nichtnullvektor in ihrer eigenen zweidimensionalen Koordinatenebene. Diese Ebenen und die t fixierten Richtungen bilden eine direkte Summe. Jede der q^r Vervollständigungen hat Rang n. Somit verfehlt A die fixierte Fläche. Für t=0 entfällt der erste Teil, das Argument bleibt gültig. RA1-max behauptet nicht, dass es keine speziellen günstigen Matrizen in höherer Dimension geben kann; es widerlegt nur die Garantie für alle T_i.

### 1.2. Randfälle und Bezug zu O4 (Herleitung C)

- r=1: D=t+1=n; im unabhängigen Fall hat V Dimension 1. Jede K²→V ist nicht injektiv (Fall IIa). Die allgemeine CAN-Zahl ist sogar exakt q^t: auf Q=Z/qZ verwende alle Wörter mit Summe 0, sodass jede Fixierung von t Koordinaten genau eine Ergänzung hat. Die triviale untere Schranke q^t folgt aus einer t-Projektion. Die Rang-Mittelwertschranke in RA2 muss dieses Optimum nicht erreichen. t=0 eingeschlossen.
- r=2: D=t+3=n+1, Quotientdimension 3. IIb entspricht der Schnittgeraden der beiden zweidimensionalen Bildräume. RA1 und RA2 sind genau O4a/b; keine neue Aussage für r=2.
- t=0: Es gibt nur die leere Festlegung. W=0, Fall II liefert mindestens ein Wort in A. Keine Division durch t und keine zusätzliche Voraussetzung t≥1.

## 2. (RA2) Exakte Größenabschätzung (Herleitung C)

Unter denselben Voraussetzungen existiert für jedes einzelne (s,t,r) eine Wahl der T_i mit

$$\boxed{|A|\le B(s,t,r):=\left\lfloor q^{t+r}\left(1-\prod_{h=r}^{t+2r-1}(1-s^{-h})\right)\right\rfloor.}\tag{RA2}$$

Insbesondere CAN(t,t+r,q)≤B(s,t,r).

**Beweis.** Wähle die n linearen Abbildungen unabhängig uniform aus Hom_K(K²,K^D), also jede D×2-Matrix gleichwahrscheinlich. Fixiere ein Wort a∈Q^n. Für jeden i ist die Auswertungsabbildung T_i↦T_i(u_{a_i}) linear und surjektiv (u_{a_i}≠0 lässt sich zu einer Basis ergänzen). Jede Faser hat s^D Elemente. Somit sind die n Bildvektoren unabhängig uniform in K^D. Nullvektoren sind eingeschlossen. Unabhängigkeit gilt hier über i bei festem Wort; eine Unabhängigkeit der Ereignisse für verschiedene Wörter wird nicht behauptet und nicht benötigt.

Da D≥n, beträgt die Wahrscheinlichkeit linearer Unabhängigkeit

$$\prod_{j=0}^{n-1}(1-s^{j-D})=\prod_{h=D-n+1}^{D}(1-s^{-h})=\prod_{h=r}^{t+2r-1}(1-s^{-h}).$$

Nach j unabhängigen Vektoren hat deren Spann genau s^j Elemente, daher der Faktor für den nächsten Vektor. Sei p=1 minus dieses Produkt. Linearität des Erwartungswertes gibt E|A|=q^n p. Mindestens eine Wahl im endlichen Matrizenraum hat |A|≤E|A|; da |A| ganzzahlig ist, folgt RA2. RA1 garantiert für jede Wahl die Überdeckung, nicht nur mit positiver Wahrscheinlichkeit. □

Die Quantoren lauten ∀s,t,r ∃(T_i) mit RA2 und ∀(T_i) gilt RA1. Keine gemeinsame Wahl über verschiedene n, kein effizienter Suchalgorithmus und keine explizit ausgerollte Matrixinstanz werden behauptet. Der Erwartungswert ist eine exakte rationale Zahl. Für eine zulässige Wahl ist B≥q^t notwendig und folgt bereits aus RA1.

## 3. (RA3) Endliche und asymptotische Überschussgrenze (Herleitung C)

Schreibe Δ(t,k,q)=CAN(t,k,q)−q^t. Die Vereinigungsabschätzung (oder Induktion über die Produktfaktoren) ergibt

$$p\le\sum_{h=r}^{D}s^{-h}=s^{-r}\frac{1-s^{-n}}{1-s^{-1}}\le s^{-r}\frac{s}{s-1}.$$

Damit erhalten wir die beauftragte endliche Abschätzung, sogar mit einem endlichen geometrischen Summenfaktor:

$$\boxed{0\le\Delta\le B-q^t\le q^t\left[(1+1/s)^r\frac{s}{s-1}(1-s^{-n})-1\right]\le q^t\left[(1+1/s)^r\frac{s}{s-1}-1\right].}\tag{RA3}$$

Für jedes feste ganzzahlige r≥1 ist

$$(1+1/s)^r\frac{s}{s-1}=1+\frac{r+1}{s}+O_r(s^{-2}).$$

Das folgt aus dem binomischen Satz (r fest) und s/(s−1)=1+1/s+O(s^−2). Mit q=s+1 und 1/s=1/q+O(q^−2) folgt

$$\boxed{\Delta(t,t+r,q)\le(r+1+O_r(1/q))q^{t-1}.}\tag{RA3a}$$

Die Fehlerkonstante hängt ausschließlich von r ab, nicht von t. Die Aussage gilt gleichmäßig für alle ganzzahligen t≥0, auch t=t(q)→∞, entlang q−1 Primzahlpotenz. Für r=1 ist Δ=0 bereits exakt; für t=0 ebenfalls. Das Symbol O_r bedeutet, dass bei festem r eine Konstante C_r existiert. Eine einheitliche Konstante über unbeschränkt wachsendes r folgt nicht. Insbesondere kein Übergang mit r→∞ in RA3a ohne erneute Auswertung von RA3.

## 4. Folgerungen für die Anzeigetafel (Herleitung C, Einordnung D)

### 4.1. (RA4) R2: t=q−1, r=3

Sei q=2^h+1, h≥1 ganzzahlig, also ungerade und s=2^h Primzahlpotenz. Dann t=q−1, n=q+2 und r=3. Aus RA3a folgt

$$\boxed{\Delta(q-1,q+2,q)\le(4+O(1/q))q^{q-2}.}\tag{RA4}$$

Die in FERNZIEL.md abgenommene Untergrenze R2-K ist (1−o(1))q^{t−2}=(1−o(1))q^{q−3}. Auf der genannten Folge erhält man damit bedingt auf Abnahme von RA4

$$(1-o(1))q^{q-3}\le\Delta(q-1,q+2,q)\le(4+O(1/q))q^{q-2}.$$

Die exponentielle Lücke beträgt noch eine Potenz q. Das ist keine Bestimmung der Ordnung von Δ. Die frühere LIN-2D-Schranke q^{t−1/2} gilt auf Quadraten; die beiden oberen Schranken gelten auf unterschiedlichen Alphabetfolgen, nicht als punktweise Verbesserung für alle Quadrate. Die neue obere Schranke ist dennoch für eine unendliche Folge ungerader q nahe der Untergrenze R2-K. Keine Behauptung über q, die nicht s+1 sind.

### 4.2. (RA5) R4: k=q+2, r=q+2−t

Für 3≤t≤q ist 2≤r≤q−1. Es ist wichtig, die **Größe der garantierten oberen Schranke** von der unbekannten tatsächlichen Größenordnung von Δ zu unterscheiden. Zur gleichmäßigen Einordnung der endlichen Formel setze U=(1+1/s)^r. Aus p≥s^−r (der erste Faktor 1−s^−r genügt) und der geometrischen oberen Schranke folgt exakt

$$U\le q^r p\le U\frac{s}{s-1}.$$

Daraus folgt für den nicht abgerundeten Erwartungswertüberschuss E_*=q^n p−q^t:

$$q^t(U-1)\le E_*\le q^t(U-1+U/(s-1)).$$

Der Unterschied zwischen B−q^t und E_* ist kleiner als 1. Die folgenden Aussagen betreffen diese Obergrenzen, nicht eine neue untere Schranke an CAN:

1. **Fester Abstand q−t=j≥0 (oder beschränkter Abstand):** r=j+2 ist fest (bzw. in einer endlichen Menge). RA3a gibt Δ≤(j+3+O_j(1/q))q^{t−1}. Entlang q=s+1 umfasst das t=q (R3-Rand), t=q−1 (R2) und t=q−2, q−3, … mit jeweils festem Abstand. Die Obergrenze ist O(q^{t−1}) mit gleichmäßig in t gültiger Konstante bei beschränktem r. Für die garantierte Schranke ist die Ordnung tatsächlich Θ(q^{t−1}), da U−1≥r/s und t→∞ in diesem Regime. Für Δ selbst wird Θ nicht beansprucht.
2. **Unbeschränktes r=o(q):** r/s→0, r→∞. Wegen log(1+1/s)=1/s+O(s^−2) gilt U−1=(1+o(1))r/s; U/(s−1)=O(1/s)=o(r/s). Folglich B−q^t=(1+o(1))r q^{t−1}. Insbesondere Δ=O(r q^{t−1})=o(q^t), aber eine absolute O(q^{t−1})-Schranke folgt aus diesem Erwartungswert nicht mehr. Beispiel r=Θ(q^α), 0<α<1: Δ=O(q^{t−1+α}).
3. **r=Θ(q):** Ist r/q→ρ∈(0,1], so U→exp(ρ), U/(s−1)→0. Damit B−q^t=(exp(ρ)−1+o(1))q^t. Ohne Grenzwert, aber bei r/q von null getrennt und ≤1, ist die garantierte obere Schranke Θ(q^t). Also erst bei linearem Abstand q−t bleibt aus der Formel nur eine obere Schranke der Ordnung q^t; der Übergang ist nicht scharf bei irgendeinem einzelnen festen t. Eine stärkere Konstruktion oder tatsächliches Δ=o(q^t) ist dadurch nicht ausgeschlossen.

Für r unbeschränkt ist die Aussage über die Größe der Schranke keine Konstantenoptimierung, sondern eine direkte Einordnung der gegebenen Formel. Alle obigen Grenzübergänge nutzen q→∞ entlang q=s+1. Für R4s sonstige q ist die neue Aussage nicht beauftragt. O6 bleibt als früherer Satz für r=2 unverändert.

### 4.3. R1: t=3, r=q−1=s (D, mit Rechnung)

Hier r/q→1. RA5(3) liefert B=(exp(1)+o(1))q³ und B−q³=(exp(1)−1+o(1))q³. Somit ist dieser Erwartungswertansatz für das Ziel Δ=o(q²) nutzlos; er verbessert nicht einmal die Ordnung eines kubischen Überschusses. Das stimmt mit R1_OBEN.md, direkter Rangübertragung, überein. Kein Ausschluss besserer gezielter Matrizenwahlen. Keine neue R1-Bauart.

### 4.4. R3: Einordnung (D)

Bei r=2 ergibt RA2 O4 wortgleich und RA3 ohne den endlichen Faktor O5. Keine Verbesserung oder neue Leitkonstante für γ(q) im Auftrag. Für t=q folgt Δ=O(q^{q−1}), wie bereits aus O4; B2 liefert unten (2−o(1))q^{q−2}. Die Aussage über γ(q) für große t wird nicht mit einer bereits gelösten Ordnung bei t=q verwechselt.

## 5. Vorab-Tabellenvergleich (Rechnung)

### 5.1. Fixierter Tabellenstand und Vergleichsregel

`chrispbsmolen/ca-tools`, `main @ 648d1b549f406eba7fdf156a134da61ff0313f7a` (aktuell beim Abruf). Drei vollständige CSV-Dateien über das GitHub-Lesewerkzeug abgerufen:

| Datei | Git-Blob-SHA |
|---|---|
| `table/ca_frame.csv` | `e36bfd28f4f8205d8d30b817b29727f0cdc068c8` |
| `table/ca_table.csv` | `19c6ff922451a64e67f48a14d1cfc0b7a04c7507` |
| `table/derived.csv` | `cdb54a1f2a6a09e857e22bfb0cd2e09601edcc5f` |

[Fixierter Tabellenordner](https://github.com/chrispbsmolen/ca-tools/tree/648d1b549f406eba7fdf156a134da61ff0313f7a/table).

Parameter: q∈{3,5,9} (s=2,4,8), r∈{3,4}, k=t+r. Es werden nicht nur exakt passende gespeicherte Zeilen verglichen, sondern gemäß RULES §4 auch alle Werte für größeres k'≥k bei gleichem t,q (Spaltenstreichung). Effektiver Vergleichswert C_tab = min der N unter diesen zulässigen Einträgen in ca_frame und derived. Die Rohdatei ca_table wird zusätzlich geprüft: Minimum über CITED, VERIFIED und SCREENED, keine FAILED_PENDING_RECHECK oder DISPUTED. Diese Rohminima unter k'≥k stimmen für alle 30 Ziele mit den effektiven Vergleichswerten überein. Kein passender Eintrag in derived mit k=t+r; auch die Einbeziehung größerer k' aus derived ändert die Minima nicht. Bei mehreren minimierenden k' wird das kleinste in der Vergleichsansicht (ca_frame bzw. derived) gewählt. Der direkte Rohwert in der Tabelle unten ist das Minimum der zulässigen exakt passenden Rohzeilen; er kann von C_tab abweichen.

Die einschlägigen Tabellen enthalten für diese q die Stärken 2 bis 6. Für jede davon ist für beide r ein Vergleichswert über k'≥k vorhanden. Insgesamt 30 Zellen, darunter 14 mit direkten Rohzeilen (11 in der verdichteten ca_frame). Das ist die vollständige Menge der hier vergleichbaren Zellen; insbesondere gibt es in diesem Tabellenstand keinen passenden R2-Vergleich für q=9,t=8. t=0,1 sind nicht als Tabellenzellen enthalten und nicht ergänzt worden. Keine weitere Literaturrecherche gemäß Auftrag: externe Ergebnistabellen der zitierten Arbeiten wurden nicht separat abgefragt. Für die negative Entscheidung genügt der Tabellenabgleich, denn ein kleinerer externer Vergleichswert kann keine der hier bereits nicht unterschreitenden Rang-Schranken zu einem Gewinn machen.

### 5.2. Ergebniswerte

B = abgerundeter Erwartungswert (RA2), Abstand = B−C_tab in Zeilen. Ein positiver Abstand bedeutet, dass die garantierte Existenzschranke schlechter ist als die Tabelle, nicht dass jede mögliche Wahl der T_i schlechter sein müsste. Die exakten Brüche vor Abrundung stehen in §5.4. Striche in der direkten Spalte bedeuten, dass der Vergleichswert durch Spaltenstreichung begründet ist. k' in Klammern ist die Quellenbreite.

| q | t | k | r | Direkt (roh) | C_tab (k') | B | Abstand |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 2 | 5 | 3 | 11 | 11 (5) | 54 | +43 |
| 3 | 2 | 6 | 4 | — | 12 (7) | 86 | +74 |
| 3 | 3 | 6 | 3 | 33 | 33 (6) | 165 | +132 |
| 3 | 3 | 7 | 4 | 39 | 39 (7) | 260 | +221 |
| 3 | 4 | 7 | 3 | 123 | 123 (7) | 499 | +376 |
| 3 | 4 | 8 | 4 | — | 135 (9) | 783 | +648 |
| 3 | 5 | 8 | 3 | 381 | 381 (8) | 1503 | +1122 |
| 3 | 5 | 9 | 4 | 405 | 405 (10) | 2355 | +1950 |
| 3 | 6 | 9 | 3 | 1377 | 1377 (9) | 4517 | +3140 |
| 3 | 6 | 10 | 4 | — | 1431 (11) | 7072 | +5641 |
| 5 | 2 | 5 | 3 | — | 25 (6) | 64 | +39 |
| 5 | 2 | 6 | 4 | 25 | 25 (6) | 81 | +56 |
| 5 | 3 | 6 | 3 | 125 | 125 (6) | 324 | +199 |
| 5 | 3 | 7 | 4 | 165 | 165 (8) | 406 | +241 |
| 5 | 4 | 7 | 3 | 825 | 825 (7) | 1620 | +795 |
| 5 | 4 | 8 | 4 | 1006 | 1000 (9) | 2032 | +1032 |
| 5 | 5 | 8 | 3 | 5000 | 5000 (8) | 8104 | +3104 |
| 5 | 5 | 9 | 4 | — | 5625 (12) | 10161 | +4536 |
| 5 | 6 | 9 | 3 | — | 28125 (11) | 40520 | +12395 |
| 5 | 6 | 10 | 4 | — | 28125 (11) | 50809 | +22684 |
| 9 | 2 | 5 | 3 | — | 81 (10) | 131 | +50 |
| 9 | 2 | 6 | 4 | — | 81 (10) | 148 | +67 |
| 9 | 3 | 6 | 3 | — | 729 (10) | 1185 | +456 |
| 9 | 3 | 7 | 4 | — | 729 (10) | 1334 | +605 |
| 9 | 4 | 7 | 3 | — | 6561 (10) | 10673 | +4112 |
| 9 | 4 | 8 | 4 | — | 6561 (10) | 12010 | +5449 |
| 9 | 5 | 8 | 3 | — | 59049 (10) | 96062 | +37013 |
| 9 | 5 | 9 | 4 | — | 59049 (10) | 108093 | +49044 |
| 9 | 6 | 9 | 3 | — | 531441 (10) | 864563 | +333122 |
| 9 | 6 | 10 | 4 | 531441 | 531441 (10) | 972844 | +441403 |

**Ergebnis: 0 von 30 Zellen unter der Tabelle.** Auch alle 14 direkten Rohwerte werden verfehlt. Keine Zelle zur Meldung; kein Array erzeugt, keine Suche gestartet. Gerade für die kleinen s ist der asymptotische Vorfaktor noch groß. Die Tabelle widerlegt den allgemeinen Existenzsatz nicht. Der wissenschaftliche Gewinn liegt in den allgemeinen asymptotischen Folgerungen, nicht in diesen Einzelzellen.

### 5.3. Rechenweg und reproduzierbarer Tabellenabruf

Aus RA2 ist der exakte Erwartungswert

$$E=q^{t+r}\frac{s^L-\prod_{h=r}^{D}(s^h-1)}{s^L},\qquad L=\sum_{h=r}^{D}h=\frac{(t+r)(t+3r-1)}2.$$

Diese rein ganzzahlige Form und die direkte Multiplikation von Brüchen wurden unabhängig gegeneinander geprüft. Die GitHub-Abfrage und Tabellenauswahl liefen in JavaScript mit BigInt; die Ergebnisdaten wurden zusätzlich im folgenden ausgeführten Python-Programm mit Fraction nachgerechnet. Kein Gleitkomma im Vergleich.

Portabler Tabellen-Nachbau für Claude (auf den drei lokalen Dateien des fixierten ca-tools-Commits; nicht zusätzlich ausgeführt, weil die eigentliche CSV-Auswahl im GitHub-Lesewerkzeug lief):

```python
import csv
from pathlib import Path
root = Path('table')
rows = []
for file in ('ca_frame.csv', 'derived.csv', 'ca_table.csv'):
    with (root/file).open(encoding='utf-8', newline='') as f:
        for a in csv.DictReader(f):
            if file == 'ca_table.csv' and a['tier'] not in {
                    'CITED','VERIFIED','SCREENED'}:
                continue
            if not all((a.get(key) or '').isdigit() for key in ('t','v','k','N')):
                continue
            t,q,k,N = (int(a[key]) for key in ('t','v','k','N'))
            if q in (3,5,9): rows.append((file,q,t,k,N))
data = []
for q in (3,5,9):
    for t in sorted({a[2] for a in rows if a[1] == q}):
        for r in (3,4):
            k=t+r
            tab=[(N,k0) for f,q0,t0,k0,N in rows
                 if f!='ca_table.csv' and q0==q and t0==t and k0>=k]
            raw=[(N,k0) for f,q0,t0,k0,N in rows
                 if f=='ca_table.csv' and q0==q and t0==t and k0>=k]
            direct=[N for N,k0 in raw if k0==k]
            if not tab:
                assert not raw
                continue
            ref,k0=min(tab)
            assert min(raw)[0]==ref
            data.append((q,t,r,min(direct,default=0),ref,k0))
assert len(data)==30 and sum(row[3]>0 for row in data)==14
print(data)  # muss DATA im ausgeführten Rechenprogramm ergeben
```

Ausgeführtes Rechenprogramm `rang_compare.py` (die Vergleichsdaten DATA sind die extrahierten und fixierten Tabellenwerte):

```python
from fractions import Fraction as F
from math import prod
from hashlib import sha256
# q,t,r, raw direct minimum (0=none), comparison minimum, source k
DATA = [
(3,2,3,11,11,5),(3,2,4,0,12,7),
(3,3,3,33,33,6),(3,3,4,39,39,7),
(3,4,3,123,123,7),(3,4,4,0,135,9),
(3,5,3,381,381,8),(3,5,4,405,405,10),
(3,6,3,1377,1377,9),(3,6,4,0,1431,11),
(5,2,3,0,25,6),(5,2,4,25,25,6),
(5,3,3,125,125,6),(5,3,4,165,165,8),
(5,4,3,825,825,7),(5,4,4,1006,1000,9),
(5,5,3,5000,5000,8),(5,5,4,0,5625,12),
(5,6,3,0,28125,11),(5,6,4,0,28125,11),
(9,2,3,0,81,10),(9,2,4,0,81,10),
(9,3,3,0,729,10),(9,3,4,0,729,10),
(9,4,3,0,6561,10),(9,4,4,0,6561,10),
(9,5,3,0,59049,10),(9,5,4,0,59049,10),
(9,6,3,0,531441,10),(9,6,4,531441,531441,10),
]
EXPECTED = [54,86,165,260,499,783,1503,2355,4517,7072,64,81,324,406,1620,2032,8104,10161,40520,50809,131,148,1185,1334,10673,12010,96062,108093,864563,972844]

def mean(q,t,r):
    s=q-1
    return q**(t+r)*(1-prod(1-F(1,s**h) for h in range(r,t+2*r)))

lines=[]
for j,(q,t,r,raw,ref,k0) in enumerate(DATA):
    p=mean(q,t,r); B=p.numerator//p.denominator
    assert B==EXPECTED[j]
    assert B>=q**t
    assert B>ref
    assert k0>=t+r
    if raw: assert ref<=raw
    lines.append(f'| {q} | {t} | {t+r} | {r} | {raw or "—"} | {ref} ({k0}) | {B} | {B-ref:+d} |')
    print(q,t,r,p,B,ref,B-ref)
print('targets',len(DATA),'direct',sum(raw>0 for q,t,r,raw,ref,k0 in DATA),'hits',sum(B<row[4] for B,row in zip(EXPECTED,DATA)))
# independent integer form of expectation
for q,t,r,*_ in DATA:
    s=q-1; exps=range(r,t+2*r)
    den=s**sum(exps)
    num=q**(t+r)*(den-prod(s**h-1 for h in exps))
    assert F(num,den)==mean(q,t,r)
print('all exact product cross-checks PASS')
```

### 5.4. Vollständige Rohausgabe: exakte Brüche

Spalten: q, t, r, E (gekürzter exakter Bruch), B, C_tab, Abstand. Die Brüche sind die Erwartungswerte, nicht etwa die nichtganzzahligen Größen tatsächlicher Arrays. Ausgeführt mit `python3 /tmp/rang_compare.py > /tmp/rang_compare.out`. SHA-256 der Rohausgabe (inkl. abschließendem Zeilenumbruch): `e16af92db012c96dcc797463a8a22f89295ef12f5f5c6347ed04659c22b2bc78`.

```text
3 2 3 1825216011/33554432 54 11 43
3 2 4 47356293483927/549755813888 86 12 74
3 3 3 1420751429343/8589934592 165 33 132
3 3 4 146538780667145019/562949953421312 260 39 221
3 4 3 2196798128135523/4398046511104 499 123 376
3 4 4 903588166721334789711/1152921504606846976 783 135 648
3 5 3 6770829038407273431/4503599627370496 1503 381 1122
3 5 4 11123273582146774460628243/4722366482869645213696 2355 405 1950
3 6 3 41668305476324599612539/9223372036854775808 4517 1377 3140
3 6 4 273611052752539658501241350343/38685626227668133590597632 7072 1431 5641
5 2 3 72925559381403125/1125899906842624 64 25 39
5 2 4 24564071077809341779984375/302231454903657293676544 81 25 56
5 3 3 23913474856345684984375/73786976294838206464 324 125 199
5 3 4 128809965984484001010804060078125/316912650057057350374175801344 406 165 241
5 4 3 31349514803858168729175078125/19342813113834066795298816 1620 825 795
5 4 4 2701463927797024532485582420411699609375/1329227995784915872903807060280344576 2032 1000 1032
5 5 3 164369143213650487808315701324609375/20282409603651670423947251286016 8104 5000 3104
5 5 4 226617801805405052122739768585501974357501953125/22300745198530623141535718272648361505980416 10161 5625 4536
5 6 3 3447109566523476541998206627039733376953125/85070591730234615865843651857942052864 40520 28125 12395
5 6 4 76040532854315230912680628133029535248590889812490234375/1496577676626844588240573268701473812127674924007424 50809 28125 22684
9 2 3 4978095896698974834295977/37778931862957161709568 131 81 50
9 2 4 24636637186870912138020902918142784527/166153499473114484112975882535043072 148 81 67
9 3 3 751687343619156601488132912403983/633825300114114700748351602688 1185 729 456
9 3 4 238081284237620505205673490559037791843281595257/178405961588244985132285746181186892047843328 1334 729 605
9 4 3 908010931643842235886114276433291093080441/85070591730234615865843651857942052864 10673 6561 4112
9 4 4 18405931610273608196672747212695724040845350875096284641471/1532495540865888858358347027150309183618739122183602176 12010 6561 5449
9 5 3 8774727479434715458079544991219382395527882448714431/91343852333181432387730302044767688728495783936 96062 59049 37013
9 5 4 11383614495423956581683968333264961633998730931509519489542440613478729/105312291668557186697918027683670432318895095400549111254310977536 108093 59049 49044
9 6 3 678369051308230469021340506921456695282610468954369715873509193/784637716923335095479473677900958302012794430558004314112 864563 531441 333122
9 6 4 56323874634370088612620244427411402656177441436643914062196726978167320669402002543/57896044618658097711785492504343953926634992332820282019728792003956564819968 972844 531441 441403
targets 30 direct 14 hits 0
all exact product cross-checks PASS
```

## 6. Prüfliste für Claude / Abnahmeentscheidung

1. RA1: beliebige T_i; W hat höchstens Dimension t; im unabhängigen Fall Quotientdimension 2r−1. Im nichtinjizierenden Fall ist jede Kernrichtung ein verfügbares Symbol. Im injizierenden Fall existiert der nichttriviale Kern der direkten Summenabbildung; Nullkomponenten der Relation erlauben beliebige Symbole, die Hebung der Relation bleibt nichttrivial.
2. RA1-max: explizite direkte Summe t fixierter Richtungen und r Zweierblöcke bei D'≥t+2r; verfehlte Fläche. Maximalität nur für die universelle Garantie, nicht für alle speziellen Matrizen.
3. Randfälle r=1, t=0; r=2 exakt O4. Repräsentantenwahl und kein Mehrfachzählen.
4. RA2: Auswertung uniform wegen Surjektivität, unabhängig über die Koordinaten eines festen Wortes, nicht über die Wörter. Produktindex D−n+1=r, letzter Index D. Erwartung/Abrundung.
5. RA3: geometrische Reihe mit n Termen, gleichmäßige in t gültige Konstante für festes r. Kein Wechsel zu unbeschränktem r ohne separate Abschätzung.
6. RA4/RA5: R2-Exponenten q−2 oben gegen q−3 unten; in R4 beschränkter Abstand, sublinear wachsender Abstand und linearer Abstand getrennt. Nur die *garantierte obere Schranke* besitzt die angegebene Θ-Ordnung, nicht notwendigerweise Δ. R1 r=s liefert kubischen statt subquadratischen Überschuss. R3 keine neue γ-Schranke.
7. Tabellen: Git-Commit und Blobs, Roh- und verdichtete Tabellenwerte, Spaltenstreichung, Brüche/Abrundungen, 30 Vergleiche. Keine Rekord- oder Neuheitsbehauptung.

**Vorschlag für die Tafel nach unabhängiger Abnahme:** R2, Obergrenze auf q=2^h+1: Δ≤(4+O(1/q))q^{q−2}; R4, q−1 Primzahlpotenz: allgemeine RA2/RA3, für festen Abstand j=q−t gilt Δ≤(j+3+O_j(1/q))q^{t−1}; R3 nur Verweis auf die Verallgemeinerung des bestehenden O4. Bis dahin Status C. Keine Änderung der Tafel durch diesen Auftrag.

**Abbruch:** RA1 und RA2 vollständig hergeleitet, Pflichtpunkte einschließlich negativer Tabellenprüfung erledigt. Keine Optimierung der Konstanten, keine zusätzlichen Bauarten, kein Literaturabgleich. Keine weitere Recherche oder Berechnung in diesem Durchgang.

```HANDOVER
branch: main (read-only)
commit: c025be0fa5b0c4ea13f5d949b1647b3bf11a0d16
target: RANG-ALLGEMEIN / RA1-RA5; R2/R4 Obergrenze
live_record: ca-tools @ 648d1b549f406eba7fdf156a134da61ff0313f7a, 0/30 unter Tabelle
files: 1 lokal neu R3_RANG_ALLGEMEIN.md / 0 Repo-geändert / geschützte Pfade leer
run_log_last_3:
  2026-12-04 R1D-Q5-EXAKT: UNSAT, DLX offen
  2026-12-04 LIN2D-EXTERN: 2x byte-gleich, ca_count + zaehler.c
  2026-12-04 TB-SDP: 278 / 3284, numerisch, Abbruch
gate_status: RA1 kein Gegenbeispiel; RA2 hergeleitet C; Tabellenvergleich abgeschlossen; keine Array-Abnahme
deviations: keine separate Literaturtabellenprüfung (Auftragsausschluss); keine Array-Suche, kein Solver, kein Repro-Lauf von Arrays; Budget nur Herleitung und exakte Rechnung
unverified: RA1-RA5 Herleitung C bis Gegenlese; keine Neuheitsprüfung
repro: python3 rang_compare.py > rang_compare.out (Code §5.3)
sha256: e16af92db012c96dcc797463a8a22f89295ef12f5f5c6347ed04659c22b2bc78 (Rohausgabe)
decision_question: RA4 Delta <= (4+O(1/q)) q^(q-2), z.B. q=5,t=4,k=7 B=1620 vs Tabelle 825; Gegenlese des Satzes, kein Arrayauftrag.
```
