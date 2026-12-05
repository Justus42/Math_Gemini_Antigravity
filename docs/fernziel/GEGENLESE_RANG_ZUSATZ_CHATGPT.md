# GEGENLESE-RANG-ZUSATZ

**05.12.2026 · ChatGPT, unabhängiger Prüfer des Zusatzes von Claude.** Ein Durchgang, ausschließlich Abnahme der vorgelegten Folgerung. Eingänge D1/D2 und RA3/RA3a als bereits abgenommen (B) verwendet.

**Quellenstand:** `Justus42/covering-arrays-theory`, `claude/rang-allgemein`, [Commit `d351c50cb4df070e7d41e2a1e28b094a9851e31f`](https://github.com/Justus42/covering-arrays-theory/commit/d351c50cb4df070e7d41e2a1e28b094a9851e31f), PR #162. Gelesen: [Zusatz Claude, Z. 16–22](https://github.com/Justus42/covering-arrays-theory/blob/d351c50/docs/fernziel/R3_RANG_GEGENLESE_CLAUDE.md#L16-L22), [D1/D2, Z. 42–75](https://github.com/Justus42/covering-arrays-theory/blob/d351c50/docs/fernziel/R3_DIAGONALE.md#L42-L75), [RA3/RA3a, §3, Z. 85–103](https://github.com/Justus42/covering-arrays-theory/blob/d351c50/docs/fernziel/R3_RANG_ALLGEMEIN.md#L85-L103), [Tafel R3, Z. 56–68](https://github.com/Justus42/covering-arrays-theory/blob/d351c50/docs/fernziel/FERNZIEL.md#L56-L68). Für den historischen Vergleich zusätzlich [Tafel vor PR #162, Z. 55–66](https://github.com/Justus42/covering-arrays-theory/blob/c025be0fa5b0c4ea13f5d949b1647b3bf11a0d16/docs/fernziel/FERNZIEL.md#L55-L66).

| Prüfpunkt | Urteil | Begründung |
|---|---|---|
| 1. Spaltenmonotonie | trägt | Jede t-Teilmenge der verbleibenden t+2 Spalten war bereits im ursprünglichen Array überdeckt. Die Zeilenzahl bleibt bei der Projektion gleich; entstehende Wiederholungen sind zulässig bzw. können ohne Überdeckungsverlust gelöscht werden. Damit CAN(t,t+2,q) ≤ CAN(t,t+r,q), und Subtraktion desselben q^t liefert die gewünschte Δ-Monotonie. Für t=0 gilt dies ebenfalls unter der in RA1 (§1) verwendeten Konvention CAN(0,k,q)=1. Keine zusätzliche Voraussetzung außer ganzzahligen t≥0, r≥2 und zulässigem Alphabet. |
| 2. D1/D2 und Rundung | trägt | D2 setzt t≥q≥2 voraus. Beide ungerundeten Maximierer t₀=2q−2 und 2q−1 liegen in diesem Bereich, auch für q=2. Schon der erste liefert δ_{t₀}≥(q−1)/(2q²−q+1). D1 (Z. 44–46) macht δ_t=d_t/q^t nicht fallend, also gilt dieselbe Schranke für jedes t≥t₀. Wegen Ganzzahligkeit folgt d_t≥⌈q^t(q−1)/(2q²−q+1)⌉. Die Abrundung der Aussage auf die reelle Untergrenze ist zulässig (sie lässt lediglich die Aufrundung weg). Z. 74 warnt ausdrücklich vor der Übertragung auf q≤t≤2q−3 und vor der Verwechslung der ungerundeten Maximierer mit den Maximierern der gerundeten oder exakten B2-Schranke. Beides wird hier vermieden. |
| 3. RA3a und Θ-Quantoren | trägt mit Korrektur | RA3a gilt für festes r, q→∞ entlang q=s+1 (s Primzahlpotenz), gleichmäßig für alle ganzzahligen t≥0 (Z. 95–103). Die eingeschränkte Familie t≥2q−2 ist daher vollständig erfasst. Die Θ-Aussage meint primär diesen gemeinsamen, in t uniformen Grenzübergang. Auch bei festem zulässigem q und t→∞ gilt die Größenordnung (aus D2 und der endlichen RA3), jedoch sind 1/2 und r+1 dann keine asymptotischen Konstanten in t. Quantoren ausdrücklich ergänzen; keine mathematische Lücke. |
| 4. Konstanten und Faktor | trägt mit Korrektur | Normiert durch q^{t−1} ist die untere Schranke L(q)=q(q−1)/(2q²−q+1)=1/2−(q+1)/(2(2q²−q+1)), also positiv und von unten gegen 1/2 konvergent. Oben steht r+1+O_r(1/q). Der Quotient der garantierten oberen und unteren Schranke beträgt asymptotisch 2(r+1)+O_r(1/q), gleichmäßig in t. Das ist eine Lücke der Schranken, keine Aussage über den exakten Leitkoeffizienten; auch keine strikte endliche Faktorgrenze 2(r+1). „Konstanten etwa 1/2 und r+1“ in diesem Sinn präzisieren. |
| 5. Bisherige Tafel / Neuheit | trägt | Im Vorgängerstand c025be0 enthält R3 „Ordnung“ (Z. 65) nur r=2, dort mit K3D+O4 und der stärkeren Grenzwertkonstante 121/120. Im geprüften Stand ist die allgemeine Zeile Z. 67 ausdrücklich der neue Zusatz (C); die ältere Zeile Z. 66 bleibt r=2. Die Aussage „bisher“ trifft auf den internen Tafelstand zu; daraus folgt kein Literatur- oder Neuheitsanspruch. Die ältere stärkere asymptotische γ-Schranke wird nicht durch die neue uniforme Untergrenze ersetzt. |
| 6. Tafelzeile / Belegart / Quelle | trägt mit Korrektur | Z. 67 enthält die richtigen Voraussetzungen, beide Schranken und die richtige Beweiskette: Spaltenstreichen + D1/D2 + RA3a, nicht D9. Die verlinkte Gegenlese enthält den Zusatz wörtlich. Für B die Uniformität und den Grenzübergang explizit nennen, C durch B ersetzen und die beiden direkten Quellen D1/D2 und RA3a sowie diese unabhängige Gegenlese ergänzen. Keine Belegart A: die Folgerung wird hier in Prosa abgenommen, nicht formalisiert. |

## Korrigierter Satz (Wortlaut)

Für jede feste ganze Zahl r≥2, jede Primzahlpotenz s≥2 mit q=s+1 und jede ganze Zahl t≥2q−2 gilt

$$
\left\lceil\frac{q^t(q-1)}{2q^2-q+1}\right\rceil
\le \Delta(t,t+r,q)
\le q^t\left[\left(1+\frac1s\right)^r\frac{s}{s-1}-1\right].
$$

Insbesondere existieren für jedes feste r≥2 Konstanten C_r≥0 und Q_r≥3, sodass für alle q≥Q_r mit q−1 Primzahlpotenz und **alle** ganzen t≥2q−2 gleichzeitig gilt:

$$
\frac{q(q-1)}{2q^2-q+1}\,q^{t-1}
\le \Delta(t,t+r,q)
\le \left(r+1+\frac{C_r}{q}\right)q^{t-1}.
$$

Somit ist Δ(t,t+r,q)=Θ_r(q^{t−1}) für q→∞ entlang q−1 Primzahlpotenz, gleichmäßig in t≥2q−2: Es existieren positive, nur von r abhängige Konstanten a_r,b_r und eine Schwelle Q_r, sodass a_r q^{t−1}≤Δ(t,t+r,q)≤b_r q^{t−1} für alle diese q,t. Die asymptotischen Schrankenkoeffizienten sind 1/2−O(1/q) und r+1+O_r(1/q); die garantierte multiplikative Lücke ist höchstens 2(r+1)+O_r(1/q). Für jedes festgehaltene zulässige q folgt aus den endlichen Schranken ebenfalls Δ(t,t+r,q)=Θ_{q,r}(q^{t−1}) für t→∞. Kein Übergang mit unbeschränkt wachsendem r ist behauptet.

**Begründung:** Spaltenmonotonie und D1/D2 liefern die linke, RA3 die rechte endliche Schranke. RA3a gibt die in t uniforme asymptotische obere Schranke, die linke folgt durch Normierung. Das ist ausschließlich die vorgelegte Folgerung in expliziter Quantorenform.

## Empfehlung für die Tafel

**Belegart B: ja.** Der mathematische Kern trägt ohne weitere Voraussetzung oder neues Lemma. Die Korrekturen sind Präzisierungen von Quantoren, Konstanten und Quellenführung.

Vorgeschlagene Tafelzeile (nur Textvorschlag):

| | Aussage | Beleg | Quelle |
|---|---|---|---|
| Ordnung, `k = t + r` | `q = s+1`, `s` Primzahlpotenz, `r ≥ 2` fest, `t ≥ 2q−2`: `q^t(q−1)/(2q²−q+1) ≤ Δ(t,t+r,q) ≤ (r+1+O_r(1/q))q^{t−1}`; also `Θ_r(q^{t−1})` für `q → ∞` auf dieser Alphabetfolge, gleichmäßig in `t ≥ 2q−2` | B (Claude 05.12., Gegenlese ChatGPT) | `R3_DIAGONALE.md` D1/D2; `R3_RANG_ALLGEMEIN.md` RA3/RA3a; `R3_RANG_GEGENLESE_CLAUDE.md`, Zusatz Claude; diese Gegenlese |

**Abgrenzung:** Keine erneute Vollprüfung der bereits abgenommenen Eingänge, keine Literaturrecherche, keine Aussage zur externen Neuheit, keine neue Konstruktion, kein Lean und keine Repository-Änderung. Geprüft wurde der angegebene Commit, nicht ein etwaiger späterer Merge-Stand. Keine numerischen Tests erforderlich; alle Prüfungen sind algebraisch bzw. quellenbezogen. Ein Durchgang, Abschluss.
