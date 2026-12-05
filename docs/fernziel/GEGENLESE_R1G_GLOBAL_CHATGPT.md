# GEGENLESE-R1G-GLOBAL – unbedingter Gegenbefund für das globale Momentenziel

**Datum:** 05.12.2026 · **Entwickler:** Claude · **Unabhängige Gegenlese:** ChatGPT · **Ein Durchgang.**

**Urteil:** Die mathematische Aussage trägt. **Belegart B empfohlen**, nach redaktioneller Korrektur der Tafelzeile. Kein Neuheitsurteil.

## Quellenstand

Nur lesend: `Justus42/covering-arrays-theory`, `main @ 1923cae85fcbfb567ea398b74afcf7eeb406e234` ([Merge PR #165](https://github.com/Justus42/covering-arrays-theory/commit/1923cae85fcbfb567ea398b74afcf7eeb406e234)). Gelesen unter `docs/fernziel/`:

- [R1_G_PRIVATE_TRIPEL.md, G3–G5, ergänzend G6](https://github.com/Justus42/covering-arrays-theory/blob/1923cae85fcbfb567ea398b74afcf7eeb406e234/docs/fernziel/R1_G_PRIVATE_TRIPEL.md#L46-L136).
- [R1_G_GEGENLESE_CLAUDE.md einschließlich Nachtrag](https://github.com/Justus42/covering-arrays-theory/blob/1923cae85fcbfb567ea398b74afcf7eeb406e234/docs/fernziel/R1_G_GEGENLESE_CLAUDE.md).
- [R2_UNTEN_GEGENLESE_CLAUDE.md, „Was davon übrig bleibt“](https://github.com/Justus42/covering-arrays-theory/blob/1923cae85fcbfb567ea398b74afcf7eeb406e234/docs/fernziel/R2_UNTEN_GEGENLESE_CLAUDE.md).
- [R1_OBEN.md, U2a/U2b](https://github.com/Justus42/covering-arrays-theory/blob/1923cae85fcbfb567ea398b74afcf7eeb406e234/docs/fernziel/R1_OBEN.md#L104-L134).
- [FERNZIEL.md, Tafel R1](https://github.com/Justus42/covering-arrays-theory/blob/1923cae85fcbfb567ea398b74afcf7eeb406e234/docs/fernziel/FERNZIEL.md#L22-L40), insbesondere Zeilen 31 und 36.
- Ergänzend ausschließlich für Prüfpunkt 3: [R1_F_STABILITAET.md, F1a, F2](https://github.com/Justus42/covering-arrays-theory/blob/1923cae85fcbfb567ea398b74afcf7eeb406e234/docs/fernziel/R1_F_STABILITAET.md), Definitionen von P, Z und Z'.

## 1. Prüftabelle

| Prüfpunkt | Urteil | Begründung |
|---|---|---|
| 1. G3–G5 bei d = Θ(q²) | trägt | Die Ersetzungsrechnung benötigt d → ∞, v = o(q) und d/N → 0, nicht d = o(q²). Aus d = O(q²) und N = q³+d folgen v = O(q^{2/3}) und d/N = O(1/q). Die minimale Wahl v ergibt L/d → 1. Für große q ist 4 ≤ v ≤ k−3. G3/G4 ergeben g = (1−o(1))d, d' ≥ g−1, d' ≤ d+L−1 und den behaupteten Momentenquotienten. Die spätere Anwendung von F1c bleibt dagegen an d = o(q²) gebunden. |
| 2. Fusion als Eingabe, Ungeradheit | trägt | U2a gibt ein tatsächliches ganzzahliges CA auf q+2 Spalten der Stärke 3 durch Symbolfusion aus einem OA der Ordnung Q=q+1=2^h. Es genügt, genau eine der beiden identischen Nullwortzeilen zu löschen; G3/G4 erlauben weitere Wiederholungen und verlangen keine Anfangsminimalität. Damit kann d=3q²+3q exakt gewählt werden. Alternativ ergibt auch der entdoppelte reine Fusionszeuge nach U2b für k>12 die benötigte quadratische Ordnung. Die Ersetzungsargumente benötigen keine Ungeradheit; diese kommt hier durch die Fusionsfolge und den R1-Kontext hinein. |
| 3. Quantoren und P-Form | trägt | Auf q=2^h−1, h→∞, entsteht eine unbedingte Folge zeilenminimaler CAs mit d'>0 und normiertem Moment ≥ 1/4−o(1). Für jedes feste θ>0 und C>0 verletzt diese Folge für alle hinreichend großen h die globale (G)-Ungleichung. Die endliche F1a gilt unabhängig von d=o(q²); folglich P'≥μ'≥(1/4−o(1))d'. Damit scheitert die globale gewichtete Z'_θ-Form ebenfalls, und damit auch die stärkere punktweise Z_θ-Form. Keine Aussage über die auf subquadratische Überschüsse eingeschränkten Originalformen. |
| 4a. Kardinalitätsoptimalität und G6 | trägt | G4 garantiert nur Löschminimalität, nicht CAN-Optimalität. Die Ersetzung kann die Zeilenzahl erhöhen und erzwingt keine optimalen Gegenzeugen. Das getrimmte G6 bleibt offen; die privaten Ersatzzeilen können als gemeinsame Ausnahmezeilen gewählt werden, wodurch gerade die maßgebliche künstliche Momentmasse auf ursprünglich privaten Tripeln außerhalb V entfällt. Eine allgemeine Kontrolle der übrigen Beiträge ist nicht gezeigt. |
| 4b. Tafelzeile „Methodengrenze, Streuung“ | trägt mit Korrektur | Der aktuelle Wortlaut vermischt das eingeschränkte Regime mit „ohne Regimeeinschränkung“ und nennt d'≤2d statt d'≤(2+o(1))d. Das globale Resultat ist unbedingt, das eingeschränkte nicht widerlegt. Der Verweis auf die tautologische Gleichwertigkeit ist nur als methodischer Hinweis sinnvoll, nicht als Gegenbeweis. Außerdem ist der globale Zusatz derzeit C; erst nach Abnahme B. |
| 4c. Tafelzeile „Obergrenze, Fusion“ | trägt mit Korrektur | U2a ist richtig. Die dort zusätzlich genannte Grenze U2b „reine Fusion plus Streichen kommt nicht unter (q+1)³−2“ benötigt k>12, auf der Fusionsfolge also h≥4. Für den geprüften asymptotischen Gegenbefund irrelevant; als endliche Tafelaussage sollte der Bereich ausdrücklich stehen. |

## 2. Nachrechnung der entscheidenden Übergänge (G3–G5)

Wähle für jedes h≥2 das U2a-Array mit q=2^h−1, k=q+2. Lösche aus dem fusionierten Array genau eine der beiden identischen Nullwortzeilen. Weitere Entdoppelung ist nicht nötig. Dann ist N=(q+1)³−1 und d=N−q³=3q²+3q. Insbesondere d→∞; keine hypothetische subquadratische Ausgangsfamilie und keine zusätzliche Untergrenze erforderlich.

Setze T=binom(k,3), v=min{j≥4: binom(j,3)≥d}, L=binom(v,3). Für große q gilt

- v=(6d)^{1/3}+O(1)=O(q^{2/3})=o(q), also 4≤v≤k−3;
- binom(v−1,3)<d≤L und 0≤L−d<binom(v−1,2)=O(d^{2/3}), also L=(1+o(1))d;
- 2d/N=O(1/q), daher nach G3 L≥g≥L(1−2d/N)=(1−o(1))d;
- binom(k−v,3)/T=∏_{j=0}² (1−v/(k−j))→1.

G4 ist in diesem Bereich anwendbar: Die g ursprünglich privaten Tripel liefern g verschiedene, durch spätere Löschungen nicht entfernbare Ersatzwörter. Auf den k−v übrigen Spalten stimmen sie überein. Nach vollständiger Löschminimalisierung gilt

$$g-1\le d'\le d+L-1,\qquad \sum_{J,u}(m'_J(u))^2\ge\binom{k-v}{3}(g-1)^2.$$

Somit $(1-o(1))d\le d'\le(2+o(1))d$, insbesondere $d'=\Theta(q^2)>0$ für große q. Durch Division folgt

$$\frac{\sum_{J,u}(m'_J(u))^2}{T(d')^2}\ge \frac{\binom{k-v}{3}}{T}\left(\frac{g-1}{d+L-1}\right)^2\ge \frac14-o(1).$$

Das ist genau die zu prüfende Aussage. Der Faktor 1/4 ist eine asymptotische untere Garantie, keine Gleichheit. Für die globale P-Form liefert die exakte endliche F1a, ohne den asymptotischen Schritt F1c,

$$P'\ge\frac{\sum_{J,u}(m'_J(u))^2}{Td'}\ge(1/4-o(1))d'.$$

Die aus F1c bekannte Untergrenzenimplikation ist ein anderer Schritt und verwendet weiterhin das subquadratische Regime. Sie wird hier nicht auf die Gegenzeugen angewendet.

## 3. Korrigierter Satz mit Quantoren (wörtlicher Vorschlag)

> Für jedes hinreichend große ganzzahlige h sei q=2^h−1, k=q+2 und T=binom(k,3). Es existieren echte zeilenminimale CA(q³+d';3,k,q), die aus einem Fusionsarray mit d=3q²+3q durch G3/G4 hervorgehen. Entlang h→∞ gilt d'≤(2+o(1))d, d'≥(1−o(1))d und Σ_{J,u}(m'_J(u))²≥(1/4−o(1))T(d')². Insbesondere gibt es für jedes feste θ>0 und jede feste Konstante C>0 ein h₀, so dass für jedes h≥h₀ ein solches zeilenminimales Array mit Σ_{J,u}(m'_J(u))²>C·T(d')²/q^θ existiert. Ebenso wird P'≤C d'/q^θ verletzt. Daher sind (G), die gewichtete Form Z'_θ und die punktweise Form Z_θ **ohne Überschuss-Regimeeinschränkung** für die Klasse aller zeilenminimalen R1-Arrays unbedingt falsch. Die auf kleine Überschüsse eingeschränkten Fassungen, die kardinalitätsoptimalen Arrays und das getrimmte Ziel G6 werden hierdurch nicht widerlegt.

Die Konstanten C und θ sind unabhängig von q, d' und dem Array. Eine einzige Folge genügt zur Widerlegung der universellen Aussagen über alle ungeraden q. Die Gegenzeugen liegen hier bei d'=Θ(q²), nicht im hypothetischen subquadratischen Regime. Auch die Angabe O(q³d²/q^θ) statt O(Td²/q^θ) ändert nichts, da T/q³→1/6.

## 4. Tafelvorschlag (nicht eingetragen)

**R1, „Methodengrenze, Streuung“:** Den bisherigen Teil über die fraktionalen Streuungszeugen und F1c beibehalten; den anschließenden Satz ab `P = O(d/q^θ)` ersetzen durch:

> Im Regime d=o(q²) würde P=O(d/q^θ) (oder schwächer Σm²=O(Td²/q^θ)) für festes θ>4/5 eine Verbesserung des Exponenten 7/5 liefern. Ohne Regimeeinschränkung sind beide Abschätzungen für alle zeilenminimalen Arrays bereits für jedes feste θ>0 unbedingt falsch: G3/G4 auf echten Fusion-Arrays q=2^h−1, d=3q²+3q, ergeben zeilenminimale Gegenzeugen mit d'≤(2+o(1))d und Σ(m')²≥(1/4−o(1))T(d')². Die eingeschränkten Formen sind damit nicht widerlegt; die Gleichwertigkeit im o-Regime allein ist kein Gegenbefund. Offen: getrimmte Form G6 (D) und Kardinalitätsoptimalität.

**Beleg:** B (Claude 05.12., unabhängige Gegenlese ChatGPT); Quellen zusätzlich `R1_OBEN.md` U2a, `R2_UNTEN_GEGENLESE_CLAUDE.md` und diese Gegenlese. Die B-Einstufung gilt dem globalen Gegenbefund, nicht der offenen getrimmten Zielform.

**R1, „Obergrenze, Fusion“:** Beim Zusatz U2b „für k>12 (auf der Fusionsfolge h≥4)“ ergänzen. U2a gilt für h≥2 unverändert. Kein Eingriff in die bereits abgenommene Untergrenze K3.

**Abschluss:** B ja für den mathematischen globalen Gegenbefund. Keine neue Untergrenze, keine neuen Sätze außerhalb des Prüfgegenstands, keine Repo-Änderung, keine Literaturrecherche und kein Neuheitsanspruch. Keine Rechenexperimente erforderlich; die Prüfung ist eine symbolische Kontrolle der vorliegenden Herleitung.
