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

---

## 6. Lauf `M3-EXAKT-Q3-M42` ($M = 42$, 4-h-Budget, 03.12.2026)

- **Datum/Phase:** 03.12.2026, Phase 9 (`M_3(R_3)`, $k = q + 3$). Lauf-ID `M3-EXAKT-Q3-M42`. Branch `gemini/m3-exakt-q3-m42` (Basis `main @ a5ff3d4`).
- **Ziel:** Entscheidung von $M = 42$ im Modell $M_3(R_3)$, Modus `full-bg3`, $q = 3$ (entspricht Lift `CA(42; 3, 6, 3)`). `q = 4` gemäß Auftrag nicht begonnen.
- **Algorithmus, Parameter & Hardware:** [`scripts/p9exakt/prove_cubes_q3_m42.py`](../../scripts/p9exakt/prove_cubes_q3_m42.py) (SHA-256 `c8dda32a5b6a983f717403f4529d6f961e03c4d7e26d0173e2916b0c811cef1f`) mit **CaDiCaL 3.1.0** (`--seed=1`) + **`drat-trim`**, Linux x86-64, Intel Xeon @ 2,30 GHz, 2 vCPU (`--workers 2`), `--direct-timeout 1.5`, `--sub-timeout 45..240`. Durchsatz `moves/sec` entfällt bei SAT.
- **Zeitbudget & Laufzeit:** Wall-Clock-Budget **4 h (`14.400 s`)**. Tatsächliche Wall-Clock des Erstlaufs (27 fortgesetzte Teilblöcke via `--resume` inkl. Teil-A-Nachlauf und kurzer Symmetrietests): **`~14.241 s` (`3 h 57 min 21 s`)**; Vorab-Stichprobe (20 zufällige Bahnen, Seed 42): `97,04 s` (20/20 `UNSAT`, `DRAT_VERIFIED`); Reproduktion separat: `0 s` (Erstlauf = Gesamtzeit). Reine CPU-Summe der `22.098` verifizierten Einzelschritte in der CSV: `11.382,2 s` CaDiCaL + `9.993,5 s` `drat-trim` = `21.375,7 s`.

### 6.1 Vollständigkeitsprüfung der Würfelaufzählung und explizite Grenze

1. **Abgleich `enum_cubes_q3.cpp` gegen `enum_cubes_q3.py`:**
   - **$M = 39$:** C++ = `9` Bahnen (`0,012 s`), Python = `9` Bahnen (`0,21 s`) → **exakte Mengengleichheit** (`EXACT_MATCH=True`).
   - **$M = 40$:** C++ = `43` Bahnen (`0,030 s`), Python = `43` Bahnen (`10,13 s`) → **exakte Mengengleichheit** (`EXACT_MATCH=True`).
   - **$M = 41$:** C++ = `262` Bahnen (`raw = 1.386`, `35` mit Doppelschicht, `227` ohne); alle `262` Würfel wurden unabhängig in Python gegen `canon3`, `PLANES_2D` und `SAT_13` geprüft (`0` Fehler, `262` eindeutig). `enum_cubes_q3.py` lief für $M = 41$ im reinen Python-DFS (`max_spread = 2`) in das 10-Minuten-Limit (`timeout 580 s`).
   - **$M = 42$:** C++ = `1.404` Bahnen (`raw = 11.076` in Teil A; `145` mit Doppelschicht, `1.259` ohne; davon `1.377` in Teil A mit mindestens einer 13er-Ebene und `27` in Teil B mit allen 27 Ebenen genau `14`). Alle `1.404` Würfel wurden unabhängig in Python gegen `canon3`, `PLANES_2D` und `SAT_13` geprüft (`0` Fehler, `1.404` eindeutig); Teil B stimmte exakt mit `enum_cubes_q3.py` (`get_2d_orbits(14)`) überein (**27/27** identisch).
2. **Offen benannte Grenze:** Die **Vollständigkeit** der Würfelaufzählung für $M = 41$ und $M = 42$ hängt damit **allein an `enum_cubes_q3.cpp`** (eine vollständige Python-Gegenaufzählung liegt nur bis $M = 40$ sowie für Teil B bei $M = 42$ vor; für $M = 41$ und Teil A von $M = 42$ wurden in Python nur Kanonizität und Ebenenbedingungen geprüft). Da das 4-h-Budget im Volllauf ausgeschöpft wurde (`3 h 57 min`), wurde kein weiterer unbegrenzter `enum_cubes_q3.py`-Lauf für $M = 41$ gestartet.

### 6.2 Nachprüfung von §2.5(3) für $M = 42$ und Begründung der Ergänzung (`Typ H1`, `Typ S`, $S_3$-Lex)

[`scripts/p9exakt/prove_cubes_q3.py`](../../scripts/p9exakt/prove_cubes_q3.py) deckt im Split den Zweig $h_u = 1$ **nicht** ab (nur der Direktversuch ist frei; der Split setzt $h_u \ge 2$ für alle drei Spalten voraus). Ein Einzelklassentest mit CaDiCaL bestätigt, dass sowohl eine Einzelklasse $|R_{u,0}| = 12$ mit voller Horizontalschicht $H_0$ als auch eine nicht-horizontale Einzelklasse (Typ 1 + 2 + 3) mit $|R_{u,s}| = 15$ für sich `SAT` sind; der Zweig $h_u = 1$ muss daher explizit in die Zerlegung aufgenommen werden.

**Nachprüfung der in §2.5(3) ursprünglich für $M \le 41$ formulierten Herleitungen für $M = 42$:**
1. **$h_u = 0$ bleibt unmöglich:** Nach Lemma B (DRAT, hier erneut mit CaDiCaL + `drat-trim` bestätigt: `0,050 s`, `s VERIFIED`) gilt $|A_{u,s}| \ge 15$ für jede nicht-horizontale Klasse. Drei nicht-horizontale Klassen in derselben Spalte $u$ erzwingen $|R_3| \ge 15 + 15 + 15 = 45 > 42$.
2. **Drei horizontale Symbole derselben Spalte auf einer Schicht bleiben unmöglich:** Da $m(p) \ge 1$ für alle $p \in \mathbb{F}_3^3$ (Typ 0), hat jede Horizontalschicht $H_z$ Summe $S_z = \sum_{p \in H_z} m(p) \ge 9$. Drei volle Symbole derselben Spalte auf $H_z$ erfordern $S_z \ge 27$, also $|R_3| \ge 27 + 9 + 9 = 45 > 42$.
3. **Zwei Doppelschichten bleiben unmöglich:** Zwei Schichten mit Multiplizität $\ge 2$ an allen 9 Punkten erfordern $|R_3| \ge 18 + 18 + 9 = 45 > 42$. Somit existiert pro Würfel höchstens eine Doppelschicht (`can_double[z]`), und im Typ S `(z, z)` bleibt das dritte Symbol $s = 2$ strikt nicht-horizontal (enthält kein volles $H_0, H_1, H_2$) mit $|A_{u,2}| \ge 15$ (Lemma B).
4. **Zusatzschranken für Typ S `(z, z)` bei $M = 42$:** Nach Lemma A ($n_u(0) \ge 12, n_u(1) \ge 12$, DRAT hier erneut in `31,0 s`, `s VERIFIED` bestätigt) und Lemma B ($n_u(2) \ge |A_{u,2}| \ge 15$) folgt aus $n_u(0) + n_u(1) + n_u(2) \le 42$ unmittelbar:
   $$n_u(0) \le 42 - 12 - 15 = 15, \qquad n_u(1) \le 15, \qquad |A_{u,2}| \le n_u(2) \le 42 - 12 - 12 = 18.$$
   Da $H_z \subseteq A_{u,s}$ für $s \in \{0, 1\}$ bereits mindestens $9$ Vertreter auf $H_z$ bindet, liegen außerhalb von $H_z$ höchstens $15 - 9 = 6$ Vertreter je Symbol $s \in \{0, 1\}$ (ab Block 16 in `prove_cubes_q3_m42.py` aktiviert; Positivkontrolle auf `R3_q3_fullbg3_m43.txt` bestanden).
5. **Neu für $M = 42$ (in §2.5(3) nur wegen $12 + 15 + 15 = 42 > 41$ ausgeschlossen) — Spaltentyp `H1` `(-1, z)` ($h_u = 1$):**
   Hat Spalte $u \in \{a, b, c\}$ genau ein Symbol mit voller Horizontalschicht (nach $S_3$-Symbolumbenennung in Spalte $u$ o. B. d. A. $s = 0$ mit $H_z \subseteq A_{u,0}$ für ein $z \in \{0, 1, 2\}$, während $A_{u,1}$ und $A_{u,2}$ kein volles $H_0, H_1, H_2$ enthalten), so erzwingen Lemma A ($n_u(0) \ge 12$) und Lemma B ($n_u(s) \ge |A_{u,s}| \ge 15$ für $s \in \{1, 2\}$) zusammen mit $n_u(0) + n_u(1) + n_u(2) = |R_3| \le 42$ überall Gleichheit:
   $$n_u(0) = 12, \qquad n_u(1) = |A_{u,1}| = 15, \qquad n_u(2) = |A_{u,2}| = 15.$$
   Daraus folgt direkt:
   - Für $s \in \{1, 2\}$ tritt an jedem Punkt $p \in \mathbb{F}_3^3$ höchstens ein Vertreter auf ($n_{u,s}(p) = y_1[u,s,p] \in \{0, 1\}$; paarweise `<= 1`-Klauseln an allen Punkten mit $m(p) \ge 2$).
   - Das algebraische 3D-Schichtlemma (§2.5(1)) liefert für $s \in \{1, 2\}$ und jede Schicht $h \in \{0, 1, 2\}$ sofort $|A_{u,s} \cap H_h| \le |A_{u,s}| - 9 = 6$ und damit wegen $\sum_{h=0}^{2} |A_{u,s} \cap H_h| = 15$ auch
     $$3 \le |A_{u,s} \cap H_h| \le 6 \qquad \forall s \in \{1, 2\},\; h \in \{0, 1, 2\}.$$
   - **Notwendige Würfelbedingungen für Zulässigkeit von `(-1, z)`:** Auf $H_z$ trägt $s = 0$ mindestens $9$ und höchstens $12$ Vertreter, jedes $s \in \{1, 2\}$ zwischen $3$ und $6$, also $15 = 9 + 3 + 3 \le S_z \le 12 + 6 + 6 = 24$. Auf jeder anderen Schicht $h \ne z$ trägt $s = 0$ höchstens $n_u(0) - 9 = 3$ Vertreter, also $S_h \le 3 + 6 + 6 = 15$. Schließlich erfordert $n_{u,1}(p), n_{u,2}(p) \le 1$ zusammen mit $n_{u,0}(p) \ge 1$ auf $H_z$ die Punktexzess-Schranke
     $$\sum_{p \in H_z} \max(0, m(p) - 3) + \sum_{p \notin H_z} \max(0, m(p) - 2) \le n_u(0) - 9 = 3.$$
   - Verteilung aller `1.404` Würfel nach `(n_dbl, n_h1)`: `(0,0): 183` (10 Tripel), `(0,1): 997` (20 Tripel), `(0,2): 79` (35 Tripel), `(1,1): 145` (35 Tripel).
6. **Symmetriebrechung (ohne Konflikt):**
   - Die $S_3$-Spaltenpermutation (Satz 1(2)) ordnet das Tripel $(\tau(a), \tau(b), \tau(c))$ der kanonischen Spaltentypen (`Typ D`, `Typ S`, `Typ H1`) lexikographisch.
   - Innerhalb jeder Spalte vom Typ S sind die Symbole $0 \leftrightarrow 1$ vertauschbar (o. B. d. A. $y_1[u, 1, (0,0,0)] \Rightarrow y_1[u, 0, (0,0,0)]$), innerhalb jeder Spalte vom Typ H1 die Symbole $1 \leftrightarrow 2$ (o. B. d. A. $y_1[u, 2, (0,0,0)] \Rightarrow y_1[u, 1, (0,0,0)]$). Alle H1- und Typ-S-Klauseln auf negiertem $y_1$ nutzen volle Äquivalenz $y_1 \Leftrightarrow \bigvee x$.
   - Bei benachbarten Spalten gleichen kanonischen Typs (Typ D oder Typ S) lässt deren Vertauschung alle Klauseln (einschließlich der identischen $0 \leftrightarrow 1$-Regel im Typ S) invariant und fixiert das Symbol $s = 2$; o. B. d. A. gilt daher für die Trägervektoren $V_u = (y_1[u, 2, p])_{p \in \mathbb{F}_3^3}$ die lexikographische Ordnung $V_{u_i} \ge_{\mathrm{lex}} V_{u_{i+1}}$ (ab `cube 1318 sub=34` bzw. Block 25 aktiviert).
   - **Positivkontrollen:** (a) Einzelklasse `15` mit allen H1-Klauseln (`<= 1` je Punkt, `3..6` je Schicht, global `= 15`, kein volles $H_h$): `SAT` (`rc=10`); (b) Würfel von `R3_q3_fullbg3_m43.txt` mit seinem kanonischen Tripel `((0,2),(1,2),(2,2))` inkl. Typ-S-Obergrenzen: `SAT` (`len=43`, `check_m3(full-bg3) = 0`).

### 6.3 Ergebnis (Teilstand bei 4-h-Abbruch) und Nachweis-CSV

- **Gesamtstatus:** **$42 \le m_3(3) \le 43$ bleibt bestehen** (Zeitbudget 4 h erreicht; `0 SAT` gefunden, `7` Bahnen teiloffen).
- **Erledigte Bahnen:** **`1.397 / 1.404` (`99,50 %`) vollständig DRAT-verifiziert `UNSAT`** (`452` per `UNSAT_DIRECT`, `945` per `UNSAT_SPLIT`):
  - **Teil A** (mindestens eine 13er-Ebene): **`1.377 / 1.377` (`100,0 %`) vollständig DRAT-verifiziert `UNSAT`**.
  - **Teil B** (alle 27 Ebenen genau 14, jede $x$-Gerade konstant): **`20 / 27` vollständig DRAT-verifiziert `UNSAT`**, **`7 / 27` teilverifiziert**.
  - **Alle `H1`-Teilfälle ($h_u = 1$):** auf **allen `1.404` Bahnen** (einschließlich sämtlicher 7 offenen Teil-B-Bahnen) zu **`100 %` DRAT-verifiziert `UNSAT`** (`0` offene `H1`-Teilfälle).
- **DRAT-Nachweis-CSV:** [`data/phase9_m3/q3_m42_drat.csv`](../../data/phase9_m3/q3_m42_drat.csv) (SHA-256 `33d556a3516f54b2b1e302530092e54c90a18e2c4668cd5af9b3f09eb5e49339`, `2,8 MiB`, `22.147` Datenzeilen nach Bereinigung wiederholter `UNKNOWN`-Versuche):
  - **`22.098`** verifizierte Einzelbeweise (`cadical_rc = 20`, `drat_trim_rc = 0`, `drat_trim_line = s VERIFIED`, 64-stellige SHA-256 je Beweisdatei; Gesamtumfang der geprüften DRAT-Beweise: `22,973 GB`; `0 DRAT_FAIL`).
  - **`49`** offene Teilfälle (`cadical_rc = 0`, Timeout `45 s` bzw. `120 s`), ausschließlich in folgenden **7 Teil-B-Bahnen** (`all14 = True`):

| Bahn (`cube_idx`) | Schichtsummen $(S_0, S_1, S_2)$ | DRAT-verifiziert | Offen | Offene Teilfälle (alle Typ D/S; `0` H1) |
|---:|---|---:|---:|---|
| `1256` | `(12, 15, 15)` | `25 / 35` | `10` | `01_01_01`, `01_01_02`, `01_01_12`, `01_02_02`, `01_02_12`, `01_12_12`, `02_02_02`, `02_02_12`, `02_12_12`, `12_12_12` |
| `1322` | `(9, 9, 24)` | `28 / 35` | `7` | `02_02_02`, `02_02_22`, `02_12_22`, `02_22_22`, `12_12_12`, `12_12_22`, `12_22_22` |
| `1398` | `(9, 12, 21)` | `27 / 35` | `8` | `01_12_12`, `02_02_02`, `02_02_12`, `02_12_12`, `02_12_22`, `12_12_12`, `12_12_22`, `12_22_22` |
| `1400` | `(12, 12, 18)` | `32 / 35` | `3` | `01_02_12`, `02_02_12`, `02_12_12` |
| `1401` | `(9, 9, 24)` | `25 / 35` | `10` | `01_22_22`, `02_02_02`, `02_02_22`, `02_12_12`, `02_12_22`, `02_22_22`, `12_12_12`, `12_12_22`, `12_22_22`, `22_22_22` |
| `1402` | `(12, 15, 15)` | `30 / 35` | `5` | `01_01_12`, `01_02_12`, `01_12_12`, `02_02_12`, `02_12_12` |
| `1403` | `(9, 15, 18)` | `29 / 35` | `6` | `01_01_12`, `01_02_12`, `01_12_12`, `02_02_12`, `02_12_12`, `12_12_12` |

### 6.4 Getrennte Belegart und Fortsetzungsbefehl

- **Rechnung mit DRAT-Zertifikat:** Alle `22.098` `UNSAT`-Einzelbeweise in [`data/phase9_m3/q3_m42_drat.csv`](../../data/phase9_m3/q3_m42_drat.csv) (`CaDiCaL 3.1.0` Exit 20 + `drat-trim` Exit 0 `s VERIFIED`, mit SHA-256 jedes Beweises). Sie schließen `1.397/1.404` Bahnen vollständig (darunter **alle `1.377/1.377` Teil-A-Bahnen** und alle `H1`-Teilfälle) sowie `186/235` Teilfälle der 7 übrigen Teil-B-Bahnen aus.
- **Argument (noch nicht gegengelesen):** Alle Reduktionen in §2 sowie die `M = 42`-Ergänzung in §6.2 (Nachprüfung von §2.5(3), Typ H1, Typ-S-Obergrenzen, $S_3$-Lex-Symmetriebrechung) und die Vollständigkeit von `enum_cubes_q3.cpp` für $M = 41, 42$ (§6.1).
- **Offener Teilstand (Zeitbudget erreicht):** `7` Teil-B-Bahnen (`49` Teilfälle) nicht abgeschlossen (`UNKNOWN`); eine Entscheidung zwischen $m_3(3) = 42$ und $m_3(3) = 43$ liegt daher noch nicht vor.
- **Fortsetzung ab dem gesicherten Teilstand:**
  ```sh
  g++ -O3 -std=c++17 -o /tmp/enum_cubes_q3 scripts/p9exakt/enum_cubes_q3.cpp
  /tmp/enum_cubes_q3 42 /tmp/cubes_42.txt
  python3 scripts/p9exakt/prove_cubes_q3_m42.py \
    --cubes-file /tmp/cubes_42.txt \
    --csv data/phase9_m3/q3_m42_drat.csv \
    --resume --subcase-mode --workers 2 --sub-timeout 300 --wall-budget 3600
  ```

### 6.5 Nachtrag `M3-Q3-M42-REST` (Restlauf + Teil-B-Symmetrien + `M = 41` Python-Abgleich, 03.12.2026)

- **Datum/Phase:** 03.12.2026, Phase 9 (`M_3(R_3)`, `full-bg3`, $q = 3$, $M = 42$). Lauf-ID `M3-Q3-M42-REST`. Branch `gemini/m3-q3-m42-rest` (Basis `main @ a6d0df9` nach Merge von PR `#123`).
- **Budget & Laufzeit:** Zwei 2-h-Schritte (gesamt **4 h Wall-Clock**, Erstlauf = Gesamtzeit `~14.400 s`, Repro separat `0 s`; `moves/sec` entfällt bei SAT):
  - **Schritt 1 (2 h Wall-Clock, `10:55–12:55 UTC`):** `--resume` auf den `49` offenen Teilfällen (`--sub-timeout 1200`), parallel auf Kern 2 `enum_cubes_q3.py 41` ohne Zeitlimit.
  - **Schritt 2 (2 h Wall-Clock, `13:08–15:08 UTC`):** Nach schriftlicher und maschineller Prüfung der Teil-B-Symmetrien ([`verify_partb_sym.py`](../../scripts/p9exakt/verify_partb_sym.py)) Lauf von [`prove_partb_rest.py`](../../scripts/p9exakt/prove_partb_rest.py) auf den `10` nicht-äquivalenten Restfällen (`--sub-timeout 1200`, `Stab324`), parallel auf Kern 2 `enum_cubes_q3.py 42` ohne Zeitlimit.

#### 6.5.1 Python-Gegenaufzählung `M = 41` (abgeschlossen) und `M = 42` (Teilstand)
- **`M = 41`:** [`enum_cubes_q3.py`](../../scripts/p9exakt/enum_cubes_q3.py) (`enumerate_all_cubes(41)`) lief ohne Zeitlimit in **`997,35 s`** (`16 min 37 s`) vollständig durch und lieferte exakt **`262` $G$-Bahnen** in **exakter Mengengleichheit** zu `enum_cubes_q3.cpp` (`EXACT_MATCH=True`). Damit sind nun **`M = 39` (`9`), `M = 40` (`43`) und `M = 41` (`262`) vollständig gegen Python abgeglichen**; insbesondere hängt die Untergrenze $m_3(3) \ge 42$ nicht mehr allein an `enum_cubes_q3.cpp`.
- **`M = 42`:** `enum_cubes_q3.py` (`enumerate_all_cubes(42)`) lief im Schritt 2 parallel `117 min 49 s` CPU ohne Abschluss im reinen Python-DFS (mit dem 2-h-Budget gestoppt). Die Vollständigkeitsgrenze von `enum_cubes_q3.cpp` betrifft daher nur noch **Teil A von $M = 42$** (Teil B von $M = 42$ ist bereits `27/27` exakt gegen Python abgeglichen).

#### 6.5.2 Schichtvertauschungen (`g_1401`, `g_1402`): Kanonische Paarwahlregel, Lösungsabbildung & maschineller Basisklausel-Abgleich
- **Kanonische Paarwahlregel (vollständig für $M = 42$):** Für eine gültige Liste $R_3$ der Größe $42$ und jede Spalte $u \in \{a, b, c\}$ sei $H(u, s) = \{z \in \mathbb{F}_3 : H_z \subseteq A_{u,s}\}$.
  1. Gibt es zwei verschiedene Symbole $s_0 \ne s_1$ und Schichten $z_0 < z_1$ mit $z_0 \in H(u, s_0)$ und $z_1 \in H(u, s_1)$ (einschließlich des Falls, dass Spalte $u$ alle **3** horizontalen Schichten $H_0, H_1, H_2$ trägt), so weist die Basis-CNF von **Typ D `(z_0, z_1)`** ausschließlich $H_{z_0} \subseteq A_{u, 0}$ und $H_{z_1} \subseteq A_{u, 1}$ zu und lässt das dritte Symbol $s = 2$ (und eventuelle zusätzliche volle Schichten von $s = 0, 1, 2$) **unbeschränkt**.
  2. Andernfalls, falls $h_u = 2$, liegen alle horizontalen Symbole auf genau einer Schicht $H_z$ (**Typ S `(z, z)`**: $H_z \subseteq A_{u, 0}, A_{u, 1}$, $s = 2$ strikt nicht-horizontal mit $|A_{u,2}| \in [15, 18]$, $\le 6$ Vertreter je $s \in \{0, 1\}$ außerhalb $H_z$).
  3. Andernfalls gilt $h_u = 1$ (**Typ H1 `(-1, z)`**; alle H1-Teilfälle bereits 100 % DRAT-widerlegt).
  Die drei Spalten werden o. B. d. A. per $S_3$ nach ihrem kanonischen Typ lexikographisch sortiert; Symmetriebrechung (`0 <-> 1` in Typ S, `S3_lex`) ist rein o. B. d. A. und gilt auf der Lösungsmenge der jeweiligen Basis-CNF.
- **Lösungsabbildung unter $g_{1402}$ und $g_{1401}$ (inkl. Spalten mit 3 horizontalen Ebenen):**
  Da die Basis-CNF von Typ D `(z_0, z_1)` keinerlei Ausschluss für eine dritte horizontale Schicht enthält, genügt es zu zeigen, dass $g \in \mathrm{Stab}_G(m)$ zusammen mit einer festen Symbolumbenennung $\pi = (\pi_a, \pi_b, \pi_c) \in S_3^3$ **jede** Lösung der Quell-Basis-CNF (unabhängig davon, ob einzelne Spalten 2 oder 3 horizontale Ebenen tragen) bijektiv auf eine Lösung der Ziel-Basis-CNF abbildet — und da eine Lösung der Ziel-Basis-CNF per o. B. d. A.-Symmetriebrechung auch eine Lösung der DRAT-widerlegten Ziel-CNF mit Symmetriebrechung liefern würde, folgt die Unerfüllbarkeit des Quell-Teilfalls:
  1. **Bahn `1402`, `sub=33 (02_12_12)` $\to$ `sub=30 (01_12_12)`:** $g_{1402}(x, y, z) = (x, y + z, 2z) \in G$ ($\lambda_0 = \lambda_1 = 1, \lambda_2 = 2, u_{12} = 1$) fixiert $H_0$, vertauscht $H_1 \leftrightarrow H_2$ und erhält `cube 1402` punktweise. Mit $\pi = (\mathrm{id}, (0\,1), (0\,1))$ gehen die Etiketten $(H_0, H_2)$ von Spalte $a$ auf $(H_0, H_1)$ über und $(H_1, H_2)$ von $b, c$ zunächst auf $(H_2, H_1)$ und durch $(0\,1)$ zurück auf $(H_1, H_2)$ (auch wenn $s = 2$ eine dritte volle Schicht trug, bleibt $s = 2$ in der Ziel-Basis-CNF unbeschränkt).
  2. **Bahn `1401`, `sub=31 (12_12_12)` $\to$ `sub=25 (02_02_02)`, `sub=32 (12_12_22)` $\to$ `sub=27 (02_02_22)`, `sub=33 (12_22_22)` $\to$ `sub=30 (02_22_22)`:** $g_{1401}(x, y, z) = (x, y, 2z + 1) \in G$ ($\lambda_0 = \lambda_1 = 1, \lambda_2 = 2, t_2 = 1$) vertauscht $H_0 \leftrightarrow H_1$, fixiert $H_2$ und erhält `cube 1401` punktweise. Mit $\pi = (\mathrm{id}, \mathrm{id}, \mathrm{id})$ gehen $(H_1, H_2)$ exakt auf $(H_0, H_2)$ und Typ S `(2, 2)` (inkl. $|A_{u,2}| \in [15, 18]$, kein volles $H_h$, und $\le 6$ Vertreter je $s \in \{0, 1\}$ außerhalb $H_2$) exakt auf Typ S `(2, 2)` über.
- **Maschineller Basisklausel-Abgleich ([`scripts/p9exakt/verify_partb_sym.py`](../../scripts/p9exakt/verify_partb_sym.py), SHA-256 `3952def6435b71293d5d4e5cf0e28e06ebf44e53a339892cdbdcce48f62bff9c`):**
  Ohne Symmetriebrechung wurde die gesamte symbolische Basisklauselmenge (Typ 0–3, $y_1$/$y_2$-Definitionen, Typ-D/S-Schichtklauseln, Typ-S-Non-Horiz) sowie die Menge aller Kardinalitätsbedingungen (27 Punkt-Schranken + Typ-S-Kardinalitäten) unter $(g, \pi)$ abgebildet und auf **exakte Mengengleichheit** mit dem Ziel-Teilfall geprüft:
  - `cube 1402` `02_12_12 -> 01_12_12`: `cube_inv=True`, `clauses_eq=True (2.538)`, `cards_eq=True (27)`.
  - `cube 1401` `12_12_12 -> 02_02_02`: `cube_inv=True`, `clauses_eq=True (2.538)`, `cards_eq=True (27)`.
  - `cube 1401` `12_12_22 -> 02_02_22`: `cube_inv=True`, `clauses_eq=True (2.784)`, `cards_eq=True (31)`.
  - `cube 1401` `12_22_22 -> 02_22_22`: `cube_inv=True`, `clauses_eq=True (3.030)`, `cards_eq=True (35)`.

#### 6.5.3 Schicht-erhaltender Stabilisator `Stab_0(1401)` und `Stab_0(1403)` (Ordnung `324`)
- **Maschinelle Generatorprüfung (`verify_partb_sym.py`):** Für alle 6 Generatoren `T_x: (x+1,y,z)`, `T_y: (x,y+z+1,z)` (für `1401`) bzw. `(x,y+z+2,z)` (für `1403`), `L_1: (x,2y,z)`, `U_01: (x+y,y,z)`, `L_0: (2x,y,z)`, `U_02: (x+z,y,z)` wurde maschinell geprüft: `cube_inv=True`, `base_clauses_inv=True` und `cards_inv=True` für alle `4/4` Restfälle auf `1401` und alle `6/6` Restfälle auf `1403`; erzeugte Gruppenordnung je exakt `324`.
- **Symmetriebrechung auf Spalte `u = 5` ([`scripts/p9exakt/prove_partb_rest.py`](../../scripts/p9exakt/prove_partb_rest.py), SHA-256 `2c6cd882c48a43e677ecb7b220337a31b534e7454c02fe8bd1eb4ea625db05e1`):**
  - `1401` (Nr. 1–4 wie vorgeschlagen auf $A_{5,2}$; `S3_lex` nur auf `(3, 4)` bei `02_02_22`, bei `02_22_22`/`22_22_22` deaktiviert).
  - `1403` (Nr. 1–3 auf $c(p) \in \{0, 1, 2\}$ über $H_0$; **eindeutig festgelegte Nr. 4** via $U_{02}$ auf $(*, 0, 2)$: `y1[5, 2, (0, 0, 2)] >= y1[5, 2, (1, 0, 2)] >= y1[5, 2, (2, 0, 2)]`, da $U_{02}$ ganz $H_0$ fixiert und auf $z = 2$ die $x$-Gerade um $2 u_{02} \pmod 3$ zyklisch verschiebt; `S3_lex` nur auf `(3, 4)` bei `01_01_12`/`02_02_12`, sonst deaktiviert).
  - **Erschöpfende Korrektheitsprüfung (`verify_stab_clauses_exhaustively`):** Bestanden auf allen `510` echten nichtleeren $H_0$-Teilmengen und `511` nichtleeren $H_1$-Teilmengen für `1401` sowie allen $3^9 = 19.683$ $H_0$-Färbungen und $2^3 = 8$ $H_2$-Bitstrings für `1403`.

#### 6.5.4 Aktualisierter Teilstand & getrennte Belegart (`data/phase9_m3/q3_m42_drat.csv`)

- **Neue CSV-SHA-256:** `f3f7dc40f99f74ccdacb8ee9501d9abafd8ca014d61e7f16a900b839cf7c2ae2` (`22.147` Datenzeilen: **`22.136` DRAT-verifiziert**, **`3` `EQUIV_VERIFIED`**, **`8` `UNKNOWN`**; `0 SAT`, `0 DRAT_FAIL`).
- **Gesamtstatus:** **$42 \le m_3(3) \le 43$ bleibt bestehen** — **`1.402 / 1.404` (`99,86 %`) Bahnen abgeschlossen**, nur noch **`2` Teil-B-Bahnen** (`1401`, `1403`) mit **`7` nicht-äquivalenten offenen Teilfällen** (+ `1` äquivalenter Teilfall `1401 sub=33`):
  - In Schritt 1 (2 h) DRAT-verifiziert (`35` Teilfälle): Bahnen **`1256`, `1322`, `1398`, `1400`** vollständig abgeschlossen (`35/35`), dazu `1401` (`sub=24, 25, 28`) und `1402` (`sub=27, 29, 30, 32`).
  - In Schritt 2 (2 h) mit `Stab324` neu DRAT-verifiziert (`3` Teilfälle): `1401 sub=27 (02_02_22+Stab324)` (`997,4 s + 1401,0 s`, `791,4 MB`), `1403 sub=17 (01_01_12+Stab324)` (`37,9 s + 29,6 s`), `1403 sub=20 (01_02_12+Stab324)` (`173,7 s + 155,4 s`).

| Bahn (`cube_idx`) | DRAT-verifiziert | Per Äquivalenz | Offen (nicht-äquiv. / gesamt) | Offene Teilfälle |
|---:|---:|---:|---:|---|
| `1401` | `29 / 35` | `2 / 35` (`31->25`, `32->27`) | `3 / 4` | `29 (02_12_22)`, `30 (02_22_22)`, `34 (22_22_22)` [je `1200 s` `UNKNOWN` mit `Stab324`]; sowie `33 (12_22_22)` $\equiv$ `30` |
| `1403` | `31 / 35` | `0 / 35` | `4 / 4` | `22 (01_12_12)` [bei `10:46` am 2-h-Budget gestoppt], `26 (02_02_12)`, `28 (02_12_12)`, `31 (12_12_12)` [noch nicht mit `Stab324` gerechnet] |

- **Getrennte Belegart:**
  1. **Rechnung mit DRAT-Zertifikat:** `22.136` `s VERIFIED`-Einzelbeweise (`29,947 GB`, SHA-256 je Beweis in `data/phase9_m3/q3_m42_drat.csv`; reine CPU-Summe `17.552,5 s` CaDiCaL + `17.150,9 s` `drat-trim` = `34.703,5 s`). Schließt **`1.401 / 1.404` Bahnen** rein per DRAT (darunter alle `1.377/1.377` Teil A und `24/27` Teil B) sowie `29/35` auf `1401` und `31/35` auf `1403`.
  2. **Per Äquivalenz (Argument + maschineller Basisklausel-Abgleich `verify_partb_sym.py`, noch nicht gegengelesen):** `3` Teilfälle (`1402 sub=33 -> sub=30`, `1401 sub=31 -> sub=25`, `1401 sub=32 -> sub=27`); schließt Bahn `1402` vollständig (`1.402 / 1.404`).
  3. **Argument (noch nicht gegengelesen):** Reduktionen §2, §6.2, `Stab_0`-Symmetriebrechung §6.5.3 sowie Vollständigkeit von `enum_cubes_q3.cpp` nur noch für Teil A von $M = 42$ (`M = 39, 40, 41` und Teil B von $M = 42$ sind vollständig in Python abgeglichen).
  4. **Offen:** `2` Bahnen (`1401`: `3` nicht-äquivalente Teilfälle + `1` äquivalent; `1403`: `4` Teilfälle).



