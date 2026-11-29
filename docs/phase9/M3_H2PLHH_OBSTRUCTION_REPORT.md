# Phase 9 / PR #54 (Option C): Realisierbarkeits- & Obstruktionsbericht zu `H_2P_L_HH` (`LP_2P_no3PLL = 143/81`)

- **Datum:** 2026-11-28
- **Branch:** `exp/phase9-biaffine-3d` (Erstfassung Basis `0686d85`; Regel-2d-Prüfstand `a5fff87`; Korrekturstand K10 nach Gutachten GPT 6.2 Sol [PR `#62`], Stand `2026-11-28`)
- **Zielprüfung:** Diskrete Realisierbarkeit der aggregierten LP-Lösung `LP_2P_no3PLL = 143/81 q^3 (~1.7654 q^3)` mittels `H_2P_L_HH`-Blöcken auf `z*` im 3D-biaffinen Modell `M_3(R_3)` (`full-bg3`, `k = q + 3`, `3 <= t <= q`).
- **Ergebnis (Abbruchkriterium AP 2.3 sauber ausgelöst):** **Negativbefund für die untersuchten Blockmuster der Familie `H_2P_L_HH`:** notwendige Zeilenbedingungen und bedingte Kosten für bestimmte Blockmuster sowie Rational-LP-Solverwerte ohne Zertifikat (rechnerisch geprüft in [`scripts/phase9_m3_h2plhh.py`](../../scripts/phase9_m3_h2plhh.py), Gesamtlaufzeit `50.03 s` für `q = 7..25`). **Reichweite (K10.1):** Keine Aussage über allgemeines `R_3`, über alle `suff = 0`-Listen, über beliebiges Zeilen-Sharing oder über summierbare Mehrkosten. Keine neuen Bestwerte gefunden; AP 3 (Dual-Verify) entfällt planmäßig; bestehende 5/5 Dual-Verify-Bestwerte (`607, 914, 1319, 2417, 4026`) bleiben unverändert.
- **Governance:** `verifiers/`, `submission/`, `staging/`, `results/`, `data/phase8_baer/` strikt unverändert; keine Schreibvorgänge auf `ca-tools`.
- **Belegstatus:** Notwendige Zeilenbedingungen (`Argument`), Rational-LP-Solverwerte (`fractions.Fraction`, ohne im Text ausgeschriebene Primär-/Dualzertifikate — `Solverwert, nicht zertifiziert`), exaktes `check_m3` (`q = 7..13`), diskrete Zählung (`q = 16..25`); Regel-2d-Erstprüfung mit Beanstandungen (K10 eingearbeitet, vom Prüferchat auf `9d8e992` abgenommen).

---

## 1. AP 1.1: Ausgangspunkt (`LP_2P_no3PLL = 143/81`) und Einordnung der Aggregat-LP

Die aggregierte LP `LP_2P_no3PLL` aus [`M3_46_27_IMPROVEMENT_REPORT.md`](M3_46_27_IMPROVEMENT_REPORT.md) §1.1 (ohne Zeilenkopplung) lieferte den Solverwert `143/81 ≈ 1.765432` mit:
- **Light-Ebenen (`Summe = 27/27`):** `L_3LHH = 10/27`, `L_1LL = 1/3`, `L_1LH = 8/27`.
- **Heavy-Ebene `z*` (`Summe = 62/81`):** `H_3HHH = 14/81`, `H_1HH = 4/9 (36/81)`, `H_2P_L_HH = 4/27 (12/81)`.
*(Einordnung K4.2: Ein engeres zeilen-gekoppeltes LP ändert nicht das Optimum des weiteren Aggregat-LPs, zeigt aber, dass die Aggregat-Lösung im zeilen-gekoppelten LP nicht zulässig ist.)*

Die explizite diskrete Übersetzung eines `H_2P_a(a_0; B_sub, C_sub)`-Blocks der Breite `h_sub = s * q` (`0 < s <= 2/3`) für ein fixes leichtes Symbol `a_0 in A_L` auf einer Zeile `(y, z*)` lautet:
$$H_{2P,a}(a_0; B_{\mathrm{sub}}, C_{\mathrm{sub}}) = \big\{(x, y, z^*, a_0, b_{u \bmod |B_{\mathrm{sub}}|}, c_{(u + x) \bmod |C_{\mathrm{sub}}|}) : x \in \mathbb{F}_q,\; 0 \le u < \max(|B_{\mathrm{sub}}|, |C_{\mathrm{sub}}|)\big\}.$$
Für `|B_sub| = |C_sub| = s * q` hat dieser Block Kosten `s * q^2`, deckt `2 s q` volle `x`-Geraden (`ab` und `ac`), deckt `s^2 q^2` `LHH`-Tripel (`Tripel-Quote = s` pro Punkt) und erzeugt auf jeder Zelle `(x, y, z*)` `0` Kopien aus `A_H`, `s q` distinkte aus `B_H` und `s q` distinkte aus `C_H`. Um `s = 2/3` (`143/81`) zu erreichen, muss `B_sub = B_H, C_sub = C_H` auf `r_2p = round(2q/27)` Symbolen je Oktant gewählt werden.

---

## 2. Notwendige Zeilenbedingungen und bedingte Kosten für Blockmuster in `H_2P_L_HH` (`Argument` + Rational-LP-Solverwerte ohne Zertifikat)

### Bedingung 1 — Zeilenweise Heavy-Multiplizität auf `z*` (Aggregat-Lösungen im zeilen-gekoppelten LP nicht zulässig)
Auf **jeder einzelnen Zeile `y`** der Heavy-Ebene `z*` seien `u_a, u_b, u_c` die Anzahlen der Punkte **pro Spalte** aus `H_2P_a`, `H_2P_b`, `H_2P_c` und `w` die Anzahl der übrigen Punkte **pro Spalte** auf Zeile `y`. Da `H_2P_a` nichts zu `A_H` beiträgt (`0` für `A_H`, `<= u_a` für `B_H, C_H`, zyklisch analog für `u_b, u_c`), erfordert `Typ 1` auf `z*` (`|A_H| = |B_H| = |C_H| = 2q/3`):
$$u_b + u_c + w \ge \frac{2q}{3}, \qquad u_a + u_c + w \ge \frac{2q}{3}, \qquad u_a + u_b + w \ge \frac{2q}{3}$$
(bzw. nach Division durch `q` in normierten Einheiten `\tilde{u}_b + \tilde{u}_c + \tilde{w} \ge 2/3` usw., mit `\tilde{u}_a = u_a / q`).
- **Überlappungsfreie Kopplung auf derselben Zeile (`2` distinkte Heavy-Inzidenzen pro `H_2P`-Punkt):** Für **gleich breite, überlappungsfrei gekoppelte** Blöcke auf derselben Zeile `y` erfordert `\tilde{u}_a + \tilde{u}_b <= 2/3` (usw.) notwendig **`s <= 1/3`** (disjunkte Hälften `B_{H1}, B_{H2}` auf derselben Zeile `y`; dies gilt nicht für einen isolierten Einzelblock). Bei `s = 1/3` sinkt die `LHH`-Tripel-Quote pro Geradenpunkt von `2/3` auf `1/3`, und der Rational-LP-Solver liefert den Zielwert **`49/27`** (kein niedrigerer Zielwert als `49/27`, auch wenn in einer berichteten optimalen Lösung `H_2P_vol = 16/81 > 0` auftritt; ohne Zertifikat).
- **Bei vollem `s = 2/3` (`\tilde{u}_a = 2/3`)** ergeben sich für die drei betrachteten vollen Zeilenmuster:
  * 1 voller Block/Zeile (`f_1`) lässt `A_H` auf Zeile `y` komplett offen und erzwingt `(2/3) q^2` Filler-Punkte auf derselben Zeile, die dort nur noch `<= 1` statt `3` neue Heavy-Symbole liefern;
  * 2 volle Blöcke/Zeile (`f_2`, Paarung `a+b`) überdecken `C_H` doppelt (`3/2` distinkte Heavy-Inzidenzen/Punkt);
  * 3 volle Blöcke/Zeile (`f_3`) überdecken alle drei Mengen doppelt (`1` distinkte Heavy-Inzidenz/Punkt).
- **Ergebnis des zeilen-gekoppelten Rational-LP (`scripts/phase9_m3_h2plhh.py`, `Solverwerte, nicht zertifiziert` — vollständige Matrix sowie primale/duale Zertifikatsvektoren sind im Text `[OFFEN]`; das 9-Term-Dual aus Dokument A zertifiziert die erweiterte Matrix nicht automatisch):**
  * **Freies zeilen-gekoppeltes LP (`allow_3p_ll = True`):** Die Aggregat-Lösung `1885/1107` ist im zeilen-gekoppelten LP **nicht zulässig**; der Solver liefert **`46/27 = 1.703704` (`H_2P_vol = 0`)** (`Solverwert, nicht zertifiziert`).
  * **Ohne `3P` in `LLL/LLH` (`allow_3p_ll = False`):** Die Aggregat-Lösung `143/81` ist im zeilen-gekoppelten LP **nicht zulässig**; der Solver liefert **`1879/1053 = 1.784425`** (`f_2 = 8/117`, `f_half = 8/117`, Differenz `1879/1053 - 143/81 = 20/1053 ≈ +0.0190`; `Solverwert, nicht zertifiziert`).

### Bedingung 2 — `HHH`-3-Zylinder-Überlappung (`[OFFEN — quantitatives Überlappungslemma & Herleitung 38/81 fehlen]`)
Die berichteten Solverwerte `143/81` und `1879/1053` setzen `H_1HH = 4/9` und `H_0HHH = 0` voraus — also im `HHH`-Würfel eine Überdeckung von `H^3` (`|H| = 2q/3`) durch drei `1P`-Zylinder `E_ab^1P x H`, `E_ac^1P x H`, `E_bc^1P x H` mit Gesamtgröße `|E_ab^1P| + |E_ac^1P| + |E_bc^1P| = |H|^2`.
- **Korrektur (K10.3 — Gegenbeispiel zur früher behaupteten Eindeutigkeit):** Die früher behauptete Eindeutigkeit der degenerierten Partition ist **falsch** (und ein entsprechender Beweis in Dokument B §1.1 existiert nicht). **Gegenbeispiel:** Für `|A| = |B| = |C| = 2` zerlege `A = A_1 ⊔ A_2` in zwei Einermengen; die Zylinder zu `E_ab = A_1 × B`, `E_ac = A_2 × C`, `E_bc = ∅` partitionieren `A × B × C` überlappungsfrei, obwohl zwei Familien nichtleer sind und keine `|H|^2` umfasst.
- **Korrektur (K10.3 — Deckel `1/2` und `38/81` `[OFFEN]`):** Auch bei gleichen Paarzahlen in allen drei Familien ist der Deckel `1/2` für die `H_1HH`-Typ-3-Quote im abstrakten Zylindermodell **nicht hergeleitet**. **Gegenrechnung (Heavy-Größe `6`, Gutachten C2):** Zerlegt man jede Heavy-Menge der Größe `6` in zwei Hälften, decken `A_1 B_1`, `A_2 C_1`, `B_2 C_2` disjunkt `3/4` von `H^3`; ergänzt man jede Paarfamilie von `9` auf `12` Paare (davon in der ersten drei Paare aus `A_1 B_2`, die mindestens `9` weitere Tripel neu decken), deckt die Vereinigung mindestens `19/24` von `H^3`, was bei Gesamtpaarzahl `|H|^2` einer Typ-3-Quote pro Geradenpunkt von mindestens `(2/3)(19/24) = 19/36 > 1/2` entspricht.
- **Status:** Ein **quantitatives Überlappungslemma** (das einen Deckel `<= 1/2` ggf. aus zusätzlichen PLS-, Symmetrie- oder Platzierungsbedingungen herleitet) sowie eine Herleitung für die früher genannte Zahl `38/81` sind **`[OFFEN]`**. Unter der *unbewiesenen* Zusatzannahme `HHH`-Cap `<= 1/2` liefert der LP-Solver **`49/27 = 1.814815`** (`Solverwert, nicht zertifiziert`).

### Bedingung 3 — Light-Plane-Bilanz auf `z(a_0)` (`pad(a_0) >= (1/3) q^2` unter Inventarannahmen) & verteiltes `H_2P_a`
Für ein leichtes Symbol `a_0 in A_{L1}`, das einen vollen Block `H_2P_a(a_0; B_H, C_H)` auf `z*` trägt:
- Auf der Light-Ebene `z(a_0)` werden `q` volle Zeilen (`q^2` Punkte) mit `a = a_0` benötigt. Ein voller Block auf `z*` deckt zwar die `a_0 × B_H`- und `a_0 × C_H`-Paare sowie die `a_0 × B_H × C_H`-Tripel dort ab, *verbietet* ihre erneute Verwendung auf `z(a_0)` für sich genommen aber nicht.
- **Bedingte Bilanz (K10.4):** Unter den drei expliziten **Inventarannahmen** — (1) bereits anderweitig verbuchte Vertreter stehen für `z(a_0)` nicht erneut zur Verfügung, (2) keine `3P`-Geraden mit `>= 2` Light-Symbolen sind zugelassen, (3) außer den höchstens `(2/3) q` `1P_LL`-Zeilen (`a_0 × B_L` und `a_0 × C_L`) ist kein weiteres budgetiertes Material für `z(a_0)` vorhanden — fehlen auf `z(a_0)` mindestens `q^2 - (2q/3) q = (1/3) q^2` Punkte (`pad(a_0) >= q^2 / 3`).
- **Reichweite & offenes Lemma:** Ein allgemeines **Inventar- und Kostenlemma**, das diese Annahmen für die beanspruchte Familie herleitet und Doppelverrechnung ausschließt, ist **`[OFFEN]`**. Ein einzelner solcher Block erzwingt nach dieser Bilanz `Omega(q^2)` (nicht `Omega(q^3)`); `Omega(q^3)` entsteht erst bei `Omega(q)` betroffenen Ownern. Nimmt man diese Bilanzbedingung ins zeilen-gekoppelte LP auf, liefert der Solver **`49/27 = 1.814815` (`H_2P_vol = 0`)** (`Solverwert, nicht zertifiziert`).
- **Verteilung von `H_2P_a` über Zeilen `y = u` auf `z(a_0)` (K10.4 — Korrektur der Einzelpaar-Aussage):**
  - Für ein **festes** Paar `(a_0, c_v)` ist die frühere Behauptung, dass *jedes* `alpha != 0` ausfällt, **falsch**. **Gegenbeispiel (`q = 7`, Gutachten C3):** Bei Blockbreite `5` und `v = 0` ergibt sich `y(x) = (0, 4, 3, 2, 1, 0, 4)`; für `alpha = -1` ist `x - y(x) mod 7 = (0, 4, 6, 1, 3, 5, 2)` eine Permutation, sodass `Typ 2` für diese Normale und dieses Paar erfüllt ist.
  - Was Teil 3 von `scripts/phase9_m3_h2plhh.py` tatsächlich misst, ist die **über alle `c_v in C_H` aggregierte** Ausfallrate für die konkrete Zyklenplatzierung: Für `q in {7, 8, 9, 11, 13}` fehlen über alle `c_v in C_H` zusammen bei `q - 1` von `q` Steigungen `alpha` Werte (`6/7, 7/8, 8/9, 10/11, 12/13` Normalen mit `68..408` fehlenden `(c_v, val)`-Tupeln). Ein allgemeiner Beweis für alle Primzahlpotenzen (bei denen Restklassenbeschriftung nicht mit Körperarithmetik gleichgesetzt werden darf) fehlt; ein `tspec`-Ausfall folgt zudem erst, wenn eine fehlerhafte Normale tatsächlich in `N_2^{(t)}` liegt.

### Zusammenfassung der Rational-LP-Solverreihe (`scripts/phase9_m3_h2plhh.py` Teil 1 — alle zeilen-gekoppelten Werte: `Solverwert, nicht zertifiziert`)

| LP-Variante | Solverwert (`Fraction`) | Dezimalwert | `H_2P_vol` | Einordnung / Belegart |
|---|---:|---:|---:|---|
| Aggregat `LP_2P` (ohne Zeilenkopplung) | `1885/1107` | `1.702800` | `4/369` | Lösung im zeilen-gekoppelten LP nicht zulässig (`Solverwert, nicht zertifiziert`) |
| **Zeilen-gekoppelt frei (`allow_3p_ll = True`)** | **`46/27`** | `1.703704` | **`0`** | Aggregat-Lösung `1885/1107` nicht zulässig (`Solverwert, nicht zertifiziert`) |
| Aggregat `LP_2P_no3PLL` (ohne Zeilenkopplung) | `143/81` | `1.765432` | `4/27` | Lösung im zeilen-gekoppelten LP nicht zulässig (`Solverwert, nicht zertifiziert`) |
| **Zeilen-gekoppelt `no-3P-LL` (Bedingung 1)** | **`1879/1053`** | `1.784425` | `56/351` | `+20/1053 ≈ +0.0190 q^3` (`f_2 + f_half`; `Solverwert, nicht zertifiziert`) |
| **Zeilen-gekoppelt `no-3P-LL`, nur `s = 1/3` (`f_half`)** | **`49/27`** | `1.814815` | `16/81` | Kein niedrigerer Zielwert als `49/27` (`Solverwert, nicht zertifiziert`) |
| **Zeilen-gekoppelt `no-3P-LL` + `HHH`-Cap `1/2` (Bed. 2)** | **`49/27`** | `1.814815` | `4/27` | Unter unbewiesener Annahme Cap `<= 1/2` `[OFFEN]` (`Solverwert, nicht zertifiziert`) |
| **Zeilen-gekoppelt `no-3P-LL` + Light-Pad-Bilanz (Bed. 3)** | **`49/27`** | `1.814815` | **`0`** | Unter Inventarannahmen `[OFFEN]` (`Solverwert, nicht zertifiziert`) |

---

## 3. AP 1.2 & AP 2: Empirische Verifikation (`q = 7..25`, `scripts/phase9_m3_h2plhh.py`)

Messwerte des deterministischen `H_2P_L_HH`-Prototyps vor Schließung (`skel`, `skel_miss = (Typ0, Typ1, Typ2, Typ3)`) und nach deterministischer Schließung auf `check_m3 = 0` (`q <= 13`) bzw. `suff = 0` (`q = 16..25`), im direkten Vergleich zu `143/81 q^3`, `49/27 q^3`, deterministischem `k`-Block (`scripts/phase9_m3_cyclic_opt.py`) und bisherigem PAWS-Bestwert. *(Hinweis zu den Spalten: `2P` und `pad` sind bereits in `skel` enthalten; zudem wird ein Teil `used_u_light` der Spalte `uLHH+uHHH` bereits in ungematchten Light-Slots innerhalb von `skel` verbucht, sodass `Closed m = skel + (uLHH + uHHH - used_u_light) + exh` gilt.)*

| `q` | Variante (`r_LP = max(1, round(2q/27))`) | `skel` (`skel/q^3`) | `skel_miss` (`T0,T1,T2,T3`) | **Closed `m`** (`m/q^3`) | `2P` (in `skel`) | `pad` (in `skel`) | `uLHH+uHHH` (gesamt) | `exh` | `143/81 q^3` | Det `k`-Block | PAWS Best |
|---:|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `7` | `r2p=0` (Kontrolle) | `553` (`1.6122`) | `(0, 3204, 0, 81)` | `654` (`1.9067`) | `0` | `0` | `54+27` | `20` | `605.5` | `613` | **`607`** |
| `7` | `r2p=1 full s=2/3 (pair2)` | `693` (`2.0204`) | `(0, 802, 0, 39)` | `734` (`2.1399`) | `105` | **`96`** | `27+21` | `2` | `605.5` | `613` | **`607`** |
| `7` | `r2p=1 half s=1/3 (disj)` | `609` (`1.7755`) | `(0, 1813, 0, 65)` | `677` (`1.9738`) | `56` | `16` | `52+32` | `3` | `605.5` | `613` | **`607`** |
| `8` | `r2p=0` (Kontrolle) | `848` (`1.6562`) | `(0, 5826, 0, 112)` | `997` (`1.9473`) | `0` | `0` | `83+29` | `37` | `903.9` | `932` | **`914`** |
| `8` | `r2p=1 full s=2/3 (pair2)` | `1024` (`2.0000`) | `(0, 1605, 0, 66)` | `1090` (`2.1289`) | `144` | **`122`** | `47+25` | `0` | `903.9` | `932` | **`914`** |
| `8` | `r2p=1 half s=1/3 (disj)` | `920` (`1.7969`) | `(0, 2545, 0, 85)` | `1011` (`1.9746`) | `72` | `18` | `77+30` | `6` | `903.9` | `932` | **`914`** |
| `9` | `r2p=0` (Kontrolle) | `1179` (`1.6173`) | `(0, 11730, 0, 194)` | `1406` (`1.9287`) | `0` | `0` | `128+66` | `33` | `1287.0` | `1326` | **`1319`** |
| `9` | `r2p=1 full s=2/3 (pair2)` | `1404` (`1.9259`) | `(0, 5420, 0, 110)` | `1519` (`2.0837`) | `180` | **`140`** | `73+50` | `5` | `1287.0` | `1326` | **`1319`** |
| `9` | `r2p=1 half s=1/3 (disj)` | `1260` (`1.7284`) | `(0, 7287, 0, 147)` | `1413` (`1.9383`) | `90` | `11` | `112+60` | `6` | `1287.0` | `1326` | **`1319`** |
| `11` | `r2p=1 full s=2/3 (pair2)` | `2398` (`1.8017`) | `(0, 20089, 0, 254)` | `2691` (`2.0218`) | `264` | **`186`** | `198+101` | `39` | `2349.8` | `2425` | **`2417`** |
| `11` | `r2p=1 half s=1/3 (disj)` | `2288` (`1.7190`) | `(0, 19879, 0, 266)` | `2599` (`1.9527`) | `132` | `12` | `231+89` | `45` | `2349.8` | `2425` | **`2417`** |
| `13` | `r2p=1 full s=2/3 (pair2)` | `3861` (`1.7574`) | `(0, 48178, 0, 458)` | `4364` (`1.9863`) | `351` | **`254`** | `378+177` | `45` | `3878.7` | `4035` | **`4026`** |
| `13` | `r2p=1 full s=2/3 (single)` | `3861` (`1.7574`) | `(0, 56227, 0, 458)` | `4461` (`2.0305`) | `351` | **`254`** | `378+177` | **`142`** | `3878.7` | `4035` | **`4026`** |
| `13` | `r2p=1 half s=1/3 (disj)` | `3731` (`1.6982`) | `(0, 49451, 0, 473)` | `4286` (`1.9508`) | `182` | `12` | `416+162` | `82` | `3878.7` | `4035` | **`4026`** |
| `16` | `r2p=1 full s=2/3 (pair2)` | `7072` (`1.7266`) | — (`suff`-Check) | `8155` (`1.9910`) | `528` | **`368`** | `768+316` | `159` | `7231.2` | **`7595`** | — |
| `17` | `r2p=1 full s=2/3 (pair2)` | `8432` (`1.7163`) | — (`suff`-Check) | `9759` (`1.9864`) | `612` | **`400`** | `922+385` | `147` | `8673.6` | **`9114`** | — |
| `19` | `r2p=1 full s=2/3 (pair2)` | `11685` (`1.7036`) | — (`suff`-Check) | `13515` (`1.9704`) | `741` | **`502`** | `1365+526` | `178` | `12109.1` | **`12848`** | — |
| `23` | `r2p=2 full s=2/3 (pair2)` | `21666` (`1.7807`) | — (`suff`-Check) | `24373` (`2.0032`) | `2208` | **`1543`** | `2190+968` | `53` | `21480.0` | **`22849`** | — |
| `25` | `r2p=2 full s=2/3 (pair2)` | `27525` (`1.7616`) | — (`suff`-Check) | `31373` (`2.0079`) | `2550` | **`1786`** | `2988+1226` | `398` | `27584.9` | **`29108`** | — |
| `25` | `r2p=2 half s=1/3 (disj)` | `26600` (`1.7024`) | — (`suff`-Check) | `30965` (`1.9818`) | `1300` | `126` | `3229+1075` | `760` | `27584.9` | **`29108`** | — |

**Empirische Bilanz & Auslösung des Abbruchkriteriums (AP 2.3; korrigiert gemäß K10.5):**
1. Bei `q = 25` (`pair2`) liegt das ungeschlossene Skelett mit `27525 = 1,7616 q^3` numerisch nahe am Aggregat-LP-Wert `143 · 25^3 / 81 = 27584,88` (`-59,9`, **nicht** exakt gleich). Die Spalten der Tabelle überschneiden sich dabei wie folgt (direkt nachgerechnet in `scripts/phase9_m3_h2plhh.py`): `skel = 27525` enthält bereits `2P = 2550`, `pad = 1786` sowie `used_u_light = 764` der insgesamt `uLHH + uHHH = 2988 + 1226 = 4214` ungedeckten Tripel (die in ungematchte Light-Slots gelegt wurden). Bei der Schließung kommen daher genau `rem_u = 4214 - 764 = 3450` verbleibende `U`-Tripel sowie `exh = 398` hinzu (`27525 + 3450 + 398 = 31373`; analog bei `single`: `exh = 1232 -> 27525 + 3450 + 1232 = 32207`). Die naive Summe `27525 + 4214 + 398 = 32137` zählt die `764` bereits in `skel` enthaltenen `U`-Tripel doppelt; die Kennzahlen `pad`, `uLHH+uHHH` und `exh` sind somit **keine** drei voneinander getrennten, summierbaren Zusatzkosten.
2. Ungeachtet dieser Spaltenüberschneidung bleibt der geschlossene `H_2P_L_HH`-Prototyp (`check_m3 = 0` für `q <= 13`, `suff = 0` für `q = 16..25`) mit `1,94–2,14 q^3` für alle `10` geprüften Ordnungen `q in {7, 8, 9, 11, 13, 16, 17, 19, 23, 25}` deutlich oberhalb des deterministischen `k`-Block-Konstruktors (Rohformel `15/8 = 1,875 q^3` für `4 | q`) und der bestehenden PAWS-Bestwerte (`607, 914, 1319, 2417, 4026`).
3. Gemäß AP 2.3 wurde daher sauber abgebrochen (kein PAWS-Warmstart auf schlechteren `H_2P_L_HH`-Seeds, keine unnötigen Dual-Verify-Läufe in AP 3).

---

## 4. Reproduzierbarkeit

```bash
python3 scripts/phase9_m3_h2plhh.py --qs 7,8,9,11,13,16,17,19,23,25 --check-m3-max 13
```
