> **OpenRouter-Antwort**
>
> - Modell: openai/gpt-6.2-sol
> - Betreiber: OpenAI (laut OpenRouter)
> - Datum: 29.11.2026, 13:35
> - Tokens: Eingabe 22.590 · Ausgabe 4.913 (davon Denken 2.609) · gesamt 27.503
> - Kosten laut OpenRouter: 0,11 US-$
> - Datenregel: kein Training (data_collection: deny)
> - Denkstufe: high
> - finish_reason: stop
> - Eingelesen: docs/openrouter/PHASE8_BAER_V2_AUFTRAG.md (3.419 Zeichen), docs/phase8/BAER_V2_BEWEIS_ALLGEMEIN.md (9.727 Zeichen), docs/phase8/BAER_V2_SPEZIFIKATION.md (5.816 Zeichen), docs/PHASE8_ARGUMENTE.md (36.449 Zeichen)

---

| Prüfschritt | Urteil | Befund |
|---|---|---|
| Wohldefiniertheit und Punktabdeckung | korrekt | Jede Regel ist im jeweiligen Parameterbereich definiert; jeder Punkt erhält mindestens einen Vertreter. |
| Lemma B, a- und b-Seite | korrekt | Beide linearen Gleichungen und beide Ausweichfälle liefern den verlangten Geradentreffer. |
| Lemma B, „genau dann“ auf \(d\ne0\) | falsch wörtlich | Für \(F=0\) kann `Fuell` das Baer-Symbol \(0\) auch außerhalb der angegebenen Fälle erzeugen. Für den Beweis genügt die Hinrichtung von den Bedingungen zum Treffer. |
| Geradentreffer für \(V_m\) | korrekt | Je Seite liegt eine volle Waagerechte im Träger. |
| Paarabdeckung \((K,K),(V,K),(K,V),(V,V)\) | korrekt | Die konstruierten Zeugen benutzen jeweils den tatsächlich geltenden Zweig der Spezifikation. |
| (R1), (R2), Charakteristik und Ränder | korrekt | Keine Annahme über ungerade Charakteristik, Primzahlordnung oder eine spezielle Basiswahl. |
| Zählformel und \(v=q\) | korrekt | Die Formel zählt Listeneinträge; in dieser Bauart sind sie zugleich verschiedene Tupel. |
| Abgrenzung und Satz C.2 | korrekt als bedingte Aussage | §7 sollte kein asymptotisches Koeffizientenlimit suggerieren. C.2 selbst lag nicht vor. |

**Gesamturteil für Satz B2: trägt.** Die wörtlich falsche Trägercharakterisierung betrifft nur zusätzliche Fülltreffer. Keine der drei Bedingungen von \(M(R)\) und keine Zählung hängt von ihr ab.

### Abdeckung und Körperarithmetik

**Lemma B.** Aus \(c=\beta-\alpha/w\) folgt auf \(d\ne0\) tatsächlich
\[
(c-i\omega)w=(\beta-i\omega)w-\alpha.
\]
Auf der a-Seite ist der Koeffizient von \(w_1\) gleich \(p_2(\beta)-i\), auf der b-Seite der Koeffizient von \(w_2\) gleich \(e_0(p_2(\beta)-i')\). Ist der jeweilige Koeffizient ungleich null, gibt es genau eine Lösung für die freie Koordinate; \(w\ne0\) ist durch die festgehaltene Nichtnullkoordinate gesichert. Verschwindet der Koeffizient, gilt \(p_2(\beta)=i\) bzw. \(i'\). Der Punkt \((\beta,0)\) liegt auf \(c+\alpha d=\beta\), und dort erreicht \((t+l)\bmod n\) jedes \(j\) bzw. \(j'\) genau einmal **pro Seite**. Der Träger ohne Füllvorkommen hat je Seite \(n\) Waagerechte mit je \(n\) Punkten außerhalb \(d=0\), plus \(n\) Punkte auf \(d=0\).

Die wörtliche Ausnahme: Bei \(n=2,\ F=r=0\) ist \(K(1,0)=0\). Auf \(w=1\) ist \(a=0\) durch `Fuell`, obwohl \(w_2=0\); auf \(w=\omega\) ist \(b=0\) durch `Fuell`, obwohl \(w_1=0\). Die beiden „genau dann“-Sätze sollten ausdrücklich auf Nichtfüllvorkommen beschränkt werden.

**Paarabdeckung.** Für \((K,K)\) sind auf \(w=i'+i\omega\) beide K-Regeln aktiv; die beiden Koordinaten von \(cw\) lassen sich unabhängig vorgeben. Für die gemischten Paare lautet die disjunkte Zerlegung, mit \(\iota\) als Index des jeweiligen K-Symbols:

- \(m<r,\ \iota=m\): Auf der Achsengeraden gilt der konstante Zweig \(\iota<r\); die K-Koordinate ist surjektiv.
- \(m<r,\ \iota\ge r\): Es gilt der variable Zweig. Bei \((V,K)\) auf \(w=i'\) wird \(p_2(cw)=\mathrm{Fn}[m]\) gesetzt und \(p_1(cw)\) für \(j'\) gewählt. Bei \((K,V)\) auf \(w=i\omega\) wird \(p_1(cw)=\mathrm{Fn}[m]\) gesetzt und \(p_2(cw)\) mit der nötigen konstanten Verschiebung für \(j\) gewählt.
- \(m<r,\ \iota<r,\ \iota\ne m\), oder \(m\ge r\): In beiden Fällen liegt \(V_m\) in \(L(\iota)\); bei festem Listenplatz durchläuft \(t\) alle K-Indizes. Die Klammer im Beweis beschreibt dieselbe Restmenge, ihre beiden Alternativen überlappen aber ohne den Zusatz \(m<r\).

Für \((V,V)\) ist bei \(s=0\) jedes Paar ausdrücklich zugeteilt; bei \(s\ge1\) wählt man \(t=(m_b-m_a)\bmod F<F\le n\). Für den **Geradentreffer** liegt bei \(m<r\) die jeweilige ausgelagerte Waagerechte vollständig im Träger, bei \(m\ge r\) die Waagerechte \(d=0\).

**Ränder und (R2).** Aus \(e_0=0\) würde \(\omega(\omega-e_1)=0\) folgen, im Widerspruch zu \(\omega\notin\mathbb F_n\). Für \(z=z_1+z_2\omega\) ist daher \(p_1(z\omega)=e_0z_2\) mit \(e_0\ne0\). Das gilt auch für \(n=4,8,9\); weder Division durch \(2\) im Körper noch \(\omega^2\in\mathbb F_n\), Spur oder Norm werden gebraucht. Die Nummerierung ist eine konsistent verwendete Aufzählung mit Null zuerst; die Modulo-Rechnungen betreffen Indizes, nicht Körperwerte. Bei \(F=0\) ist \(r=0\) und alle V-Fälle entfallen; bei \(r=0\) entfallen die ausgelagerten Zweige; bei \(r=F\) entfallen die Fälle \(m\ge r\); bei \(F=n\) ist \(s\ge1\); bei \(r=n-1\) gilt für jeden Nichtnullindex \(\iota<r\). Das gilt auch für \(n=2\), wo es nur den Nichtnullindex \(0\) gibt.

### Zählung von Hand

Außerhalb \(d=0\) stehen \(q(q-1)\) Einträge. Auf \(d=0,\ c_2\ne0\) gibt es \(n\) Punkte je Index, also
\[
n\bigl[r(n+F-1)+(n-1-r)(n+F-r)\bigr]
=(q-n)(n+F)-nr(n-r).
\]
Auf \(d=0,\ c_2=0\) stehen bei \(F=0\) genau \(n\) Füllvertreter. Bei \(F>0,\ s=0\) belegen die aufeinanderfolgenden Paarindizes genau \(\min(n,F^2)\) Restklassen; nur die übrigen Punkte werden gefüllt. Bei \(s\ge1\) stehen dort \(F^2+(n-F)s\ge n\) Vertreter. Das ergibt genau den Max-Term aus §3.

Am selben Punkt sind die \(k_l\) verschieden, und die Paartypen \((V,K),(K,V),(K,K)\) sind disjunkt. Bei \(c_2=0\) sind die zugeteilten Paare verschieden, und Füller stehen nur an sonst leeren Punkten. Auf \(d\ne0\) steht ohnehin nur ein Eintrag pro Punkt. Es gibt keine identischen Tupel. Hypothetische Duplikate würden keine Abdeckung zerstören, aber als Listeneinträge mitzählen.

Für \(F=n,\ r=\lfloor n/2\rfloor\) habe ich die drei Ortsbeiträge separat addiert: \(12+6+4=22\), \(72+30+9=111\), \(240+(8\cdot7+4\cdot6)+16=336\). Das ist keine Aufzählung der Vertreter. Für die Umformung gilt \(\lfloor n/2\rfloor\lceil n/2\rceil=(n^2-(n\bmod2))/4\); mit \(q=n^2\) ergibt sich der angegebene Ausdruck. Maximierung von \(r(n-r)\) optimiert nur **innerhalb dieser Familie**.

### Gegenbeispielversuch und Prüfgrenze

Bei \((n,F,r)=(2,2,1)\) fehlt \((V_0,K(1,0))\) im zuständigen \(L(0)\) auf \(d=0\); es steht aber bei \((c,d)=(0,1)\). Bei \((2,0,0)\) liefert die Gerade \(c=\omega\) für \(K(1,1)\) auf keiner Seite einen Treffer mit \(d\ne0\); \((\omega,0)\) trifft jedoch beide Träger. Beide gezielten Gegenbeispielversuche scheitern.

Die Belegart „Argument“ passt. Die Notiz behauptet eine obere Schranke in \(M(R)\), keine CAN-Schranke, keine globale Minimalität und kein Resultat zu Baer-v3, zum Hybrid oder zu \(v\) außerhalb \(q-n\le v\le q\). Die Kombination mit C.2 ist korrekt **sofern** dessen Untergrenze im selben Modell für \(v=q\) und denselben \(q\)-Bereich gilt. Dann liegen \(\liminf\) und \(\limsup\) des normierten Überschusses \((\min|R|-q^2)/q^{3/2}\) zwischen \(1\) und \(7/4\); ein Grenzwert folgt nicht.

Ich habe kein Programm ausgeführt und weder Skripte, Listen, Laufberichte noch C.2 geprüft. Die berichteten Programmbestätigungen stützen dieses Urteil nicht.
