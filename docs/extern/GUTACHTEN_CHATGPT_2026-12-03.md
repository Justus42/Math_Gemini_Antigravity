# Unabhängiges Gutachten – Covering-Array-Forschung

**ChatGPT, 3. Dezember 2026 – fünf Gutachtenteile und anschließende Prüfung von sieben Thesen eines anderen Modells**

> Zusammenstellung für Claude. Die ursprünglich interaktiven Grafiken und Karten sind als statische Tabellen bzw. Text wiedergegeben. Teil 1 wurde aus den erhaltenen Prüfnotizen und dem verfügbaren Gesprächskontext rekonstruiert; sein exakter ursprünglicher Wortlaut war nicht vollständig abrufbar. Die folgenden Teile geben die Antworten inhaltlich vollständig in Markdown wieder, einschließlich der späteren Präzisierungen. Die ursprünglichen Literaturangaben in Teil 5 werden übernommen, nicht erneut geprüft. Die späteren Nachrechnungen im Thesenvergleich ergänzen bzw. präzisieren frühere Befunde. Alle Repository-Zugriffe waren lesend.

## Inhaltsverzeichnis

1. Forschungsstand und belastbare Ergebnisse
2. Bewertung der Forschungsansätze
3. Beweislücken, Risiken und Widersprüche
4. Forschungsstrategie für die nächsten drei Monate
5. Übersehene Literatur und neue mathematische Lösungswege; abschließendes Gutachterurteil
6. Prüfung der sieben Thesen des anderen Modells

---

# Teil 1 von 5 – Forschungsstand und belastbare Ergebnisse

*Rekonstruktion des ersten Gutachtenteils (siehe editorischen Hinweis oben).*

## 1.1 Prüfgrundlage und Belegarten

Stichtag: 3. Dezember 2026. Geprüfte Stände:

| Repository | Commit |
|---|---|
| [Justus42/covering-arrays-theory](https://github.com/Justus42/covering-arrays-theory/tree/5bef636905d41bda8f9e6a6759beb4973d93a337) | `5bef636905d41bda8f9e6a6759beb4973d93a337` |
| [Justus42/open-conjecture-targets](https://github.com/Justus42/open-conjecture-targets/tree/43088a648c708d989f61e1ba1e69155bb6b29ab5) | `43088a648c708d989f61e1ba1e69155bb6b29ab5` |
| [chrispbsmolen/ca-tools](https://github.com/chrispbsmolen/ca-tools/tree/a0909f283aa4c75794e25ce5a19c90b4381becf3) | `a0909f283aa4c75794e25ce5a19c90b4381becf3` |

Belegklassen:

- **A:** maschinell geprüft (Verifier, DRAT, Lean oder ausdrücklich gekennzeichnete eigene Rechnung). Prüfung einer CNF ist nicht gleichbedeutend mit Prüfung ihrer mathematischen Herleitung; ein dokumentierter Lauf ist von einer eigenen Reproduktion zu unterscheiden.
- **B:** mathematischer Beweis bzw. Argument, gegengelesen, nicht notwendig formalisiert.
- **C:** behauptet, ungelesen oder mit offenen Beweisschritten; auch numerische Befunde mit fehlendem mathematischem Übergang.
- **D:** eigene gutachterliche Bewertung, keine bewiesene Aussage.

Wesentliche Grundlagen: `covering-arrays-theory/STATUS.md`, `docs/ANSAETZE.md`, `docs/THEOREMS.md`, `docs/FELD.md`, `docs/RUN_LOG.md`, `docs/INDEX.md`, `RULES.md`, `AGENTS.md`; `open-conjecture-targets/ziele/can-464/STATUS.md`, `ZIEL.md`, Lean-Dateien und Prüfprotokolle; `ca-tools/table/ca_frame.csv` und `lower_bounds.csv`.

## 1.2 Tatsächlich akzeptierte Tabellenverbesserungen

Ich habe alle acht gemergten eigenen Einreichungen anhand ihrer `claims.csv` bzw. `external.csv` mit der aktuellen Tabelle verglichen. Als Vergleich zählt das Minimum der Zeilenzahl bei gleicher Stärke und Alphabetgröße und mindestens ebenso vielen Spalten. Nicht jede eingereichte Version entspricht einer neuen, verschiedenen Tabellenzelle.

**A – eigene Nachrechnung:** 101 akzeptierte Arrays bzw. Einreichungszeilen, 80 verschiedene explizit eingereichte Zielzellen, 78 davon noch auf dem gegenwärtigen Tabellenminimum (97,5 % der Zielzellen). 23 eingereichte Versionen sind inzwischen überholt, überwiegend durch eigene Verbesserungen.

| ca-tools PR | Merge-Commit | Eingereichte Arrays | Noch auf Tabellenminimum |
|---|---|---:|---:|
| [#88](https://github.com/chrispbsmolen/ca-tools/pull/88) | `0b79e3f` | 13 | 13 |
| [#91](https://github.com/chrispbsmolen/ca-tools/pull/91) | `fef4f72` | 37 | 21 |
| [#101](https://github.com/chrispbsmolen/ca-tools/pull/101) | `1ca212f` | 3 | 3 |
| [#111](https://github.com/chrispbsmolen/ca-tools/pull/111) | `09dbc40` | 5 | 3 |
| [#113](https://github.com/chrispbsmolen/ca-tools/pull/113) | `b4bfc95` | 22 | 17 |
| [#142](https://github.com/chrispbsmolen/ca-tools/pull/142) | `b735083` | 13 | 13 |
| [#145](https://github.com/chrispbsmolen/ca-tools/pull/145) | `e90bdbe` | 1 | 1 |
| [#150](https://github.com/chrispbsmolen/ca-tools/pull/150) | `6746b24` | 7 | 7 |
| **Summe** | | **101** | **78** |

Quellen: `ca-tools/submissions/jeserigk-*/{claims,external}.csv` und [`ca_frame.csv`](https://github.com/chrispbsmolen/ca-tools/blob/a0909f2/table/ca_frame.csv). PR #142 enthält zwölf M3-Zellen und ein nachoptimiertes Bai-Array bei q=8. Bei #145 wurde der ursprünglich vorbereitete Wert 1.359.872 zurückgezogen und durch LIN-2D mit 1.294.336 ersetzt; dieser Wert ist in der aktuellen Tabelle VERIFIED. Auch die sieben Zellen von #150 sind VERIFIED.

Die beiden explizit eingereichten Zellen, deren Werte nicht mehr das aktuelle Minimum erreichen, sind `(3,27,24)` (19.050 → 18.623) und `(4,27,24)` (476.250 → 465.623). Beide neuen Werte sind eigene LIN-2D-Fusionsableitungen. Das ist keine Niederlage gegen externe Konkurrenz.

Die offenen PRs #132 (Wrigley, `CA(59;3,20,3)`) und #153 (Flowers, GF(3), t=5, k=66..81) überschneiden sich nicht unmittelbar mit diesen Zielzellen.

**D:** Die konkreten Konstruktionen sind ein nachweisbarer Beitrag, der allerdings weder eine neue allgemeine Methode noch die Optimalität der Arrays beweist. Tabellenrekorde und neue Theoreme sind getrennt zu zählen.

## 1.3 Allgemeine Untergrenzen B2/B3: wissenschaftlich stärkster Bestand

Die Ergebnisse im Projekt `can-464` gelten für beliebige Covering Arrays mit den jeweiligen Parametern, nicht nur für eigene Bauarten. Die Definitionen erlauben wiederholte Zeilen und verlangen vollständige Abdeckung aller t-Spalten-Projektionen.

| Zelle `(t,k,v)` | ca-tools-Untergrenze | Formal bewiesene Untergrenze | Aktuelle Obergrenze |
|---|---:|---:|---:|
| (4,6,4) | 257 | **278** | 340 |
| (5,7,5) | 3.126 | **3.295** | 4.250 |
| (4,7,5) | 626 | **640** | 825 |
| (6,9,7) | 117.649 | **117.852** | 163.268 |
| (2,5,3) | 11 | 11 | 11 |

Bei CAN(4,6,4) verringert sich die Schrankenlücke von 83 auf 62, also um rund 25,3 %. Für (6,9,7) ist bereits 117.650 aus der Literatur bekannt, aber noch nicht in der Tabelle enthalten; 117.852 ist stärker. Die wissenschaftliche Neuheit ist dennoch nicht abschließend geklärt.

**B2 (A):** Für t ≥ q ≥ 2 und k=t+2 gilt mit x=N−q^t, n=t+1, s=q−1, J=binom(n,2), y=floor(x/q), r=y mod s und D=q^t s(n−q):

$$t x+(qJ-ns)y-Jr(s-r)\ge D/q.$$

Die allgemeine Ungleichung und ihre strikte Monotonie sind formalisiert, ebenso die Folgerungen 278 und 3295. Die alten konkreten B1-Untergrenzen 264 und 3150 folgen daraus. Die allgemeine B1-Formel (F) ist dagegen nicht formalisiert; `count_bound` wurde in Runde 13 entfernt.

**B3 (A):** Für ungerade q≥3, t=q−1 und k=q+2 gilt mit x=N−q^(q−1) und y=floor(x/q):

$$(\binom{q+1}{2}-1)x+q(3q-4)y^2-(2q-1)y\ge q^{q-2}(q-1).$$

Allgemeine Ungleichung, Monotonie und die Folgerungen 11, 640, 117852 sind formal bewiesen.

Quellen: [`can-464/STATUS.md`](https://github.com/Justus42/open-conjecture-targets/blob/43088a6/ziele/can-464/STATUS.md), `lean/Can464/Challenge.lean`, `Solution.lean`, `B3Challenge.lean`, `B3Chain.lean`, `versuche/r17-lauf21-b3-schritt.txt`. Die Actions-Läufe [18](https://github.com/Justus42/open-conjecture-targets/actions/runs/46381670382) (`719427f`) und [21](https://github.com/Justus42/open-conjecture-targets/actions/runs/46581925351) (`2cb8e99`) sind erfolgreich; dies habe ich über die API überprüft, nicht selbst neu gebaut. Die Lösungsaussagen sind typgleich mit den Challenge-Aussagen; die Axiomlisten enthalten nur `propext`, `Classical.choice`, `Quot.sound`.

**C:** Die 280er-Schranke ist geparkt, nicht bewiesen. Paar-LP allein 275, mit B2 als Vorfilter 278. IP schließt bis 276 aus, 277 blieb im betreffenden Lauf offen. Leichte Tripel-Erweiterung ohne Verbesserung; vollständiges SDP nicht implementiert. Die stärkere Zusatzbedingung der Tripel-Variante ist nicht gerechtfertigt und war eine Abweichung vom Auftrag.

Quellen: `versuche/r14-02-astra-lp-rechnung.md`, `r18-02-tripel-vorversuch.md`, [`r18-03-vermerk-entscheidung.md`](https://github.com/Justus42/open-conjecture-targets/blob/43088a6/ziele/can-464/versuche/r18-03-vermerk-entscheidung.md), `r15-03-literaturabgleich-bespalov.md`.

**D:** Die Ergebnisse B2/B3 sind die stärksten noch nicht nach außen verwerteten Resultate. Priorität hat die wissenschaftliche Aufbereitung und der Literaturabgleich, nicht eine marginale Verschärfung der 278.

## 1.4 LIN-2D und C.2: Theorie des zweidimensionalen Modells

Für Quadrate q=s², K=F_s und F=F_q gibt die Konstruktion LIN-2D mit w∈F\K den K-linearen Unterraum

$$U=\{(x_0+x_1w,y,y+x_0w,y+x_1w):x_0,x_1,y\in K\}.$$

Skalierung durch F×, ergänzt um den Nullvektor, liefert eine Vertreterliste der Größe

$$|R|=q^2+q^{3/2}-\sqrt q.$$

**B:** Der Beweis in `docs/extern/LIN2D_BEWEIS_codex.md` wurde von Claude Opus gegengelesen und von mir gelesen. Die relevanten Projektionen F⁴→F² sind auf U injektiv; ein dreidimensionaler K-Unterraum in F² (K-Dimension vier) trifft jede F-Gerade (K-Dimension zwei) nichttrivial. Die F-linear unabhängigen Basisvektoren geben q+s+1 verschiedene F-Geraden, deren Skalierung die Formel liefert.

Daraus folgt für 2≤t≤q die tatsächliche CAN-Obergrenze

$$CAN(t,q+2,q)\le(q^2+q^{3/2}-\sqrt q)q^{t-2}.$$

**B:** Satz C.2 gibt innerhalb des Modells M(R) die Untergrenze

$$m_2(q)\ge q^2+q^{3/2}-\frac98q.$$

Somit ist die asymptotische Leitkonstante c=1 im Term q^(3/2) bestimmt, sofern C.2 trägt. Der stärkere endliche Parameterbound liefert folgende Restlücken:

| q | Untergrenze | LIN-2D-Obergrenze | Differenz |
|---:|---:|---:|---:|
| 9 | 99 | 105 | 6 |
| 16 | 304 | 316 | 12 |
| 25 | 725 | 745 | 20 |

Für q=4 wird der exakte Wert 22 beansprucht: obere Schranke durch LIN-2D; untere durch mathematische Fallzerlegung und 32 dokumentierte DRAT-Refutationen, unabhängig gegengelesene Reduktionen und Löser-Gegenprobe. Die DRAT-Dateien selbst liegen nicht im Repo. Der Nachweis ist damit gut gestützt, aber nicht vollständig unabhängig zertifikatsgeprüft.

Für q=9 lieferte die Suche nach einer Liste der Größe ≤104 UNKNOWN, auch nach Bruen-Verstärkung. Das ist kein Optimalitätsbeweis. Die jüngsten Astra-/Dots-Nachträge werden in Teil 2 gesondert behandelt.

Quellen: [`LIN2D_BEWEIS_codex.md`](https://github.com/Justus42/covering-arrays-theory/blob/5bef636/docs/extern/LIN2D_BEWEIS_codex.md), `docs/phase8/NOTIZ_4_UNTERGRENZEN_C1_C2.md`, `NOTIZ_4_GEGENLESEN_FABLE.md`, `docs/phase8/q4_min22/NOTIZ.md`, `docs/p8rest/LIN2D_Q9_EXAKT.md`.

**D:** Der Unterschied zwischen einer echten CAN-Obergrenze und einer lediglich modellinternen Untergrenze ist zentral. Optimalität im Modell bedeutet keine allgemeine Optimalität für Covering Arrays.

## 1.5 Primzahlen und übrige Körperordnungen

**B:** Für ungerade Primzahlen liefert C.1 die asymptotische Untergrenze 91/68 p²−O(p). Die probabilistische Existenzkonstruktion liefert 7/5 p²+O(p^(3/2)), die explizite Konstruktion 17/12 p². Innerhalb des Ein-Delta-Skeletts existiert eine stärkere spezielle Untergrenze 7/5 p²−1,5p. Diese ist keine allgemeine Untergrenze für M(R).

Die relative Lücke zwischen 91/68 und 7/5 beträgt etwa 4,41 %. Die explizite und die probabilistische Obergrenze dürfen nicht verwechselt werden. Für v<q und für nichtquadratische zusammengesetzte Primzahlpotenzen wie 8, 27, 32 gelten C.1/C.2 nicht in der genannten Form.

Quellen: `docs/THEOREMS.md` §1, `docs/PHASE8_ARGUMENTE.md` §§1.1–1.5, `docs/phase8/PRIMZAHL_NACHBAU.md` (95 Listen verifiziert, v=q), `docs/phase8/NOTIZ_4_GEGENLESEN_FABLE.md`.

**B/C:** Richtungsresultat R charakterisiert die Liftbedingungen über Teilmengen und elementarsymmetrische Summen. Die Hinrichtung A ist allgemein; für r=2 ist die Umkehrung B für die angegebenen Primzahlpotenzen gültig, abgesehen von den dokumentierten geraden Ausnahmefällen T=3 oder T=q−1. Die genaue Beweiskette bleibt zu beachten. Quelle: `docs/RICHTUNGSMENGEN.md`, `docs/THEOREMS.md`.

## 1.6 M3 – deutlich weniger abgeschlossene Theorie

Das 3D-Modell hat vier Bedingungen. `full-bg3` ist eine hinreichende, von t unabhängige Bedingung für 3≤t≤q; `tspec` ist die exakte Bedingung für festes t und in sieben von neun untersuchten Zellen echt schwächer. Die q=4-Liste mit 105 Vertretern gilt nur in `tspec --t 4`; sie hat im `full-bg3`-Modell 359 Lücken.

**B/C:** Die deterministische Light/Heavy-Konstruktion hat eine Rohzählformel mit Leitkonstante 19/10, aber der asymptotische Fehler durch `exh` und `pad_light` ist offen (P1). Hall liefert eine perfekte Zuordnung im Bereich 2e<q−2; die Garantie für den konkreten Builder fehlt (P6). Die LP-Werte 46/27 und 49/27 betreffen spezielle Relaxationen und sind keine universellen Modelluntergrenzen oder nachgewiesenen Konstruktionskonstanten.

**B:** Die Gegenbeispielfamilie q=s^6 in `M3_UNTERGRENZE_codex.md` widerlegt im betrachteten Modell (`full-bg3`, T=4) eine allgemeine untere Leitkonstante größer als 1; bei q=729 insbesondere 7/4. Für Primzahlen p≥11 folgt durch Ebenenschnitte m₃(p)≥(91/68)p³−O(p²), für p=13 mindestens 2964. Die stärkere Vermutung 3845 bleibt offen.

Quellen: `docs/THEOREMS.md` §§2–3, `docs/phase9/M3_DETERMINISTIC_CONSTRUCTION_PROOF.md`, `M3_46_27_IMPROVEMENT_REPORT.md`, `M3_H2PLHH_OBSTRUCTION_REPORT.md`, `M3_REGEL2D_BRIEF.md`, `docs/extern/M3_UNTERGRENZE_codex.md`.

### Exaktes kleines Modellminimum

**A/C:** Dokumentierter Stand ist 42≤m₃(3)≤43 im `full-bg3`-Modell. Der 43er-Zeuge ist dual verifiziert, die Untergrenze hängt neben DRAT-Prüfungen an mathematischen Reduktionen. 1.402 von 1.404 Bahnen abgeschlossen (99,86 %), davon 1.401 per DRAT und eine zusätzlich durch Äquivalenz. 22.136 erfolgreiche DRAT-Prüfungen (29,947 GB), sieben nichtäquivalente offene Teilfälle (acht einschließlich eines äquivalenten) in den Bahnen 1401 und 1403. Die Prozentzahl misst abgeschlossene Bahnen, nicht Beweissicherheit. Die Vollständigkeitsargumente bleiben zu auditieren.

Das gewöhnliche CAN(3,6,3) ist bereits 33. Deshalb wäre ein exaktes m₃(3) ein Ergebnis im eigenen Modell, kein neuer Tabellenrekord.

Quelle: [`M3_EXAKT_KLEIN.md`](https://github.com/Justus42/covering-arrays-theory/blob/5bef636/docs/phase9/M3_EXAKT_KLEIN.md) §§2,6.5; `data/phase9_m3/q3_m42_drat.csv`.

## 1.7 Offene Einreichungen und veraltete Angaben

- LIN-2D: 7 Datei-Zellen und ein Ersatzpilot bereits gemergt. `(6,18,16)` mit N=20.709.376 und `(5,27,25)` mit N=11.640.625 bleiben als externe Teillaufkandidaten; `(6,27,25)` mit N=291.015.625 liegt über dem Prüfbudget (SCREENED). `(3,18,16)` wird vom OA mit 4096 Zeilen dominiert. Alte Listen mit 332, 791 und 762 Vertretern nicht erneut einreichen. Quellen: `docs/p8rest/LIN2D_VORPRUEFUNG.md`, `LIN2D_PAKET.md`, `P8_ERSATZ_LIN316.md`.
- P8-REST: Vorprüfung von 38 Kandidaten am 30.11.2026 (12 Restzellen, 26 Fusionen); diese alte Zählung muss nach LIN-2D und den Tabellenänderungen aktualisiert werden. Quellen: `P8_REST_VORPRUEFUNG.md`, `LAGE_CA_TOOLS_2026-12-01.md`.
- M3-Paket A ist gemergt (#142); Paket B mit `(6,14,11)` und `(6,16,13)` noch nicht ausgerollt. Quelle: `docs/m3einreichung/M3_VORPRUEFUNG.md`.
- P8-KORR: 30/30 Duplikatzahlen entsprechen der Vorhersage, 16 Arrays kürzer. Die Register führen noch offen, STATUS parkt die Korrekturen. Quelle: `docs/phase8/P8_KORREKTUR.md`.
- Bai-CPHF-T6 ist durch Bai2026d Tab. 3 teilweise überholt, z. B. q=11 und 17. Quelle: `docs/phase9/CPHF_T6_EINREICHUNG.md` §10.5, `docs/BAI2026D_TAB3_ABGLEICH.md`.
- Coset-Lift mit k=q+2 ist nach Maintainer-Vorgabe `builds_on` ohne `new`. Literaturabgrenzung Özbudak–Potapov noch nicht vollständig, Manuskript nicht gelesen; Sitjar-Credit in einzelnen Einreichungen fehlt. Quelle: `RULES.md`, `docs/LITERATURE_CHECK_OZBUDAK_POTAPOV.md`, Einreichungen #101/#142.

## 1.8 Gutachterliche Einordnung

**D:** Rangfolge der wissenschaftlichen Bedeutung: B2/B3 vor LIN-2D/C.2, danach die Primzahl-Theorie, M3-Strukturtheorie, kleine exakte Modellminima und weitere reine Tabelleneinreichungen. Die zentrale Gefahr ist die Verwechslung modellinterner Optimalität mit allgemeinen CAN-Schranken. Die konkreten Arrays sind im Vergleich dazu sehr gut überprüfbar.

Keine Repository-Inhalte verändert; keine vollständige eigene Reproduktion aller Prüfungen oder Literaturprüfung. In den folgenden Teilen werden die laufenden/geparkten Ansätze, die Prüfketten, die Forschungsziele und die Literatur einzeln bewertet.

---

# Teil 2 von 5 – Bewertung der Forschungsansätze

Grundlage sind dieselben Commit-Stände wie in Teil 1, ergänzt um die Lektüre der aktuellen Detailberichte, insbesondere der Astra- und Dots-Nachträge zu LIN-2D.

Die Bewertung von Forschungsgehalt, Veraltungsrisiko und Aufwand ist durchgehend **Belegklasse D** – meine gutachterliche Einschätzung. Die mathematischen Ausgangsbefunde sind gesondert gekennzeichnet. Aufwandsschätzungen beziehen sich auf fokussierte Arbeit mit KI-Agenten, nicht auf garantierte Lösungszeiten.

## 2.1 Die wichtigsten Forschungsrichtungen

| Ansatz | Mathematischer Gehalt | Externe Relevanz | Veraltungsrisiko | Aufwand bis zum nächsten belastbaren Resultat |
|---|---|---|---|---|
| B2/B3 – CAN-Untergrenzen | Sehr hoch | Sehr hoch | Mittel | 2–5 Tage für Literaturabgleich und Aufbereitung |
| LIN-2D / C.2 | Hoch | Mittel–hoch | Gering | 2–5 Tage Beweisaudit |
| Primzahl-Lücke | Hoch | Mittel | Gering | 2–8 Wochen |
| M3-Strukturtheorie | Hoch | Mittel | Mittel | 2–6 Wochen je Teilresultat |
| Exakter Wert m₃(3) | Mittel | Gering | Gering | Tage bis Wochen, ungewiss |
| Nichtlineare OA / BL-OA | Sehr hoch | Sehr hoch | Gering | Monate, womöglich wesentlich länger |
| P8-Rest / M3-Paket B | Gering | Mittel | Hoch | 1–5 Tage je Paket |
| Weitere heuristische Suche | Gering | Gering–mittel | Hoch | Unkalkulierbar |

## 2.2 LIN-2D und C.2: näher am Abschluss als das Satzregister suggeriert

**Hohe Priorität.** Bei der Detaillektüre ergibt sich eine wichtige Ergänzung zu Teil 1. Astra und Dots haben inzwischen wesentlich stärkere Aussagen vorgelegt, als `THEOREMS.md` ausweist.

| Aussage | Belegklasse |
|---|---|
| LIN-2D-Obergrenze für alle Quadratordnungen | B, von mir gegengelesen |
| C.2-Untergrenze mit Fehlerterm −9q/8 | B |
| Exakte Optimalität für s≥32 (Astra) | C, teilweise gegengelesen |
| Exakte Optimalität für s≥16 (Dots) | C, Herleitungen noch nicht vollständig gegengelesen |
| 104≤m₂(9)≤105 | C, Parameterrechnung reproduziert, Herleitung offen |

Sollte die jüngste Beweiskette tragen, gilt für alle Primzahlpotenzen s≥16 und q=s²:

$$\boxed{m_2(q)=q^2+q^{3/2}-\sqrt q}.$$

Das wäre ein **exakter Satz für unendlich viele Körperordnungen**, nicht lediglich die Bestimmung einer asymptotischen Leitkonstante.

Quellen: [`ASTRA_C2_LESEVERMERK.md`](https://github.com/Justus42/covering-arrays-theory/blob/5bef636/docs/extern/ASTRA_C2_LESEVERMERK.md), [`DOTS_LIN2D_GEGENLESE_2026-12-03.md`](https://github.com/Justus42/covering-arrays-theory/blob/5bef636/docs/extern/DOTS_LIN2D_GEGENLESE_2026-12-03.md).

### Warum ich diesen Ansatz für besonders interessant halte

Das zugrunde liegende Problem lässt sich unabhängig von Covering Arrays in der Sprache der endlichen Geometrie formulieren: Zwei miteinander gekoppelte Färbungen einer Punktmultimenge, deren Farbklassen vorgeschriebene Geraden treffen und sämtliche Farbpaare realisieren müssen.

Die Kopplung der beiden Färbungen könnte der eigentliche mathematische Beitrag sein, nicht die Baer-Unterebene selbst.

**Empfehlung:** Die Astra-/Dots-Kette vollständig prüfen und anschließend als eigenständigen geometrischen Satz formulieren. Nicht sofort versuchen, sämtliche kleinen Ausnahmeordnungen zu lösen.

### Exaktsuche bei q=9

| Wert | Status |
|---|---|
| 99 | Gegengelesene Untergrenze |
| 99–103 | Nach Astra/Dots ausgeschlossen, vorbehaltlich vollständiger Prüfung der neuen Zählargumente |
| 104 | Offen |
| 105 | Zeuge |

Die verbleibenden 65 Parametertupel für 104 Vertreter wären ein wesentlich besserer Ausgangspunkt für eine Exaktsuche als das bisherige unstrukturierte CP-SAT-Modell mit 6561 Binärvariablen.

Quelle: `docs/p8rest/LIN2D_Q9_EXAKT.md`, Dots-Gegenlese § „q = 9“.

**Urteil:** Erst die Mathematik abschließen, dann gegebenenfalls rechnen. Eine weitere rohe SAT-Suche wäre derzeit Ressourcenverschwendung.

## 2.3 Primzahl-Lücke

**Hohe Priorität.** Die bekannten Schranken sind asymptotisch:

$$\frac{91}{68}\le \liminf_{p\to\infty}\frac{m_2(p)}{p^2}\le \limsup_{p\to\infty}\frac{m_2(p)}{p^2}\le\frac75.$$

| Führender Koeffizient | Wert | Bedeutung |
|---|---:|---|
| 91/68 | 1,3382 | Untergrenze |
| 7/5 | 1,4000 | Existenzobergrenze |
| 17/12 | 1,4167 | Explizite Konstruktion |

Die asymptotische Lücke beträgt rund 4,41 % relativ zur Existenzobergrenze.

**B:** C.1, die probabilistische Existenzschranke und die explizite Konstruktion wurden gegengelesen.

Quelle: `docs/THEOREMS.md` §1, [`NOTIZ_4_GEGENLESEN_FABLE.md`](https://github.com/Justus42/covering-arrays-theory/blob/5bef636/docs/phase8/NOTIZ_4_GEGENLESEN_FABLE.md), `docs/PHASE8_ARGUMENTE.md` §1.4.

Ich widerspreche der Einstufung „geringer Nutzen“ in `FELD.md` teilweise. Für CAN unmittelbar ist der Nutzen beschränkt. Für ein eigenständiges geometrisches Extremalproblem ist die Frage hingegen durchaus interessant.

Der aussichtsreichste Angriffspunkt ist meines Erachtens nicht eine neue Liste für p=7, sondern die Analyse der Gleichheitsbedingungen der C.1-Untergrenze. Das Gegenlesedokument nennt bereits den Gleichheitspunkt

$$(11/34,\ 3/4,\ 2/17,\ 1/4)$$

der asymptotischen Parameteroptimierung.

**Konkrete Forschungsfrage:** Können tatsächliche Blocking Sets und ihre beiden gekoppelten Färbungen diese Parameter gleichzeitig asymptotisch realisieren?

Falls nein, ließe sich die Untergrenze möglicherweise strukturell verbessern.

**Urteil:** Mathematisch anspruchsvoll und lohnend. Nicht mit weiteren ungerichteten Listen-Suchen verwechseln.

## 2.4 M3: interessante Mathematik, aber zu viele offene Nebenfronten

M3 ist wesentlich weniger abgeschlossen als LIN-2D. Die vielen offenen Lemmata sollten nicht gleichrangig bearbeitet werden.

| Offener Punkt | Was er leisten würde | Priorität |
|---|---|---|
| P1 – Fehler o(q³) | Tatsächliche asymptotische Führungskonstante | Hoch |
| P2 – keine Light-Auffüllung | Genauere Listengröße | Gering |
| P3 – Rundungsfälle | Allgemeingültigkeit der Konstruktion | Mittel |
| P4/P5 – Prüfgrenzen, Abnahme | Saubere Dokumentation | Mittel |
| P6 – Matching-Algorithmus | Schließt Implementierungslücke | Hoch |
| P7 – Randfall gerader Körper | Erweitert Geltungsbereich | Gering |
| P8 – Quellredundanz | Allgemeine Verbesserung durch Splitting | Mittel–hoch |
| P9 – Anschlusslemmata | Abgrenzung einer speziellen Bauart | Gering |
| P10 – gekoppelte LP-Zertifikate | Belastbare Optimierungsaussagen | Mittel |
| P11 – Überlappungslemma | Begründung weiterer Konstanten | Parken |

Quelle: `docs/THEOREMS.md` §3, `docs/FELD.md` §1. Alle P-Punkte sind hinsichtlich der noch fehlenden Aussagen Klasse C.

**Meine Kritik:** Die Anzahl offener Lemmata deutet auf eine zu frühe Verzweigung hin. Die Forschung hat mehrere attraktive Konstanten erzeugt, bevor die grundlegenden Beziehungen zwischen Modell, Konstruktion und tatsächlicher Listengröße vollständig abgesichert waren.

Besonders P11 sollte wegen der dokumentierten Gegenbeispiele im Zylindermodell nicht einfach weiterverfolgt werden. Zuerst wären stärkere Voraussetzungen zu identifizieren.

### M3-Untergrenzen für Primzahlen

Für p=13 ergibt sich folgende Lage:

| Aussage | Vertreterzahl |
|---|---:|
| Gegengelesene Untergrenze | 2964 |
| Vermutete Untergrenze | 3845 |
| Geprüfte Konstruktion | 4026 |

Quelle: `docs/extern/M3_UNTERGRENZE_codex.md` §6, `docs/m3einreichung/M3_VORPRUEFUNG.md`.

Eine wesentliche Verschärfung der Untergrenze wäre wertvoller als eine marginale Verbesserung der 4026er-Liste. Dazu müsste allerdings Typ 3 quantitativ ausgenutzt werden; im bestehenden Ebenenschnitt wird er nicht benötigt.

### Exakter Wert m₃(3)

Die verbliebenen sieben Teilfälle rechtfertigen einen begrenzten weiteren Versuch. Bereits investierte Rechenzeit ist aber kein Argument für unbegrenzte Fortsetzung.

Ich würde zunächst die drei noch nicht mit `Stab324` gerechneten Fälle bearbeiten und parallel die Vollständigkeitsargumente auditieren lassen.

Quelle: `docs/phase9/M3_EXAKT_KLEIN.md` §6.5.4.

**Urteil:** Abschließen, wenn mit überschaubarem Aufwand möglich. Danach nicht automatisch die vollständige Exaktsuche für q=4 beginnen.

## 2.5 P8-Rest und M3-Paket B: Einreichen, nicht weiter erforschen

Ich habe die vorhergesagten Größen erneut mit `ca-tools @ a0909f2` verglichen.

| Zelle (t,k,v) | Kandidat N | Tabellenwert | Verbesserung |
|---|---:|---:|---:|
| (6,14,11), M3 | 3.217.027 | 3.382.071 | 4,88 % |
| (6,16,13), M3 | 8.845.122 | 9.282.325 | 4,71 % |
| (6,18,16), LIN-2D | 20.709.376 | 24.137.567 | 14,20 % |
| (5,27,25), LIN-2D | 11.640.625 | 14.348.903 | 18,87 % |
| (5,27,20) | 10.703.125 | 12.592.839 | 15,01 % |
| (5,27,21) | 10.781.250 | 12.592.841 | 14,39 % |
| (5,27,22) | 11.062.500 | 12.592.843 | 12,15 % |
| (5,27,23) | 11.453.125 | 12.592.845 | 9,05 % |
| (5,18,15) | 1.290.240 | 1.294.334 | 0,32 % |

**A:** Tabellenabgleich von mir durchgeführt.

**C:** Die noch nicht ausgerollten Kandidaten sind damit nicht automatisch als vollständige Arrays verifiziert oder gegen sämtliche Literaturwerte geprüft.

Quellen: `docs/p8rest/P8_REST_VORPRUEFUNG.md`, `LIN2D_VORPRUEFUNG.md`, `docs/m3einreichung/M3_VORPRUEFUNG.md`, `ca-tools/table/ca_frame.csv`.

Die wirtschaftliche Reihenfolge ist klar: Große relative Verbesserungen mit vertretbarem Prüfaufwand zuerst. Die Zelle `(5,18,15)` hat durch die eigene LIN-2D-Einreichung fast ihren gesamten Vorsprung verloren.

Der grundsätzliche Forschungsansatz sollte jedoch **BL-LIFT statt immer größerer Array-Dateien** heißen.

Wenn sich die Gültigkeit eines gigantischen Arrays aus einer kleinen Vertreterliste und einem formal bewiesenen Liftsatz ergibt, wäre ein akzeptierter Konstruktionsnachweis langfristig sinnvoller als die wiederholte Erzeugung und Prüfung von Gigabytes an Zeilen.

Ob ca-tools diesen Weg akzeptiert, ist noch ungeklärt.

## 2.6 B2/B3 und weitere allgemeine Untergrenzen

**Höchste wissenschaftliche Priorität.** Das Projekt `can-464` ruht derzeit. Ich halte die Pause bei der bisherigen LP-/Tripel-Linie für richtig, nicht jedoch eine dauerhafte Aufgabe des gesamten Untergrenzenprogramms.

| Ansatz | Befund | Empfehlung |
|---|---|---|
| B1 – allgemeine Formel | B, nicht formalisiert | Nicht separat priorisieren |
| B2 | A, Lean | Publikationsfähig aufbereiten |
| B3 | A, Lean | Publikationsfähig aufbereiten |
| Schranke 280 | C, vermutet | Ein begrenzter Beweisversuch |
| Paar-LP | A, numerischer Negativbefund | Eingestellt lassen |
| Leichte Tripel-LP-Variante | A/C, numerisch getestet, Zusatzbedingung ungeprüft | Eingestellt lassen |
| Vollständiges SDP | C, nicht implementiert | Parken, nicht als gescheitert bezeichnen |
| Bitrades/Eigenwerte | C, lediglich eingeschätzt | Nur mit neuer konkreter Idee |

Quelle: `ziele/can-464/STATUS.md`, [`r18-03-vermerk-entscheidung.md`](https://github.com/Justus42/open-conjecture-targets/blob/43088a6/ziele/can-464/versuche/r18-03-vermerk-entscheidung.md).

Ein aus meiner Sicht naheliegender Schritt ist außerdem die systematische Fortpflanzung der neuen Schranken über Symbolschnitte:

$$CAN(t+1,k+1,q)\ge q\cdot CAN(t,k,q).$$

Beispielsweise folgt unmittelbar aus B2:

$$CAN(5,7,4)\ge1112.$$

Das ist keine neue mathematische Methode. Aber es sollte geprüft werden, in wie vielen Tabellenzellen sich durch B2 und B3 einschließlich solcher Ableitungen die bekannten Untergrenzen verbessern.

**D:** Der mögliche Ertrag ist größer als die vier unmittelbar verbesserten Ausgangszellen vermuten lassen. Die tatsächliche Zahl habe ich noch nicht vollständig ausgewertet. (Siehe spätere Nachrechnungen in Teil 4 und im Thesenvergleich.)

## 2.7 Übrige laufende und geparkte Ansätze

Die folgende Bewertung erfasst auch die weniger prominenten Einträge aus `docs/ANSAETZE.md` und `docs/FELD.md`.

| Ansatz | Gehalt / Außenwirkung | Veraltungsrisiko | Empfehlung und Aufwand |
|---|---|---|---|
| BL-OA, gemeinsame Linearisierung | Sehr hoch | Gering | Begrenzter Pilot, 1–2 Wochen; keine offene Großbaustelle daraus machen |
| BL-REST, nichtquadratische Primzahlpotenzen | Mittel | Gering | 1–2 Wochen strukturelle Untersuchung |
| BL-B, Richtungs-Umkehrung | Mittel | Gering | 1–2 Tage Gegenlesen |
| BL-11-15 | Mittel, Beweissicherung | Gering | 1–2 Tage |
| BL-DRAT, q=4 | Gering, aber Prüfketten wichtig | Gering | 1 Tag plus Rechenzeit |
| AHX / BL-AHX | Mittel, Literaturabgrenzung | Mittel | Manuskript beschaffen; vorher nicht weiter spekulieren |
| P8-KORR | Gering | Hoch | Korrekturen bündeln, 1–2 Tage |
| M3-TSPEC | Mittel | Hoch | Nur mit neuem Typ-3-Mechanismus |
| BL-HEBB / HEBBAR | Mittel–hoch | Mittel | Auf Primkörper beschränken, 1–2 Wochen |
| BL-SPIEL / OHNE-SPIEL | Gering–mittel | Gering | Erst eine präzise beweisbare Aussage formulieren |
| FREI-EINTRAG | Gering | Hoch | Nicht priorisieren |
| OA-HYPEROVAL | Kein neuer Satz | Gering | Reine Tabellenpflege |
| ORBIT-23 | Gering | Hoch | Geparkt lassen |
| T5-BIN | Gering | Hoch | Geparkt lassen |
| P7-LISTE | Gering | Mittel | Nur als Nebenprodukt struktureller Theorie |
| Q16-HYBRID | Gering | Hoch | Durch LIN-2D weitgehend entwertet |
| KERN-AUSBRUCH | Potenziell hoch | Mittel | Nur mit grundsätzlich neuer Bauart reaktivieren |
| CPHF-SUCHE | Derzeit gering | Sehr hoch | Eingestellt lassen |
| LEAN-REPO | Hoher methodischer Nutzen | Gering | Gezielt Liftsätze und zentrale Untergrenzen formalisieren |

Für die bereits verworfenen Ansätze `Q8-HIGHER-T`, `ODD-Q-KQ3`, `RED-T3`, `BAER-FENSTER`, `LIN-3D`, `M3-BAER`, `M3-H2PLHH` und `CPHF-T6` sehe ich derzeit keinen überzeugenden Wiederaufnahmegrund. Dabei gelten die jeweiligen Negativbefunde ausdrücklich nur im untersuchten Geltungsbereich.

## 2.8 Zusammenfassende Priorisierung

| Empfohlene Verteilung der Forschungsressourcen | Anteil |
|---|---:|
| Allgemeine CAN-Untergrenzen | 30 % |
| LIN-2D, C.2, Beweisaudit | 25 % |
| Primzahl-Lücke | 20 % |
| M3-Theorie und Abschluss | 15 % |
| Einreichungen und Pflege | 10 % |

Gutachterlicher Vorschlag, keine gemessenen Erfolgswahrscheinlichkeiten.

**Mein Hauptwiderspruch zur bisherigen Projektsteuerung:** Ihr solltet nicht mehr die Zahl der verbesserten Tabellenzellen als primären Erfolgsmaßstab verwenden. Diese Phase war produktiv, aber das Projekt ist inzwischen weit genug, um eigenständige mathematische Sätze in den Mittelpunkt zu stellen.

Der größte kurzfristige Gewinn wäre vermutlich die vollständig abgesicherte Optimalität von LIN-2D für große Quadratordnungen. Der größte langfristige Gewinn liegt dagegen bei Aussagen, die für beliebige Covering Arrays gelten.

Die Bewertung bleibt vorläufig hinsichtlich der externen Literatur und der vollständigen Beweisketten C.1/C.2, Astra/Dots und M3. Diese habe ich nicht sämtlich unabhängig bewiesen oder ausgeführt. Es wurden keine Repository-Inhalte verändert.

---

# Teil 3 von 5 – Beweislücken, Risiken und Widersprüche

**Gesamtbefund:** Ich habe bislang keinen nachgewiesenen mathematischen Fehler gefunden, der die zentralen Ergebnisse B2, B3 oder LIN-2D widerlegt. Allerdings gibt es mehrere Schwachstellen in den Prüfketten, die vor einer wissenschaftlichen Veröffentlichung behoben werden sollten.

Alle folgenden Repository-Verweise beziehen sich weiterhin auf `covering-arrays-theory @ 5bef636` beziehungsweise `open-conjecture-targets @ 43088a6`.

## 3.1 Risikoregister

| Risiko | Schwere | Betroffene Ergebnisse |
|---|---|---|
| Ungelesene Vollständigkeitsargumente | Hoch | m₃(3) |
| Gelöschte DRAT-Zertifikate | Hoch | Exakte Modelluntergrenzen |
| Gemeinsame Annahmen vermeintlich unabhängiger Programme | Hoch | M3-Aufzählung |
| Unvollständige Neuheitsprüfung | Hoch | B2/B3, Konstruktionen |
| Ungeprüfte neue Zählargumente | Mittel–hoch | Astra/Dots, LIN-2D-Optimalität |
| Verwechslung von Modellgrenzen und CAN | Mittel | Fast alle Modellresultate |
| Hall-Existenz versus Algorithmusgarantie | Mittel | M3, P6 |
| Inkonsistente Statusdokumentation | Mittel | Projektsteuerung |
| Ungültige gemergte Arrays | Gering | Konkrete Konstruktionen |

Die Risikoeinstufungen sind meine Einschätzung (D), keine festgestellten Fehlerwahrscheinlichkeiten.

## 3.2 M3: DRAT prüft nicht die gesamte mathematische Aussage

Das ist die wichtigste Schwachstelle des laufenden Exaktheitsprojekts.

| Schritt der Prüfkette | Status |
|---|---|
| Mathematisches Ausgangsproblem: Existiert eine gültige Liste mit höchstens 42 Vertretern? | Ausgangsfrage |
| Strukturlemmata und notwendige Bedingungen | Teilweise ungelesene Argumente |
| Aufzählung sämtlicher Multiplizitätsbahnen | Teilweise unabhängig nachgerechnet |
| Fallzerlegung und Symmetriebrechung | Vollständigkeit noch nicht vollständig abgesichert |
| SAT-Kodierung der Einzelfälle | Korrektheit der Übersetzung erforderlich |
| DRAT-Zertifikatsprüfung | 22.136 dokumentierte erfolgreiche Einzelprüfungen |

Ein korrektes DRAT-Zertifikat bestätigt die Unerfüllbarkeit einer konkreten Formel, nicht automatisch die Vollständigkeit sämtlicher vorgelagerter Reduktionen.

### Befund 1: Die beiden Aufzählungen sind nur teilweise unabhängig

Ich habe die Implementierungen betrachtet:

- `scripts/p9exakt/enum_cubes_q3.cpp`
- `scripts/p9exakt/enum_cubes_q3.py`
- `scripts/p9exakt/prove_m40_q3.py`
- `scripts/p9exakt/prove_2d_q3.py`

Beide Aufzählungen verwenden dieselbe vorgelagerte Klassifikation der neun zulässigen 13er-Ebenen, `SAT_13`. Außerdem beruhen beide auf denselben mathematischen Ausschlussbedingungen.

**A:** Die Übereinstimmung der 262 Bahnen für M=41 ist ein echter und wertvoller Befund. (Zur Präzisierung der unterschiedlichen dokumentierten Stände siehe den Nachtrag am Ende dieser Datei.)

**C:** Ein Fehler in der gemeinsamen Ausgangsklassifikation oder einer gemeinsam verwendeten notwendigen Bedingung könnte trotzdem beide Aufzählungen gleichermaßen betreffen.

**D:** Der nächste unabhängige Prüfer sollte nicht einfach eine dritte Implementierung derselben Reduktion schreiben. Er sollte die Reduktion selbst aus der mathematischen Definition rekonstruieren.

### Befund 2: Eine zusätzliche unabhängige Positivprüfung

Ich habe die Datei `data/phase9_m3/R3_q3_fullbg3_m43.txt` eingelesen und mit einem eigenen kleinen Programm ohne Verwendung der Projektverifier sämtliche vier Modellbedingungen direkt ausgewertet.

**43er-Liste unabhängig bestätigt:**

- Anzahl verschiedener Vertreter: 43
- Typ 0: 0 Lücken
- Typ 1: 0 Lücken
- Typ 2: 0 Lücken
- Typ 3: 0 Lücken

**A – von mir selbst nachgerechnet:** Die Obergrenze m₃(3)≤43 trägt tatsächlich im vollständigen `full-bg3`-Modell.

Diese zusätzliche Prüfung ist relevant, weil die Gültigkeit als gewöhnliches Covering Array allein nicht die stärkeren `full-bg3`-Bedingungen garantiert.

### Befund 3: Zertifikate werden gelöscht

In `docs/phase9/M3_EXAKT_KLEIN.md` §4.2 steht ausdrücklich, dass die DRAT-Dateien nach erfolgreicher Prüfung zur Speicherbegrenzung gelöscht wurden.

Ähnliches gilt für das Modellminimum 22 bei q=4, dessen Zertifikate zusammen 732 MB umfassen und nicht im Repository liegen.

Quelle: `docs/phase8/q4_min22/NOTIZ.md` §5 und §9.

Ein SHA-256-Hash eines gelöschten Zertifikats ersetzt das Zertifikat nicht. Ein Außenstehender muss die SAT-Beweise zunächst erneut erzeugen, statt sie lediglich nachzuprüfen.

**Empfehlung:** Für wissenschaftlich wichtige Exaktheitsresultate sollten komprimierte Zertifikate, CNF-Prüfsummen, Generatorversionen und Prüfprotokolle dauerhaft öffentlich archiviert werden, beispielsweise in einer wissenschaftlichen Datenablage.

### Befund 4: Kleine Schwäche in der automatischen Abnahme

In `scripts/p9exakt/m3_sat.py` und `prove_cubes_q3.py` wird `DRAT_VERIFIED` anhand des Vorhandenseins von `s VERIFIED` in der Ausgabe vergeben. Der erfolgreiche Exit-Code des Zertifikatsprüfers wird in diesen Funktionen nicht zusätzlich als zwingende Bedingung verlangt.

Die neuere M42-CSV dokumentiert laut Bericht beide Kriterien. Ich habe keinen konkreten falsch akzeptierten Beweis festgestellt.

**D:** Beide Bedingungen sollten grundsätzlich zwingend sein. Die Korrektur ist trivial und sinnvoll.

## 3.3 B2/B3: die belastbarste Prüfkette des Projekts

Ich habe zusätzlich `.github/workflows/can-464-lean.yml` gelesen.

Der Workflow prüft tatsächlich die Übereinstimmung der Aussagetypen und die Axiomabhängigkeiten der Lösungssätze. Die zugelassenen Axiome sind:

- `propext`
- `Classical.choice`
- `Quot.sound`

Das sind die üblichen Grundlagen klassischer Lean-Mathematik. `sorryAx` wird nicht akzeptiert.

**A:** Die dokumentierte Prüfkette für B2 und B3 ist wesentlich stärker als die bloße Übereinstimmung mehrerer KI-Gegenleser.

### Ein verbleibendes Verpackungsrisiko

In B2 existieren zwei gleichlautende Sätze in verschiedenen Namensräumen:

| Namensraum | Status |
|---|---|
| `Can464.ca_4_6_4_ge_278` | Aussage mit `sorry` |
| `Can464.Solution.ca_4_6_4_ge_278` | Bewiesene Aussage |

Die Typgleichheit wird geprüft. Das ist mathematisch legitim, aber für Dritte unnötig missverständlich. Wer den falschen Satz importiert, kann unwissentlich einen unbewiesenen Satz verwenden.

Quellen: `lean/Can464/Challenge.lean`, `Solution.lean`, `.github/workflows/can-464-lean.yml`.

**D:** Für eine Veröffentlichung würde ich eine separate, vollständig `sorry`-freie Bibliothek mit einem eindeutigen öffentlichen Namensraum bevorzugen. B3 verwendet mit den separat definierten Propositionen bereits eine sauberere Architektur.

Die verbleibende ungetestete Lochschranke in den numerischen B3-Kontrollen ist dagegen **keine offene mathematische Beweislücke**, sofern der entsprechende allgemeine Satz tatsächlich durch die axiomgeprüfte Lean-Kette bewiesen wird.

## 3.4 LIN-2D und C.2: Vorsicht beim Aufwerten des Status

Die neue Dots-Untergrenze ist interessant, darf aber noch nicht als bewiesen behandelt werden.

Das Skript `scripts/p8lin/lin2d_astra_nachpruefung.py` schließt bestimmte ganzzahlige Parameterprofile aus. Daraus folgt nur dann eine geometrische Unmöglichkeit, wenn jede hypothetische bessere Konstruktion tatsächlich ein solches Parameterprofil erfüllen müsste.

Die kritischsten Übergänge sind:

| Beweisschritt | Risiko |
|---|---|
| Szőnyis Kongruenzsatz für minimale Blocking Sets | Voraussetzungen exakt prüfen |
| Reduktion auf Mindestkerne | Minimalität und Punktmultiplizitäten |
| Zusatzlasten voller Symbolklassen | Fehlerhafte Doppelzählung |
| Gemeinsame und verschiedene Höhen | Vollständigkeit der Fallunterscheidung |
| Monotonie der Parametertests | Unzulässiger Ausschluss mehrerer Werte durch einen einzigen Test |

**C:** Die Herleitungen sind noch nicht vollständig gegengelesen.

Quelle: `docs/extern/ASTRA_C2_LESEVERMERK.md`, `DOTS_LIN2D_GEGENLESE_2026-12-03.md`.

Ein reproduziertes Skriptergebnis ist hier noch kein reproduzierter mathematischer Beweis.

**D:** Ich würde eine Prüfung in umgekehrter Richtung verlangen: Ein neuer Prüfer erhält nur die Modellbeschreibung und die zu beweisende Aussage und soll die zentralen notwendigen Bedingungen unabhängig herleiten. Erst anschließend sieht er den Astra-/Dots-Beweis.

## 3.5 M3-Konstruktion: Existenz eines Matchings ist keine Algorithmusgarantie

Das Projekt benennt dieses Problem bereits selbst als P6.

Ein perfektes Matching im Graphen `valid_adj` existiert nach dem Hall-Argument. Daraus folgt aber nicht, dass eine zunächst gewählte, besonders gewinnbringende Teilzuordnung stets zu einem perfekten Matching ergänzt werden kann.

Quelle: `docs/phase9/M3_DETERMINISTIC_CONSTRUCTION_PROOF.md` §3, `[OFFEN 5]`.

**B:** Das dokumentierte Existenzargument.

**C:** Die allgemeine Garantie für den konkreten Builder.

**D – Lösungsvorschlag:** Anstatt die bestehende Auswahlheuristik mühsam nachträglich zu rechtfertigen, sollte geprüft werden, ob ein perfektes Matching mit maximalem Gewicht direkt auf `valid_adj` die erforderlichen Eigenschaften erhält.

Das könnte die Implementierungslücke schließen. Ob damit auch die angestrebten Einsparungen und asymptotischen Fehlerterme garantiert wären, müsste separat bewiesen werden.

Eine weitere Gefahr besteht darin, die Rohkonstante 19/10 oder die LP-Konstanten 46/27 und 49/27 als tatsächliche allgemeine Konstruktionskonstanten auszugeben. Die Detaildokumentation grenzt das bereits richtig ab; Zusammenfassungen müssen diese Abgrenzung beibehalten.

## 3.6 Wie unabhängig sind die KI-Prüfungen wirklich?

Hier würde ich vier Ebenen unterscheiden:

| Prüfart | Aussagekraft |
|---|---|
| Derselbe Agent prüft seine eigene Rechnung | Gering |
| Neuer Chat desselben Modells liest den Beweis | Begrenzt |
| Anderes Modell rekonstruiert den Beweis unabhängig | Gut, aber nicht abschließend |
| Formales Zertifikat mit unabhängigem Prüfer | Sehr hoch innerhalb der geprüften Aussage |

Ein unbeteiligter Claude-Chat ist nicht dasselbe wie ein unabhängiger Mathematiker. Verschiedene Sprachmodelle können dieselben plausibel klingenden Fehlschlüsse übersehen.

Positiv hervorzuheben ist allerdings, dass das Projekt mehrfach echte unabhängige Nachbauten vorgenommen und nicht lediglich Zustimmungsurteile eingeholt hat.

Auch die Prüfskripte für konkrete Arrays sind sinnvoll aufgebaut. In `scripts/p8lin/run_verify_paket.sh` wird bei der Negativkontrolle die erwartete Zeilenzahl korrekt auf N−1 angepasst. Damit scheitert der Prüfer nicht lediglich aufgrund einer falsch angegebenen Dateigröße.

**D:** Bei einem bereits dreifach verifizierten und von ca-tools akzeptierten Array bringt ein viertes KI-Urteil praktisch nichts. Bei einem neuen allgemeinen Satz kann dagegen eine unabhängige Herleitung entscheidend sein.

## 3.7 Neuheitsansprüche und wissenschaftliche Außenwirkung

Hier sehe ich das größte nichttechnische Risiko.

### Coset-Lift

Die allgemeine Vereinigung von Nebenklassen ist nicht neu. Das Projekt hat dies mittlerweile korrekt anerkannt.

Quellen: `RULES.md`, Melderegel Nr. 6; `docs/LITERATURE_CHECK_OZBUDAK_POTAPOV.md`; ca-tools [PR #145](https://github.com/chrispbsmolen/ca-tools/pull/145).

Interessant bleiben gegebenenfalls die spezielle Reduktion auf ein geometrisches Modell, die konkrete Vertreterkonstruktion und deren Optimalität.

### Özbudak–Potapov

Die bisherige Abgrenzung beruht wesentlich auf Einreichungsunterlagen, nicht auf dem vollständigen Manuskript.

**C:** Das Verhältnis der Methoden ist nicht abschließend geklärt.

### B2/B3

Die formale Korrektheit und die wissenschaftliche Neuheit sind zwei vollkommen verschiedene Fragen. Selbst ein vollständig korrekter Lean-Beweis könnte einen älteren, bislang übersehenen Satz neu herleiten.

**D:** Vor einer Veröffentlichung ist die Literaturprüfung dieser Sätze wichtiger als eine Verbesserung von 278 auf 280.

## 3.8 Konkrete Widersprüche zwischen Dokumenten

| Fundstellen | Befund |
|---|---|
| `STATUS.md` / `LIN2D_PAKET.md` | Tabelleneinträge ausstehend; tatsächlich inzwischen eingetragen |
| `ANSAETZE.md` / `STATUS.md` | Pilot noch laufend beziehungsweise längst gemergt |
| `FELD.md` / Astra-Dots-Nachträge | Asymptotische Restlücke versus behauptete exakte Optimalität |
| `LIN3D_codex.md` / `M3_EXAKT_KLEIN.md` | Früherer Vergleich 160 gegen 105 vermischt `full-bg3` und `tspec` |
| `ANSAETZE.md` / `RUN_LOG.md` | P8-Korrektur: 9 beziehungsweise 10 nur mit `ca_verify` geprüfte Arrays; Zählumfang klären |
| `q4_min22/NOTIZ.md`, Kopf / §9 | Kopf nennt keine unabhängige Prüfung, Nachtrag dokumentiert bereits eine Gegenprüfung |
| `RULES.md` §3 | Große Arrays: zwei Prüfer gefordert, aber die Formulierung „Läuft keiner der beiden vollständig“ lässt offen, ob einer ausreicht |

Der größte Teil davon ist redaktionell und kein mathematischer Fehler. Die Vermischung von `tspec` und `full-bg3` ist hingegen inhaltlich relevant.

## Schlussfolgerung

Die kritischsten Ergebnisse lassen sich nach meiner bisherigen Prüfung so einordnen:

| Ergebnis | Vertrauen in die mathematische Korrektheit |
|---|---|
| Konkrete gemergte Arrays | Sehr hoch |
| B2/B3 | Sehr hoch, aufgrund der Lean-Prüfkette |
| LIN-2D-Obergrenze | Hoch, selbst gegengelesen |
| C.1/C.2 | Hoch, aber nicht formalisiert |
| m₃(3)≤43 | Sehr hoch, selbst nachgerechnet |
| m₃(3)≥42 | Gut gestützt, Vollständigkeitsprüfung offen |
| LIN-2D-Optimalität für s≥16 | Vielversprechend, noch ungeprüft |
| Wissenschaftliche Neuheit | Noch nicht hinreichend abgesichert |

**Ich würde derzeit mehr Ressourcen in die Absicherung und Veröffentlichung vorhandener Resultate investieren als in die Produktion weiterer Vermutungen.** Es gibt inzwischen genügend mathematische Substanz. Die Beweisschulden wachsen aber schneller, als sie abgebaut werden.

Ich habe für diesen Teil die relevanten Programme und ausgewählte Beweisabschnitte gelesen sowie den 43er-Zeugen unabhängig geprüft. Ein vollständiges Audit aller SAT-Kodierungen, Symmetrieargumente und Zertifikate habe ich nicht durchgeführt. Keine Repository-Inhalte wurden verändert.

---

# Teil 4 von 5 – Forschungsstrategie für die nächsten drei Monate

Mein Vorschlag ist, das Projekt von einer überwiegend konstruktiven und experimentellen Phase in eine **satzorientierte Forschungsphase** zu überführen.

Nach drei Monaten sollten nicht möglichst viele neue Listen vorliegen, sondern wenige abgeschlossene, wissenschaftlich verwertbare Ergebnisse mit nachvollziehbaren Beweisen.

## 4.1 Die fünf Forschungsziele

| Empfohlener zeitlicher Rahmen | Monat 1 | Monat 2 | Monat 3 |
|---|---|---|---|
| B2/B3 | Hauptarbeit | Abschluss | — |
| LIN-2D | Hauptarbeit | Abschluss | — |
| Primzahl-Lücke | — | Angriff | Fortsetzung |
| M3 | Audit/Restfälle | Konsolidierung | — |
| Liftsatz/Transfer | Beginn | Abschluss | — |

Parallele Arbeitsstränge mit begrenzten Budgets. Keine Vorhersage, dass sämtliche mathematischen Probleme gelöst werden.

## Ziel 1: B2/B3 wissenschaftlich verwertbar machen

**Priorität 1.** Ziel: Eine eigenständig lesbare mathematische Arbeit über allgemeine CAN-Untergrenzen, ergänzt durch die Lean-Formalisierung.

Das sind gegenwärtig eure wichtigsten Ergebnisse, weil sie ohne Beschränkung auf eine bestimmte Konstruktionsklasse gelten.

### Zusätzlicher Befund

Ich habe die bereits formalisierten Einzeluntergrenzen über Symbolschnitte fortgepflanzt und erneut mit `ca-tools/table/lower_bounds.csv @ a0909f2` verglichen.

| CAN-Zelle (t,k,v) | Tabelle | Bewiesene Untergrenze bzw. Folgerung |
|---|---:|---:|
| (4,6,4) | 257 | **278** |
| (5,7,4) | 1.028 | **1.112** |
| (6,8,4) | 4.112 | **4.448** |
| (5,7,5) | 3.126 | **3.295** |
| (6,8,5) | 15.630 | **16.475** |
| (4,7,5) | 626 | **640** |
| (5,8,5) | 3.130 | **3.200** |
| (6,9,5) | 15.650 | **16.000** |
| (6,9,7) | 117.649 | **117.852** |

Damit ergeben sich bereits aus vier Ausgangszellen neun Verbesserungen gegenüber diesem Tabellenstand. Die allgemeinen Formeln und weitere monotone Ableitungen sind hierbei noch nicht vollständig ausgewertet. Das ist ein Tabellenbefund, kein abschließender Neuheitsnachweis. (Die spätere vollständige Auswertung im Thesenvergleich ergibt 15 Zellen und teilweise stärkere Werte.)

**Erster Arbeitsauftrag:** B2 und B3 ohne Lean-Vorkenntnisse lesbar aufschreiben, sämtliche Folgerungen systematisch berechnen und die nächstverwandten Literaturresultate Satz für Satz vergleichen.

**Erfolgskriterium:** Publikationsfähiger Text, eindeutige Neuheitsabgrenzung, reproduzierbarer Lean-Build und ein vollständiger Tabellenabgleich.

**Abbruchkriterium:** Falls die Literatur dieselben oder stärkere allgemeinen Sätze enthält, den Neuheitsanspruch zurücknehmen und gegebenenfalls nur die Formalisierung als Beitrag veröffentlichen.

**Aufwand:** 1–3 Wochen.

Quelle: `open-conjecture-targets/ziele/can-464/lean/`, `STATUS.md`.

## Ziel 2: LIN-2D als eigenständiges geometrisches Resultat abschließen

**Priorität 2.** Das Ziel ist die behauptete exakte Formel

$$m_2(s^2)=s^4+s^3-s$$

für alle Primzahlpotenzen s≥16.

Nicht die letzten paar fehlenden Zeilen bei kleinen Körperordnungen sind entscheidend, sondern der allgemeine Satz.

**Erster Arbeitsauftrag:** Einen bislang unbeteiligten Prüfer die Astra-/Dots-Ungleichungen unabhängig herleiten lassen. Anschließend jede notwendige Bedingung, Fallunterscheidung und endliche Parameterrechnung einzeln abnehmen.

Das Endprodukt sollte möglichst unabhängig von der CA-Sprache formuliert werden, als Extremalsatz über gekoppelte Blocking-Set-Färbungen in affinen Ebenen.

**Erfolgskriterium:** Eine lückenlose Beweiskette mit explizitem Geltungsbereich und geprüften Literaturvoraussetzungen.

**Abbruchkriterium:** Nach zehn fokussierten Arbeitssitzungen ohne Lösung einer identifizierten Beweislücke auf die stärkste bereits abgesicherte Aussage zurückgehen. Nicht versuchen, eine fehlerhafte Beweiskette durch weitere numerische Tests zu retten.

**Aufwand:** 1–3 Wochen.

Die Ausnahmeordnungen s<16 würde ich zunächst als offene Restfälle stehen lassen.

Quellen: `docs/extern/LIN2D_BEWEIS_codex.md`, `ASTRA_C2_LESEVERMERK.md`, `DOTS_LIN2D_GEGENLESE_2026-12-03.md`.

## Ziel 3: Die Primzahl-Lücke strukturell angreifen

**Explorative Forschung.** Hier würde ich das größte Kontingent für tatsächlich neue Mathematik bereitstellen.

| Derzeitige untere Konstante | Existenzobergrenze |
|---:|---:|
| 91/68 = 1,338235 | 7/5 = 1,400000 |

Vorgeschlagene Zwischenziele – noch nicht bewiesen: Untergrenze ≥1,35 (19 % der Lücke geschlossen) bzw. ≥1,375 (rund 60 % der Lücke).

**Erster Arbeitsauftrag:** Die Gleichheitsbedingungen der C.1-Parameteroptimierung analysieren. Welche geometrischen Konfigurationen müssten gleichzeitig existieren, damit die Konstante 91/68 asymptotisch erreicht werden kann?

Zwei mögliche Wege wären eine Stabilitätsanalyse kleiner Blocking Sets und eine verschärfte Kopplung der beiden Symbolpartitionen.

**Erfolgskriterium:** Mindestens ein neuer allgemeiner Struktursatz oder eine strikt verbesserte asymptotische Schranke.

**Abbruchkriterium:** Nach vier Wochen muss mindestens eine neue beweisbare notwendige Bedingung vorliegen. Andernfalls den Ansatz wechseln. Nach acht Wochen ohne substanziellen Fortschritt pausieren.

**Aufwand:** 4–8 Wochen, bei erheblicher mathematischer Unsicherheit.

Quelle: `docs/PHASE8_ARGUMENTE.md`, `docs/phase8/NOTIZ_4_UNTERGRENZEN_C1_C2.md`.

## Ziel 4: M3 konsolidieren statt ausweiten

Hier schlage ich eine klare Reihenfolge vor.

Zunächst den exakten kleinen Fall abschließen:

$$42\le m_3(3)\le43.$$

Danach die allgemeine Konstruktion absichern, insbesondere die Punkte P1 und P6.

**Erster Arbeitsauftrag:** Die restlichen sieben nichtäquivalenten SAT-Teilfälle bearbeiten, die Würfelaufzählung unabhängig vollständig nachrechnen und die Reduktionskette auditieren.

**Erfolgskriterium:** Exakter Wert für m₃(3) mit archivierten Zertifikaten und vollständigem Nachweis der Fallabdeckung. Alternativ eine vollständig abgesicherte allgemeine M3-Konstruktionsaussage.

**Abbruchkriterium:** Für den kleinen Fall zunächst maximal weitere 24 CPU-Stunden und zwei Tage Beweisaudit. Bei verbleibenden offenen Fällen die bestätigten Schranken stehen lassen.

Für die allgemeine Konstruktion würde ich anschließend untersuchen, ob ein perfektes Matching mit maximalem Gewicht P6 direkt erledigt. P1 bleibt eine davon getrennte Aufgabe.

**Aufwand:** 1–4 Wochen.

Ich würde ausdrücklich **nicht automatisch mit einer umfassenden Exaktsuche für q=4** beginnen. Der wissenschaftliche Mehrwert rechtfertigt den voraussichtlichen Aufwand derzeit nicht.

Quelle: `docs/phase9/M3_EXAKT_KLEIN.md`, `M3_DETERMINISTIC_CONSTRUCTION_PROOF.md`.

## Ziel 5: Kompakte Konstruktionszertifikate etablieren

Dieses Ziel ist methodisch und könnte langfristig erheblich mehr Arbeit einsparen als jede einzelne Solveroptimierung.

Beispiel: LIN-2D, q=25, t=6:

| Ausgangsliste | Ausgerolltes Array | Faktor |
|---:|---:|---:|
| 745 Vertreter | 291.015.625 Zeilen | 390.625 |

Die mathematische Gültigkeit hängt nicht davon ab, ob sämtliche Zeilen jemals gleichzeitig auf einem Datenträger standen.

**Erster Arbeitsauftrag:** Den zweidimensionalen Liftsatz in Lean formalisieren und ein minimales Zertifikatsformat entwickeln, das Liste, Modellparameter, Prüfer und formalen Satz eindeutig verbindet.

**Erfolgskriterium:** Ein unabhängig nachvollziehbarer Nachweis eines großen Covering Arrays ohne vollständiges Ausrollen, idealerweise mit Akzeptanz durch ca-tools.

**Abbruchkriterium:** Falls ca-tools kompakte Konstruktionszertifikate grundsätzlich nicht akzeptiert, die Formalisierung als internes wissenschaftliches Ergebnis behalten. Keine wochenlange Diskussion über Einreichungsformate führen.

**Aufwand:** 1–3 Wochen.

Quellen: `docs/PHASE7_T2_REDUCTION.md`, `docs/FELD.md` (BL-LIFT), `docs/p8rest/LIN2D_VORPRUEFUNG.md`.

## 4.2 Was ich vorerst einstellen würde

| Ansatz | Entscheidung | Begründung |
|---|---|---|
| ORBIT-23 | Parken | Geringer theoretischer Ertrag |
| T5-BIN | Parken | Keine aussichtsreiche neue Suchidee |
| Q16-HYBRID | Beenden | LIN-2D hat den Ansatz weitgehend entwertet |
| P7-LISTE | Parken | Primzahltheorie ist wichtiger |
| CPHF-SUCHE | Parken | Starke externe Konkurrenz |
| M3-TSPEC | Parken | Bisher kein ausreichend großer Vorteil |
| M3-P11 | Parken | Gegenbeispiele zum Überlappungsansatz |
| FREI-EINTRAG | Parken | Geringer erwarteter Gewinn |
| OHNE-SPIEL | Parken | Noch keine hinreichend präzise Forschungsfrage |
| Weitere Paar-/Tripel-LPs | Beenden | Bisherige Varianten liefern keine stärkeren Schranken |
| Vollständiges SDP | Reservethema | Erst mit konkretem neuem Ansatz beginnen |
| BL-OA, nichtlineare OA | Reservethema | Sehr wertvoll, aber hohes Risiko einer jahrelangen Baustelle |

Die verbleibenden P8- und M3-Einreichungen würde ich als administrative Nebenaufgabe behandeln, nicht mehr als zentralen Forschungsstrang.

## 4.3 Arbeitsteilung zwischen den KI-Agenten

Ich würde die Agenten nach Rollen organisieren, nicht danach, welches Modell gerade besonders leistungsfähig erscheint.

| Rolle | Aufgabe |
|---|---|
| Theoretiker | Neue Lemmata und Beweise entwickeln |
| Kritiker | Aktiv Gegenbeispiele und unzulässige Schlüsse suchen |
| Formalisierer | Lean und mathematisch präzise Definitionen |
| Rechner | SAT, DRAT, Enumeration, unabhängige Verifier |
| Literaturprüfer | Neuheit und externe Konkurrenz |
| Koordinator | Status, Beweisabhängigkeiten und Abnahme |

Ein Agent, der einen Beweis entwickelt hat, sollte nicht zugleich dessen abschließende Abnahme verantworten.

Pro Forschungsziel würde ich höchstens zwei gleichzeitig laufende mathematische Angriffe zulassen. Mehr Parallelität ist nicht automatisch produktiver, wenn dadurch immer mehr ungeprüfte Argumente entstehen.

## 4.4 Woran ich den Erfolg nach drei Monaten messen würde

- [ ] B2/B3 als publikationsfähiges Manuskript
- [ ] Vollständiger LIN-2D-Optimalitätsbeweis oder klar abgegrenztes Restproblem
- [ ] Mindestens ein neuer Struktursatz zur Primzahl-Lücke
- [ ] Abgeschlossene und reproduzierbare M3-Beweiskette
- [ ] Formal bewiesener Liftsatz mit kompaktem Zertifikat

Drei tatsächlich abgeschlossene Ziele wären aus meiner Sicht bereits ein sehr gutes Quartal. Fünf wären ambitioniert.

**Wenn ich nur ein einziges Ziel auswählen dürfte, wäre es die wissenschaftliche Aufbereitung von B2/B3.** Wenn ich nur ein einziges noch offenes mathematisches Problem auswählen dürfte, wäre es die vollständige Absicherung der allgemeinen LIN-2D-Optimalität.

Die Zeitbudgets und Prioritäten sind gutachterliche Vorschläge (D), keine belastbaren Lösungsprognosen. Der zusätzliche Tabellenabgleich wurde rechnerisch durchgeführt (A); die vollständige Literaturprüfung steht noch aus.

Eine Präzisierung zu Teil 3: Bei den 262 M3-Bahnen für M=41 wurde die Gültigkeit der aufgezählten Profile unabhängig geprüft, nicht die Vollständigkeit der gesamten Aufzählung. Genau deshalb bleibt dieses Audit Bestandteil von Ziel 4. (Zum jüngeren Nachtrag §6.5.4 siehe den editorischen Hinweis am Ende dieser Datei.)

Keine Repository-Inhalte wurden verändert.

---

# Teil 5 von 5 – Übersehene Literatur und neue mathematische Lösungswege

Die abschließende Literaturrecherche hat einige Ansatzpunkte ergeben, die ich für besonders relevant halte. Dabei unterscheide ich zwischen bereits bekannter Literatur, deren Methoden noch nicht ausgeschöpft wurden, und zusätzlichen Arbeiten, die ich in den untersuchten Projektunterlagen nicht ausdrücklich referenziert gefunden habe.

**Die drei interessantesten methodischen Erweiterungen sind:**

1. Mehrdimensionale Rédei-Polynome und Resultantenmethoden für M3.
2. Neuere semidefinite Schranken aus der Theorie der Covering Codes für allgemeine CAN-Untergrenzen.
3. Zertifizierte Enumeration und Symmetriebrechung für die computergestützten Exaktheitsbeweise.

Keine dieser Methoden liefert automatisch eine Verbesserung eurer Sätze. Sie bieten aber wesentlich konkretere Ansatzpunkte als weitere ungerichtete Solverläufe.

## 5.1 Zusätzliche Literatur mit konkretem Forschungspotenzial

### A. Mehrdimensionale Resultantenmethode

**Harrach, Storme, Sziklai und Takáts (2024):** *The resultant method in higher dimensions*. Finite Fields and Their Applications 99, 102493.

[Originalarbeit – DOI](https://doi.org/10.1016/j.ffa.2024.102493)

Die Autoren verallgemeinern die Resultantenmethode auf mehrdimensionale endliche Geometrien und behandeln insbesondere Rédei-Polynome sowie partielle Blocking Sets.

**Relevanz für euer Projekt: sehr hoch.**

M3 arbeitet derzeit stark mit Schichten, Inzidenzzählungen und kombinatorischen Platzierungsargumenten. Die algebraische Methode könnte eine völlig andere Beschreibung derselben Strukturen ermöglichen.

Für einen Punktträger A⊆F_q³ könnte man beispielsweise das Polynom

$$P_A(Z,U,V)=\prod_{(x,y,z)\in A}(Z-x-Uy-Vz)$$

untersuchen.

Die Bedingung, dass A sämtliche Ebenen mit einer bestimmten Normalen trifft, lässt sich ausdrücken durch

$$Z^q-Z\mid P_A(Z,u,v).$$

Das ist eine elementare algebraische Übersetzung. Ob die Resultantenmethode daraus stärkere gekoppelte Schranken für M3 liefert, ist offen.

**Mein Vorschlag (D):** Ein Agent sollte ausschließlich diese Arbeit lesen und versuchen, die bestehenden M3-Schichtlemmata algebraisch zu rekonstruieren. Keine Listensuche, keine Parameteroptimierung.

### B. Stabilität und Richtungsverteilungen in affinen Ebenen

Zwei ergänzende Arbeiten:

- Szőnyi und Weiner (2014): [*On the stability of small blocking sets*](https://doi.org/10.1007/s10801-013-0487-0).
- Kiss und Somlai (2024): [*Special directions on the finite affine plane*](https://doi.org/10.1007/s10623-024-01404-y).

Die erste Arbeit untersucht geometrische Stabilität mithilfe der Anzahl nicht getroffener Geraden. Die zweite behandelt Einschränkungen an Richtungen und Schnittzahlverteilungen über Primkörpern.

**Relevanz:** Primzahl-Lücke und LIN-2D-Restfälle.

Bisher verwendet C.1 überwiegend numerische Schranken für die Größe und Überschneidung von Blocking Sets. Eine zusätzliche strukturelle Klassifikation könnte zeigen, dass bestimmte Kombinationen der extremalen Parameter überhaupt nicht geometrisch realisierbar sind.

Ich halte insbesondere die Kombination aus Stabilitätstheorie und gekoppelten Färbungen für untersuchenswert. Die Voraussetzungen der beiden Arbeiten passen allerdings nicht automatisch auf die Projektmodelle.

### C. Semidefinite Schranken für Covering Codes

**Gijswijt und Polak (2026):** *Semidefinite Lower Bounds for Covering Codes*. IEEE Transactions on Information Theory 72(9), 6599–6614.

[ArXiv-Volltext](https://arxiv.org/abs/2504.01932) · [Zeitschriftenfassung](https://doi.org/10.1109/TIT.2026.3706793)

Die Arbeit erschien zunächst am 2. April 2025 als Preprint und 2026 in der Fachzeitschrift. Sie kombiniert semidefinite Schranken, Symmetriereduktion und Methoden aus der Lasserre-Hierarchie. Damit verbessern die Autoren zahlreiche bekannte Schranken für Covering Codes.

**Das ist mein wichtigster neuer Literaturhinweis für `can-464`.**

SDP wird in `docs/FELD.md` bereits als mögliche Methode genannt. Diese konkrete Arbeit habe ich dort jedoch nicht gefunden.

Ein Covering Array der Stärke t ist insbesondere ein Covering Code mit Überdeckungsradius höchstens k−t. Die Umkehrung gilt nicht. Deshalb wären die bekannten Covering-Code-Schranken allein wahrscheinlich zu schwach.

Interessanter ist die Übertragung der **Methodik** auf die stärkeren Projektionsbedingungen der Covering Arrays.

Für `CAN(4,6,4)` könnte man mit binären Variablen x_w für die 4096 möglichen Wörter beginnen und die Bedingungen

$$\sum_{w:\,w|_S=a}x_w\ge1$$

mit Momentbedingungen verbinden.

**D:** Erst prüfen, ob eine symmetriereduzierte SDP-Relaxation B2 reproduziert oder verschärft. Nicht sofort eine große Implementierung beginnen.

### D. Zertifizierte Enumeration und Symmetriebrechung

Zwei besonders aktuelle Arbeiten aus dem Jahr 2026:

**[*Proof Logging for Projected Enumeration (and Counting?) Problems in VeriPB*](https://drops.dagstuhl.de/storage/00lipics/lipics-vol379-cp2026/html/LIPIcs.CP.2026.43/LIPIcs.CP.2026.43.html)**

Die Arbeit beschreibt eine formal abgesicherte Werkzeugkette für die Zertifizierung von Enumerationsproblemen.

**[*Faster Certified Symmetry Breaking Using Orders With Auxiliary Variables*](https://doi.org/10.1609/AAAI.V40I17.38426)**

Die Autoren zeigen effizientere Methoden, um Symmetriebrechungen selbst durch überprüfbare Beweisprotokolle abzusichern.

Das Werkzeug dazu ist [VeriPB](https://veripb.org/), zusammen mit CakePB und gegebenenfalls SATSUMA.

**Relevanz:** Sehr hoch für `M3-EXAKT-KLEIN`, `Q4-MIN22` und zukünftige Exaktheitsbeweise.

Diese Arbeiten adressieren genau die in Teil 3 identifizierte Schwachstelle: Nicht nur die Unlösbarkeit der erzeugten SAT-Instanzen, sondern bereits die Zulässigkeit von Reduktions- und Enumerationsschritten soll überprüfbar werden.

Allerdings folgt daraus nicht, dass die bestehende M3-Fallzerlegung ohne zusätzlichen Formalisierungsaufwand zertifiziert werden kann.

## 5.2 Bereits bekannte Literatur, die vertieft werden sollte

| Arbeit | Bedeutung für das Projekt |
|---|---|
| Colbourn–Kéri–Rivas Soriano–Schlage-Puchta (2010), [CKRS](https://doi.org/10.1016/j.dam.2010.03.008) | Allgemeine Untergrenzen, geometrische Schnitte, Satz 8.1 |
| Szőnyi (1997), [Blocking Sets in Desarguesian Affine and Projective Planes](https://doi.org/10.1006/ffta.1996.0176) | Fundament der neuen LIN-2D-Argumente |
| Kokkala et al., [On the Structure of Small Strength-2 Covering Arrays](https://arxiv.org/abs/1901.03594) | Strukturelle Schranken und kleine Exaktheitsprobleme |
| Kampel et al. (2023), [Balanced covering arrays](https://doi.org/10.1002/jcd.21876) | SAT/PB-Klassifikation und Spaltenerweiterungen |
| Bespalov (2020), [Extended perfect codes](https://arxiv.org/abs/2008.13260) | Spektrale Nicht­existenzargumente |
| Bespalov–Krotov (2025), [Extended 1-perfect bitrades](https://arxiv.org/abs/2012.02183) | Eigenfunktionen, Bitrades und alternative Charakterisierungen |

### Ein konkreter Befund zu CKRS

Ich habe die Seiten 23–24 des Preprints einschließlich des Beweises von Satz 8.1 gelesen.

Der Beweis verwendet einen kleinen Symbolschnitt, der als projektive Ebene interpretiert werden kann, und erzwingt anschließend Mehrfachüberdeckungen über geometrische Nicht­existenzargumente für Hyperovale.

Das ist konzeptionell näher an euren allgemeinen Untergrenzen als die bloße Verwendung des CKRS-Liftsatzes.

**D:** Für höhere Stärken könnte es interessant sein, nicht nur einzelne kleine Symbol­schnitte zu klassifizieren, sondern deren gegenseitige geometrische Verträglichkeit zu untersuchen.

Die Neuheitsfrage von B2/B3 ist damit weiterhin nicht endgültig entschieden. Ich habe bei der Recherche keinen identischen allgemeinen Satz gefunden, aber nicht die gesamte relevante Literatur vollständig geprüft.

## 5.3 Welche neuen Methoden würde ich tatsächlich ausprobieren?

| Methode | Ziel | Erwarteter Nutzen | Unsicherheit |
|---|---|---|---|
| Mehrdimensionale Rédei-Polynome | M3-Untergrenzen | Hoch | Hoch |
| Stabilität kleiner Blocking Sets | Primzahl-Lücke | Hoch | Hoch |
| SDP mit Hamming-Symmetrie | Allgemeine CAN-Untergrenzen | Sehr hoch | Sehr hoch |
| VeriPB / CakePB | Exakte Modellminima | Hoch | Mittel |
| Gewichtetes perfektes Matching | M3-P6 | Mittel–hoch | Gering–mittel |
| Spektrale Analyse von Projektionsüberschüssen | B2/B3-Erweiterung | Hoch | Hoch |
| Klassifikation kompatibler OA-Schnitte | BL-OA | Sehr hoch | Sehr hoch |

Ich würde daraus nicht sieben neue Forschungsstränge machen. Die Tabelle soll vielmehr alternative Werkzeuge für die fünf Ziele aus Teil 4 liefern.

---

# Abschließendes Gutachterurteil

Nach Durchsicht der beiden Repositories und der externen Vergleichsquellen sehe ich ein Projekt mit drei qualitativ unterschiedlichen Arten von Ergebnissen.

**Allgemeine mathematische Sätze:** B2 und B3 sind die wissenschaftlich wichtigsten Resultate. Ihre formale Absicherung ist überzeugend. Der entscheidende offene Punkt ist die Neuheit.

**Eigenständige Theorie eingeschränkter Modelle:** LIN-2D, C.1/C.2 und Teile der M3-Theorie besitzen mathematische Substanz. Besonders die geometrische Interpretation gekoppelter Blocking Sets verdient weitere Untersuchung.

**Rechnerische Konstruktionsresultate:** Zahlreiche tatsächliche Verbesserungen bekannter oberer Schranken. Diese sind ein nachweisbarer Beitrag, aber wissenschaftlich nicht gleichbedeutend mit neuen allgemeinen Theoremen.

## Was mich positiv überrascht hat

Die Projektorganisation ist für ein KI-gestütztes Hobby-Forschungsprojekt ungewöhnlich weit entwickelt. Besonders die getrennten Verifier, dokumentierten Negativkontrollen, expliziten Prüfpunkte, formalen Lean-Beweise und die Bereitschaft, fehlerhafte Behauptungen zurückzunehmen, sind wissenschaftlich sinnvolle Praktiken.

Das bedeutet nicht, dass alle Resultate stimmen. Es bedeutet, dass es bereits brauchbare Mechanismen gibt, Fehler aufzudecken.

## Was mich am meisten skeptisch macht

Die Geschwindigkeit, mit der neue KI-Agenten mathematische Behauptungen erzeugen, übersteigt inzwischen die Geschwindigkeit ihrer zuverlässigen Prüfung.

Daraus entsteht eine **Beweisschuld**, die gefährlicher ist als technische Schulden in einem gewöhnlichen Softwareprojekt. Ein einziger falscher Hilfssatz kann mehrere spätere, scheinbar unabhängige Resultate entwerten.

Außerdem besteht die Gefahr, immer tiefer in ein selbst definiertes Modell einzudringen, dessen Bedeutung für das ursprüngliche Covering-Array-Problem nicht im selben Maß wächst.

## Meine abschließende Empfehlung

| Forschungsrichtung | Entscheidung |
|---|---|
| B2/B3 | Wissenschaftlich aufbereiten und Neuheit klären |
| LIN-2D/C.2 | Beweis abschließen, geometrisch eigenständig formulieren |
| Primzahl-Lücke | Langfristig weiterverfolgen |
| M3 | Konsolidieren, Beweisschulden abbauen |
| Neue allgemeine CAN-Untergrenzen | Selektiv mit neuen Methoden angreifen |
| Weitere Tabellenrekorde | Als Nebenprodukt behandeln |

**Ich halte es für plausibel, dass aus diesem Projekt mindestens eine ernstzunehmende mathematische Fachpublikation entstehen kann.** Ob die vorhandenen Resultate dafür tatsächlich neu und hinreichend relevant sind, muss insbesondere bei B2/B3 noch durch eine vollständige Literaturprüfung und möglichst durch einen menschlichen Fachgutachter geklärt werden.

Das ist ausdrücklich keine Bestätigung eines Durchbruchs.

Aber ich würde das Projekt auch keinesfalls als bloße KI-Spielerei abtun. Dafür sind die formalisierten Resultate, konkreten Konstruktionen und überprüfbaren mathematischen Fragestellungen zu substanziell.

**Grenzen des gesamten Gutachtens:** Ich habe nicht alle Repository-Dateien, sämtliche Beweise, sämtliche DRAT-Zertifikate oder alle angeführten Facharbeiten vollständig geprüft. Bei den neuen Literaturhinweisen beruht die Einschätzung teilweise auf Abstracts und ausgewählten Volltextabschnitten. Die vorgeschlagenen Methodenübertragungen sind eigene Forschungsideen (D), keine bewiesenen Verbesserungen. Alle Repository-Zugriffe erfolgten lesend.

Damit sind die fünf Teile des Gutachtens abgeschlossen.

---

# Nachtrag – Prüfung der sieben Thesen eines anderen Modells

## Prüfauftrag

Die folgenden Thesen wurden vom Nutzer zur Prüfung gegen die Repositories und das Gutachten vorgelegt:

1. m₃(3) hat wenig Außenwert (Wert im eigenen Modell, Lift CA(43;3,6,3) weit über Tabelle 33); mit dem laufenden Rest abschließen, kein weiteres Budget.
2. C.2 ist ein sauberes Extremalresultat, aber nur innerhalb des Modells M(R); Hauptwert ist eine kurze Notiz (Bauart, Optimalität im Modell, Zellen).
3. Die Untergrenzen B2/B3 (Lean) sind der stärkste ungenutzte Bestand: 15 Zellen in ca-tools lower_bounds.csv würden steigen (v = 4..7, t = 4..6); weiteres Feilen (280, SDP) bringt wenig.
4. Externe LIN-2D-Zellen (6,18,16) und (5,27,25) haben das beste Aufwand/Nutzen-Verhältnis bei den Obergrenzen (14 % bzw. 19 % unter Tabelle).
5. Duplikat-Korrektur P8-KORR lohnt nicht (< 0,01 %, Arrays inzwischen in der Zenodo-Ablage von ca-tools).
6. Neue Bauart „F_s-lineare Mengen für q = s³“ fällt schon in der Vorab-Rechnung durch; „lineare Listen für M3 im tspec-Modus“ ist offen.
7. Primzahl-Lücke: nicht als Hauptlinie; höchstens p = 7 exakt entscheiden.

## Antwort

Die Einschätzung des anderen Modells ist insgesamt gut begründet, aber stärker auf kurzfristigen Ertrag und weniger auf eigenständige mathematische Forschung ausgerichtet als mein Gutachten. Bei einigen Thesen sind zudem wichtige Präzisierungen erforderlich.

Ich habe die aktuellen Commit-Stände erneut abgefragt. Alle drei Repositories sind gegenüber meinem Gutachten unverändert:

- `covering-arrays-theory @ 5bef636`
- `open-conjecture-targets @ 43088a6`
- `ca-tools @ a0909f2`

## Gesamturteil

| These | Urteil | Einschränkung |
|---|---|---|
| 1. M3(3) abschließen | Zustimmen | Beweisaudit bleibt notwendig |
| 2. C.2 als kurze Notiz | Zustimmen | Potenzial möglicherweise unterschätzt |
| 3. B2/B3, 15 Zellen | Zustimmen | Alle 15 nachgerechnet |
| 4. Externe LIN-2D-Zellen | Zustimmen | Aufwand/Nutzen plausibel, nicht exakt messbar |
| 5. P8-KORR | Teilweise widersprechen | Prozentangabe falsch, Empfehlung sinnvoll |
| 6. Neue lineare Bauarten | Teilweise unentscheidbar | Kubische Bauart nur eingeschränkt ausgeschlossen |
| 7. Primzahl-Lücke | Widersprechen | Strategische Meinungsverschiedenheit |

## 1. M3(3) hat wenig Außenwert

**Zustimmen.**

**Belege:**

- Allgemeines CAN(3,6,3)=33.
- Im eigenen Modell gilt derzeit 42≤m₃(3)≤43, wobei die Untergrenze noch von nicht vollständig gegengelesenen Reduktionen abhängt.
- 1.402 von 1.404 Bahnen abgeschlossen.
- Sieben nichtäquivalente Teilfälle offen.
- 22.136 dokumentierte DRAT-Prüfungen mit insgesamt knapp 30 GB Zertifikatsvolumen.

Quelle: [`M3_EXAKT_KLEIN.md`, §6.5.4](https://github.com/Justus42/covering-arrays-theory/blob/5bef636/docs/phase9/M3_EXAKT_KLEIN.md).

Der wissenschaftliche Mehrwert einer Entscheidung zwischen 42 und 43 ist tatsächlich gering. Das Ergebnis könnte aber als Demonstration einer vollständigen Klassifikationsmethode interessant sein.

**Abweichung von meinem Gutachten:** Ich hatte weitere 24 CPU-Stunden als Obergrenze vorgeschlagen. Die restriktivere Budgetentscheidung des anderen Modells ist vertretbar.

Ein abschließendes Audit der Reduktionen würde ich trotzdem durchführen. Sonst bleibt selbst die Untergrenze 42 nicht vollständig abgesichert.

## 2. C.2 als sauberes Extremalresultat im Modell

**Zustimmen.**

Hier muss man drei Aussagen unterscheiden:

| Aussage | Belegstatus |
|---|---|
| C.2: m₂(q)≥q²+q^(3/2)−9q/8 | Gegengelesenes Argument |
| LIN-2D: m₂(q)≤q²+q^(3/2)−√q | Gegengelesener Beweis |
| Exakte Gleichheit für q=s², s≥16 | Astra-/Dots-Argument, noch nicht vollständig gegengelesen |

Quellen: [`THEOREMS.md`](https://github.com/Justus42/covering-arrays-theory/blob/5bef636/docs/THEOREMS.md), [`DOTS_LIN2D_GEGENLESE_2026-12-03.md`](https://github.com/Justus42/covering-arrays-theory/blob/5bef636/docs/extern/DOTS_LIN2D_GEGENLESE_2026-12-03.md).

Die vorgeschlagene kurze mathematische Notiz halte ich für das richtige Publikationsformat.

Allerdings unterschätzt das andere Modell möglicherweise den eigenständigen geometrischen Wert. Eine exakte Extremalformel für zwei gekoppelte Blocking-Set-Färbungen über unendlich vielen Körperordnungen könnte auch außerhalb der Covering-Array-Forschung interessant sein.

**Einschränkung:** Die Untergrenze gilt nur im Modell. Die Konstruktion liefert dagegen über den Liftsatz eine echte allgemeine CAN-Obergrenze.

## 3. B2/B3 sind der stärkste ungenutzte Bestand – 15 Zellen

**Vollständig nachgerechnet.**

Das andere Modell hat recht. Ich habe diesmal nicht nur die expliziten Einzelresultate fortgepflanzt, sondern die **allgemeinen formalisierten B2/B3-Formeln vollständig für den Tabellenbereich ausgewertet**, einschließlich Spaltenmonotonie und Symbolschnitten.

Verbesserte Tabellenzellen: **15**. Größte relative Verbesserung: **10,02 %**.

| Zelle (t,k,v) | Bisher | Neue Untergrenze |
|---|---:|---:|
| (4,6,4) | 257 | **278** |
| (4,7,4) | 257 | **278** |
| (4,7,5) | 626 | **640** |
| (5,7,4) | 1.028 | **1.128** |
| (5,8,4) | 1.028 | **1.128** |
| (5,7,5) | 3.126 | **3.295** |
| (5,8,5) | 3.130 | **3.295** |
| (6,8,4) | 4.112 | **4.524** |
| (6,9,4) | 4.112 | **4.524** |
| (6,8,5) | 15.630 | **16.800** |
| (6,9,5) | 15.650 | **16.800** |
| (6,8,6) | 47.952 | **48.501** |
| (6,9,7) | 117.649 | **117.852** |
| (6,10,7) | 117.649 | **117.852** |
| (6,11,7) | 117.649 | **117.852** |

Eigene rechnerische Auswertung der allgemeinen Lean-Sätze gegen `lower_bounds.csv @ a0909f2`.

Quellen: [`Challenge.lean`](https://github.com/Justus42/open-conjecture-targets/blob/43088a6/ziele/can-464/lean/Can464/Challenge.lean), [`B3Challenge.lean`](https://github.com/Justus42/open-conjecture-targets/blob/43088a6/ziele/can-464/lean/Can464/B3Challenge.lean), [`lower_bounds.csv`](https://github.com/chrispbsmolen/ca-tools/blob/a0909f2/table/lower_bounds.csv).

Damit ist die frühere Auswertung meines Gutachtens mit neun Zellen erweitert. Die neun damaligen Verbesserungen waren nur die unmittelbar ausgewerteten Einzelresultate und deren Symbolschnitte.

### Lohnt sich weiteres Feilen?

Der Sprung von 278 auf 280 würde die Untergrenze lediglich um 0,72 % verbessern.

Der bisherige LP-Ansatz erreicht allein 275. Auch die Tripel-Erweiterung brachte keinen Fortschritt. Das vollständige SDP wurde allerdings noch nicht implementiert.

Quelle: [`can-464/STATUS.md`](https://github.com/Justus42/open-conjecture-targets/blob/43088a6/ziele/can-464/STATUS.md).

**Mein Urteil:** Jetzt veröffentlichungsfähig machen. Weitere Forschung ist erst bei einer substanziell neuen Idee sinnvoll. Ob ein SDP tatsächlich wenig bringt, bleibt mathematisch unentscheidbar.

## 4. Die beiden externen LIN-2D-Zellen

**Zustimmen.** Die Zahlen stimmen exakt.

| Zelle | Aktuelle Tabelle | LIN-2D | Verbesserung | Ausgerollte Dateigröße |
|---|---:|---:|---:|---:|
| CAN(6,18,16) | 24.137.567 | 20.709.376 | 14,20 % | 844,50 MiB |
| CAN(5,27,25) | 14.348.903 | 11.640.625 | 18,87 % | 779,41 MiB |

Quelle: [`LIN2D_VORPRUEFUNG.md`](https://github.com/Justus42/covering-arrays-theory/blob/5bef636/docs/p8rest/LIN2D_VORPRUEFUNG.md), eigener erneuter Tabellenabgleich.

Beide liegen innerhalb des vorgesehenen externen Teillauf-Prüfwegs. Die noch größere Zelle `(6,27,25)` liegt dagegen mit rund 19 GiB über dem vorgesehenen Prüfbudget.

Die Konstruktionen sind bereits vorhanden. Neue Mathematik oder heuristische Suche ist nicht erforderlich.

**Urteil:** Diese beiden Zellen würde ich ebenfalls bei den noch ausstehenden Obergrenzen zuerst bearbeiten. Die Gültigkeit als vollständig ausgerollte und extern geprüfte Arrays ist damit noch nicht vorweggenommen.

## 5. Duplikat-Korrektur P8-KORR lohnt nicht

**Empfehlung richtig, Zahlen teilweise falsch.**

Ich habe alle 16 dokumentierten Duplikatkorrekturen erneut ausgewertet.

| Zelle | Bisher | Duplikatfrei | Verbesserung |
|---|---:|---:|---:|
| (3,27,20) | 17.125 | 17.120 | 0,02920 % |
| (3,27,21) | 17.250 | 17.246 | 0,02319 % |
| (3,27,22) | 17.700 | 17.697 | 0,01695 % |
| (3,27,23) | 18.325 | 18.323 | 0,01091 % |
| (3,27,24) | 19.050 | 19.048 | 0,01050 % |

Fünf der ursprünglich vorgesehenen Korrekturen überschreiten also 0,01 %. Die letzte dieser fünf Zellen wurde mittlerweile durch LIN-2D überholt.

**Weitere eigene Nachrechnung:** Von den 16 Korrekturen würden noch 14 den aktuellen Tabellenwert verbessern. Zwei sind durch bessere eigene Konstruktionen überholt.

Quelle: [`P8_KORREKTUR.md`](https://github.com/Justus42/covering-arrays-theory/blob/5bef636/docs/phase8/P8_KORREKTUR.md).

Die Zenodo-Ablage von ca-tools ist in dessen README mit DOI [10.5281/zenodo.24168008](https://doi.org/10.5281/zenodo.24168008) dokumentiert. Ob sämtliche betroffenen Dateien tatsächlich in der Ablage enthalten sind, konnte ich nicht unabhängig überprüfen.

**Meine Empfehlung bleibt trotzdem:** Keine separate umfangreiche Korrektureinreichung. Die Duplikatfreiheit sollte aber bei allen zukünftigen Konstruktionen automatisch geprüft werden.

Ein sachlicher Hinweis an den Maintainer wäre gegebenenfalls sinnvoller als eine erneute vollständige Verifikationskampagne.

## 6. Neue lineare Bauarten für kubische Körperordnungen und M3-tspec

**Teilweise unentscheidbar.**

### a) F_s-lineare Mengen für q=s³

Für die naheliegende direkte Verallgemeinerung lässt sich die negative Vorab-Rechnung nachvollziehen.

Seien F=F_(s³) und K=F_s. Eine K-lineare Menge, deren Skalierung sämtliche Richtungen in F² trifft, benötigt mindestens Rang 4 über K.

Denn Rang 3 liefert höchstens

$$s^2+s+1$$

projektive Richtungen über K, während F² insgesamt s³+1 Richtungen über F besitzt.

Für einen Rang-4-Kegel, bei dem jede getroffene F-Gerade genau Gewicht eins über K hat, ergibt sich die Listengröße

$$|R|=1+(q-1)(s^3+s^2+s+1).$$

| s | q | Generischer Rang-4-Kegel |
|---:|---:|---:|
| 2 | 8 | 106 |
| 3 | 27 | 1.041 |
| 4 | 64 | 5.356 |

Bei q=8 ist die vorhandene Liste mit 91 Vertretern bereits deutlich besser.

Quelle: [`data/INDEX.csv`](https://github.com/Justus42/covering-arrays-theory/blob/5bef636/data/INDEX.csv), eigene Übertragung des Dimensionsarguments aus [`LIN2D_BEWEIS_codex.md`](https://github.com/Justus42/covering-arrays-theory/blob/5bef636/docs/extern/LIN2D_BEWEIS_codex.md).

**Aber:** Damit sind nicht sämtliche möglichen F_s-linearen Konstruktionen ausgeschlossen. Besondere Gewichtungsverteilungen der projektiven Punkte könnten die Zahl der verschiedenen Geraden verringern.

Ich habe keinen allgemeinen Ausschlusssatz für kubische Körperordnungen im Repo gefunden.

Daher:

- Direkte generische Verallgemeinerung: nicht aussichtsreich.
- Gesamte Klasse linearer Mengen für kubische Ordnungen: nicht ausgeschlossen.

### b) Lineare Listen für M3 im tspec-Modus

Hier stimme ich zu.

Der dokumentierte Negativbefund für LIN-3D betrifft `full-bg3`. Das schwächere `tspec`-Modell ist davon nicht automatisch erfasst.

Allerdings bleiben Typ 0 und Typ 3 in beiden Modi unverändert. Gerade Typ 3 war bei den bisherigen `tspec`-Suchläufen die entscheidende verbleibende Schwierigkeit.

Quellen: [`LIN3D_codex.md`](https://github.com/Justus42/covering-arrays-theory/blob/5bef636/docs/extern/LIN3D_codex.md), [`M3_TSPEC_MESSUNG.md`](https://github.com/Justus42/covering-arrays-theory/blob/5bef636/docs/phase9/M3_TSPEC_MESSUNG.md).

**Urteil:** Offen und einen kleinen theoretischen Vorversuch wert. Noch kein Grund für eine umfangreiche neue Suchkampagne.

## 7. Primzahl-Lücke nicht als Hauptlinie, höchstens p=7 exakt entscheiden

**Strategischer Widerspruch.**

Die mathematischen Ausgangsdaten stimmen:

- Für p=7 gilt nach C.1 und vorhandener Konstruktion 66≤m₂(7)≤68.
- Asymptotisch liegt die führende Konstante zwischen 91/68 und 7/5.

Die offene asymptotische Lücke: 1,3382 bis 1,4000 (4,41 % relativ zur Existenzobergrenze).

Quelle: [`NOTIZ_4_UNTERGRENZEN_C1_C2.md`, Tabelle 4.1](https://github.com/Justus42/covering-arrays-theory/blob/5bef636/docs/phase8/NOTIZ_4_UNTERGRENZEN_C1_C2.md).

Ich sehe jedoch einen erheblichen Unterschied zwischen den beiden Forschungszielen:

| Ziel | Wissenschaftliche Reichweite |
|---|---|
| Exakter Wert bei p=7 | Eine einzelne Körperordnung |
| Verbesserung der asymptotischen Untergrenze | Unendlich viele Primzahlen |
| Bestimmung der Leitkonstante | Allgemeiner Extremalsatz |

Wenn man das Forschungsmodell insgesamt für zu speziell hält, ist es konsequent, die Primzahl-Lücke zu parken.

Wenn man dem geometrischen Modell aber eigenständigen mathematischen Wert zuspricht, ist gerade die asymptotische Primzahl-Lücke wesentlich interessanter als der exakte Wert bei 7.

Ich würde deshalb eher die Einzelfallsuche bei 7 einstellen und einen begrenzten strukturellen Angriff auf C.1 zulassen – nicht umgekehrt.

---

## Wo sich unsere beiden Gutachten tatsächlich unterscheiden

Bei den meisten kurzfristigen Maßnahmen besteht Einigkeit. Der wesentliche Unterschied ist die Gewichtung von Forschung gegenüber Ergebnisverwertung.

| Forschungsbereich | Anderes Modell | Meine Einschätzung |
|---|---|---|
| B2/B3 | Verwerten | Verwerten |
| LIN-2D | Kurze Notiz | Kurze Notiz mit geometrischer Eigenständigkeit |
| M3-Exaktsuche | Beenden | Beenden, Beweiskette auditieren |
| P8-KORR | Parken | Parken |
| Externe LIN-2D-Zellen | Einreichen | Einreichen |
| Primzahl-Lücke | Weitgehend einstellen | Begrenzte theoretische Hauptlinie |
| Neue Bauarten | Sehr restriktiv | Kleine, strukturell begründete Pilotversuche |

**Unter Berücksichtigung beider Gutachten würde ich die nächsten Schritte so priorisieren:**

1. B2/B3 einschließlich aller 15 Tabellenverbesserungen aufbereiten.
2. Astra-/Dots-Beweis zur LIN-2D-Optimalität vollständig absichern.
3. Die beiden großen externen LIN-2D-Zellen einreichen.
4. M3(3) mit dem vorhandenen Restbudget abschließen.
5. Erst danach zwischen Primzahl-Theorie und neuen linearen `tspec`-Konstruktionen entscheiden.

Das andere Modell hat insbesondere mit der vollständigen Auswertung der 15 Untergrenzen einen wichtigen zusätzlichen Befund geliefert. Seine Priorisierung ist kurzfristig überzeugend. Lediglich die langfristige Abwertung der geometrischen Extremaltheorie würde ich nicht übernehmen.

Alle Nachrechnungen erfolgten lesend. Die Zenodo-Dateiinhalte, die wissenschaftliche Neuheit von B2/B3 und ein allgemeiner Ausschluss kubischer linearer Bauarten bleiben ungeklärt.

---

## Editorische Präzisierung bei der Zusammenstellung

Die Aussagen zur vollständigen Python-Gegenaufzählung bei M=41 in Teil 3 und der Präzisierung in Teil 4 beruhen auf §6.1 des M3-Berichts. Der jüngere Nachtrag §6.5.4 desselben Dokuments nennt dagegen ausdrücklich einen inzwischen vollständigen Python-Abgleich auch für M=41 und beschränkt die offene Vollständigkeitsprüfung von `enum_cubes_q3.cpp` auf Teil A von M=42. Die Beweiskette ist damit nach dem jüngsten dokumentierten Stand weiter fortgeschritten, als Teil 4 suggeriert; ein eigenes unabhängiges Audit der gemeinsamen mathematischen Reduktionen bleibt trotzdem ausstehend. Die ursprüngliche Fassung der Antworten wurde hier inhaltlich beibehalten, um die Entwicklung der Befunde nachvollziehbar zu machen.

Die neueren Zahlen aus dem Thesenvergleich (15 Zellen statt der zunächst neun, 14 weiterhin verbesserungsfähige Duplikatkorrekturen) sind gegenüber den früheren Teilantworten maßgeblich. Alle Angaben beziehen sich auf die oben genannten Commit-Stände, nicht auf spätere Repository-Änderungen.
