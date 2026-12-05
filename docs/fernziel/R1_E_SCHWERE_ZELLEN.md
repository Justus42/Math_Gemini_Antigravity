# R1-E – Schwere Zellen: Ganzzahligkeit, reine Symbolschnitte und die Grenze des Maximalparameters

**Status C – zur unabhängigen Abnahme durch Claude.** ChatGPT, 05.12.2026. Ein Durchgang. Kein Neuheitsanspruch, keine Selbstabnahme, keine Änderung des Repositories oder der Anzeigetafel.

## 0. Ergebnis und Abbruch

**Keine der beiden verlangten Stufen und keine exponentenverbessernde Potenzschranke für das rohe Maximum M ist erreicht.** Die stärkste Teilaussage ist stattdessen ein ganzzahliger Struktursatz (E3–E5): Ein reiner Symbolschnitten einer Paarüberdeckung enthält seinen gesamten Überschuss als Kopien eines einzigen Wortes. Daraus folgt für beliebige ungerade ganzzahlige q ≥ 3:

> Kein CA(N; 3, q+2, q), unabhängig von N, kann den gesamten Paarüberschuss in jedem Spaltenpaar auf einer einzigen Permutation tragen (auch nicht auf paarweise zunächst unabhängig gewählten Permutationen).

Dies schließt den exakt konzentrierten Kern des bekannten fraktionalen Zeugen aus, nicht aber die gestreuten Zeugen mit zusätzlich eingefügten Zeilen. Der Satz verallgemeinert den in der Tafel für q=3 und q=5 festgehaltenen Spezialbefund. Er benutzt die Ganzzahligkeit tatsächlicher Zeilen über eine orthogonale Projektion des Inzidenzraums, nicht nur die Ganzzahligkeit von Projektionsmultiplizitäten.

Ein zweiter Befund (E1) betrifft die Zielformulierung: Eine universelle obere Schranke M=O(d/q) für **alle** echten Arrays mit d=o(q²) wäre bereits gleichbedeutend mit dem Ausschluss einer solchen subquadratischen Folge. Durch künstliches Anhäufen zusätzlicher Zeilen lässt sich M immer bis zur Größenordnung d treiben, sofern eine subquadratische Ausgangsfamilie existiert. Das ist kein bedingungsloses Gegenbeispiel, weil die Existenz einer solchen Familie offen ist. Auch M=o(d/q) hat dieses Problem. Ein Ziel für minimale Arrays oder eine effektiv zur Parität beitragende schwere Restmasse wäre anders.

**Abbruch:** nach dem vorliegenden Durchgang. Die genaue Reinheit kann bewiesen werden; ein quantitativer Stabilitätssatz bei Streuung fehlt. Die Untergrenze q^(7/5) bleibt unverändert. Keine weitere Suche nach Exponenten, keine neuen Tabellenmeldungen.

### Quellenstand / Lesestand

CA-Repo `Justus42/covering-arrays-theory`, `main @ f6e6626615b35fe0a07cfc21a23371444c6a6447` (nur gelesen):

- [FERNZIEL.md](https://github.com/Justus42/covering-arrays-theory/blob/f6e6626615b35fe0a07cfc21a23371444c6a6447/docs/fernziel/FERNZIEL.md), Tafel R1, insbesondere Methodengrenze und Streuung, §3 Punkt 6b.
- [R1_C_STREUUNG.md](https://github.com/Justus42/covering-arrays-theory/blob/f6e6626615b35fe0a07cfc21a23371444c6a6447/docs/fernziel/R1_C_STREUUNG.md), §4.1–4.6 (insbesondere S2-Integral, S2-LP, S2-M).
- [R1_LOKALE_PARITAET_GRENZE.md](https://github.com/Justus42/covering-arrays-theory/blob/f6e6626615b35fe0a07cfc21a23371444c6a6447/docs/fernziel/R1_LOKALE_PARITAET_GRENZE.md), insbesondere §§1–5, LP+ und gemeinsame Vergleichsmaß-Relaxation.

Belegarten: **Herleitung C** = vollständig ausgeschrieben, nicht unabhängig abgenommen. **Rechnung** = tatsächlich ausgeführte endliche Kontrolle, keine Abnahme des allgemeinen Satzes. **D** = Einschätzung bzw. offene Lücke. Die schon abgenommenen Eingänge behalten B. Kein zusätzlicher Literatur- oder Neuheitsabgleich beauftragt.

## 1. Notation und Prüfung der Ziele

Setze k=q+2, N=q³+d, e_i(a)=n_i(a)−q², δ_ij(a,b)=n_ij(a,b)−q und m_J(u)=n_J(u)−1 für |J|=3. Alle sind nichtnegative ganze Zahlen; die Summen je Orientierung betragen d, und Marginalisierung liefert ∑_b δ_ij(a,b)=e_i(a), ∑_c m_ijl(a,b,c)=δ_ij(a,b). Sei M=max δ_ij(a,b).

Der abgenommene Eingang S2-M lautet A_q ≤ B_S/2+M B_R, wobei A_q=(q−1)(q²−1)/(4q), B_S=kd(q²+d)/N, B_R=2 C(k,3)d/N. Bei d=o(q²) folgt Md≥(3/4−o(1))q². Eine gültige Schranke M≤C d^α q^β mit α≥0 würde folglich d≥c q^((2−β)/(1+α)) liefern. Ein Gewinn verlangt β<3/5−7α/5.

### (E1) Rohes Maximum und künstliche Zusatzzeilen (Herleitung C)

Nehme hypothetisch eine Folge echter CAs für ungerades q→∞ mit d=o(q²) an. d>0 (bereits K3). Wähle je eine Zeile r und ein Spaltenpaar i,j. Füge d Kopien von r hinzu. Das neue CA hat d'=2d=o(q²), aber M'≥d. Also

$$\frac{M'}{d'/q}\ge q/2.$$

Dies funktioniert auch ohne wiederholte ganze Wörter: Zunächst entdoppele das Ausgangsarray, falls die Klasse nur verschiedene Zeilen zulässt, und verwende seinen Überschuss d>0. Für ein bereits entdoppeltes Array füge d bisher nicht vorhandene Wörter mit festgehaltenen zwei Symbolen r_i,r_j hinzu. Es gibt q^(k−2)=q^q solche Wörter, davon höchstens N bereits vorhanden; für hinreichend große q ist die Zahl freier Wörter größer als d. Alle Überdeckungen bleiben erhalten. Die gleiche Ungleichung gilt.

Folglich: Ein für beliebige echte CAs im Regime d=o(q²) gültiger asymptotischer Satz M=O(d/q) würde jede solche Folge ausschließen; dies ist äquivalent zu einer uniformen quadratischen Untergrenze Δ(3,q+2,q)=Ω(q²) entlang ungerader q (falls kein positives uniformes c existiert, kann man eine Folge Δ/q²→0 auswählen). Umgekehrt ist der Satz bei einer solchen Untergrenze im genannten Regime leer. Das gilt auch für M=o(d/q). Es handelt sich **nicht** um eine Widerlegung der Ziele, sondern um eine Präzisierung ihrer Stärke und Quantoren. Eine obere Schranke nur für zeilenminimale Arrays wäre nicht von diesem Argument betroffen. Entdoppeln allein reicht dagegen nicht aus.

Für einen allgemeinen Potenzansatz mit konstantem C ergibt dieselbe künstliche Anhäufung zusätzlich d^(1−α)≤C·2^α q^β. Zusammen mit K3 ist z.B. für 0≤α≤1 und β<3/5−7α/5 keine subquadratische Folge möglich: aus d≥c q^(7/5) folgt bereits β≥(7/5)(1−α), was um 4/5 größer als die geforderte Obergrenze an β ist. Bei α>1 würde die Anhäufung d≥c q^(−β/(α−1)) erzwingen. Diese Implikationen sind keine neuen bewiesenen CAN-Untergrenzen, da die vorausgesetzte M-Schranke fehlt.

### (E2) Gegenzeugen-Prüfung vor dem Ganzzahligkeitsangriff (Herleitung C)

Der Ausgangszeuge W_q aus der abgenommenen Methodengrenze hat m=⌈4√q⌉, d0=qm, δ_ij(a,b)=m·1_(a=b), m_J(u)=m·1_(u konstant). Also M=m=d0/q. Dies widerlegt Stufe 2 bereits innerhalb der Relaxation, **nicht allein Stufe 1**. Für Stufe 1 ist folgende Ergänzung wichtig.

Füge W_q genau d0 Kopien eines einzigen Trägerwortes hinzu. Die neuen Ein-, Zwei- und Dreispaltenprojektionen sind weiterhin ganzzahlig. (4.1) bleibt durch Monotonie von H und S erhalten. Für LP+ werden die je Tripel modellierten Vergleichsmaße um genau die eingefügten Zeilen mit Übereinstimmung in diesem Tripel ergänzt, wie in §4.4 der Streuungsdatei. Pro neuer Zeile ändern sich D,E,T* für einen Fremdsymbolschnitt um h, C(h,2), C(h,3), sofern sie im betreffenden Schnitt liegt. Die bereits benutzte Ungleichung

$$4\binom h3+2h\ge (2+2/q)\binom h2$$

für ganzzahliges h≥0 und q≥3 garantiert den Erhalt von LP+. Der Träger ändert sich nicht; alle projizierten Budgets bleiben echt die der gewichteten Wörter. Nun gilt d=2d0 und M≥d0, also M/(d/q)≥q/2. Damit scheitert eine bloße Ableitung von Stufe 1 aus der bisherigen Relaxation.

Auch der stärkere gestreute Zeuge W'_q aus S2-Integral mit d'=3d0 und höchstens neun **zusätzlichen** Treffern je Paarzelle lässt sich so ändern, ohne die wachsende Halbmasse-Streubreite zu zerstören. Füge L=⌊d0/2⌋ Kopien eines Trägerwortes hinzu. Der neue Überschuss ist d''=3d0+L, M≥L. Eine Vereinigung von w Permutationen kann höchstens d0+9wq+L Masse tragen. Soll sie mindestens d''/2 tragen, muss

$$9wq\ge (d0-L)/2\ge d0/4,$$

also w≥m/36=(1/9−o(1))√q gelten. Alle Paarorientierungen zugleich. LP+ bleibt wie oben erhalten. M/(d''/q)≥q L/(3d0+L)∼q/7. Somit versagt auch Stufe 1 innerhalb der bisherigen Relaxation einschließlich ganzzahliger ≤3-Projektionen, LP+ und einer mit √q wachsenden Halbmasse-Breite. Die Ausgangsgewichte bleiben fraktional; kein tatsächliches CA wird konstruiert.

**Konsequenz für den Angriff:** Weder reine Streuung noch Abschneiden nach dem rohen maximalen Gewicht ist ausreichend. Benötigt wird eine gemeinsame, tatsächlich ganzzahlige Zeilenrealisierung. Die folgende Rechnung prüft gerade eine solche Bedingung, bevor ein allgemeiner Satz beansprucht wird.

## 2. Ganzzahlige Geometrie reiner Symbolschnitte

### (E3) Lokales Reinheitslemma (Herleitung C)

Sei B ein Array der Stärke 2 auf q+1 Spalten mit q²+e **Zeilenindizes**, e≥0 ganzzahlig. Für jede Spalte i wähle ein Symbol b_i. In jeder Paarprojektion sollen alle Multiplizitäten genau 1 sein, außer dem Paar (b_i,b_l), das Multiplizität 1+e hat. Dann enthält B mindestens e Kopien des Wortes b=(b_i)_i. Entfernt man e davon, bleibt ein OA der Stärke 2 und vom Index 1. Genauer: Für e>0 enthält B entweder genau e oder genau e+1 Kopien von b; die zweite Möglichkeit liegt genau dann vor, wenn jede Zeile mindestens eine gewählte Position b_i trifft.

**Beweis.** Der Fall e=0 ist bezüglich Entfernen trivial. Für e>0 bilde die Inzidenzmatrix X der q²+q+1 Punkte

$$P=\{\infty\}\cup\{(i,a): i\in[q+1],a\in[q]\}$$

und der q²+q+1+e **indizierten** Blöcke: ein Block pro Zeile, sowie die q+1 Gruppenblöcke G_i={∞}∪{(i,a):a∈[q]}. Jeder Block hat q+1 Punkte. S={(i,b_i):i∈[q+1]} enthalte die gewählten Punkte, v sei sein Indikator. Es gilt: Ein Punkt in S hat Replikation q+1+e, alle übrigen q+1; jedes Paar verschiedener Punkte liegt in genau einem Block außer einem Paar aus S, welches in genau 1+e Blöcken liegt. Paare innerhalb einer Gruppe sowie Paare mit ∞ sind durch die Gruppenblöcke abgedeckt. Also exakt

$$G=XX^T=qI+\mathbf1\mathbf1^T+e vv^T=:G_0+e vv^T.\tag{E3.1}$$

G ist positiv definit. Für einen Block s bezeichne x_s seinen Inzidenzvektor, h_s=|s∩S|, ℓ_st=|s∩t|. Mit p=q²+q+1 gilt q+p=(q+1)², daher

$$G_0^{-1}=\frac1q I-\frac{\mathbf1\mathbf1^T}{q(q+1)^2},\qquad v^TG_0^{-1}v=1,$$

$$x_s^TG_0^{-1}v=(h_s-1)/q,\qquad x_s^TG_0^{-1}x_t=(\ell_{st}-1)/q.$$

Die Rang-eins-Inversionsformel (durch Multiplikation verifizierbar) ergibt G⁻¹=G0⁻¹−[e/(1+e)]G0⁻¹vvᵀG0⁻¹. Setze c=e/(1+e). Die Matrix

$$K=I-X^TG^{-1}X$$

ist die reelle orthogonale Projektion auf ker X (symmetrisch, K²=K); insbesondere positiv semidefinit. Es folgt für alle Blockindizes s,t:

$$K_{st}=\mathbf1_{s=t}-\frac{\ell_{st}-1}{q}+\frac{c(h_s-1)(h_t-1)}{q²},\qquad K_{ss}=\frac{c(h_s-1)^2}{q²}.\tag{E3.2}$$

**Hier wird die wirkliche Zeilenrealisierung benutzt:** jeder Block ist ein ganzzahlig vorhandener Zeilenindex mit ungewichteter Inzidenzspalte und Diagonalterm 1. Bei gewichteten, fraktionalen Spalten ist genau dieser Diagonalterm in (E3.2) nicht verfügbar.

1. Zwei verschiedene Blöcke s,t mit h_s=h_t=0 können höchstens einen Punkt gemeinsam haben, weil jede Paarmultiplizität außerhalb S gleich 1 ist. Bei ℓ=0 ergäbe (E3.2) K_st=1/q+c/q²>c/q²=√(K_ss K_tt), ein Widerspruch zu PSD. Also ℓ=1 und K_st=K_ss=K_tt. Wegen K²=K folgt ||K e_s−K e_t||²=K_ss+K_tt−2K_st=0 (e_s hier Einheitsvektor des Blockindexraums). Alle Spalten von K zu h=0 sind identisch.
2. Jeder Block u mit h_u=1 hat K_uu=0, damit K_ut=0 für alle t, und nach (E3.2) schneidet er jeden anderen Block in genau einem Punkt. Insbesondere sind sämtliche Gruppenblöcke von diesem Typ.
3. Hat ein Zeilenblock u einen gewöhnlichen Punkt z∉S und h_u≥2, so existiert ein Zeilenblock s mit h_s=0 durch z. Tatsächlich gehen durch z genau q Zeilenblöcke. Jedes der q gewählten Symbole b_l in den anderen Gruppen kommt zusammen mit z genau einmal vor, das gewählte Symbol derselben Gruppe nie. Folglich ist die Summe der h-Werte der q Zeilenblöcke durch z genau q. Ein Summand ≥2 erzwingt einen Summanden 0, da alle h ganzzahlig und nichtnegativ sind.
4. Angenommen, es existiert ein h=0-Block s. Ein Block u, der s nicht trifft, ist kein h=1-Block nach Schritt 2 und kein h=0-Block nach Schritt 1. Er ist also ein Zeilenblock mit h≥2. Da alle h=0-Spalten von K gleich sind, liefert (E3.2) für festes u dieselbe Schnittzahl mit **jedem** h=0-Block. Enthielte u einen gewöhnlichen Punkt, gäbe es nach Schritt 3 einen h=0-Block, der u trifft. Widerspruch. Somit hat u nur gewählte Punkte und ist das Wort b. Umgekehrt ist jede Kopie von b disjunkt von s. Die q+1 gewöhnlichen Punkte von s liegen jeweils in genau q weiteren Blöcken. Keiner dieser Blöcke kann zwei Punkte von s enthalten. Daher treffen genau q(q+1) andere Blöcke s, während es q(q+1)+e andere Blöcke gibt. Genau e sind disjunkt. Somit enthält B genau e Kopien von b.
5. Angenommen, es gibt keinen h=0-Block. Nach Schritt 3 muss jeder Zeilenblock mit h≥2 nur gewählte Punkte haben, also b sein. Eine beliebige Paarzelle aus zwei gewählten Punkten besitzt 1+e Zeilenindizes, von denen jeder h≥2 hat. Also gibt es genau e+1 Kopien von b.

In beiden Fällen kann man e Kopien von b entfernen. Alle ausgewählten Paarmultiplizitäten sinken von 1+e auf 1, alle anderen bleiben 1. Damit ist das verbleibende Array ein OA. Ende der Herleitung C.

Das Argument setzt keine Primzahlpotenz, Desargues-Eigenschaft oder Ungeradheit voraus. Es ist nicht die Behauptung, jedes Array mit Überschuss sei eine Erweiterung eines OA; die **vollständige Konzentration auf dieselben gewählten Punkte je Paar** ist die entscheidende Voraussetzung.

### (E4) Lokale Konsequenz für schwere Zellen (Herleitung C)

In einem echten CA der Stärke 3 fixiere einen Schnitt j=σ mit e=e_j(σ)>0. Angenommen, für jede andere Spalte i ist der gesamte Schnittüberschuss δ_ji(σ,a) auf genau ein Symbol b_i konzentriert. Dann ist der Paarüberschuss im geschnittenen Array auf q+1 Spalten nur bei (b_i,b_l) möglich, weil seine Marginalen sonst null sind. Seine Summe je Paar ist e. Daher erfüllt der Schnitt E3.

Er enthält folglich mindestens e Kopien des ganzen Wortes (σ,b_i). In einem **entdoppelten** CA ist e≤1 für jeden solchen reinen Schnitt. Insbesondere gilt für jede Symbolzelle e_j(σ)≥2 in einem entdoppelten CA:

$$\sum_{i\ne j}\big(e_j(\sigma)-\max_a\delta_{ji}(\sigma,a)\big)\ge1.\tag{E4}$$

Denn andernfalls wären alle Summanden null und der Schnitt rein. Jede schwere Paarzelle mit M≥2 zwingt somit an beiden Enden zu einer nicht reinen Symbolzelle. Das ist nur eine qualitative notwendige Bedingung bzw. eine Einheiten-Untergrenze auf die abgespaltene Masse, **keine** obere Schranke an M. Die e entfernten Kopien in E3 lassen sich nicht pauschal aus einem CA3 entfernen: Tripel ohne die Schnittspalte könnten dadurch ihre letzte Deckung verlieren. Für E4 wird nur die Existenz mehrfacher identischer Wörter benutzt, nicht eine unzulässige globale Entfernung. Bei e=1 und einem reinen Schnitt in einem entdoppelten CA ist der Fall mit e+1 Kopien ausgeschlossen.

### (E5) Exakt konzentrierter Paarüberschuss ist bei jeder ungeraden Ordnung unmöglich (Herleitung C)

**Version mit gemeinsamen Symbolbenennungen.** Angenommen, δ_ij(a,b)=0 für a≠b, alle i≠j. Aus den Randsummen folgt δ_ij(a,a)=e_i(a)=e_j(a)=:m(a)≥0. Jede nichtkonstante Dreierzuordnung besitzt eine ungleiche Paarzuordnung, also m_J=0. Für konstante Dreierzuordnungen folgt aus der Marginalisierung m_J(a,a,a)=m(a). Fixiere eine Spalte j; der Schnitt j=a ist rein und E3 liefert mindestens m(a) Kopien des **global** konstanten Wortes (a,…,a). Entferne m(a) davon für jedes a. Jetzt sind *alle* Tripelmultiplizitäten genau 1, nicht nur die Tripel, welche j enthalten. Man erhält ein OA(q³;3,q+2,q).

**Warum dies für q ungerade unmöglich ist (selbständiger Beweis).** Fixiere einen Symbolschnitten in einer OA-Spalte. Auf den q+1 übrigen Spalten liegt ein OA2 vom Index 1 mit q² Zeilen vor. Erweitere wie in E3 mit den Gruppenblöcken und ∞. Jetzt gibt es p=q²+q+1 Punkte und p Blöcke der Größe q+1, jedes Punktepaar liegt genau einmal in einem Block und jeder Punkt liegt in q+1 Blöcken. Zwei verschiedene Blöcke haben höchstens einen gemeinsamen Punkt; die q(q+1) weiteren Blöcke werden von den q+1 Punkten eines festen Blocks vollständig getroffen. Daher schneiden sich zwei Blöcke stets genau einmal: projektive Ebene der Ordnung q. Nimm eine OA-Zeile aus einem anderen Schnitt; ihre q+1 Punkte zusammen mit ∞ bilden eine Menge Y von q+2 Punkten. Jeder Zeilenblock trifft Y in höchstens zwei Punkten, weil drei Übereinstimmungen zwischen zwei verschiedenen OA3-Zeilen unmöglich sind; Gruppenblöcke treffen Y in genau zwei. Durch jeden Punkt von Y gehen q+1 Geraden, die q+1 anderen Y-Punkte liegen auf verschiedenen davon. Somit gibt es keine Gerade mit genau einem Y-Punkt. Jede Gerade trifft Y in null oder zwei Punkten. Für einen Punkt außerhalb Y zerlegen die Geraden durch ihn Y in solche Schnitte. Ihre Summe wäre gerade, aber |Y|=q+2 ist ungerade. Widerspruch. Existenz äußerer Punkte: p−|Y|=q²−1>0.

**Version mit unabhängig gewählten Permutationen.** Angenommen, in jedem Spaltenpaar liegt der gesamte Überschuss auf irgendeiner Permutation π_ij (invers bei Vertauschung), also Ω_loc=0 in der Notation der Streuungsdatei. Für jede Spalte i seien P_i={a:e_i(a)>0}. Jede π_ij induziert wegen der Randsummen eine Bijektion P_i→P_j und erhält die positiven Gewichte. Für a∈P_i ist δ_ij(a,π_ij(a))>0; daher existiert für jede dritte Spalte l eine Dreierzuordnung mit diesen beiden Symbolen und positivem Überschuss. Deren l-Symbol muss sowohl π_il(a) als auch π_jl(π_ij(a)) sein. Also π_il(a)=π_jl(π_ij(a)) auf dem positiven Träger. Fixiere eine Referenzspalte. Relabele die positiven Träger der übrigen Spalten mit den inversen Zuordnungen zur Referenz; ergänze auf den gleich großen Mengen der Nullüberschusssymbole beliebig zu Bijektionen. Danach liegt jeder Paarüberschuss auf der gemeinsamen Diagonale. Die erste Version liefert den Widerspruch. Falls alle P_i leer sind, liegt bereits ein unmögliches OA3 vor.

**Folge:** Ω_loc>0 für jedes echte CA der betrachteten ungeraden Ordnung, unabhängig von d und von Wiederholungen. Dies ist eine qualitative Erweiterung des exakt konzentrierten Spezialfalls q=3,5 auf alle ungeraden q≥3. Die Formulierung behauptet nicht, dass die außerhalb liegende Masse proportional zu d oder auch nur unbeschränkt mit q wächst.

## 3. Gemeinsame Realisierung bei nicht reinen Schnitten: stärkste verbleibende Teilaussage

### (E6) Allgemeines Nullüberschusspunkt-Lemma (Herleitung C)

Für einen beliebigen Symbolschnitten wie in E3 mit q²+e Zeilen, aber beliebigen Überschüssen, definiere wieder X, G=XXᵀ, G0=qI+11ᵀ. Sei η(p)=ρ(p)−(q+1) der Punktüberschuss und S={p:η(p)>0}, ∞∉S. Die Einträge von E=G−G0 sind nichtnegativ (Paarüberdeckung und Replikationen). Die Identität ∑_{p'≠p}(λ(p,p')−1)=qη(p) zeigt, dass jede Zeile und Spalte von E außerhalb S null ist. Ein PSD-Nachweis für E selbst wird **nicht** vorausgesetzt; G kann singulär sein.

Sei K=I−XᵀG⁺X die orthogonale Projektion auf ker X, mit G⁺ der Moore–Penrose-Inversen (folgt unmittelbar aus einer Singulärwertzerlegung von X). Zwei verschiedene Blöcke s,t, die beide S vermeiden, haben Schnittzahl ℓ≤1. Setze z=x_s−x_t. Es gilt Ez=0 und 1ᵀz=0, also Gz=qz und G⁺z=z/q. Damit

$$\|K(e_s-e_t)\|^2=2-z^TG^+z=2-2(q+1-\ell)/q=2(\ell-1)/q.$$

Die linke Seite ist nichtnegativ, folglich ℓ=1 und K e_s=K e_t. Weiter gilt aus K(e_s−e_t)=0 für jeden anderen Block u:

$$0=(K(e_s-e_t))_u=-x_u^TG^+(x_s-x_t)=-(\ell_{us}-\ell_{ut})/q.$$

Also haben alle S-vermeidenden Blöcke exakt dieselben disjunkten Partner. Wie in E3 hat jeder solche Block genau e disjunkte Partner. Bei e>0 sind die Gruppenblöcke nicht S-vermeidend, denn die Punktüberschüsse jeder Gruppe summieren sich zu e; Gruppenblöcke treffen S-vermeidende Zeilenblöcke ohnehin jeweils einmal.

Sei S_i die Menge der positiven Punkte in Gruppe i; schreibe |S|=q+1+s (e>0 impliziert s≥0). Ein disjunkter Partner u eines S-vermeidenden Blocks, der einen gewöhnlichen Punkt p in Gruppe i enthält, muss in jedem der q Zeilenblöcke durch p mindestens einen S-Punkt haben (sonst träfe u einen S-vermeidenden Block). Die Summe dieser q Schnittzahlen ist exakt |S|−|S_i|, weil p mit jedem S-Punkt anderer Gruppen genau einmal zusammen vorkommt. Daher gilt

$$|u\cap S|\le |S|-|S_i|-(q-1)\le s+1.\tag{E6}$$

Folglich muss jeder disjunkte Partner mit mehr als s+1 positiven Punkten vollständig in S liegen. Diese Aussage über tatsächliche gemeinsame Blockrealisierung benutzt keine Linearität und nicht die exakte Reinheit. Sie gilt auch für beliebige Wiederholungen von Zeilen, deren Indizes einzeln behandelt werden. Für e=0 gibt es keine disjunkten Partner, wie die Zählung zeigt.

**Offene Stelle (D):** E6 setzt die Existenz eines S-vermeidenden Blocks voraus und kontrolliert nur dessen disjunkte Partner. Es gibt weder einen Beweis, dass solche Blöcke bei d=o(q²) hinreichend häufig sind, noch dass alle disjunkten Partner mehr als s+1 positive Punkte haben. Außerdem kann ein einzelner großer δ-Wert mit vielen kleinen positiven Zellen in derselben Symbolzeile koexistieren. Dann ist s groß und (E6) wenig wirksam. Die Rang-eins-Form in (E3.1) geht verloren; insbesondere darf man die Formel (E3.2) nicht einfach weiterbenutzen.

### (E7) Prüfung gegen die bekannten Zeugen und genaue Lücke (Herleitung C / D)

| Profil | Was gilt? | Was wird ausgeschlossen? |
|---|---|---|
| W_q mit d0=qm, nur diagonalen Überschüssen | alle ≤3-Projektionen, (4.1), LP+ in der angegebenen Relaxation | E5 schließt jede ganzzahlige CA-Realisierung dieser exakten Projektionszahlen aus (bei ungeradem q) |
| Fraktional skalierter Zeuge aus §4.2 der Streuung | breite Streuung; nicht notwendig ganzzahlige Projektionen | E3/E5 greifen nicht (nicht rein); kein Ausschluss durch diese Arbeit |
| W'_q mit d=3d0, ≤9 zusätzliche Paar-Treffer, ganzzahlige ≤3-Projektionen und LP+ | Streuung wächst, mehrere positive Zellen möglich | E3/E5 nicht anwendbar; E6 liefert keine hinreichende Schranke; tatsächliche Realisierbarkeit bleibt offen |
| W'_q plus ⌊d0/2⌋ Kopien aus E2 | ebenso, zusätzlich M=Θ(d) | widerlegt Stufe 1 in der bisherigen Relaxation; keine Behauptung, es sei ein CA |

Die Zusatzzeilen von W'_q sind als Liste ganzzahlig gegeben bzw. existentiell gewählt, aber daraus folgt **nicht**, dass eine hypothetische andere ganzzahlige Realisierung seiner Projektionszahlen dieselbe Liste als Teilarray enthält. Man darf diese Zeilen nicht von einer beliebigen solchen Realisierung subtrahieren und E5 auf den Rest anwenden. Falls sie tatsächlich als Teilarray enthalten wären, wäre die Subtraktion zulässig: die Restprojektionszahlen wären gerade die von W_q und E5 würde widersprechen. Das ist eine klar benannte gemeinsame Realisierungslücke.

In der reinen fraktionalen Realisierung hat eine Dreierzuordnung mit Gesamtmasse 1 viele positive Wortgewichte; bei echten Zeilen hat sie genau einen Zeilenindex. Die Projektionsmatrix in E3/E6 benutzt diese indivisiblen Zeilen: Bei gewichteten Inzidenzspalten √w_s x_s steht in der Diagonale von I−XᵀG⁻¹X die Größe 1−w_s plus die korrigierenden Terme. Die Gleichheit der Projektionsspalten bzw. die Intersektionsrechnung mit zwei ungewichteten Blockindizes kann nicht aus den alten Budgets importiert werden. Insbesondere behauptet E5 nicht, dass die alte Relaxation widersprüchlich ist.

**Was für einen weiteren Durchgang fehlen würde:** quantitative Stabilität des Nullüberschusspunkt-Lemmas bzw. eine Trimmungsregel, die schwere, bloß hinzugefügte Masse von der für die Parität notwendigen schweren Masse trennt. Eine kleine Zahl positiver Zellen ist nicht durch eine kleine Gesamtmasse garantiert. Die punktweise Reinheit ist zu stark; ein quantitatives Ersatzlemma, das die schwere Kernmasse mit der abgespaltenen Masse in derselben echten Realisierung koppelt, ist nicht gefunden. Das ist der Abbruchpunkt, nicht eine Vermutung über einen neuen Exponenten.

## 4. Endliche Kontrollen (Rechnung)

### (E8) Echte CA-Kontrollen und künstliche Anhäufung, q=3,5

ca-tools @ `35de174ce89b4c3ab5991b08f1dea1a899a9fa0d`, Dateien über GitHub gelesen; Berechnung mit direkter Ganzzahlzählung der Paar- und Dreierprojektionen. Für q=3 erste fünf Spalten des 6-spaltigen Arrays; q=5 direkt sieben Spalten. Jeweils alle Tripel vollständig geprüft.

| q | Datei / Git-Blob-SHA | N | d | M | positive reine Schnitte |
|---:|---|---:|---:|---:|---:|
| 3 | `CA_33_3_6_3.txt` / `5f5e497af2c1a0f720f810cb923ef0c0aa4e7f1e` | 33 | 6 | 1 | 0 |
| 5 | `CA_165_3_7_5.txt` / `8568f9101a5e90482a693f5ddff98520218cf95a` | 165 | 40 | 2 | 0 |

| q | Art der Anhäufung | N' | d' | M' | verschiedene Wörter | fehlende Tripelprojektionen |
|---:|---|---:|---:|---:|---:|---:|
| 3 | d Kopien der ersten Zeile | 39 | 12 | 7 | 33 | 0 |
| 3 | d neue verschiedene Wörter in derselben Paarzelle | 39 | 12 | 7 | 39 | 0 |
| 5 | d Kopien der ersten Zeile | 205 | 80 | 42 | 165 | 0 |
| 5 | d neue verschiedene Wörter in derselben Paarzelle | 205 | 80 | 42 | 205 | 0 |

Auch alle positiven Symbolschnitte der vier angehäuften Arrays wurden auf Reinheit geprüft: keiner rein. Die positiven e-Werte liegen bei den Ausgangsarrays konstant bei 2 bzw. 8, nach Anhäufung zwischen 2 und 8 bzw. 8 und 48. Die kleinen Fälle liegen **nicht** im asymptotischen Regime d=o(q²); sie testen nur Zählungen und den Mechanismus der Anhäufung, nicht die asymptotischen Zielaussagen.

### (E9) Inzidenz- und Projektorkontrolle für beide Fälle von E3, q=3,5

Konstruiere OA2 auf q+1 Spalten über F_q mit Zeilen (x+ay)_(a∈F_q), y. Füge e Kopien eines gewählten Wortes b hinzu. Zwei Typen: b=0^(q+1) ist bereits im OA enthalten; b=(1,0,…,0) liegt nicht darin. In beiden Fällen wurden e∈{1,2,4} getestet, alle zwölf Instanzen. Direkte Prüfung der Inzidenzidentität (E3.1), der ganzzahlig skalierten Projektoridentität K²=K, der Spur (=e), der Gleichheit der h=0-Spalten, der disjunkten Partner, sowie der OA2-Paarprojektionen nach Entfernen der e Kopien. Alles bestanden.

| q | b im OA? | Anzahl h=0-Blöcke | e | Anzahl Kopien b |
|---:|:---:|---:|---:|---:|
| 3 | ja | 0 | 1,2,4 | 2,3,5 |
| 3 | nein | 2 | 1,2,4 | 1,2,4 |
| 5 | ja | 0 | 1,2,4 | 2,3,5 |
| 5 | nein | 4 | 1,2,4 | 1,2,4 |

Für b nicht im OA: h-Histogramm inklusive Gruppenblöcken bei q=3: 0:2, 1:7, 2:3, 3:1, 4:e; bei q=5: 0:4, 1:21, 2:5, 5:1, 6:e. Für b im OA: h=1 mit Häufigkeit q(q+1), h=q+1 mit Häufigkeit e+1. Bei jeder Instanz hatten alle h=0-Blöcke genau e disjunkte Partner, sämtlich vom Typ b.

**Kontrolle gerade Ordnung:** GF(4)-Hyperoval-OA3 mit vier Auswertungsspalten und den beiden Leitkoeffizienten, 64 Zeilen, sämtliche 20 Tripel vollständig geprüft. Füge je zwei Kopien jedes der vier konstanten Wörter hinzu: N=72, alle Tripelmultiplizitäten exakt 1 außer konstanten Zuordnungen mit 3. E3/E5 bis zur Entfernung der Zusatzzeilen ist also mit dem geraden Fall verträglich; der Widerspruch in E5 benutzt erst anschließend die Ungeradheit. Auch wenn einige konstante Wörter bereits im OA liegen, ist die Entfernung der genau zwei Kopien pro Symbol zulässig.

## 5. Prüfliste für Claude / Entscheidung

1. E1: Quantoren sorgfältig trennen – kein unbedingtes Gegenbeispiel und kein neuer unterer Exponent. Anhäufung auch bei verschiedenen Zeilen, nicht bei optimalen Arrays.
2. E2: LP+-Erhaltung aus S2-LP, ganzzahlige Projektionen trotz fraktionaler Zeilen, Halbmasse-Rechnung mit L=⌊d0/2⌋. Die Ausgangszeugen allein erfüllen M=O(d/q); erst die zusätzliche Konzentration schließt die Ableitung dieser Schranke aus der Relaxation aus.
3. E3: Replikationen und Gram-Matrix, Größen q+p=(q+1)² und vᵀG0⁻¹v=1. Prüfe K-Formel einschließlich Gruppenblöcken und Diagonale, Identität der h=0-Spalten, Replikationszählung durch einen gewöhnlichen Punkt, beide Fälle zur Anzahl von Kopien b. Erhalt der Paarüberdeckung nach Entfernen der e Kopien.
4. E4: Nur in entdoppelten Arrays e≤1 bei reinen Schnitten. Keine unerlaubte Entfernung von Zeilen bezüglich Tripeln ohne Schnittspalte.
5. E5: gemeinsame Umbenennung aus unabhängig gewählten Permutationen nur auf positiven Trägern, Marginalbeziehungen, Entfernung genau m(a) global konstanter Wörter, Hyperoval-Parität in beliebiger projektiver Ebene. q=3,5 als Spezialfälle, kein Neuheitsanspruch.
6. E6: G kann singulär sein; Pseudoinverse statt G⁻¹. Nullüberschusszeilen von E, PSD-Projektor-Differenz und tatsächliche h=0-Blöcke, Gleichheit der disjunkten Partner, Grenze s+1 mit |S|=q+1+s.
7. E7: nicht behaupten, dass E3/E5 den gestreuten Gegenzeugen ausschließen. Insbesondere keine Abziehbarkeit seiner explizit hinzugefügten Wörter ohne Nachweis ihres Vorkommens. Reine Ganzzahligkeit der ≤3-Projektionen genügt nicht.
8. Rechenkontrollen E8–E9; die endlichen Tests sind nicht der Beweis der allgemeinen Sätze. Keine Tafeländerung vor Abnahme. Wenn E5 trägt, ist der exakte Grenzfall der Tafel erledigt; die beauftragte Zeile „Untergrenze superlinear“ bleibt bei K3.

**Abbruchentscheidung:** erfüllt, ein Durchgang. E3–E6 sind aus demselben Inzidenz-/Projektoransatz entstanden; kein zweiter Forschungsangriff. Keine Lösung für M=O(d/q), M=o(d/q) oder eine wirksame Potenzschranke. Die negative Aussage und der exakte Reinheitssatz sind die Lieferung.

## Anhang A – ausgeführter Python-Code für E9

```python
from itertools import product,combinations
from collections import Counter
from math import comb
import numpy as np

def slice_check(q,w,e):
    n=q+1
    rows=[tuple((x+a*y)%q for a in range(q))+(y,) for x,y in product(range(q),repeat=2)]
    rows+= [w]*e
    p=q*q+q+1
    cols=[{i*q+r[i] for i in range(n)} for r in rows]+[{p-1,*range(i*q,(i+1)*q)} for i in range(n)]
    v=np.zeros(p,dtype=np.int64);v[[i*q+w[i] for i in range(n)]]=1
    B=np.zeros((p,len(cols)),dtype=np.int64)
    for i,c in enumerate(cols): B[list(c),i]=1
    assert np.array_equal(B@B.T,q*np.eye(p,dtype=np.int64)+np.ones((p,p),dtype=np.int64)+e*np.outer(v,v))
    h=B.T@v; L=B.T@B; b=len(cols)
    # K scaled by q^2*(1+e), exact integer representation.
    Q=q*q*(e+1)*np.eye(b,dtype=np.int64)-q*(e+1)*(L-1)+e*np.outer(h-1,h-1)
    assert np.array_equal(Q@Q,q*q*(e+1)*Q)
    assert np.trace(Q)==e*q*q*(e+1)
    zero=np.flatnonzero(h==0)
    assert all(np.array_equal(Q[:,i],Q[:,zero[0]]) for i in zero)
    for i in zero:
        assert sum(L[i,:]==0)==e
        assert all(h[j]==n for j in np.flatnonzero(L[i,:]==0))
    # remove e copies of distinguished row: OA2 projection
    assert all(Counter((r[i],r[j]) for r in rows[:-e])==Counter(product(range(q),repeat=2)) for i,j in combinations(range(n),2))
    print('slice',q,e,'w',w,'zero',len(zero),'constant-type',sum(h==n),'h-hist',sorted(Counter(h).items()),'K trace',e)

for q in (3,5):
    for e in (1,2,4):
        slice_check(q,(0,)*(q+1),e)
        slice_check(q,(1,)+(0,)*q,e)

# GF(4) hyperoval OA3 (x,y,z)-> ax^2+bx+c etc, plus coefficients a,b.
def mul(a,b):
    v=0
    while b:
        if b&1:v^=a
        b>>=1;a<<=1
        if a&4:a^=7
    return v
q=4;k=6
A=[tuple(mul(a,mul(x,x))^mul(b,x)^c for x in range(q))+(a,b) for a,b,c in product(range(q),repeat=3)]
assert all(len({tuple(r[i] for i in J) for r in A})==q**3 for J in combinations(range(k),3))
A+= [(x,)*k for x in range(q) for _ in range(2)]
assert all(Counter(tuple(r[i] for i in J) for r in A)==Counter({v:1+(2 if len(set(v))==1 else 0) for v in product(range(q),repeat=3)}) for J in combinations(range(k),3))
print('even q=4',len(A),'exact diagonal m=2, all triplets pass')
```

Die Projektorprüfung benutzt für diese kleinen Instanzen int64; die Einträge und Matrixprodukte sind weit unter der 64-bit-Grenze. Kein numerischer Eigenwerttest als Beweisgrundlage.

## Anhang B – Reproduktionscode für E8

Die Zählung wurde im GitHub-Lesewerkzeug mit JavaScript auf den beiden direkt abgerufenen Dateien ausgeführt. Folgender eigenständiger Python-Nachbau benutzt dieselbe Zeilenauswahl, dieselbe lexikographische Enumeration (kleinste freie Stelle als niedrigstwertige q-adische Ziffer) und dieselben ganzzahligen Tests; er benötigt die zwei Dateien vom oben fixierten Commit als lokale Eingabe. Dieser Python-Nachbau wurde nicht zusätzlich ausgeführt; die Zahlen in E8 stammen aus dem ausgeführten JavaScript-Lauf.

```python
from collections import Counter
from itertools import combinations
from pathlib import Path

def stats(A,q):
    k=q+2
    N=len(A)
    pair={}
    for i,j in combinations(range(k),2):
        c=Counter((r[i],r[j]) for r in A)
        assert len(c)==q*q and min(c.values())>=q
        pair[i,j]=c
    M=max(max(c.values())-q for c in pair.values())
    bad=sum(len({tuple(r[i] for i in J) for r in A})!=q**3
            for J in combinations(range(k),3))
    pure=[]; es=[]
    for i in range(k):
        for a in range(q):
            e=sum(r[i]==a for r in A)-q*q
            if e<=0: continue
            es.append(e)
            if all(sum((pair[min(i,j),max(i,j)][(a,b) if i<j else (b,a)]>q)
                       for b in range(q))==1 for j in range(k) if j!=i):
                pure.append((i,a,e))
    return N,N-q**3,M,len(set(A)),bad,pure,min(es),max(es)

for q,name in [(3,'CA_33_3_6_3.txt'),(5,'CA_165_3_7_5.txt')]:
    A=[tuple(map(int,l.split()))[:q+2] for l in Path(name).read_text().splitlines() if l.strip()]
    d=len(A)-q**3
    print(q,'original',stats(A,q))
    print(q,'copies',stats(A+[A[0]]*d,q))
    B=list(A); used=set(A)
    x=0
    while len(B)<len(A)+d:
        y=x; r=list(A[0][:2])
        for i in range(q):
            r.append(y%q); y//=q
        r=tuple(r); x+=1
        if r not in used: B.append(r); used.add(r)
    print(q,'distinct padding',stats(B,q))
```
