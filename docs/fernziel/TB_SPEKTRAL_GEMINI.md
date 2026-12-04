# TB-SPEKTRAL – Bericht Gemini (04.12.2026)

> Abgelegt von Claude. Zwei Teile aus dem Gemini-Chat, Text unverändert. Beim Kopieren gingen die abgesetzten Formeln verloren (leere Zeilen); der Gang bleibt lesbar. Status C. Abnahme: [`TB_GEGENLESE_CLAUDE.md`](TB_GEGENLESE_CLAUDE.md) §2.

## Teil 1

1. Existenz und bibliografische Prüfung beider Quellen
Beide Preprints existieren auf arXiv (die genauen Titel weichen leicht von den Kurzformen ab):
 * Evgeny Bespalov: „On the non-existence of extended perfect codes and some perfect colorings“, arXiv:2008.13260v1 [math.CO], 30. August 2020 (15 Seiten).
 * Evgeny A. Bespalov, Denis S. Krotov: „On extended 1-perfect bitrades“, arXiv:2012.02183 [math.CO] (v1: 3. Dezember 2020; v2: 29. August 2024; erschienen in Discrete Mathematics 348(1), 2025, 114222, S. 1–12).
2. Relevante Sätze und Nummern (aus den Quellen belegt)
In Bespalov (arXiv:2008.13260)
 * Einordnung MDS \leftrightarrow erweiterter 1-perfekter Code (S. 2–3): Hält explizit fest, dass ein erweiterter 1-perfekter Code in H(q+2, q) zugleich ein MDS-Code mit Minimaldistanz 4 ist (und zitiert Ball [28] für die Nichtexistenz linearer Codes für ungerade Primzahlen q). In der Einleitung wird angekündigt, dass erweiterte 1-perfekte Codes in H(n, q) nur für gerades n existieren können, was insbesondere die Nichtexistenz bestimmter MDS-Codes mit Distanz 4 impliziert.
 * Theorem 1 (Abschnitt 3): Spektrale Ganzzahligkeitsbedingung für perfekte Färbungen in H(n, q) (q \in \{2, 3, 4\}) und Doob-Graphen D(m, n) (in Abschnitt 5 genutzt, um n > q+2 für q=3, 4 auszuschließen).
 * Theorem 2 (Abschnitt 4, S. 7–8): Teil 1 besagt, dass ein Code C in H(n, q) genau dann ein erweiterter 1-perfekter Code ist, wenn C vollständig regulär (completely regular) mit Überdeckungsradius 2 und der Quotientenmatrix S (siehe Abschnitt 3) ist.
 * Paritätssatz auf S. 11–12 (exakte Satz-/Korollarnummer im abgerufenen PDF-Ausschnitt abgeschnitten): Der Wortlaut ist direkt belegt als: „Let C be an extended 1-perfect code in H(n, q). Then n is even.“ Der Beweis beginnt auf S. 12 unmittelbar mit der Distanzfärbung f zu C. (Transparente Einschränkung: Die genaue Nummerierung/Umgebung unmittelbar vor diesem Satz auf S. 11 war im indexierten Auszug abgeschnitten und wird daher nicht geraten.)
 * Theorem 3 (Abschnitt 5): Vollständige Parametercharakterisierung für die Existenz erweiterter 1-perfekter Codes in H(n, 3) und D(m, n).
In Bespalov–Krotov (arXiv:2012.02183)
 * Propositions 1–4 (Abschnitt 3): Äquivalente Charakterisierungen erweiterter 1-perfekter Codes C in H(n, q), insbesondere:
   * Proposition 2 (zitiert Bespalov 2008.13260 als [3]): C ist genau dann erweitert 1-perfekt, wenn C vollständig regulär mit Überdeckungsradius 2 und Schnittzahlen b_0 = n(q-1), b_1 = (n-1)(q-1), c_1 = 1, c_2 = n ist.
   * Proposition 3: C ist genau dann erweitert 1-perfekt, wenn C uniformly packed (in the wide sense) mit Koeffizientenvektor \bar{\alpha} = \left(1, 1, \frac{2}{n}\right) ist.
   * Proposition 4: Spektrale Charakterisierung über die Eigenwerte n(q-1), q-2 und -n.
 * Definitions 1–5 & Theorem 1 (Abschnitte 4–5, bewiesen über Propositions 5–7): Äquivalenz von fünf Definitionen eines extended 1-perfect bitrade (T_+, T_-) in H(n, q) — darunter Projektionsdefinition (Definition 1), Zylinder-/Anticode-Definition (Definition 2), completely regular bitrade mit Matrix S (Definition 3), uniformly packed bitrade mit \bar{\alpha} = (1, 1, 2/n) (Definition 4, Gl. (5)) und Eigenraumdefinition (Definition 5).
 * Theorem 2: Existenz von extended 1-perfect bitrades für q = 2^m und jedes n = lq + 2 (l \ge 1).
 * Theorem 3 (zentraler Nichtexistenzsatz): Existiert ein extended 1-perfect bitrade (T_+, T_-) in H(n, q), so gilt:
   * n ist gerade,
   * n = lq + 2 für ein l \in \{0, 1, \dots\}.
3. Beweis der Nichtexistenz von \mathrm{OA}(q-1, q+2, q) für ungerades q (auch nichtlinear)
Schritt A: Äquivalenz zum erweiterten 1-perfekten Code (ohne Linearitätsannahme)
 * Ein orthogonales Array \mathrm{OA}(t, k, q) mit Index \lambda = 1 im Regime t = q-1, k = q+2 besitzt N = q^{q-1} Zeilen in \mathbb{Z}_q^{q+2}. Da jedes (q-1)-Tupel pro Koordinatenwahl höchstens einmal auftritt, stimmen zwei verschiedene Zeilen in höchstens t - 1 = q - 2 Koordinaten überein; die Minimaldistanz des Codes C \subseteq \mathbb{Z}_q^{q+2} ist daher d(C) \ge (q+2) - (q-2) = 4 (und wegen der Singleton-Schranke d \le k - t + 1 = 4 exakt d(C) = 4). Somit ist C ein (beliebiger, nicht notwendig linearer) MDS-Code in H(q+2, q) mit d = 4 und \vert{}C\vert{} = q^{q-1}.
 * Jede Punktierung (i-Projektion) C_i \subseteq \mathbb{Z}_q^{q+1} hat Mächtigkeit q^{q-1} und Minimaldistanz d(C_i) \ge 3. Da ein Hamming-Ball vom Radius 1 in H(q+1, q) genau 1 + (q+1)(q-1) = q^2 Knoten enthält und q^{q-1} \cdot q^2 = q^{q+1} gilt, ist jede i-Projektion C_i ein 1-perfekter Code in H(q+1, q).
 * Damit ist C per Definition ein erweiterter 1-perfekter Code in H(n, q) mit n = q + 2.
 * (Übergang zum Bitrade für Bespalov–Krotov:) Ist C ein erweiterter 1-perfekter Code in H(n, q) und e ein Vektor vom Hamming-Gewicht 1, so sind C und C + e wegen d(C) = 4 disjunkt, und (T_+, T_-) = (C, C+e) ist ein extended 1-perfect bitrade in H(n, q).
Schritt B: Der Kernschritt als exakte Gleichung
Beide Arbeiten nutzen dieselbe lokale Doppelzählung / uniformly-packed-Identität für Knoten auf Distanz 2 (Linearität spielt an keiner Stelle eine Rolle):
 * In Bespalov–Krotov (arXiv:2012.02183, Beweis von Theorem 3, Teil 1 — direkt aus dem Volltext belegt):
   Nach Definition 4 (Gl. (5)) und Theorem 1 gilt für jeden Knoten y \in \mathbb{Z}_q^n:
   
   
   Wähle x \in T_+. Dann gibt es einen Nachbarn y \in S_1(x), der zu keinem Knoten aus T_- adjazent (und auch nicht in T_-) ist. Wegen x \in S_1(y) \cap T_+ und d(T_+) = 4 ist w_+(y) = 1, also auch w_-(y) = 1. Da \vert{}S_0(y) \cap T_-\vert{} = \vert{}S_1(y) \cap T_-\vert{} = 0 gilt, kollabiert die Gleichung zu:
   
   
   Da \vert{}S_2(y) \cap T_-\vert{} \in \mathbb{Z}, muss n gerade sein.
 * Direkt für einen einzelnen Code C (Bespalov 2008.13260, Theorem 2 & S. 11–12; Bespalov–Krotov 2012.02183, Propositions 2 & 3):
   C ist vollständig regulär mit Quotientenmatrix
   
   
   und äquivalent uniformly packed mit \bar{\alpha} = (1, 1, 2/n):
   
   
   Für jeden Knoten y \in \mathbb{Z}_q^n mit d(y, C) = 2 zählt man Paare (u, c) mit u \in S_1(y), c \in C, d(u, c) = 1 doppelt:
   * Jeder der c_2 = n Nachbarn u \in S_1(y) mit d(u, C) = 1 (genau einer pro Koordinatenrichtung i \in \{1, \dots, n\}, da jede Projektion C_i 1-perfekt ist) hat genau c_1 = 1 Nachbarn c \in C.
   * Jedes Codewort c \in S_2(y) \cap C unterscheidet sich von y in genau 2 Koordinaten und hat daher genau 2 gemeinsame Nachbarn u \in S_1(y) mit y.
   Daraus folgt die exakte Kerngleichung:
   
Schritt C: Anwendung auf t = q - 1, k = n = q + 2, q ungerade
Für ungerades q ist n = q + 2 ungerade, also \frac{n}{2} = \frac{q+2}{2} \notin \mathbb{Z} — Widerspruch. (Hinweis: Die zweite Bedingung aus Theorem 3 von Bespalov–Krotov, n \equiv 2 \pmod q, ist für n = q + 2 erfüllt und schließt diesen Fall nicht aus; der Ausschluss kommt ausschließlich aus der Paritätsgleichung 2\,\vert{}S_2(y) \cap C\vert{} = n.)
Teil 1 von 2 ist damit abgeschlossen — ich warte auf dein OK für Teil 2.


## Teil 2

1. Aus der Quelle belegt
Aus Bespalov (arXiv:2008.13260, Theorem 2 & S. 11–12) und Bespalov–Krotov (arXiv:2012.02183, Propositions 2–3, Definition 4, Theorem 1 & Theorem 3) ist ausschließlich der exakte Fall \Delta = 0 (erweiterter 1-perfekter Code bzw. \mathrm{OA}(q-1, q+2, q)) belegt:
 * Für einen erweiterten 1-perfekten Code C in H(n, q) (n = q+2) ist jede i-Projektion C_i in H(n-1, q) ein 1-perfekter Code, d. h. jeder Knoten u \in \mathbb{Z}_q^{n-1} liegt in exakt einem 1-Ball um C_i.
 * Daraus folgt die uniformly-packed-Identität n\,m_0(y) + n\,m_1(y) + 2\,m_2(y) = n für alle y \in \mathbb{Z}_q^n, und für Knoten y mit d(y, C) = 2 die Kerngleichung 2\,m_2(y) = n, die für ungerades n = q+2 einen Widerspruch liefert.
 * Aussagen über Covering Arrays mit Überschuss \Delta > 0 enthalten beide Arbeiten nicht. Alles Folgende ist eigene Herleitung.
2. Eigene Herleitung: Kernschritt für \mathrm{CA}(q^t + \Delta;\, q-1, q+2, q)
Sei q \ge 3 ungerade, t = q - 1, n = k = q + 2 (ungerade), m = n - 1 = q + 1, und C = (c^{(1)}, \dots, c^{(N)}) eine (beliebige, nicht notwendig lineare; ggf. mehrfachzeilige) Covering Array \mathrm{CA}(N; t, n, q) über einem Alphabet Q der Größe q mit N = q^t + \Delta Zeilen (\Delta \in \mathbb{Z}_{\ge 0}).
2.1 Welche Größe ersetzt die exakte Gleichung?
Für jedes y \in Q^n und r \ge 0 sei m_r(y) := \vert{}\{\alpha \in [N] : d(y, c^{(\alpha)}) = r\}\vert{}. Für jede Koordinate i \in [n] bezeichne C_i = (c^{(1)}_{-i}, \dots, c^{(N)}_{-i}) die i-Projektion in Q^m und


die 1-Ball-Überdeckungsvielfachheit von y_{-i} in C_i.
Für jede einzelne Zeile c^{(\alpha)} zählt man direkt nach, für wie viele i \in [n] die Bedingung d(y_{-i}, c^{(\alpha)}_{-i}) \le 1 gilt: bei d(y, c^{(\alpha)}) \in \{0, 1\} für alle n Indizes, bei d(y, c^{(\alpha)}) = 2 für exakt die 2 Differenzkoordinaten, bei d(y, c^{(\alpha)}) \ge 3 für 0 Indizes. Summation über \alpha \in [N] liefert ohne jede Annahme an C die exakte Identität

Definiert man den lokalen Projektionsdefekt


so ersetzt diese Größe die exakte Gleichung 2\,m_2(y) = n: Für jedes y \in Q^n gilt


Im OA-Fall (\Delta = 0) ist e_i \equiv 0. Im CA-Fall kann e_i sowohl positiv (Überdeckung: b_i \ge 2) als auch negativ (e_i = -1, d. h. b_i = 0: unüberdeckter Knoten in C_i) sein.
2.2 Punktweise Paritätsungleichung und globale L^1-Schranke
Für jeden Knoten y \in Q^n mit d(y, C) \ge 2 gilt m_0(y) = m_1(y) = 0, also


Da n = q + 2 ungerade ist, ist die rechte Seite eine ungerade ganze Zahl, also insbesondere ungleich 0. Damit folgt punktweise:

Summation über alle y \in Q^n ergibt (da \vert{}e_i(y)\vert{} \ge 0 überall und e_i(y) nur von y_{-i} \in Q^m abhängt):

\big\vert{}\{y \in Q^n : d(y, C) \ge 2\}\big\vert{} \le \sum_{y \in Q^n} \sum_{i=1}^{n} \vert{}e_i(y)\vert{} = q \sum_{i=1}^{n} \sum_{u \in Q^m} \vert{}b_i(u) - 1\vert{}. 
Linke Seite von (1): Jede Zeile c^{(\alpha)} überdeckt \vert{}B_1(c^{(\alpha)})\vert{} = 1 + n(q-1) = q^2 + q - 1 Knoten in Q^n. Somit gilt

\big\vert{}\{y \in Q^n : d(y, C) \ge 2\}\big\vert{} \ge q^{q+2} - (q^{q-1} + \Delta)(q^2 + q - 1) = q^t(q^3 - q^2 - q + 1) - (q^2 + q - 1)\Delta. 
Rechte Seite von (1) — Trennung in Unter- und Überdeckung: Fixiere i \in [n] und setze U_i := \{u \in Q^m : b_i(u) = 0\} sowie O_i := \{u \in Q^m : b_i(u) \ge 2\}. Da jeder 1-Ball in Q^m die Größe 1 + m(q-1) = 1 + (q+1)(q-1) = q^2 hat, gilt für die vorzeichenbehaftete Summe exakt:


Andererseits ist \sum_{u \in Q^m} (b_i(u) - 1) = \sum_{u \in O_i} (b_i(u) - 1) - \vert{}U_i\vert{}, also \vert{}U_i\vert{} = \sum_{u \in O_i}(b_i(u) - 1) - q^2\Delta, und folglich

\sum_{u \in Q^m} \vert{}b_i(u) - 1\vert{} = \sum_{u \in O_i} (b_i(u) - 1) + \vert{}U_i\vert{} = 2 \sum_{u \in O_i} (b_i(u) - 1) - q^2 \Delta. 
2.3 Obere Schranke für \sum_{u \in O_i} (b_i(u) - 1) über die CA-Eigenschaft
Fixiere i \in [n] und arbeite in Q^m (m = q + 1). Für u \in Q^m sei
 * r_0(u) := \vert{}\{\alpha \in [N] : c^{(\alpha)}_{-i} = u\}\vert{},
 * s_a(u) := \vert{}\{\alpha \in [N] : \mathrm{supp}(c^{(\alpha)}_{-i} - u) = \{a\}\}\vert{} für a \in [m],
 * A(u) := \vert{}\{a \in [m] : s_a(u) \ge 1\}\vert{}.
Dann ist b_i(u) = r_0(u) + \sum_{a=1}^{m} s_a(u) = r_0(u) + A(u) + \sum_{a=1}^{m} \max(0, s_a(u) - 1). Für jedes u \in O_i (b_i(u) \ge 2) folgt unmittelbar (mit Gleichheit für A(u) \ge 1 und strikter Ungleichung für A(u) = 0, r_0(u) \ge 2):


Summation über u \in O_i zerlegt das Problem in drei Summen T_1 + T_2 + T_3, die jeweils durch die CA-Eigenschaft von C_i (Stärke t = q - 1 = m - 2) beschränkt werden: Für jedes Paar J = \{a, b\} \in \binom{[m]}{2} mit Komplement I = [m] \setminus J (\vert{}I\vert{} = t) und jedes x \in Q^I enthält der 2-Subwürfel F_{I, x} = \{u \in Q^m : u\vert{}_I = x\} \cong Q^2 genau

Gitter-Lemma (Schranke für T_1): Sei P eine Multimenge aus 1 + \delta Punkten (\delta \ge 0) im Gitter Q^2 mit Zeilen-/Spaltensummen R_y, C_z und Vielfachheiten p(y, z). Für G(P) := \vert{}\{(y, z) \in Q^2 : R_y - p(y, z) \ge 1 \text{ und } C_z - p(y, z) \ge 1\}\vert{} gilt

Beweis des Lemmas: Für \delta = 0 ist G(P) = 0; für \delta \ge q ist G(P) \le \vert{}Q^2\vert{} = q^2 \le q\delta. Sei nun 1 \le \delta \le q - 1. Bezeichne c' die Anzahl nichtleerer Spalten (C_z \ge 1), sodass c' \le 1 + \delta \le q. Ist c' = 1, so gilt R_y = p(y, z_0) für alle y, also G(P) = 0. Sei daher c' \ge 2. In jeder Zeile mit R_y = 1 (Anzahl r_1) scheidet der eindeutige Punkt (y, z_y) wegen R_y - p(y, z_y) = 0 aus, sodass höchstens c' - 1 Zellen in G(P) liegen; in jeder Zeile mit R_y \ge 2 (Anzahl r_{\ge 2}) höchstens c' Zellen. Wegen r_1 + 2r_{\ge 2} \le 1 + \delta ist r_1 + r_{\ge 2} \le 1 + \delta - r_{\ge 2}, also

Nun schätzen wir T_1, T_2, T_3 einzeln ab:
 * Hauptterm T_1: Da \max(0, A - 1) \le \binom{A}{2} für alle A \in \mathbb{Z}_{\ge 0}, zählt \binom{A(u)}{2} Paare J = \{a, b\} mit s_a(u) \ge 1 und s_b(u) \ge 1, was innerhalb jedes F_{I, x} \cong Q^2 genau der Bedingung in G(P_{I, x}) entspricht:
   
 * Term T_3: Fixiere a \in [m] und eine beliebige zweite Koordinate b \neq a (J = \{a, b\}, I = [m]\setminus J). Für jede Linie \ell \parallel a mit k(\ell) := \vert{}\{\alpha : c^{(\alpha)}_{-i} \in \ell\}\vert{} gilt s_a(u) = k(\ell) - r_0(u). Bei k(\ell) \le 1 ist \sum_{u \in \ell} \max(0, s_a(u) - 1) = 0; bei k(\ell) \ge 2 erhält man (q - 1)(k(\ell) - 1) (falls alle Punkte auf \ell zusammenfallen) bzw. (q - 1)(k(\ell) - 1) - 1 (falls mindestens zwei verschiedene Punkte belegt sind). In jedem 2-Subwürfel F_{I, x} bilden die q Linien \ell \parallel a eine Zerlegung mit \sum_{\ell \subset F_{I, x}} k(\ell) = 1 + \delta_i(x, J) \ge 1, also \sum_{\ell \subset F_{I, x}} \max(0, k(\ell) - 1) \le \delta_i(x, J). Summation über x \in Q^I und a \in [m] liefert:
   
 * Term T_2: Zerlege \{u \in Q^m : r_0(u) \ge 1,\; b_i(u) \ge 2\} in zwei Teilmengen:
   * Für r_0(u) \ge 2 ist r_0(u) \le 2(r_0(u) - 1). Mit einem fest gewählten Paar J = \{1, 2\} gilt in jedem F_{I, x} analog \sum_{u \in F_{I, x}} \max(0, r_0(u) - 1) \le \delta_i(x, J), also insgesamt \sum_{r_0(u) \ge 2} r_0(u) \le 2\Delta.
   * Für r_0(u) = 1 und b_i(u) \ge 2 existiert mindestens ein a \in [m] mit s_a(u) \ge 1, sodass die Linie \ell \parallel a durch u die Bedingung k(\ell) \ge 2 erfüllt. Da jede solche Linie höchstens k(\ell) \le 2(k(\ell) - 1) Knoten mit r_0(u) = 1 trägt, liefert die obige Liniensumme höchstens 2m\Delta = 2(q+1)\Delta.
   Zusammen folgt T_2 \le (2q + 4)\Delta.
2.4 Resultierende Schranke \Delta \ge f(q)
Addition von T_1 + T_2 + T_3 ergibt


Einsetzen in (3) liefert


Einsetzen in (1) gemeinsam mit (2) und Auflösen nach \Delta ergibt für jedes ungerade q \ge 3 (auch ohne Primzahlpotenz- oder Linearitätsannahme):


also explizit:

(Anmerkung: Verwendet man statt der T_1/T_2/T_3-Zerlegung und des Gitter-Lemmas die einfachere Kreuz-Abschätzung \sum_{u \in Q^2} \max(0, c(u) - 1) \le (2q - 1)\delta, erhält man denselben Exponenten q^{t-2}, aber nur die halbe Leitkonstante \left(\frac{1}{2} - O(1/q)\right) q^{t-2}.)
3. Vergleich mit der bekannten Schranke \Delta \ge (1 - o(1))\,q^{t-2} und Einordnung
3.1 Quantitativer Vergleich (eigene Herleitung)
Der verallgemeinerte Bespalov–Krotov-Kernschritt liefert nicht bloß \Delta \ge O(1), sondern reproduziert sowohl den exakten Exponenten q^{t-2} als auch die Leitkonstante 1 der bekannten Schranke \Delta \ge (1 - o(1))\,q^{t-2}:
| q | t = q - 1 | q^{t-2} | Explizite Schranke \lceil f(q) \rceil | Quotient f(q) / q^{t-2} |
|---|---|---|---|---|
| 3 | 2 | 1 | \lceil 0{,}151 \rceil = 1 (real: \Delta = 2) | 0{,}151 |
| 5 | 4 | 25 | \lceil 8{,}494 \rceil = 9 | 0{,}340 |
| 7 | 6 | 2401 | \lceil 1130{,}18 \rceil = 1131 | 0{,}471 |
| q \to \infty | q - 1 | q^{q-3} | \left(1 - \frac{5}{q} + O(q^{-2})\right) q^{t-2} | 1 - \frac{5}{q} + O(q^{-2}) |
Die Methode übertrifft die bekannte Schranke \Delta \ge (1 - o(1))\,q^{t-2} jedoch nicht in Ordnung oder Leitkonstante; der Term O(1/q) im Verlustfaktor ist sogar etwas größer (5/q), während der Beweis rein elementar und völlig linearitätsfrei bleibt.
3.2 Warum der Kernschritt bei q^{t-2} an eine natürliche Barriere stößt (eigene Analyse / Vermutung)
 * Analyse (belegt aus der obigen Rechnung): Der führende Nenner q^5 entsteht aus vier Faktoren: n \sim q Projektionen, Faktor q beim Liften von Q^m nach Q^n, Faktor 2 in (3) (jeder überschüssige Überlapp erzeugt im selben Maß unüberdeckte Knoten U_i und überdeckte Knoten O_i), sowie \binom{q+1}{2} \cdot q \sim \frac{1}{2}q^3 aus T_1. Im Gitter-Lemma ist G(P) \le q\delta scharf (erreicht durch eine q-Permutationsmatrix mit \delta = q - 1). Um \frac{1}{2}q^3\Delta in einer Projektion C_i zu erreichen, werden pro Koordinatenpaar J etwa \Delta/(q-1) solche q-Permutationsmatrizen benötigt, also insgesamt über alle \binom{q+1}{2} Paare J etwa \frac{1}{2}q^2 \Delta Zeilen-Richtungs-Inzidenzen — für \Delta \lesssim q^{t-2} = q^{q-3} ist \frac{1}{2}q^2\Delta \lesssim \frac{1}{2} q^{q-1} < N, sodass auf Ebene der einzelnen Projektionen C_i keine triviale Zeilenzahl-Obstruktion dagegen besteht.
 * Vermutung (nicht bewiesen): Ohne globale Kopplung zwischen verschiedenen Projektionen C_i, C_j bzw. zwischen verschiedenen Koordinatenpaaren J, J' innerhalb desselben C_i (die verhindern müsste, dass dieselben \Delta Überschusszeilen gleichzeitig in fast allen \binom{q+1}{2} Richtungen J gebündelt als q-Permutationsmatrizen auftreten) lässt sich der Exponent t - 2 mit dem reinen Bespalov–Krotov-Paritätsschritt nicht auf t - 1 anheben. Eine Verbesserung auf \Delta \ge \omega(q^{t-2}) würde entweder eine signifikante Verschärfung von \vert{}U_i\vert{} = o(q^3\Delta) für \mathrm{CA}(q^{q-1}+\Delta; q-1, q+1, q) erfordern (bei \vert{}U_i\vert{} = O(q^2\Delta) ergäbe Gleichung (1) unmittelbar \Delta \ge \Omega(q^{t-1})) oder ein globales Argument direkt in H(q+2, q).
