# Theorie-Paket 2: Das Fenster `[1, 7/4]` in `M(R)` (`q = n^2`, `v = q`)

- **Stand:** 29.11.2026, Claude (Opus), erstellt auf Branch `exp/baer-window-1-74` ab `main @ 69a83c1`; übernommen auf `docs/baer-window-analyse` ab `main @ 73329c8` mit Nachträgen in §4.3 (Punktabdeckung) und §5 (Tabellenmaßstab). Lauf `P8-BAER-WINDOW` in `docs/RUN_LOG.md`.
- **Belegart:** Rechnung an Listen und kleinen Fällen (`q = 4, 9, 16, 25, 49`) plus zwei kurze Argumente (§4 Kreislemma, §4.3 Folgerung). Kein Satz im Sinne von Regel 2d; die Formulierung als Satz bleibt Fable vorbehalten (Arbeitsteilung laut Auftrag). Kein Neuheitsanspruch.
- **Geltungsbereich:** nur Modell `M(R)`, `v = q`, Bezeichnungen wie in `BAER_V2_BEWEIS_ALLGEMEIN.md` und `NOTIZ_4_UNTERGRENZEN_C1_C2.md`. `E := |R| - q^2`.
- **Skripte:** `scripts/phase8_baer_window.py` (std-only, ca. `36 s`, gibt alle Zahlen aus §2, §3, §4, §6 aus), `scripts/phase8_baer_window_lib.py`, `scripts/phase8_baer_window_cpsat.py` (braucht `ortools`, §5).

## 1. Urteil

**(b) Sauberer Stopp.** Weder eine Bauart mit `c < 7/4` noch eine Schranke `c > 1` ist entstanden. Gefunden wurden:

1. Die exakte Herkunft von `7/4` (§2): `7/4 = 1 + min_rho (1 - rho + rho^2)` bei `rho = r/n = 1/2`.
2. Satz C.2 kann `c = 1` grundsätzlich nicht überschreiten: das „Ganz-Baer-Muster“ erfüllt jede Ungleichung, die C.2 benutzt (§3.3). Eine Verbesserung von unten braucht Geometrie, die C.2 nicht enthält.
3. Die Waagerechten einer tangentialen Baer-Unterebene bilden einen **Kreis** (Baer-Teilgerade des Büschels in `P_inf`, ohne `oo`). Daraus folgt: Das Baer-Gerüst von v1/v2 lässt sich für `n >= 4` **nicht** zum Ganz-Baer-Muster ergänzen (Argument), für `n = 3` auch nicht (CP-SAT). Das ist die Obstruktion für Strang 1 (§4).
4. Für das Ganz-Baer-Muster selbst (Fables Leitfrage) gibt es bei `q = 4` eine Lösung; bei `q = 9` und `q = 16` keine in den geprüften Teilfamilien, aber auch keinen Ausschluss (§5).

## 2. Strang 1.1: Zerlegung von `(7/4) q^(3/2)`

**Befund A (alle Baer-v2-Listen `v = q`, `r = floor(n/2)`, `5/5`).** In Baer-v1, v2, v3 und im `q = 16`-Hybrid liegt jede Zeile außerhalb der Waagerechten `d = 0` genau einmal (`M_d = q` für `d != 0`). Der ganze Überschuss sitzt auf `d = 0`: `E = M_0 - q`. Für Baer-v2 zerfällt `M_0` exakt in

| Beitrag auf `d = 0` | Zeilen | `q = 4` | `9` | `16` | `25` | `49` |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Baer-Segmente (`q - n` Symbole je `n` Punkte) | `(q - n) n` | 4 | 18 | 48 | 100 | 294 |
| `n - r` Symbole `V_m`, `m >= r`, voll auf `d = 0` (abzüglich Grundbelegung `q`) | `(n - r - 1) q` | 0 | 9 | 16 | 50 | 147 |
| Paarergänzung der `r` Symbole `V_m`, `m < r` | `n r^2` | 2 | 3 | 16 | 20 | 63 |
| **`E`** | `(q - n)n + (n - r - 1)q + n r^2` | **6** | **30** | **80** | **170** | **504** |

Mit `rho = r/n` ist der Leitkoeffizient `1 + (1 - rho) + rho^2` (exakt: `E = q n - q + (n - r - 1) q + n r^2`). Über `rho in [0, 1)` liegt er in `[7/4, 2]`: `2` bei `r = 0` (Baer-v1), Minimum `7/4` bei `rho = 1/2`. Werte wie `4/3` oder `3/2` sind in dieser Familie nicht erreichbar; `1` gäbe es nur ohne die Terme `(1 - rho)` und `rho^2`, also ohne Vollgeraden-Symbole.

- *Woher `(1 - rho)`:* Die `q - n` Baer-Klassen decken außerhalb von `d = 0` genau die Waagerechten mit `1/d notin F_n`. Für die `n` Zusatzsymbole bleiben die `n - 1` Waagerechten `d in F_n^*`. In v2 bekommen `r` Zusatzsymbole davon eine private Vollgerade; die übrigen `n - r` sind voll auf `d = 0` und belegen dort je `q` Zeilen.
- *Woher `rho^2`:* `V_m` (`m < r`) trifft auf seiner privaten Geraden nur die b-Klasse `K(i_m, ·)`. Die Paare mit den Klassen der übrigen `r - 1` privaten Indizes entstehen auf `d = 0` über die Listen `L(iota)` (`(r - 1) n` Zeilen), dazu `n` Zeilen `V x V` an den Punkten `c2 = 0`: je Symbol `r n`, zusammen `n r^2` (gezählt: `8` je Symbol bei `q = 16`).

**Korrektur zu Fables Zusatz:** Die Summe `(3/4) q n - q` stimmt, die Verteilung nicht. Bei `q = 16` haben die vier `V_m` je Seite `36, 28, 16, 16` Vertreter, nicht je `24`. Die `n - r` Symbole voll auf `d = 0` haben genau `q` Vertreter (Überschuss `0`); den ganzen Vollgeraden-Überschuss tragen die `r` Symbole mit privater Geraden (Zeilen `|R_s|`/auf `d = 0`: `36/8`, `28/8`). Baer-Symbole: je genau `q + n`, alle als tangentiale Baer-Unterebenen bestätigt (Bruen-Gleichheit, §4).

**Befund B (v3, Hybrid).** Baer-v3 (`q = 9, 16, 25`) und der Hybrid bleiben im selben Rahmen (`M_d = q` für `d != 0`, Überschuss nur auf `d = 0`) und benutzen sogar weniger Baer-Klassen (`q = 16`: `10` statt `12`; `q = 25`: `18` statt `20`). Die Ersparnis `-3, -2, -4` gegenüber v2 (`111 -> 108`, `336 -> 334`, `795 -> 791`) kommt aus Feinverteilung auf `d = 0`, nicht aus einem anderen Leitmechanismus. Das stützt den Eindruck „Feinschliff niedriger Ordnung“, beweist ihn nicht.

## 3. Strang 2.1: Schlupf-Audit von Satz C.2

C.2 (Rolle X) addiert `E - Delta_A >= c1X` (Bruen über die Symbole außerhalb `H_A`) und `E + Delta_A >= c2X` (Lemma J über alle b plus `sum r_b <= Delta_A`). An einer Liste gilt exakt

    2E = c1X + c2X + s1 + s2 + s3,
    s1 = sum_{a notin H_A} (|R_a| - q - n)              (Bruen-Schlupf a-Seite)
    s2 = Delta_A - sum_b r_b                             (Schlupf der Paarzählung)
    s3 = sum_b ((|R_b| - q) + r_b - untere_b)            (Lemma J auf H_B bzw. Bruen außerhalb H_B)

| Liste | `E` | `(k_A, h_A)` | `e_X` | `s1` | `s2` | `s3` (Lemma J auf `H_B` + Bruen sonst) | `E - e_X` |
| --- | ---: | --- | ---: | ---: | ---: | --- | ---: |
| v2 `q = 9` | 30 | (3, 2) | 20 | 0 | 6 | 15 = 12 + 3 | 10 |
| v2 `q = 16` | 80 | (4, 3) | 52 | 0 | 8 | 48 = 32 + 16 | 28 |
| v2 `q = 25` | 170 | (5, 3) | 105 | 0 | 30 | 100 = 70 + 30 | 65 |
| v2 `q = 49` | 504 | (7, 4) | 305 | 0 | 84 | 315 = 210 + 105 | 199 |
| v3 `q = 16` | 78 | (6, 4) | 49 | 0 | 5 | 53 = 33 + 20 | 29 |
| v3 `q = 25` | 166 | (7, 5) | 104 | 0 | 4 | 120 = 66 + 54 | 62 |

Bilanz `2E = c1X + c2X + s1 + s2 + s3` an allen 8 Listen nachgerechnet (`ok`). Fables Wert `e_X = q n - (3/4) q` an den eigenen Parametern von v2 (`k = n`, `h = n/2 + 1`) bestätigt (`q = 16`: `52`).

### 3.1 Wo der Schlupf sitzt (gerades `n`, führende Ordnung)

Die Lücke `E - e_X ≈ (3/4) q n` verteilt sich auf:
- `s3`, Teil Lemma J auf `H_B` (`≈ (3/4) q n` in `2E`, also `3/8` in `E`): C.2 verlangt von einem b-Symbol mit voller Waagerechter nur `(|R_b| - q) + r_b >= h_A - 1 = O(n)`; dessen eigener Überschuss `Delta_B` wird dort nicht gebraucht.
- `s3`, Teil Bruen außerhalb `H_B` (`≈ (1/2) q n` in `2E`, `1/4` in `E`): Die Baer-b-Symbole meiden fast alle privaten Vollgeraden der a-Seite (`r_b = r` bzw. `r - 1`); die Paare `(a_d, b)` zählen in `Delta_A`, rechts steht für diese b aber nur `n`.
- `s2` (`≈ (1/4) q n` in `2E`, `1/8` in `E`): C.2 nimmt je Vollgeraden nur **ein** Vertreter-Symbol `a_d`; Überschuss weiterer Symbole auf derselben Geraden geht nur über `(k - h) q` ein, und der steht im Maximum, nicht in der Summe.
- `s1 = 0` überall: Bruen ist an den Baer-Symbolen scharf.

### 3.2 Gleichzeitige Kopplung beider Familien (Strang 2.2)

Kopplung von `{A_a}` und `{B_b}` über volle Waagerechte hebt nur die Terme mit `k_A, k_B > 0`. Der Zweig `k_A = k_B = 0` von C.2 ergibt `E >= q n`, und dort gibt es keine vollen Geraden, also nichts zu koppeln.

### 3.3 Durchlässigkeit bei `c = 1`

Das **Ganz-Baer-Muster** (je Seite `q` Symbole, jeder Träger eine tangentiale Baer-Unterebene ohne `P_inf`, je Trägerpunkt genau ein Vertreter, `|R| = q^2 + q n`) erfüllt jede Ungleichung, die in C.1/C.2/Notiz 3 vorkommt: Bruen mit Gleichheit, Lemma J (`n + 1` Waagerechte, `q + n >= q + n`), Paarzählung (`q + n` Zeilen je Symbol für `q` Partner), Vielfachheit (`k = 0`). Also kann **keine** Kombination dieser Zählargumente `c > 1` liefern. Eine Verbesserung von unten muss zeigen, dass das Ganz-Baer-Muster (oder eine Störung davon mit `o(q^(3/2))` Mehrzeilen) geometrisch nicht realisierbar ist. Genau das ist Fables Leitfrage (§5).

## 4. Geometrie der tangentialen Baer-Unterebenen

**Bezeichnung.** Für eine tangentiale Baer-Unterebene `B` an der Fahne `(P_inf, l_inf)` sei `D(B)` die Menge der Waagerechten, die `B` affin trifft.

**Kreislemma (Argument).** `D(B)` ist eine Baer-Teilgerade des Büschels in `P_inf` (identifiziert mit `PG(1, q) = F_q ∪ {oo}`, `l_inf <-> oo`), die `oo` nicht enthält; `|D(B)| = n + 1`, auf jeder dieser Waagerechten liegen genau `n` affine Punkte von `B`.
*Begründung:* Die Geraden von `B` durch `P_inf` bilden das Büschel von `PG(2, n)` in `P_inf`, also eine Baer-Teilgerade des Büschels; `l_inf` gehört nicht dazu (Tangente). Jede andere Gerade durch `P_inf` trifft `B` nur in `P_inf`.
*Folgerung:* Zwei Waagerechten-Mengen `D(B) != D(B')` teilen höchstens `2` Waagerechte. Liegen drei Waagerechte `d_1, d_2, d_3` auf einer Baer-Teilgeraden durch `oo` (affin: `{d_0 + t u : t in F_n}`), so trifft keine tangentiale Baer-Unterebene alle drei.

**Gerechnet (§4 der Skriptausgabe):** Die `q (n - 1)` Kreise ohne `oo` (`4, 18, 48, 100`) sind genau die Waagerechten-Mengen der `48, 648, 3840` tangentialen Baer-Unterebenen (`q = 4, 9, 16`). Kein Kreis enthält mehr als `2` Punkte einer affinen `F_n`-Geraden (`q = 9, 16, 25, 49`). Der Anteil affin disjunkter Paare von Unterebenen (`0,093 / 0,177 / 0,234`) liegt nahe am Anteil disjunkter Kreise `n(n-1)(n-2)/2 / (n^3 + n)` (`0,100 / 0,176 / 0,231`; Grenzwert `1/2`): Affine Disjunktheit wird im Wesentlichen schon von den Kreisen entschieden.

### 4.1 Struktur von Baer-v1/v2 in dieser Sprache

Alle `q - n` Baer-Klassen haben Kreise durch `d = 0` (Stern im Punkt `0`). Kreuzschnitte a-Baer gegen b-Baer: nur `1` oder `n + 1` Punkte, nie leer (`q = 9, 16, 25`); gleiche Seite: `0` oder `n`. Die übrig bleibenden Waagerechten `d in F_n^*` liegen auf dem Kreis `F_n ∪ {oo}` durch `oo`.

### 4.2 Stern-Schranke (Argument)

Durch einen Punkt `d_0 in F_q` gehen `q + n` Kreise, davon `n + 1` durch `oo`. Höchstens **`q - 1`** Kreise durch `d_0` meiden `oo`. Ein Rahmen, in dem alle `q` Baer-Träger einer Seite dieselbe Waagerechte treffen, ist also unmöglich; v1/v2 nutzen `q - n` davon.

### 4.3 Folgerung für Strang 1.2: Das v1-Gerüst ist eine Sackgasse

**Argument (`n >= 4`).** Halte die `q - n` Baer-Klassen je Seite aus v1/v2 fest und verlange `|R| = q^2 + q n` mit `n` weiteren tangentialen Baer-Trägern je Seite. Die Waagerechten `d in F_n^*` (`n - 1` Stück) trägt kein Gerüst-Symbol der a-Seite. Jede muss voll belegt werden: Nach der Punktabdeckung in `M(R)` (Bedingung 1 in `NOTIZ_4_UNTERGRENZEN_C1_C2.md` §1, ebenso `docs/PHASE8_ARGUMENTE.md` Bedingung 1) trägt jeder affine Punkt `(c, d)` mindestens einen Vertreter `(c, d, a, b)`, und dessen a-Symbol hat `(c, d)` in seinem Träger `A_a`; also liegt jeder Punkt jeder Waagerechten in mindestens einem a-Träger. Jeder Baer-Träger liefert dort höchstens `n` Punkte, also müssen alle `n` neuen Träger jede dieser `n - 1` Waagerechten treffen. Für `n >= 4` sind das mindestens `3` Punkte des Kreises `F_n ∪ {oo}` durch `oo`; nach dem Kreislemma trifft sie keine tangentiale Baer-Unterebene. Widerspruch, ohne Paar- oder Vielfachheitsbedingung.

**Gerechnet (CP-SAT, `scripts/phase8_baer_window_cpsat.py --ergaenzung`):** `q = 4`: Ergänzung existiert (`24` Zeilen, `M(R)` gültig). `q = 9`: `INFEASIBLE` (`2,1 s`; auch ohne Schnittbedingung `INFEASIBLE`, `0,8 s`). `q = 16`: `INFEASIBLE` (`29,3 s`; ohne Schnittbedingung `7,9 s`).

Das ist die konkrete Obstruktion für „anderes Koppeln im Baer-Rahmen“: Solange die Baer-Klassen einen Stern bilden, dessen Rest auf einem Kreis durch `oo` liegt, müssen die Zusatzsymbole Nicht-Baer-Träger haben; in v1/v2/v3 sind das volle Waagerechte, und deren Preis ist der Term `(1 - rho) + rho^2`. **Nicht gezeigt** ist, dass jede Bauart mit diesem Gerüst `>= 7/4` kostet (Zusatzsymbole mit Nicht-Baer-Trägern ohne volle Waagerechte sind nicht untersucht).

## 5. Fables Leitfrage: Gibt es das Ganz-Baer-Muster?

Notwendig für `|R| = q^2 + q n` mit lauter Baer-Trägern: gleiche Punktvielfachheit `mu_A = mu_B >= 1`, jeder a-Träger trifft jeden b-Träger affin, an jedem Punkt eine perfekte Paarung, alle `q^2` Paare. Auf Kreis-Ebene: je Seite `q` Kreise ohne `oo` mit gleichen Punktgraden `x_d >= n` (`M_d = n x_d`) und kreuzweise schneidend.

| Probe | `q = 4` | `q = 9` | `q = 16` | `q = 25` |
| --- | --- | --- | --- | --- |
| Kreisproblem (CP-SAT, `--kreise`) | lösbar | lösbar | lösbar (`3,9 s`) | lösbar (`129,9 s`) |
| `W`-invariant: Träger `B0 + W`, `B1 + W`, `W = {(phi(e), e)}`, alle `phi`, alle `B1` | `64` Lösungen, `24` Zeilen gültig | `324` Paare `(W, B1)` mit Überdeckung und Kreuzschnitt, **Zuordnung unmöglich** in allen | `1024` `W` überdecken, `21504` profilgleiche `B1`, **Kreuzschnitt** scheitert in allen | — |
| Volles Modell Stufe 1 (Familien) + Stufe 2 (Zuordnung), CP-SAT | Lösungen | Stufe 1 lösbar (`122 s`), Stufe 2 `INFEASIBLE` für 3 von 3 geprüften Familien | nicht gerechnet | — |

`q = 49`: Kreisproblem `UNKNOWN` nach `300 s`.

**Lesart.** Die Kreis-Ebene schließt das Muster nicht aus. Wo es scheitert, scheitert es eine Ebene tiefer: bei `q = 9` an der Zuordnung, im invarianten Ansatz bei `q = 16` schon am Kreuzschnitt. Für `q >= 9` ist weder Existenz noch Unmöglichkeit gezeigt. Bei `q = 9` brächte das Muster ohnehin nur `108` (= Baer-v3); der erste Fall mit möglichem Gewinn wäre `q = 16`.

**Maßstab ist die Tabelle, nicht der Repo-Bestwert `332`.** Der Lift auf `t = 4` ergibt `CA(256 |R|; 4, 18, 16)`. In der Tabelle steht `(4, 18, 16) = 83519` (`chrispbsmolen/ca-tools @ 2be5ad6`, Angabe Justus 29.11.2026, hier nicht neu abgefragt). `332 · 256 = 84992` liegt darüber; ein Gewinn braucht `256 |R| <= 83519`, also `|R| <= 326` (`326 · 256 = 83456`, `327 · 256 = 83712`). Das Ganz-Baer-Muster (`|R| = 320`, `81920`) läge darunter.

## 6. Benennung der Obstruktion (beide Richtungen)

- **Von oben:** Jede Bauart mit `c < 7/4` muss den Baer-Stern aus v1/v2/v3 verlassen. Nach dem Kreislemma kann ein Stern mit Rest auf einem Kreis durch `oo` nur durch Nicht-Baer-Symbole ergänzt werden. Die Alternative sind Baer-Familien ohne gemeinsamen Punkt in der Kreis-Ebene; deren Realisierbarkeit (Kreuzschnitt plus perfekte Paarungen an Punkten mit `mu > 1`) ist die offene Stelle.
- **Von unten:** Zählargumente (Bruen, Lemma J, Paarzählung, Vielfachheit) sind am Ganz-Baer-Muster alle scharf. Für `c > 1` fehlt eine Aussage über **Familien** tangentialer Baer-Unterebenen an einer festen Fahne: kreuzweiser Schnitt plus Zuordnung. Ein Ansatzpunkt ist das Kreislemma (Schnitt zweier Kreise `<= 2` Punkte) zusammen mit `x_d >= n`.

## 7. Literaturspur (Suchrichtung, nicht gelesen)

- Barwick, Jackson, Wild (arXiv 1906.03296) und arXiv 1503.05341: In der Bruck-Bose-Darstellung `PG(4, n)` entspricht eine tangentiale Baer-Unterebene einer Regelfläche dritter Ordnung („Baer ruled cubic“) mit der Spread-Geraden des Berührpunkts als Leitgerade. Das bestätigt Fables Literaturspur; im Kreis-Bild sind die `n + 1` Erzeugenden die `n + 1` Waagerechten aus `D(B)`. Nicht im Original geprüft.
- Bose, Freeman, Glynn (1980), *Utilitas Math.* 17, 65–77: vollständige Liste der möglichen Schnitte zweier Baer-Unterebenen; Donati, Durante (2008), *Des. Codes Cryptogr.* 46: Verallgemeinerung. Die beobachteten affinen Schnittgrößen `0, 1, 2, n, n + 1, q + n` passen dazu. Nicht gelesen.
- Für `q = p^2`: Vermutlich sind minimale blockierende Mengen mit weniger als `3(q + 1)/2` Punkten Baer-Unterebenen (Szőnyi u. a.). Träfe das zu, kostete jedes Nicht-Baer-Symbol ohne volle Waagerechte `>= (q + 1)/2` Überschuss. Das wäre eine mögliche Hebelstelle für Strang 2. Nur aus der Erinnerung; vor Verwendung prüfen.

## 8. Reproduktion

```bash
python3 scripts/phase8_baer_window.py                                            # §2, §3, §4, §6  (std-only, ~36 s)
python3 scripts/phase8_baer_window_cpsat.py --ergaenzung 16 data/phase8_baer_v2/R_q16_v16_r2_m336.txt 600   # §4.3
python3 scripts/phase8_baer_window_cpsat.py --kreise 16 300                       # §5 Kreisproblem
python3 scripts/phase8_baer_window_cpsat.py 9 900 3                               # §5 volles Modell q = 9
```

CP-SAT (`ortools 9.15`, 2 Threads): `INFEASIBLE`/`OPTIMAL` sind Aussagen des Lösers, kein unabhängig geprüfter Beweis.
