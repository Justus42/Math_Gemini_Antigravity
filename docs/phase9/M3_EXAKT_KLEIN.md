# M3-EXAKT-KLEIN: Exaktes Minimum $m_3(q)$ im Modell $M_3$ für kleine $q$ (`docs/phase9/M3_EXAKT_KLEIN.md`)

- **Datum/Phase:** 02.12.2026, Phase 9 (`M_3(R_3)`, $k = q + 3$). Lauf-ID `M3-EXAKT-KLEIN`. Branch `gemini/m3-exakt-klein` (Basis `main @ 6b15154`). Gegenlesung durch Claude vorgesehen.
- **Ziel:** Exaktes Minimum $m_3(q) = \min |R_3|$ im 3D-Modell $M_3(R_3)$ ($k = q + 3$, Modus `full-bg3`, Prüfer [`scripts/phase9_m3_lift.py`](../../scripts/phase9_m3_lift.py) `--check-m3 --mode full-bg3`) für $q = 3$ (Budget 30 min); danach Schritt 3 für $q = 4$ nur, falls $q = 3$ mit `OPTIMAL` abgeschlossen wird.
- **Vergleichswerte:**
  - $q = 3$, `full-bg3`: gemergte Obergrenze $m = 43$ ([`data/phase9_m3/R3_q3_fullbg3_m43.txt`](../../data/phase9_m3/R3_q3_fullbg3_m43.txt), SHA-256 `453457d0e3df5080d8e2ae9a798581e227715224215881fcb6cb411218bd67ab`); Ebenenschnitt-Vergleich $q \cdot m_2(3) = 3 \cdot 12 = 36$.
  - $q = 4$: Vergleich $q \cdot m_2(4) = 4 \cdot 22 = 88$; Obergrenzen getrennt nach Modus (siehe §1).
- **Hardware & Werkzeuge:** Linux x86-64, Intel Xeon @ 2,30 GHz, 2 vCPU (2 Kerne), Python 3.12.16.
  - **Umgebungshinweis zu OR-Tools:** Auf der Remote-VM ist `ortools` nicht vorinstalliert, und `pypi.org` sowie Ubuntu-APT-Mirrors sind in der Netzwerk-Sandbox nicht auflösbar (`NameResolutionError`). Die CP-SAT-Formulierung liegt vollständig unter [`scripts/p9exakt/m3_exakt.py`](../../scripts/p9exakt/m3_exakt.py) (inkl. `drycheck`-Prüfung aller Klauseln und Zusatzbedingungen gegen `phase9_m3_lift.py`). Für die exakten Läufe wurden die über GitHub gebauten Open-Source-Löser **CaDiCaL 3.1.0** + **`drat-trim`** (DRAT-Zertifizierung jedes UNSAT-Teilschritts) sowie **HiGHS 1.16.0** (LP/MILP-Kontrolle) verwendet.
  - Durchsatzangabe in `moves/sec` entfällt bei SAT/MILP (analog [`LIN2D_Q9_EXAKT.md`](../p8rest/LIN2D_Q9_EXAKT.md)).

---

## 1. Repo-Prüfung (Schritt 1) und vollständiger Befund zu $q = 4$

1. **Ist $m_3(3)$ bereits exakt bekannt?** **Nein.** Im Repo lag für $q = 3$, `full-bg3` bisher nur die heuristisch gefundene Obergrenze $m = 43$ (`P9-2-43`, PAWS, 1,98 s, [`M3_3D_PILOT_LOG.md`](M3_3D_PILOT_LOG.md)) vor. Heuristische Läufe für $m = 42, 41, 40, 38$ (PAWS/SA, 10–30 s) endeten in `TIMEOUT` (bestes `unc = 2` bei $m = 42$, [`M3_STRUKTURANALYSE.md`](M3_STRUKTURANALYSE.md) §2.4). Die zuvor dokumentierten Untergrenzen im Repo (`M3 Schranke S` für $q \ge 4$ und `M3 Aussage P` für Primzahlen $p \ge 11$ in `tspec T = 4`, [`M3_UNTERGRENZE_codex.md`](../extern/M3_UNTERGRENZE_codex.md) §§5–6) deckten $q = 3$ nicht ab. (Hinweis: In [`docs/ANSAETZE.md`](../ANSAETZE.md) existieren `M3`, `M3-TSPEC`, `M3-BAER`, `M3-H2PLHH`, `SOL-3` und `LIN-2D`; `LIN-3D` liegt im offenen PR `#115`.)
2. **Vollständiger Befund zu $q = 4$:** Die in [`data/INDEX.csv`](../../data/INDEX.csv) (Zeile 119) geführte Liste [`data/phase9_m3/R3_q4_t4_tspec_m105.txt`](../../data/phase9_m3/R3_q4_t4_tspec_m105.txt) ($m = 105$, SHA-256 `bbdfba28faa1a2b6adeb9d17308d6a941d7c030e27da379ccb0df136c0546fbd`) gilt **ausschließlich im Modus `tspec --t 4`** ($|D_1| = 4, |N_2| = 6$, `total_missing = 0`). Im Modus **`full-bg3`** ($|D_1| = 16, |N_2| = 16$) ist sie **ungültig**:
   ```
   M_3(full-bg3) q=4 m=105 |D1|=16 |N2|=16 | Typ0=0 Typ1=135 (fail_sets=36) Typ2=224 (fail_sets=30) Typ3=0 | total_missing=359
   ```
   (bereits als Negativkontrolle in [`M3_TSPEC_MESSUNG.md`](M3_TSPEC_MESSUNG.md) Z. 43 vermerkt). Eine auf `main` gemergte `full-bg3`-Liste für $q = 4$ existiert im Repo bisher nicht; als `full-bg3`-Obergrenze liefert `LIN-3D` (PR `#115`, `data/phase9_linear3d/R3_q4_lin_m160.txt`) den Wert $m = 160$. (Zudem existiert für $q = 3$ kein Lift mit $T = 4$, da $3 \le t \le q$ gilt; die Modellbedingung `full-bg3` selbst ist $t$-unabhängig.)

---

## 2. Modellformulierung und schriftliche Begründung aller Zusatzbedingungen

### 2.1 Grundmodell (exakt wie in `phase9_m3_lift.py`)

Variablen sind $x_{c_0, c_1, c_2, a, b, c} \in \{0, 1\}$ für alle $q^6$ Tupel in $\mathbb{F}_q^6$ (`729` für $q = 3$, `4.096` für $q = 4$). Doppelte 6-Tupel einer Multimenge tragen zu keiner der rein existentiellen Bedingungen Typ 0–3 neu bei und können ohne Vergrößerung von $|R_3|$ gestrichen werden; das Minimum über Multimengen stimmt daher mit dem Minimum über Mengen $R_3 \subseteq \mathbb{F}_q^6$ überein.

Alle vier Typen werden in [`scripts/p9exakt/m3_exakt.py`](../../scripts/p9exakt/m3_exakt.py) (`build_covering_specs`) direkt aus `FieldOps(q)` und `directions_and_normals(ops, mode, t)` von [`scripts/phase9_m3_lift.py`](../../scripts/phase9_m3_lift.py) erzeugt (für $q = 3$, `full-bg3`: `27` Typ-0-, `729` Typ-1-, `729` Typ-2-, `27` Typ-3-Klauseln = `1.512` Klauseln). Optionale Punkt-Trägervariablen $y_1[u, s, p] \Leftrightarrow \bigvee_{\text{übrige 2 Symbole}} x_{p, \dots}$ und Paar-Trägervariablen $y_2[u_1, u_2, s_1, s_2, p] \Rightarrow \bigvee_{\text{drittes Symbol}} x_{p, \dots}$ sind rein äquivalenz- bzw. erfüllbarkeitserhaltende Hilfsvariablen.

### 2.2 Symmetriegruppe von `M_3(full-bg3)`

**Satz 1 (Erlaubte Symmetrien).** Die Bedingungen Typ 0–3 im Modus `full-bg3` bleiben für jede Primzahlpotenz $q$ invariant unter:
1. unabhängigen Symbolumbenennungen $S_q^3$ in den drei Zusatzspalten $a, b, c$,
2. Spaltenpermutationen $S_3$ der drei Zusatzspalten $(a, b, c)$,
3. der affinen Gruppe $G = \mathbb{F}_q^3 \rtimes B_3(\mathbb{F}_q)$ auf den Koeffizientenpunkten $(c_0, c_1, c_2)$ mit $T(v) = M v + t$, wobei $t \in \mathbb{F}_q^3$ und $M \in B_3(\mathbb{F}_q)$ eine invertierbare obere Dreiecksmatrix mit Diagonale $(\lambda_0, \lambda_1, \lambda_2) \in (\mathbb{F}_q^\times)^3$ und Nebendiagonaleinträgen $u_{01}, u_{02}, u_{12} \in \mathbb{F}_q$ ist (für $q = 3$: $|G| = 27 \cdot 2^3 \cdot 3^3 = 5.832$).

**Beweis.** Translationen $t$ permutieren Punkte, verschieben je Richtung $(v, w, 1)$ die Zielpaare $(p_0, p_1)$ um $(t_0 - v t_2, t_1 - w t_2)$ und je Normale $(1, \alpha, \beta)$ die Werte $h$ um $t_0 + \alpha t_1 + \beta t_2$. Für $M \in B_3(\mathbb{F}_q)$ gilt:
- Typ 0: $M$ ist bijektiv auf $\mathbb{F}_q^3$.
- Typ 1: $M (v, w, 1)^T = \lambda_2 (v', w', 1)^T$ mit $w' = (\lambda_1 w + u_{12})/\lambda_2$ und $v' = (\lambda_0 v + u_{01} w + u_{02})/\lambda_2$. Da $\lambda_0, \lambda_1, \lambda_2 \ne 0$, ist $(v, w) \mapsto (v', w')$ eine Bijektion auf $D_1^{\mathrm{full}} = \mathbb{F}_q^2$; Geraden der Richtung $(v, w, 1)$ gehen bijektiv auf Geraden der Richtung $(v', w', 1)$ über.
- Typ 2: $c_0' + \alpha' c_1' + \beta' c_2' = \lambda_0 (c_0 + \alpha c_1 + \beta c_2)$ mit $\alpha = (u_{01} + \alpha' \lambda_1)/\lambda_0$ und $\beta = (u_{02} + \alpha' u_{12} + \beta' \lambda_2)/\lambda_0$. Da $\lambda_0, \lambda_1, \lambda_2 \ne 0$, ist $(\alpha', \beta') \mapsto (\alpha, \beta)$ eine Bijektion auf $N_2^{\mathrm{full}} = \mathbb{F}_q^2$.
- Typ 3: $(a, b, c)$ bleibt unverändert. $\square$

### 2.3 Gültigkeit des Ebenenschnitts (`--plane-lb`) für JEDE gültige `full-bg3`-Liste

**Satz 2 (Ebenenschnitt in `full-bg3`).** Für jede Primzahlpotenz $q \ge 2$, jede gültige `full-bg3`-Liste $R_3 \subseteq \mathbb{F}_q^6$ und jede der $q^3$ Ebenen
$$E_{\alpha, \beta, h} = \{(c_0, c_1, c_2) \in \mathbb{F}_q^3 : c_0 + \alpha c_1 + \beta c_2 = h\} \qquad (\alpha, \beta, h \in \mathbb{F}_q)$$
definiert die Projektion $(c_0, c_1, c_2, a, b, c) \mapsto (c_1, c_2, a, b, c)$ eine bijektive Abbildung von $R_3 \cap (E_{\alpha, \beta, h} \times \mathbb{F}_q^3)$ auf eine Teilmenge $R' \subseteq \mathbb{F}_q^5$ derselben Mächtigkeit und mit **identischen Punktmultiplizitäten** $m'(c_1, c_2) = m(h - \alpha c_1 - \beta c_2, c_1, c_2)$, die im 2D-Modell $M(R')$ alle Bedingungen für **alle drei** Zusatzspalten $(a, b, c)$ gleichzeitig erfüllt.

**Beweis.** Auf $E_{\alpha, \beta, h}$ ist $c_0 = h - \alpha c_1 - \beta c_2$ eindeutig durch $(c_1, c_2)$ bestimmt, daher ist die Projektion injektiv und erhält Punktmultiplizitäten.
1. *2D-Typ 0:* Für jedes $(c_1, c_2) \in \mathbb{F}_q^2$ liefert 3D-Typ 0 einen Vertreter am Punkt $(h - \alpha c_1 - \beta c_2, c_1, c_2) \in E_{\alpha, \beta, h}$.
2. *2D-Typ 2:* Für jedes Paar $\{u_1, u_2\} \subset \{a, b, c\}$ und jedes $(s_1, s_2) \in \mathbb{F}_q^2$ liefert 3D-Typ 2 mit der Normalen $(1, \alpha, \beta) \in N_2^{\mathrm{full}}$ einen Vertreter in $R_3$ mit $(u_1, u_2) = (s_1, s_2)$ und $c_0 + \alpha c_1 + \beta c_2 = h$, also in $R'$.
3. *2D-Typ 1:* Für jedes $u \in \{a, b, c\}$, $s \in \mathbb{F}_q$, jede Steigung $\gamma \in \mathbb{F}_q$ und jeden Achsenabschnitt $p_1 \in \mathbb{F}_q$ setze $w = -\gamma$, $v = \alpha \gamma - \beta$ und $p_0 = h - \alpha p_1$. Da $(v, w) \in D_1^{\mathrm{full}} = \mathbb{F}_q^2$, liefert 3D-Typ 1 einen Vertreter $(c_0, c_1, c_2, a, b, c) \in R_3$ mit $u = s$, $c_0 - v c_2 = p_0$ und $c_1 - w c_2 = p_1$. Dann gilt $c_1 + \gamma c_2 = p_1$ sowie
$$c_0 + \alpha c_1 + \beta c_2 = (p_0 + v c_2) + \alpha(p_1 + w c_2) + \beta c_2 = (p_0 + \alpha p_1) + (v + \alpha w + \beta) c_2 = h,$$
also liegt der Zeuge in $E_{\alpha, \beta, h}$ und seine Projektion in $R'$. $\square$

**Folgerung für $q = 3$ (2D-3-Spalten-Klassifikation).** Sei $m_{2,3}(3)$ das Minimum einer solchen 2D-3-Spalten-Liste über $\mathbb{F}_3$.
- Elementar (und unabhängig durch [`scripts/p9exakt/check_m23_q3.py`](../../scripts/p9exakt/check_m23_q3.py) sowie DRAT-verifiziert durch [`scripts/p9exakt/prove_2d_q3.py`](../../scripts/p9exakt/prove_2d_q3.py)): Es gibt keine 2D-3-Spalten-Liste der Größe $12$ (alle 7 Multiplizitätsbahnen mod $\mathrm{AG}(2,3)$-Symmetriegruppe der Ordnung 108 sind unlösbar; Positivkontrolle: 36 gültige 2-Spalten-Paare der Größe 12). Somit gilt **$m_{2,3}(3) \ge 13$**, also für **jede** gültige `full-bg3`-Liste $R_3$ über $\mathbb{F}_3$:
$$|R_3 \cap E_{\alpha, \beta, h}| \ge 13 \quad \forall (\alpha, \beta, h) \in \mathbb{F}_3^3 \qquad \text{und damit sofort} \qquad m_3(3) \ge 3 \cdot 13 = 39.$$
- Bei Größe $13$ klassifiziert [`scripts/p9exakt/prove_2d_q3.py`](../../scripts/p9exakt/prove_2d_q3.py) alle 14 Multiplizitätsbahnen vollständig: genau **5 Bahnen** sind `DRAT_VERIFIED UNSAT`, genau **9 Bahnen** sind `SAT` (Menge `SAT_13`). Nach Satz 2 muss jede 13er-Ebene $E_{\alpha, \beta, h}$ von $R_3$ ein Multiplizitätsprofil aus `SAT_13` besitzen.

### 2.4 Doppelzähl-Identität für $x$-Geraden ($q = 3$)

**Satz 3 ($x$-Geraden-Spannweite).** Für jede gültige `full-bg3`-Liste $R_3$ über $\mathbb{F}_3$ der Größe $M = |R_3|$ sei $m(x, y, z)$ die Punktmultiplizität und $L(y, z) = \sum_{x \in \mathbb{F}_3} m(x, y, z)$. Dann gilt für jeden Punkt $(x, y, z) \in \mathbb{F}_3^3$:
$$L(y, z) - 3 m(x, y, z) \le M - 39.$$

**Beweis.** Summiere $|R_3 \cap E_{\alpha, \beta, x + \alpha y + \beta z}| \ge 13$ über alle 9 Paare $(\alpha, \beta) \in \mathbb{F}_3^2$. Der Punkt $(x, y, z)$ liegt in allen 9 Ebenen; Punkte $(x', y, z)$ mit $x' \ne x$ liegen in 0 dieser Ebenen; jeder Punkt $(x', y', z')$ mit $(y', z') \ne (y, z)$ erfüllt $\alpha(y'-y) + \beta(z'-z) = x - x'$ für genau 3 Paare $(\alpha, \beta) \in \mathbb{F}_3^2$. Somit
$$9 \cdot 13 \le 9 m(x, y, z) + 3\big(M - L(y, z)\big) \iff L(y, z) - 3 m(x, y, z) \le M - 39. \quad \square$$

### 2.5 Gültigkeit des 3D-Schichtlemmas (`--layer-bound`) und der Einzelklassenschranke (`--class-lb`)

1. **Algebraisches 3D-Schichtlemma (alle $q \ge 3$):** Sei $A_{u, s} \subseteq \mathbb{F}_q^3$ der Punktträger einer Symbolklasse ($u \in \{a, b, c\}$, $s \in \mathbb{F}_q$). Enthält $A_{u, s}$ keine volle horizontale Ebene $H_z = \{c_2 = z\}$, existiert auf jeder Schicht $z$ ein Fehlpunkt $P_z \in H_z \setminus A_{u, s}$. Die $q^2$ Geraden $P_z + t(v, w, 1)$ ($(v, w) \in D_1^{\mathrm{full}}$) sind außerhalb $H_z$ paarweise disjunkt und treffen $A_{u, s} \setminus H_z$ je mindestens einmal ([`M3_UNTERGRENZE_codex.md`](../extern/M3_UNTERGRENZE_codex.md) §1). Daher $|A_{u, s} \cap H_z| \le |A_{u, s}| - q^2$ für alle $z$; Summieren über $z \in \mathbb{F}_q$ liefert $|A_{u, s}| \ge \lceil q^3 / (q - 1) \rceil = q^2 + q + 2$ (`14` für $q = 3$, `22` für $q = 4$).
2. **DRAT-verschärfte Einzelklassen-Lemmata für $q = 3$ ([`scripts/p9exakt/prove_lemmas_q3.py`](../../scripts/p9exakt/prove_lemmas_q3.py)):**
   - **Lemma A:** Jede Einzelklasse $R_{u, s} = \{r \in R_3 : r_u = s\}$ erfüllt für sich Typ 1 ($u = s$), Typ 2 für beide Paare mit $u$ sowie Typ 3 für alle 9 Paare der übrigen zwei Spalten. Die Formel $|R_{u, s}| \le 11$ ist `UNSAT` (CaDiCaL 40,33 s, `drat-trim`: **`s VERIFIED`**); Positivkontrolle $|R_{u, s}| \le 12$: `SAT` (0,64 s). Somit gilt **$n_u(s) \ge 12$** für jede gültige Liste.
   - **Lemma B:** Jeder Punktträger $A \subseteq \mathbb{F}_3^3$, der alle 81 Geraden der Richtungen $(v, w, 1)$ trifft und keine volle horizontale Ebene $H_z$ enthält, hat **$|A| \ge 15$** (Formel $|A| \le 14$: `UNSAT` in 0,051 s, `drat-trim`: **`s VERIFIED`**; Positivkontrolle $|A| \le 15$: `SAT` in 0,005 s).
3. **Folgerung (kanonische 2-Ebenen-Zerlegung für $M \le 41$):** Nach Lemma A und Lemma B hat für jede gültige Liste mit $|R_3| \le 41$ jede Spalte $u \in \{a, b, c\}$ mindestens $h_u \ge 2$ Symbole mit voller horizontaler Ebene $H_z$ (denn $h_u \le 1$ erzwingt $|R_3| \ge 12 + 15 + 15 = 42 > 41$). Da $|R_3 \cap H_z| \ge 9 \cdot \max(k_a(z), k_b(z), k_c(z), 1)$ gilt, kann keine Schicht 3 Symbole derselben Spalte tragen ($27 + 9 + 9 = 45 > 41$) und höchstens eine Schicht 2 Symbole derselben Spalte ($18 + 18 + 9 = 45 > 41$). Wählt man je Spalte $u$ nach der **kanonischen Paarwahlregel** zwei horizontale Symbole auf verschiedenen Schichten $(z_0 < z_1)$, sobald solche existieren, und nur andernfalls zwei horizontale Symbole auf derselben Schicht $(z, z)$, so gilt im Fall $(z, z)$ zwingend:
   - Schicht $H_z$ hat an allen 9 Punkten Multiplizität $\ge 2$,
   - das dritte Symbol $s = 2$ enthält **keine** volle horizontale Ebene $H_0, H_1, H_2$ und erfüllt nach Lemma B $|A_{u, 2}| \ge 15$,
   - die beiden Symbole $0$ und $1$ derselben Schicht $H_z$ sind frei vertauschbar (also o. B. d. A. $y_1[u, 1, (0,0,0)] \Rightarrow y_1[u, 0, (0,0,0)]$).

---

## 3. Positiv- und Negativkontrollen (Gate 0)

1. **Prüfer- und Verifier-Integrität:**
   - `sha256sum -c verifiers/SHA256SUMS`: `3/3 OK`; `python3 verifiers/test_verifiers.py`: `23/23 PASS`; `git diff main -- verifiers/`: leer.
   - `R3_q3_fullbg3_m43.txt` (`453457d0…67ab`): `phase9_m3_lift.py --check-m3 --mode full-bg3` ergibt `total_missing = 0`; Lift `CA(43; 3, 6, 3)` (SHA-256 `faf07d0975430e6bd728e40511e9f1bf55ed64f207674bbd6a2821757e29866b`) besteht `ca_verify` (rc=0) und `verify_independent.py` (rc=0); Negativkontrolle (42 Zeilen) scheitert bei beiden (rc=1, 4 Lücken).
2. **Modellkontrolle CP-SAT-Skript ([`m3_exakt.py`](../../scripts/p9exakt/m3_exakt.py), `drycheck:` ohne OR-Tools):**
   - `R3_q3_fullbg3_m43.txt` (`SYM=0`, roh und mit `--layer-bound --plane-lb 13`, sowie `--canon-hint` mit `SYM=1`): `miss = (0, 0, 0, 0)`, `ref_match = True`, `extra_fail = 0`, `sym_fail = 0`.
   - Negativkontrollen: `43/43` Einzelzeilen-Streichungen der 43er-Liste haben `total_missing > 0`; `6/6` Zufallslisten ($q = 3, 4$) und `R3_q4_t4_tspec_m105.txt` (`tspec`: `0`, `full-bg3`: `359`) stimmen zu 100 % mit `check_m3` überein.
3. **Totalizer- und Löserkontrollen (CaDiCaL 3.1.0 & HiGHS 1.16.0):**
   - `m3_sat.py 3 selftest`: Totalizer exakt auf allen Bitstrings für $n = 1 \dots 6$ (`PASS`).
   - `m3_sat.py 3 check:R3_q3_fullbg3_m43.txt`: roh (`SYM=0`) `SAT` in 0,03 s (`check_m3 = 0`); mit `--support --layer-bound 14 --plane-lb 13 --plane-ub-all --class-lb 12 --sym 1 --canon` `SAT` in 0,07 s (`check_m3 = 0`).
   - `m3_milp.py 3 check:R3_q3_fullbg3_m43.txt`: roh `Optimal/43` in 0,04 s; mit allen Schnitten & `SYM=1` `Optimal/43` in 0,05 s; LP-Relaxation mit Schnitten: `39,0` in 0,70 s.
   - Freie Suche bei $m = 43$ (ohne Hinweis, `43pat`): CaDiCaL findet in `2,07 s` eine gültige 43er-Liste (`check_m3(full-bg3) = 0`).
   - Positivkontrollen der Hilfslemmata: 2D 2-Spalten Größe 12 (`36` Paare in `check_m23_q3.py`); 2D 3-Spalten Größe 13 (`9` SAT-Bahnen in `prove_2d_q3.py`); Lemma A bei 12 (`SAT` in 0,64 s); Lemma B bei 15 (`SAT` in 0,005 s).

---

## 4. Ergebnisse für $q = 3$, `full-bg3` (Schritt 2)

**Hauptergebnis:**
$$42 \le m_3(3) \le 43 \qquad \big(\text{Status: Schranken, } M \le 41\text{ DRAT-verifiziert unmöglich, } M = 42\text{ offen}\big).$$

Im Vergleich zur Ebenenschnitt-Basis $3 \cdot m_2(3) = 36$ liegt das exakte Minimum mindestens **6 Vertreter höher** ($\ge 42$). Da $q = 3$ innerhalb des 30-Minuten-Budgets nicht vollständig auf `OPTIMAL` ($M = 42$ offen) entschieden wurde, wurde Schritt 3 ($q = 4$) gemäß Auftrag **nicht** begonnen.

### 4.1 Tabellarische Übersicht der Läufe

| Stufe / Lauf | Skript & Einstellung | Instanzen / Fälle | Wall-Clock | Ergebnis | Schranke / Zertifikat |
|---|---|---|---:|---|---|
| 2D 3-Spalten ($m = 12$) | `check_m23_q3.py` (Python) + `prove_2d_q3.py` (CaDiCaL, `S_3^3` an `(0,0)`) | 7 Bahnen | 3,0 s / 3,5 s | `0` Lösungen / **7/7 `UNSAT`** | $m_{2,3}(3) \ge 13$, $m_3(3) \ge 39$ (`DRAT_VERIFIED`) |
| 2D 3-Spalten ($m = 13$) | `prove_2d_q3.py` (CaDiCaL + `drat-trim`) | 14 Bahnen | 1,0 s | **5 `UNSAT`, 9 `SAT`** (`SAT_13`) | 5/5 `DRAT_VERIFIED` |
| Hilfslemmata A & B | `prove_lemmas_q3.py` (CaDiCaL + `drat-trim`) | $n_u(s) \le 11$, non-horiz $\le 14$ | 41,0 s | **2/2 `UNSAT`** (POS 12, 15 `SAT`) | $n_u(s) \ge 12$, non-horiz $\ge 15$ (`DRAT_VERIFIED`) |
| Monolithisch `le:42` | `m3_sat.py` (CaDiCaL, alle Schnitte, 1 Worker) | 1 Formel (`18.257` Var., `80.046` Kl.) | 60,0 s | `UNKNOWN` | — |
| MILP-Probe `min` | `m3_milp.py` (HiGHS 1.16.0, alle Schnitte, 1 Thread) | 1 MILP (`1.008` Var., `4.251` Zeilen) | 120,1 s | `UNKNOWN` (203 Knoten, LP `39,0`) | Dualschranke 39 |
| 10-Bahnen-2-Ebenen `le:41` | `prove_2plane_q3.py` (CaDiCaL, 2 Worker, 40 s/Bahn) | 10 globale Bahnen | 192,4 s | **2/10 `UNSAT`** (Bahnen 3, 4), 8 `UNKNOWN` | 2/2 `DRAT_VERIFIED` |
| **Exakt $M = 39$** | `enum_cubes_q3.cpp` + `prove_cubes_q3.py` / Einzelruns (CaDiCaL + `drat-trim`) | **9** $G$-Bahnen (bzw. 14 ungefiltert) | 153,7 s | **14/14 `UNSAT`** (11 direkt, 3 per 2-Ebenen-Split) | **$m_3(3) \ge 40$** (`DRAT_VERIFIED`) |
| **Exakt $M = 40$** | `prove_m40_q3.py` (2 Worker, 287,6 s) + 3 `(2,2)^3`-Teilfälle mit Non-Horiz (3,1 s) | **43** $G$-Bahnen ($S = 11, 12$: 0 Würfel) | 290,8 s | **43/43 `UNSAT`** (14 direkt, 29 per 2-Ebenen-Split) | **$m_3(3) \ge 41$** (`DRAT_VERIFIED`) |
| **Exakt $M = 41$** | `enum_cubes_q3.cpp` (0,3 s) + `prove_cubes_q3.py` (2 Worker, `--direct-timeout 1.5`, `--sub-timeout 25..45`) | **262** $G$-Bahnen (227 ohne + 35 mit Doppelschicht) | ~1.404 s (3 Teilblöcke `0..220`, `221..250`, `251..261`) | **262/262 `UNSAT`** (0 Timeouts, 0 SAT) | **$m_3(3) \ge 42$** (`DRAT_VERIFIED`) |
| Vorab-Zählung $M = 42$ | `enum_cubes_q3.cpp 42` | **1.404** $G$-Bahnen (1.259 ohne + 145 mit Doppelschicht) | 1,2 s | nur gezählt, nicht gelöst (Budget erschöpft) | $M = 42$ offen |

*(Zusätzliche kurze Vorversuche/Benchmarks während der Modellentwicklung: `m3_sat`-Falltests `43pat`/`hvy2`/`all012` ~219 s, PAWS-Gegenprobe `m=42` 15 s mit `best_unc = 2`, globaler 30-s-Test $M=39$. Summe der reinen Beweiskette $M \le 41$ inkl. 2D/Lemmata: ~1.895 s; davon `M = 41` ~1.404 s auf 2 Kernen. Reproduktion: 0 s separat, Erstlauf = Gesamtzeit.)*

### 4.2 Belegart

- **Untere Schranke $m_3(3) \ge 42$:** **Rechnung mit DRAT-Zertifikat + Argument (noch nicht gegengelesen).** Jeder einzelne SAT-Refutationsschritt (2D Größe 12: 7/7; 2D Größe 13 Ausschluss: 5/5; Lemma A & B: 2/2; $M = 39$: alle Bahnen; $M = 40$: 43/43; $M = 41$: 262/262) lieferte CaDiCaL-Exit 20 (`UNSAT`) und bestand `drat-trim` mit `s VERIFIED`. Die Gültigkeit der Gesamtaussage hängt an den schriftlich begründeten Reduktionen in §2 (Sätze 1–3, kanonische 2-Ebenen-Zerlegung, Vollständigkeit der Würfelaufzählung `enum_cubes_q3.cpp`). Die DRAT-Dateien wurden zur Speicherbegrenzung nach bestandener `drat-trim`-Prüfung gelöscht und sind mit den Befehlen in §5 reproduzierbar.
- **Obere Schranke $m_3(3) \le 43$:** **Dual-verifizierter Zeuge** (`R3_q3_fullbg3_m43.txt`, `check_m3(full-bg3) = 0`, Lift `CA(43; 3, 6, 3)` mit `ca_verify` und `verify_independent.py` POS rc=0 / NEG rc=1).
- **$M = 42$:** **Offen (Zeitbudget erreicht);** die vollständige Würfelaufzählung ergibt `1.404` $G$-Bahnen (`145` mit Doppelschicht, `1.259` ohne; für $M = 42$ ist bei der 2-Ebenen-Zerlegung zusätzlich der Zweig $h_a = 1 \implies n_a = (12, 15, 15)$ einzubeziehen).

---

## 5. Artefakte (SHA-256) und Reproduktion

| Datei (`scripts/p9exakt/`) | Zweck | SHA-256 |
|---|---|---|
| `m3_exakt.py` | CP-SAT-Modell (OR-Tools) + `drycheck`-Prüfer | `44876958b5c04e4a25b949240a204d467f3ffba9cd1c6c6a8631c2f2a358fd56` |
| `m3_sat.py` | CaDiCaL+DRAT-Encoder, gemeinsame Klauselspezifikation | `bcf5f513b904e31f2b8b95a272f91c8827bb468f1fd692370cbae2d710b686bd` |
| `m3_milp.py` | HiGHS-MILP/LP-Encoder | `cbd0f08201ec296b4d90ccf70e9e24554e0e912666044f7aad2ea2299b87e155` |
| `check_m23_q3.py` | Erschöpfender Python-Nachweis $m_{2,3}(3) \ge 13$ | `97c65e304cde6e7305c1e8306e536bfe3b5938f674663301f81153be34bac5e8` |
| `prove_2d_q3.py` | DRAT-Klassifikation 2D 3-Spalten Größe 12 & 13 | `6f31351401a34bfc31d9d5584053dab6369db379884bf68f5128e9e4feac9890` |
| `prove_lemmas_q3.py` | DRAT-Beweis Lemma A ($n_u(s) \ge 12$) & B (non-horiz $\ge 15$) | `4940d5e44b911093ee1b8c77391264da4444fef4a5f23a89eaa85195e0ebcdad` |
| `enum_cubes_q3.cpp` | Schnelle C++-Aufzählung aller $G$-Bahnen ($M = 39 \dots 42$) | `a949beabcf3cfc11b315f8a49fb761e059e193b3cea3f4deabf66e552abb9bde` |
| `enum_cubes_q3.py` | Python-Referenzaufzählung ($M = 39, 40$) | `f3178e1c1460201b77786ac9d72380cc4ae3756858f86b520c6ac9be813bd6d5` |
| `prove_m40_q3.py` | Wuerfel-Beweiser für $M = 39, 40$ (mit kanon. Non-Horiz-Regel) | `855ca67361ccf216439fb5623db19c386274f7bb48d8e6dd732ddcf09e2b61a6` |
| `prove_cubes_q3.py` | Schneller Basis-CNF-Wuerfel-Beweiser ($M = 39, 40, 41$) | `7784cf10784ffd943b3c9dbb3545443be439b37f9c064206a1cc84521a6b78c5` |
| `prove_2plane_q3.py` | Globale 10-Bahnen-2-Ebenen-Zerlegung ($M \le 42$) | `807654d4f86edb38d05f1bce83e87e85a94535bdbc0526aeb20f95ad0510de7b` |

Reproduktionskette (vom Repository-Stamm mit CaDiCaL 3.1.0 unter `/tmp/cadical/build/cadical` und `drat-trim` unter `/tmp/drat-trim/drat-trim`):

```sh
set -e
python3 scripts/phase9_m3_lift.py --q 3 --reps data/phase9_m3/R3_q3_fullbg3_m43.txt --check-m3 --mode full-bg3
SYM=0 python3 scripts/p9exakt/m3_exakt.py 3 drycheck:data/phase9_m3/R3_q3_fullbg3_m43.txt 1 --layer-bound --plane-lb 13
python3 scripts/p9exakt/check_m23_q3.py
python3 scripts/p9exakt/prove_2d_q3.py
python3 scripts/p9exakt/prove_lemmas_q3.py
g++ -O3 -std=c++17 -o /tmp/enum_cubes_q3 scripts/p9exakt/enum_cubes_q3.cpp
/tmp/enum_cubes_q3 39 /tmp/cubes_39.txt
/tmp/enum_cubes_q3 40 /tmp/cubes_40.txt
/tmp/enum_cubes_q3 41 /tmp/cubes_41.txt
python3 scripts/p9exakt/prove_cubes_q3.py --cubes-file /tmp/cubes_39.txt --workers 2
python3 scripts/p9exakt/prove_cubes_q3.py --cubes-file /tmp/cubes_40.txt --workers 2
python3 scripts/p9exakt/prove_cubes_q3.py --cubes-file /tmp/cubes_41.txt --workers 2 --sub-timeout 45
```

