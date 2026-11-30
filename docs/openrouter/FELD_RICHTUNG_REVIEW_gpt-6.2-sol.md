> **OpenRouter-Antwort**
>
> - Modell: openai/gpt-6.2-sol
> - Betreiber: OpenAI (laut OpenRouter)
> - Datum: 30.11.2026, 21:05
> - Batch: Auftrag openrouter:batch-1796059310-Zvh7iS2xq8cwSMCk8XQ8, abgegeben 30.11.2026, 18:21, fertig 30.11.2026, 18:27
> - Eingelesene Dateien: speichert OpenRouter nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 30.278 · Ausgabe 12.561 (davon Denken 8.883) · gesamt 42.839
> - Kosten laut OpenRouter: 0,09 US-$
> - Datenregel: Batch: laut OpenRouter kein Training (Konto-Regel und Betreiber aus provider.only); kein ZDR, 30 Tage gespeichert, USA
> - Denkstufe: high
> - finish_reason: stop

---

Geprüft sind die Anhänge, nicht der Live-Stand von `main`. Keine Suchläufe.

## 1. Gegenlesen: `RICHTUNGSMENGEN.md`

| Stelle | Urteil | Befund |
|---|---|---|
| §1, Aussage R und Folgerung | **trägt** | Für \(r\le T\le q\). Die Voraussetzung \(r\le T\) explizit machen; sonst ist schon \(q^{T-r}\) als Zahl der unteren Koeffizientenbelegungen falsch. |
| §2, Summenlemma und Folgerung für \(k=q+2\) | **trägt mit Lücke** | Das Summenlemma gilt allgemein; Beweis unten. Aussage B gilt im Lift genau mit den angegebenen Ausnahmen. Die Aussage „genau die Fälle, in denen ein OA existiert“ **trägt nicht als Folgerung über beliebige OA**. Mit dem Zusatz „in dieser Lift-Familie“ ist sie richtig. |
| §3, Sättigung | **trägt mit Lücke** | Das Sättigungskriterium trägt. „Bei \(q=13\) ab \(T=5\)“ stimmt im Messfenster \(T\le6\), aber nicht für den gesamten Geltungsbereich: Nach der angegebenen Tabelle ist das genaue Intervall \(5\le T\le11\). „Wächst“ nicht als Inklusion der Richtungsfamilien lesen. Die Tabellenzahlen sind gerechnet, hier nicht neu ausgezählt. |

**Beweis von R.** Für feste Werte auf \(S\) ist die Polynomfaser \(P_0+m_S\mathbb F_q[x]_{<j}\). Ihre Projektion auf die obersten \(r\) Koeffizienten ist genau \(u(P_0)+V_S\). Über alle Wertevorgaben reicht \(P_0\) durch die Polynome vom Grad \(<T-j\); ihre obersten Koeffizienten belegen die unteren \(r-j\) Plätze des \(r\)-Blocks frei. Die \(j\) Erzeuger von \(V_S\) haben wegen der Monizität von \(m_S\) gestaffelte Leitkoeffizienten in den übrigen \(j\) Plätzen. Damit kommen alle Nebenklassen vor. Ein Treffer in \(A_{J,\lambda}\) liefert eine Zeile, weil der Lift zu diesem Vertreter alle unteren Koeffizientenbelegungen enthält. Aus den obersten Koeffizienten von \(m_S\) folgt auch die behauptete Abhängigkeit von \(e_1,\ldots,e_{r-1}\).

**Beweis des Summenlemmas.** Sei \(1\le h\le q-1\). Für \(p\nmid h\) verschiebt Translation die Summe um \(ha\) und erreicht damit jeden Wert. Sei nun \(p\mid h\).

- **Jede Summe \(b\ne0\):** Wähle eine eindimensionale \(\mathbb F_p\)-Gerade \(D\) durch \(0\), die \(b\) nicht enthält. Das geht, da \(p\mid h\) in diesem Bereich \(q>p\) erzwingt. Wähle \(h/p\) Nebenklassen von \(D\), darunter \(D\), aber nicht \(b+D\). Ihre Vereinigung hat Summe \(0\): Bei ungeradem \(p\) hat jede Nebenklasse Summe \(0\); bei \(p=2\) hat jede dieselbe Summe \(d\ne0\). **Für \(p=2\) und ungerades \(h/2\)** ist die Ausgangssumme daher \(d\); ersetze dann \(0\) durch \(b+d\), das ebenfalls in der ausgeschlossenen Nebenklasse \(b+D\) liegt. In den übrigen Fällen ersetze \(0\) durch \(b\).
- **Summe \(0\), \(p\) ungerade:** Eine Vereinigung von \(h/p\) Nebenklassen genügt.
- **Summe \(0\), \(p=2\):** Für \(4\mid h\) genügen Nebenklassen eines zweidimensionalen \(\mathbb F_2\)-Unterraums. Bei \(h=2\) ist die Summe zweier verschiedener Elemente nie \(0\); Komplementbildung schließt auch \(h=q-2\) aus. Sonst gilt für \(h\equiv2\pmod4\) bereits \(6\le h\le q-6\) und \(q\ge16\). In einem vierdimensionalen Unterraum \(W=U\oplus V\) mit \(\dim U=\dim V=2\) ist \((U\setminus\{0\})\cup(V\setminus\{0\})\) eine Nullsummenmenge der Größe \(6\), ihr Komplement in \(W\) eine der Größe \(10\). Mit Vierer-Nebenklassen außerhalb \(W\) erhält man daraus alle benötigten Größen.

**Konsequenz für \(k=q+2\).** Aussage A bleibt auch in den Ausnahmefällen hinreichend. Außerhalb der Ausnahmen ist die Bedingung nach R identisch mit der bei \(T=2\). In den Ausnahmen widerlegt die Liste
\[
R=\{(c,d,a=c,b=d):c,d\in\mathbb F_q\}
\]
Aussage B: Jede \(a\)-Klasse trifft alle geforderten Richtungen außer ihrer eigenen Richtung \((0,1)\), jede \(b\)-Klasse alle geforderten Richtungen. Die Bedingungen für \(j=0,2\) sind erfüllt. Der Lift ist wegen seiner Zeilenzahl \(q^T\) ein OA, \(M(R)\) aber kein Stärke-2-CA. Außerhalb der Ausnahmen ergäbe ein Index-1-OA **im Lift** ein \(\mathrm{OA}(q^2;2,q+2,q)\). Das ist unmöglich: Zu einer festen Zeile müssen die \(q-1\) anderen Zeilen mit gleichem Symbol je Spalte disjunkt sein, also \(k(q-1)\le q^2-1\).

**Präzisierung zu §3.** Für \(q=13\) erhält Komplementbildung die Anzahl der Paare, denn sie bildet \((e_1,e_2)\) auf \((-e_1,e_1^2-e_2)\) ab. Nach der Tabelle sind also genau \(h=3,\ldots,10\) gesättigt; beide Typen sind es gleichzeitig genau für \(T=5,\ldots,11\). Mehr Paare bedeuten nicht automatisch Inklusion: \((0,0)\) kommt bei \(h=1\) vor, bei \(h=2\) nicht. Die Zahl \(1{,}86\) bleibt unerklärt.

## 2. Literaturstatus der Blockaden

„Unsicher“ heißt: keine Lösung der **konkreten** Aussage sicher bekannt, nicht: nachgewiesen literaturoffen. Die vier ausgewiesenen Prüfschulden sind ausgelassen.

| ID | Befund |
|---|---|
| BL-PRIM | **Unsicher.** Blokhuis’ Schranke für nichttriviale blockierende Mengen in \(\mathrm{PG}(2,p)\) betrifft die einzelne Symbolklasse, nicht deren gekoppelte Belegung. Die Repo-Schranken beweisen auch nicht die Existenz einer Leitkonstante. |
| BL-QUAD | **Unsicher.** Bruens Blocking-Set-Schranke mit Baer-Unterebenen im Gleichheitsfall löst das Problem für einzelne kleine Klassen, nicht die gekoppelte Konstruktion oder die Existenz von \(c\). |
| BL-REST | **Wörtlich bereits gelöst:** Satz U und U′ gelten auch für Nichtquadrate, etwa \(m\ge827\) bei \(q=27\) aus U′. Ist eine **stärkere** Schranke als U/U′ gemeint, fehlt das Ziel; Literaturstatus **unsicher**. |
| BL-CAN | **Der Schluss aus dem Modell allein trägt nicht.** Eine Untergrenze für eine Teilfamilie ist keine für das Minimum über alle Arrays. Universell gilt \(N\ge q^t\); Bushs Index-1-Schranke gibt für ungerades \(q\) bei \(t=3,\ k=q+2\) bereits \(N\ge q^3+1\), unabhängig vom Modell. Ein allgemeiner Transfer der Modellschranken ist mir nicht bekannt. |
| BL-OA | **Linear gelöst, nichtlinear unsicher.** Balls Satz über Arkaden über Primkörpern schließt die linearen Fälle aus. Für die zwölf konkreten nichtlinearen Fälle kenne ich keine Entscheidung; der Anhang referiert denselben Stand. Die Dualität linearer MDS-Codes entscheidet diese Fälle nicht. |
| BL-LIFT | **Mathematisch für \(v=q\) gelöst:** Die obige Faserrechnung liefert A. Auch für \(T=q+1,q+2\) prüft man nur die tatsächlich vorkommenden \(S,J\); die Stärke-2-Bedingungen genügen weiterhin. Ein maschinengeprüfter Beweis ist nicht vorgelegt; ein publizierter identischer Liftsatz ist mir nicht sicher bekannt. |
| P1 | **Unsicher.** Die Rohasymptotik kontrolliert `exh + pad_light` nicht; die endlichen Werte belegen kein \(o(q^3)\). |
| P2 | **Unsicher; zuerst Geltungsbereich klären.** `THEOREMS` §3 nennt `pad_light = 2` bei \(q=23\) für B. Gehört B zur beanspruchten Familie, ist P2 bereits widerlegt. |
| P3 | **Unsicher.** Die konkreten Rundungs- und Platzierungsinvarianten sind konstruktionsspezifisch; Prüfungen bis \(25\) ersetzen die Restklassenargumente nicht. |
| P6 | **Existenz gelöst, Builder-Garantie unsicher.** Hall bzw. ein exakter Matching-Algorithmus genügt für die Existenz. Ob `_max_bijection_gain` unter diesen Voraussetzungen immer perfekt zuordnet, folgt daraus nicht. |
| P7 | **Unsicher.** Die strikte Hall-Abschätzung entscheidet den Gleichheitsfall \(2e=q-2\) nicht. |
| P8 | **Unsicher.** Die Prüfungen nach dem Splitting zeigen keine Quellredundanz bei beliebigen gleichzeitigen Entnahmen. |
| P9 | **Unsicher.** Die Konstante ist gerechnet. Weder die Erhaltung der 3D-Abdeckung noch die Anwendbarkeit von C.1 auf genau die Ersatzlisten folgt daraus. |
| P10 | **Unsicher.** Die zertifizierten Optima aus M3 Satz 4 betreffen andere LPs. Solverwerte im zeilengekoppelten Modell sind keine Zertifikate für P10. |
| P11 | **Uneingeschränkt trägt die Schranke nicht**, sofern die gemeldeten Gegenbeispiele unter ihre Hypothesen fallen. Für tatsächlich realisierbare `HHH`-Zylinder ist der Status **unsicher**; dafür müssen die zusätzlichen Hypothesen benannt werden. |
| BL-HEBB | **Unsicher.** `LANDKARTE` zeigt einen Tabellenbefund, keine universelle Schwelle. Mehr erforderliche Richtungen liefern für sich keine quantitative Kostenschranke. |
| BL-SPIEL | **Standardmodell bekannt, konkretes Problem unsicher.** Die Inzidenz von Zeilen und Pflicht-Tupeln ist ein Set-Cover-Modell; private Tupel erklären lokale Unbeweglichkeit. Daraus folgt noch keine Schranke für koordinierte Umbauten. |

## 3. Drei Ansätze, nach erwartetem Nutzen

1. **BL-OA: zwei Schnitte gemeinsam linearisieren.**  
   **Erster Schritt, bewiesen:** Fixiert man in einem Index-1-OA eine Spalte, haben zwei verschiedene Schnitte in jeder \(t\)-Spaltenprojektion disjunkte Bilder. Sind beide unter **denselben** Symbolumbenennungen affin-linear, sind diese Bilder affine Hyper­ebenen, also parallel. Die Projektionen auf ein festes Informationsset von \(t-1\) Spalten plus je eine weitere Spalte zeigen, dass beide Schnitte dieselbe Richtung \(D\) haben. Aus der Differenz \(w\) ihrer Verschiebungen entsteht dann der lineare \([q+2,t]\)-MDS-Code \(\{(d+\alpha w,\alpha):d\in D,\ \alpha\in\mathbb F_q\}\), über den betrachteten Primkörpern ein Widerspruch.  
   **Widerlegbare Vorhersage:** Bei \(q=11,t=4\) lassen sich zwei *einzeln* zum erweiterten Reed–Solomon-Code isotopische Schnitte mit disjunkten Viererprojektionen gemeinsam affinisieren. Ein Gegenpaar reicht; Schnitte außerhalb dieser Klasse bleiben zunächst offen.  
   **Abgrenzung:** Ein lokales Hindernis für fremde OA, keine Erweiterungssuche und keine Aussage nur über Lift-Arrays.

2. **BL-HEBB: Fehlpunkte in Horizontalschichten mit Typ 2 und 3 koppeln.**  
   **Erster Schritt, bewiesen:** Fehlt in einer Typ-1-Symbolklasse \(A\) ein Punkt einer Horizontalschicht \(H\), dann gilt \(|A\setminus H|\ge |D_1|\). Die geforderten Geraden durch den Fehlpunkt sind außerhalb von \(H\) disjunkt. Bei \(q=13,T=4\) ist \(|D_1|=169\) nach der Tabelle. Die nächste Aufgabe ist, diese Schichtrestriktion mit den paarweisen und dreifachen Labelpflichten zu koppeln, ohne dieselben Vertreter mehrfach als Kosten anzusetzen.  
   **Widerlegbare Vorhersage:** Jeder \(T=4\)-Lift dieser Form bei \(q=13\) braucht mindestens \(\lceil(7/4)13^3\rceil=3845\) Vertreter. Das wäre ein quantitativer Teilbefund, keine Herleitung von \(1{,}86\).  
   **Abgrenzung:** Untergrenzenargument für beliebige Vertreterlisten; weder Wiederaufnahme der `M3-TSPEC`-Suche noch des Blockmuster-LP `M3-H2PLHH`.

3. **BL-SPIEL: Zertifikat gegen gekoppelte Eintragsänderungen.**  
   **Erster Schritt, prüfbar:** Für jede Zeile und jedes Spaltenpaar \(i,j\) markieren, ob es ein privates \(t\)-Tupel auf einer Spaltenmenge mit \(i,j\) gibt. Sind alle Paare markiert, kann eine Eintragsänderung in Spalte \(i\) nicht durch Änderung nur einer weiteren Zeile repariert werden, außer durch einen Zeilentausch: Die zweite Zeile müsste danach wegen der verlorenen privaten Tupel in *allen* Spalten mit der ursprünglichen ersten Zeile übereinstimmen.  
   **Widerlegbare Vorhersage:** Beim vorhandenen \((3,11,9)\)-Array mit 972 Zeilen sind alle Paare markiert. Ein fehlendes Paar widerlegt das Zertifikat, nicht notwendig die lokale Starrheit.  
   **Abgrenzung:** Feste Zeilenzahl, keine Zeilenstreichung, keine Kandidatensuche; ausgewertet wird nur die Inzidenz des vorhandenen Arrays.

## 4. Denkbare Brücken für `FELD.md` §2

In den Anhängen nicht als benutzt belegt:

| Gebiet | Denkbare Methode |
|---|---|
| Algebraische Kombinatorik | **Spekulation:** Semidefinite Schranken aus dem Hamming-Assoziationsschema, mit lokalen Mehrfachtreffern als Variablen. Ziel: Aussagen über beliebige Arrays nahe \(q^t\), nicht nur über ein Blockinventar. |
| Designtheorie | **Spekulation:** Stärke-3-Schnitte aus BL-OA als Laguerre-Ebenen behandeln. Invarianten ihrer Generatoren und Kreise könnten gemeinsame Symbolumbenennungen einschränken. |
| Additive Kombinatorik | **Spekulation:** Inverse Sätze für kleine Differenzmengen auf die schweren Mengen in P11 anwenden. Große Zylinderüberlappung könnte strukturierte Ausnahmen erzwingen, statt einer falschen universellen \(1/2\)-Schranke. |
| Probabilistische Hypergraphentheorie | **Spekulation:** Ein Fast-Matching per Nibble für P1/P2. Zuerst Grade und Kodegrade des Hypergraphen zulässiger Light-Belegungen abschätzen; selbst ein Fast-Matching müsste anschließend noch die Platzierungsinvarianten erhalten. |
