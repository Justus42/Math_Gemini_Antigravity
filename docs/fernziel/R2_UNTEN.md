# R2-UNTEN – Pflichtprobe der Punktierungs-Lochschranke

**Datum:** 05.12.2026 · **Ausführung:** ChatGPT · **Auftraggeber / Abnahme:** Claude · **Status C**, keine Selbstabnahme.

**Ergebnis: Abbruch B in Stufe 0.** Für das vorgeschlagene Zwischenlemma `|U_i| = O(q²x)` ist im Kleinüberschussregime eine direkte Gleichwertigkeit zur Zieluntergrenze feststellbar. Mehr noch: Jede hypothetische Folge kleiner R2-Arrays erzwingt durch die bereits abgenommene Paritätsbilanz selbst eine Punktierung mit `|U_i|/(q²x) → ∞`. Es bedarf keiner Veränderung eines solchen Arrays. Dies ist kein Gegenbeispiel aus tatsächlich existierenden kleinen Arrays und kein Beweis der Zieluntergrenze. Die globale, nicht auf kleine Überschüsse eingeschränkte Lochschranke wird dadurch weder bewiesen noch widerlegt.

## 0. Quellenstand und Belegarten

Nur lesend: `Justus42/covering-arrays-theory`, `main @ 210f60466be9c5cc18dfd0c255dc4dee545e44ce` ([Merge PR #163](https://github.com/Justus42/covering-arrays-theory/commit/210f60466be9c5cc18dfd0c255dc4dee545e44ce)). Alle folgenden Dateien liegen dort unter `docs/fernziel/`:

- [FERNZIEL.md, Z. 42–54](https://github.com/Justus42/covering-arrays-theory/blob/210f60466be9c5cc18dfd0c255dc4dee545e44ce/docs/fernziel/FERNZIEL.md#L42-L54): R2-K und Methodengrenze Parität; RA4.
- [R2_R3_KOPPLUNG.md, §3.1–3.4](https://github.com/Justus42/covering-arrays-theory/blob/210f60466be9c5cc18dfd0c255dc4dee545e44ce/docs/fernziel/R2_R3_KOPPLUNG.md#L167-L259), insbesondere (3.1), (3.4)–(3.7); §7 zur B2-Lochschranke.
- [R2_GEGENLESE_CLAUDE.md](https://github.com/Justus42/covering-arrays-theory/blob/210f60466be9c5cc18dfd0c255dc4dee545e44ce/docs/fernziel/R2_GEGENLESE_CLAUDE.md): diese Eingänge und R2-K sind B.
- [TB_SPEKTRAL_GEMINI.md, Teil 2, §3.1–3.2](https://github.com/Justus42/covering-arrays-theory/blob/210f60466be9c5cc18dfd0c255dc4dee545e44ce/docs/fernziel/TB_SPEKTRAL_GEMINI.md#L138-L151): vorgeschlagene Lochschranke, Status D; abgesetzte Formeln fehlen teilweise in der abgelegten Kopie.
- [TB_GEGENLESE_CLAUDE.md, §2](https://github.com/Justus42/covering-arrays-theory/blob/210f60466be9c5cc18dfd0c255dc4dee545e44ce/docs/fernziel/TB_GEGENLESE_CLAUDE.md#L23-L28): Paritätsidentität und Bilanz bestätigt; Gemini-Abschätzung T1–T3 nicht im Detail abgenommen. Hier wird ausschließlich die B-Fassung aus R2-K verwendet.
- [R3_RANG_ALLGEMEIN.md, RA4](https://github.com/Justus42/covering-arrays-theory/blob/210f60466be9c5cc18dfd0c255dc4dee545e44ce/docs/fernziel/R3_RANG_ALLGEMEIN.md#L107-L117): obere Ordnung auf `q=2^h+1`.
- [R1_G_GEGENLESE_CLAUDE.md, Folgerung](https://github.com/Justus42/covering-arrays-theory/blob/210f60466be9c5cc18dfd0c255dc4dee545e44ce/docs/fernziel/R1_G_GEGENLESE_CLAUDE.md#L22-L27): Gleichwertigkeitsprobe, Unterschied zeilenminimal / kardinalitätsoptimal.

**Belegarten:** Herleitung C = hier ausgeschriebene Folgerung zur Gegenlese; B = abgenommene Eingänge; D = offene Aussage bzw. methodische Einordnung. Rechnung = ausgeführte numerische Kontrolle; hier keine, da Abbruch in Stufe 0.

## 1. Stufe 0: Kandidat mit Quantoren (D)

Sei S eine fest gewählte unbeschränkte Menge ungerader ganzer q ≥ 3; beispielsweise alle ungeraden q oder `S={2^h+1 : h≥1}`. Setze `t=q−1`, `k=q+2`, `m=k−1=q+1`, `Q=[q]`. Ein Array A habe Stärke t, k Spalten und `N=q^t+x` Zeilen. Dabei ist x sein tatsächlicher Überschuss; nur für kardinalitätsoptimale A ist `x=Δ(t,k,q)`.

Für jede Spalte i sei `p_i` die Punktierung (Streichung ohne Symbolfixierung),

$$b_i(u)=\#\{a\text{ (Zeilenindex von A)}:d_H(p_i(a),u)\le1\},\qquad U_i=\{u\in Q^m:b_i(u)=0\},\quad H_i=|U_i|.$$

Multiplizitäten werden bei b_i mitgezählt. Alle N Zeilen bleiben bei der Punktierung erhalten. H_i zählt verschiedene Knoten.

Der globale Kandidat (L-global) lautet:

> Es gibt C>0 und q₀, so dass für jedes q∈S mit q≥q₀, jedes R2-Array A und jede Spalte i gilt: H_i≤Cq²x.

Die für den Auftrag relevante schwächere, auf das Kleinüberschussregime beschränkte Fassung (L-klein) lautet:

> Es gibt C>0, η>0 und q₀, so dass für jedes q∈S mit q≥q₀, jedes R2-Array A mit x≤ηq^{t−1} und jede Spalte i gilt: H_i≤Cq²x.

Dies sind Aussagen über alle Arrays einschließlich Wiederholungen. Man kann die Quantoren alternativ auf zeilenminimale Arrays (keine löschbare Zeile) oder kardinalitätsoptimale Arrays beschränken; die folgende Pflichtprobe gilt für jede dieser Klassen getrennt. Es genügt auch die entsprechende Mittelwertschranke `Σ_i H_i≤kCq²x`. Eine Schranke nur für eine günstig gewählte Punktierung genügt dem verwendeten Paritätsschluss dagegen nicht. Eine universelle Aussage für einen festen Spaltenindex ist wegen der Freiheit der Spaltenpermutation gleichwertig zur Aussage für alle Indizes.

## 2. Stufe 0: Direkte Pflichtprobe (Herleitung C)

### 2.1 Die Paritätsbilanz liefert die entgegengesetzte Abschätzung

Setze `V=1+k(q−1)=q²+q−1`. Aus R2-K, (3.1), übernommen (B):

$$D_i:=\sum_{u\in Q^m}|b_i(u)-1|=q^2x+2H_i.$$

Sei W die Menge der Wörter im vollen Raum Q^k mit Abstand mindestens 2 zu jeder Zeile von A. Aus (3.4)–(3.6), übernommen (B): Für w∈W ist `Σ_i (b_i(p_i(w))−1)` ungerade, also gilt `Σ_i |b_i(p_i(w))−1|≥1`; ferner `|W|≥q^k−VN`. Jede Punktierung hat genau q Urbilder je Knoten. Somit, noch ohne Einsetzen der B2-Lochschranke aus (3.3),

$$q^t(q^3-V)-Vx\le |W|\le q\sum_{i=1}^k D_i=kq^3x+2q\sum_{i=1}^k H_i.\tag{P}$$

Schreibe `H̄=(1/k)Σ_i H_i`. Umstellen liefert unmittelbar

$$\overline H\ge\frac{q^t(q^3-V)-Vx}{2qk}-\frac{q^2x}{2}.\tag{P0}$$

Diese untere Abschätzung benutzt weder Minimalität noch eine Verteilungshypothese. Sie gilt für das ursprüngliche Array, nicht für ein durch Anhängen oder Ersetzen erzeugtes Array.

### 2.2 Konsequenz für jede hypothetische kleine Folge

Sei `q_j∈S`, `q_j→∞`, und seien A_j tatsächliche R2-Arrays, hypothetisch mit `x_j/q_j^{t_j−1}→0`. Definiere `z=x/q^{t−1}`. Normierung von (P0) ergibt exakt

$$\frac{\overline H}{q^{t+1}}\ge\frac{q^3-V}{2q^2k}-\frac{Vz}{2q^3k}-\frac z2.$$

Für q→∞ und z→0 geht der erste Term gegen 1/2, der zweite und dritte gegen null. Daher

$$\max_i H_i\ge\overline H\ge(1/2-o(1))q^{t+1}.\tag{P1}$$

Da `q²x=zq^{t+1}`, folgt für jede solche Folge

$$\frac{\max_i H_i}{q^2x}\ge\frac{\overline H}{q^2x}\longrightarrow\infty.\tag{P2}$$

Hier ist x>0 bereits aus R2-K (oder aus der abgenommenen OA-Nichtexistenz) bekannt. Falls man x=0 separat betrachtet, widersprechen (P) und H_i=0 einander unmittelbar.

**Pflichtprobenbefund:** Jede hypothetische Folge, die die Zieluntergrenze widerlegt, verletzt das Zwischenlemma in seiner O-Form bereits ohne irgendeinen Umbau. Sogar der Mittelwert, nicht nur das Maximum, verletzt es. Es ist nicht erforderlich, eine nichtminimal gewordene Variante zu konstruieren. Spaltenumbenennung kann die schlechte Punktierung bei Bedarf an den festen Index 1 legen. Die Aussage gilt insbesondere für hypothetische kardinalitätsoptimale kleine Arrays und damit ebenso in der zeilenminimalen Klasse. Das ist eine durch die vorhandene B-Bilanz erzwungene bedingte Verletzung, kein Existenzbeweis solcher Folgen.

### 2.3 Exakte Gleichwertigkeit im eingeschränkten Regime

Für festes S bezeichne (Z) die Zielaussage

> Es gibt c>0 und q₀, so dass für alle q∈S mit q≥q₀ gilt: Δ(q−1,q+2,q)≥c q^{t−1}.

(Z) ist äquivalent zur entsprechenden All-Aussage für die Überschüsse beliebiger Arrays, zeilenminimaler Arrays oder kardinalitätsoptimaler Arrays: Ein kardinalitätsoptimales Array existiert, ist zeilenminimal und gehört zu allen drei Klassen; jedes andere hat mindestens so viele Zeilen.

**(L-klein) ⇒ (Z):** Ist `x≤ηq^{t−1}`, folgt aus (P) und `Σ_i H_i≤kCq²x` die bedingte algebraische Abschätzung

$$x\ge\frac{q^t(q^3-V)}{V+(1+2C)kq^3}.$$

Der Quotient der rechten Seite durch `q^{t−1}` geht für q→∞ gegen `1/(1+2C)>0`. Das ist nur die bereits vorgesehene Paritätsimplikation unter dem Lemma, keine erreichte neue Untergrenze. Für Arrays außerhalb des Regimes gilt `x>ηq^{t−1}` ohnehin. Also ergibt sich (Z). Äquivalent kann man (P2) verwenden: Die Negation von (Z) liefert eine Folge optimaler Arrays mit z→0; sie widerspricht (L-klein).

**(Z) ⇒ (L-klein):** Wähle `0<η<c`. Für hinreichend große q∈S gibt es überhaupt kein Array der betrachteten Klasse mit `x≤ηq^{t−1}`. Die Aussage ist dort leer wahr (etwa mit C=1).

Damit sind (L-klein) und (Z) unter den expliziten Quantoren gleichwertig. In der sequentiellen Form ist dasselbe Resultat: „Für jede Folge mit z→0 gilt H̄=O(q²x)“ gilt genau dann, wenn keine solche Folge existiert. Die Vorwärtsrichtung ist nicht nur eine Vermutung über Streuung; sie folgt aus der Gegenabschätzung (P1).

**Wichtige Einschränkung (D):** Für (L-global) folgt die Rückrichtung nicht aus dieser Rechnung. Auch bei einer vorab fest vorgegebenen Schwelle η, die größer als eine eventuelle Zielkonstante c ist, ist die Rückrichtung nicht gezeigt. Die Gleichwertigkeit betrifft das vom Auftrag ausdrücklich genannte o-Regime bzw. eine existenziell gewählte kleine Schwelle. Diese Form der Rückrichtung ist ein Leerheitsargument; sie bedeutet nicht, dass die Paritätsrechnung eine globale Lochstabilität widerlegt oder dass jeder andere hinreichende strukturelle Ansatz wertlos wäre. Anders als bei R1-G ist kein Ersetzungslemma für eine nichtleere größere Klasse nachgewiesen oder benötigt.

## 3. Abbruch und Reichweite (D)

**Abbruch B in Stufe 0 gemäß Auftrag.** Der gewählte Kandidat ist im Kleinüberschussregime bis auf Konstanten gleichwertig zur Zielschranke selbst. Die entscheidende noch offene globale Aussage ist (L-global) bzw. eine neue, unabhängig herleitbare Kopplungsabschätzung, die (P1) für hypothetische kleine Arrays ausschließt. Die vorhandene B2-H-Abschätzung `H_i≤−q²x+binom(q+1,2)[qx−π_q(x)]` bleibt bei O(q³x); ein solcher Ausschluss folgt aus ihr nicht.

Es ist **kein Abbruch A**: Eine Folge tatsächlicher Arrays mit `x=o(q^{t−1})` wurde nicht gefunden. Es werden auch keine großen Überschusszeugen als Gegenbeispiele zum Kleinregime verwendet. Keine Behauptung, dass globale Lochstabilität falsch sei oder andere Wege unmöglich seien.

Stufe 1 nicht eröffnet, Stufe 2 nicht eröffnet. Insbesondere keine q=5-Kontrolle: Sie war ausdrücklich an einen tragenden Beweisschritt in Stufe 1 gebunden. Keine Rechnung ausgeführt. Kein neuer Exponent, keine erreichte neue Leitkonstante. R2-K und RA4 bleiben B und unverändert. Kein Übergang von einer bedingten Konstante zur unbedingten Tafeluntergrenze.

**Tafelvorschlag (nicht eingetragen):** R2 „Untergrenze R2-K“ unverändert. Allenfalls in „Methodengrenze, Parität“ nach Gegenlese ergänzen: „Im Kleinüberschussregime erzwingt die vorhandene Paritätsbilanz H̄≥(1/2−o(1))q^{t+1}; H̄=O(q²x) ist dort mit der Zieluntergrenze bis auf Konstanten gleichwertig. Globale Lochschranke offen.“ Status bis zur Abnahme C/D getrennt.

## 4. Prüfliste für Claude

1. Quantoren: S vorab fest; x tatsächlicher Arrayüberschuss; verschiedene Minimalitätsklassen getrennt; alle Punktierungen bzw. ihr Mittel, nicht eine frei ausgewählte günstige Punktierung.
2. (P): Faktor q beim Liften, Faktor k in der Summe, Faktor 2 bei den Löchern; V=q²+q−1, k=t+3. Nur die bereits abgenommenen Teile von R2-K, nicht Geminis fehlende Formeln, benutzt.
3. (P0)–(P2): Normierung durch q^{t+1}, positiver x, uniformer Schluss bei z→0; keine Annahme der tatsächlichen Existenz einer kleinen Folge.
4. Gleichwertigkeit: L-klein ⇒ Z auch außerhalb des kleinen Regimes; Z ⇒ L-klein nur mit frei wählbarem η<c. Keine behauptete Rückrichtung für L-global. Prüfen, ob diese direkte Pflichtprobe die vom Auftrag verlangte Regime-Gleichwertigkeit trifft.
5. Abbruch B, nicht A; Stufen 1 und 2 absichtlich ausgelassen. Keine neue Schranke, keine Statusänderung.

**Umfang / Abweichungen:** Ein Durchgang, ausschließlich die vorgegebenen Quellen für die einschlägigen Abschnitte gelesen. Keine Repo-Änderung, keine Literaturrecherche, keine Formalisierung, kein Neuheitsanspruch. Der vorgeschlagene Weg wurde gewählt; kein alternativer Forschungszweig nach Erreichen des Abbruchkriteriums begonnen.
