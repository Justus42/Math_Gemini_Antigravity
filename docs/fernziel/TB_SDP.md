# TB-SDP: Semidefinite Untergrenze für `k = t + 2` (`docs/fernziel/TB_SDP.md`)

- **Datum/Phase:** 04.12.2026, Fernziel R3 (und `CAN(4,6,4)`), Testballon nach [`AUFTRAG_TESTBALLONE.md`](AUFTRAG_TESTBALLONE.md) §TB-SDP. Ein Durchgang.
- **Ausführung:** Claude Code (Opus). **Abnahme:** offen (Claude). Nicht gegengelesen. **Status C.**
- **Lauf-ID:** `TB-SDP`.
- **Zielzellen:** `CA(N; 4, 6, 4)` (B2: `N ≥ 278`, Tabelle 340) und `CA(N; 5, 7, 5)` (B2: `N ≥ 3295`, Tabelle 4250). Kontrollen: `q = 2`, `t = 2..7`; `(3,5,3)`; `(4,6,3)`.
- **Code:** [`scripts/fernziel/tb_sdp/`](../../scripts/fernziel/tb_sdp/). **Rohdaten:** [`tb_sdp/laeufe.jsonl`](tb_sdp/laeufe.jsonl) (eine Zeile je Lauf).

## 0. Ergebnis

**Negativbefund.** Die Relaxation nach dem Muster von Gijswijt–Polak, auf 2-Flächen statt Hamming-Kugeln übertragen, schlägt B2 an keiner der beiden Zellen. Damit greift das Abbruchkriterium des Auftrags, und S3 entfällt.

| Zelle | B2 (Lean) | S1: LP, Paarvariablen | S2: SDP, `|C|³`-Ziel | S2: festes `N`, kleinstes zulässiges | Tabelle |
|---|---|---|---|---|---|
| `(4,6,4)` | 278 | 263,86 → 264 | 277,286 → **278** | **278** (277 unzulässig) | 340 |
| `(5,7,5)` | 3295 | 3180,64 → 3181 | 3280,80 → **3281** | **3284** (3283 unzulässig) | 4250 |

An `(4,6,4)` erreicht das SDP genau B2 (278), nicht mehr. An `(5,7,5)` bleibt es 11 Zeilen (feste-`N`-Variante) bzw. 14 Zeilen (Würfelziel) unter B2.

**Belegart:** numerisch (Clarabel 0.11.1, doppelte Genauigkeit; Gegenprobe SCS 3.3.2). Keine rationale Rundung, keine geprüfte duale Lösung. Für den Negativbefund liegen nahezu zulässige Primalpunkte unter B2 vor. Am Würfelziel ist der kleinste relative Eigenwert über alle Blöcke ≥ −7,4·10⁻⁹ und der kleinste lineare Schnitt ≥ −8,1·10⁻¹¹. Die Punkte mit festem `N = 278` bzw. `N = 3284` haben Eigenwerte ≥ −3,6·10⁻¹⁰ und erfüllen alle linearen Schnitte (§4.2, §4.3). Die Einzelwerte stehen in `laeufe.jsonl`, Feld `residuals`. Für einen positiven Befund hätte der Auftrag ein exaktes Zertifikat verlangt; es wurde nicht gebaut, weil keiner gebraucht wird.

**Nebenbefund (numerisch):** Für `q = 2` trifft das SDP an allen gerechneten Zellen den bekannten exakten Wert `CAN(t, t+2, 2) = 2^t + ⌊2^t/3⌋`: `t = 2..7` ergibt 5, 10, 21, 42, 85, 170. Die LP-Stufe bleibt ab `t = 4` darunter (20, 39, 79, 159). Für `q ≥ 3` liegt die Relaxation unter bekannten Werten: `(3,5,3)` 31 gegen den exakten Wert 33, `(4,6,3)` 96 gegen die Literaturschranke 99 (`Δ ≥ (2/9)·3^t`, R3-Tafel).

## 1. S0: das Papier

Gijswijt, Polak, *Semidefinite lower bounds for covering codes*, [arXiv 2504.01932](https://arxiv.org/abs/2504.01932). v1 vom 02.04.2025, v2 vom 19.06.2026. Gelesen wurde v2 in der HTML-Fassung über einen Abruf-Agenten. §§1–4.1 sind wörtlich gelesen, §4.1 ab Prop. 4.5, §4.2, §5 und der Anhang nur als Zusammenfassung. Das Papier existiert und passt zur Frage.

- **Relaxation.** Gearbeitet wird auf der „3-Punkt“-Stufe, das ist Lasserre-Stufe 2 auf Tripel beschränkt; volle Stufe 2 und höher gelten als zu groß. Die Variablen sind `M'_{u,v} = Pr_σ[0, u, v ∈ σC]` über `G = Aut(q,n)` und hängen nur von der Bahn von `{0, u, v}` ab. Es gibt vier Gruppen von Bedingungen:
  - PSD: `M' ⪰ 0` und `R(1 − M'_{00}, M'') ⪰ 0` mit `M''_{u,v} = M'_{0,v−u} − M'_{u,v}`.
  - Lasserre-Lokalisierung `R(c, N) ⪰ 0` der Überdeckungsungleichung `Σ_ℓ λ_ℓ |C ∩ S_ℓ(v)| ≥ β`, mit Hamming-Sphären `S_ℓ(v)`.
  - Vier Familien von Matrixschnitten nach Lovász–Schrijver.
  - Ziel `|C|³ = q^n Σ_{u,v} M'_{u,v}`; die Kubikwurzel ist die schärfste der drei Zielformen.
- **Symmetrie.** Gerechnet wird in der Terwilliger-Algebra des Hamming-Schemas, binär nach Schrijver, nichtbinär nach Gijswijt–Schrijver–Tanaka. Die Blöcke haben die Größe `n + a − 2k + 1`, die Algebra die Dimension `C(n+4, 4)`. Für `q = 4, 5`, `n = 6` nennt das Papier 64 Variablen.
- **Rechnung.** Julia/JuMP mit SDPA-GMP bei 512 Bit. Die Laufzeit reicht von Sekunden bis zu etwa zwei Wochen, der Speicher bis etwa 32 GB. Neue Schranken unter anderem `K_2(13,1) ≥ 607` (vorher 598) und `K_3(14,4) ≥ 273` (vorher 255).
- **Verifikation.** In den gelesenen Teilen steht keine rationale Rundung und kein duales Zertifikat; die Werte sind numerische SDP-Optima.
- **Kugeln gegen Flächen.** Bei GP ist die Bedingung je Wort `v` eine gewichtete Kugelzählung. Sie ist invariant unter dem Stabilisator von 0, deshalb genügt eine Algebra. Hier ist die Bedingung je **2-Fläche** `F`: `|C ∩ F| ≥ 1`. Der Stabilisator einer Fläche durch 0 bewegt 0 innerhalb der Fläche. Er ist `(S_q ≀ S_2) × (S_{q−1} ≀ S_{n−2})`, und die Flächenmatrix braucht eine zweite Blockzerlegung (§3). Summiert man über alle Flächen durch 0, erhält man genau eine GP-Kugelungleichung mit `λ = (C(n,2), n−1, 1)` und `β = C(n,2)`. Die Flächenform ist deshalb mindestens so stark wie diese GP-Form (Argument, §2). Außerdem sind die Zahlen klein: Für `n ≤ 7` hat das SDP höchstens 95 Variablen, eine Rechnung dauert unter 2 s.

## 2. Modell (S1, S2)

Gesucht ist `CAN(t, n, q)` mit `n = t + 2`. Ein Array ist eine Zeilenmenge `C ⊆ [q]^n`. Doppelte Zeilen zu streichen erhält die Überdeckung; das Minimum wird also von einer Menge angenommen. Die Bedingung: Jede 2-Fläche `F = {w : w_k = c_k für k ∉ {i,j}}` trifft `C`. Für eine solche Menge sei `y_T = Pr_{σ∈G}[T ⊆ σC]` für `|T| ≤ 3`. `y` hängt nur von der `G`-Bahn von `T` ab und ist als Menge definiert, also `x_u² = x_u`. Die Bahnen sind:

- leer;
- `{u}`;
- `{u,v}` mit Abstand `d`;
- `{u,v,w}`, gegeben durch die sortierten Anzahlen der Koordinaten mit genau einem gleichen Paar `(a ≤ b ≤ c)` und die Anzahl `e` der Koordinaten mit drei verschiedenen Werten.

Jedes `σC` ist wieder ein Array, und jede der folgenden Bedingungen gilt für jede einzelne Menge; nach Mittelung gilt sie für `y` (Argument). Mit `g_F = |C ∩ F| − 1 ≥ 0` und `x_u = [u ∈ C]`:

| Nr. | Bedingung | Stufe |
|---|---|---|
| (M) | Momentmatrix `[[1, y_{u}]; [y_{u}, y_{uv}]] ⪰ 0` über `{∅} ∪ [q]^n` | S1 (als Krawtchouk-LP mit 2×2-Rand), S2 |
| (M') | `(y_{0uv})_{u,v} ⪰ 0` (Lokalisierung mit `x_0`) | S2 |
| (M'') | `[[1 − y_0, ·]; [·, y_{uv} − y_{0uv}]] ⪰ 0` mit Rand (Lokalisierung mit `1 − x_0`) | S2 |
| (N^F) | `[[q² y_1 − 1, ·]; [·, Σ_{w∈F} y_{uvw} − y_{uv}]] ⪰ 0` mit Rand, `F` = Fläche durch 0 mit freien Koordinaten 1, 2 (Lasserre-Lokalisierung von `g_F`) | S2 |
| (SA) | Produkte von Literalen `x_u`, `1 − x_u` über alle Bahnvertreter ≥ 0 (Sherali–Adams, Paare bzw. Tripel) | S1: Paare, S2: Tripel |
| (F1) | `x_u g_F ≥ 0`, `(1 − x_u) g_F ≥ 0`, `g_F ≥ 0` | S1, S2 |
| (F2) | `x_u x_v g_F`, `x_u(1 − x_v) g_F`, `(1 − x_u)(1 − x_v) g_F ≥ 0` über Stab(F)-Bahnen von `(u, v)` (Gegenstück der GP-Matrixschnitte) | S2 |
| (H) | Kugel-Hüllschnitte, siehe unten | S1: `(1 − x_v) h_d`, S2: zusätzlich mal `x_u` bzw. `1 − x_u` |

Zu (H). Für `v ∉ C` seien `A_1` und `A_2` die Anzahlen der Zeilen im Abstand 1 und 2, und `D` die Menge der Koordinaten mit einem Nachbarn im Abstand 1, `|D| = d'`. Eine Fläche durch `v`, deren freie Koordinaten beide außerhalb von `D` liegen, kann nur ein Wort im Abstand 2 enthalten. Jedes Wort im Abstand 2 liegt in genau einer Fläche durch `v`. Also gilt `A_1 ≥ d'` und `A_2 ≥ C(n − d', 2)`. Weil `d ↦ C(n − d, 2)` konvex ist, gilt für jedes `d = 0..n−2` die Tangente

`h_d := (n−d−1) A_1 + A_2 − (n−d−1) d − C(n−d, 2) ≥ 0`.

Der Fall `d = 0` ist die über alle Flächen durch `v` summierte Flächenbedingung. Die Fälle `d ≥ 1` folgen nicht aus gemittelten Einzelflächen. Sie sind vom Typ der van-Wee-Ungleichungen (Argument).

**Ziele.** Es gelten `|C| = q^n y_1`, `|C|² = q^n Σ_u y_{0u}` und `|C|³ = q^n Σ_{u,v} y_{0uv}`. Gerechnet werden drei Varianten: Minimum je Ziel (Schranke = Wurzel), und als stärkste Variante die Zulässigkeit bei festem `N`, mit allen drei Gleichungen gleichzeitig.

**S1** nutzt nur Paarvariablen, also die Bose–Mesner-Algebra von `S_q ≀ S_n`: (M) als Krawtchouk-Ungleichungen, dazu (SA) für Paare, (F1) und (H) für `(1 − x_v) h_d`. **S2** nutzt alle Zeilen der Tabelle. S2 enthält die GP-Relaxation für die summierte Kugelungleichung: (M'), (M'') wie bei GP; die GP-Matrix `N` ist die Summe der `N^F` über die Flächen durch 0 (Argument, nicht gerechnet).

## 3. Symmetriereduktion

Je Koordinate wird `C^q` zerlegt: unter dem Stabilisator von 0 in `U ⊕ W` mit `U = ⟨e_0, f⟩`, `f = Σ_{s≠0} e_s/√(q−1)`, und `W` der Rest (Dimension `q − 2`); auf den beiden freien Koordinaten der Fläche unter `S_q` in `triv ⊕ std`.

Eine invariante Matrix wirkt auf der Komponente zu `(B, A)` als `X_{B,A} ⊗ I`. Dabei ist `B` die Menge der freien Koordinaten mit `std`-Faktor (für M, M', M'' ist `B` leer) und `A` die Menge der festen Koordinaten mit `W`-Faktor. `X_{B,A}` wirkt auf `U^{⊗m}` mit `m = n − |A|` bzw. `n − 2 − |A|` und ist `S_m`-invariant. Es wird weiter in die binären Terwilliger-Blöcke zerlegt, mit Basis `L^{i−k} h_k`; `h_k` sind Singuletts auf `k` Paaren, `L` ist der Absenkoperator. Die Blöcke haben die Größe `m − 2k + 1`. Der Rand (leere Menge) liegt in der trivialen Komponente.

Die Blockeinträge werden exakt als Linearform in `y` berechnet, als Produkt der Musterverteilungen über die Koordinaten. Es werden keine Formeln aus der Literatur übernommen.

**Prüfungen (bestanden):**
- [`test_blocks.py`](../../scripts/fernziel/tb_sdp/test_blocks.py) und [`test_reduce.py`](../../scripts/fernziel/tb_sdp/test_reduce.py) bauen alle vier Matrixtypen voll über `[q]^n` auf, mit zufälligen Bahnwerten, für `(q, n) ∈ {(2,3), (2,4), (2,5), (3,3), (3,4), (3,5), (4,3), (4,4), (5,3)}`. Die Eigenwerte stimmen mit Vielfachheit mit den Blöcken überein; die größte Abweichung ist 1,8·10⁻¹².
- [`test_valid.py`](../../scripts/fernziel/tb_sdp/test_valid.py) arbeitet an echten Arrays: gierig ausgedünnter Vollraum, `(q, n) = (2,4), (2,5), (3,4), (3,5), (4,4)`. Aus jedem Array werden die exakten `y` gebildet. Alle PSD-Bedingungen und Schnitte halten (≥ −10⁻¹⁵), und die drei Ziele ergeben genau `|C|`.
  - Negativkontrolle 1: `q^{n−2} − 1` Zeilen verletzen in allen fünf Fällen (N^F), (F1), (F2) und (H).
  - Negativkontrolle 2 (nur berichtet): Eine zufällige, nicht überdeckende Menge gleicher Größe verletzt in allen fünf Fällen die Flächenmatrix (N^F).

## 4. Rechnungen (S1, S2)

- **Hardware:** Intel Xeon 2,1 GHz, 4 Threads, 15 GB, Cloud-Container.
- **Software:** Python 3.13, cvxpy 1.9.4, Clarabel 0.11.1, SCS 3.3.2, numpy 2.5.3, scipy 1.18.1.
- **Budget:** Je Lauf 1800 s (Prozess-Zeitlimit). Kein Clarabel-Lauf zu den Zielzellen brauchte mehr als 2,3 s Wandzeit; die SCS-Gegenprobe bei `(5,7,5)` brauchte 61 s. Gesamter Sammellauf: §4.4.
- **Seeds:** keine. Die Löser sind deterministisch; die Tests nutzen feste Seeds.
- **Durchsatz** (`moves/sec`): entfällt, keine Suche.

### 4.1 Hauptwerte (aus `laeufe.jsonl`)

Wert → aufgerundete Schranke (Aufrundung mit Toleranz 10⁻⁶; `*`: Löserstatus `optimal_inaccurate`). LP = S1, SDP = S2; `lin`, `sq`, `cube` = Ziel `|C|`, `|C|²`, `|C|³`.

| `(t, t+2, q)` | LP lin | LP sq | SDP lin | SDP sq | SDP cube | bekannt |
|---|---|---|---|---|---|---|
| `(2,4,2)` | 4.597 → 5 | 4.597 → 5 | 5.000 → 5 | 5.000 → 5 | 5.000 → 5 | 5 |
| `(3,5,2)` | 9.333 → 10 | 9.333 → 10 | 10.000 → 10* | 10.000 → 10 | 10.000 → 10 | 10 |
| `(4,6,2)` | 19.200 → 20 | 19.200 → 20 | 20.914 → 21* | 20.978 → 21 | 20.993 → 21 | 21 |
| `(5,7,2)` | 38.838 → 39 | 38.838 → 39 | 42.000 → 42 | 42.000 → 42* | 42.000 → 42* | 42 |
| `(6,8,2)` | 78.712 → 79 | 78.712 → 79 | 84.703 → 85 | 84.839 → 85* | 84.866 → 85 | 85 |
| `(7,9,2)` | 158.476 → 159 | 158.476 → 159 | 169.879 → 170* | 169.999 → 170 | 170.000 → 170* | 170 |
| `(3,5,3)` | 28.588 → 29 | 28.606 → 29 | 30.222 → 31 | 30.736 → 31 | 30.899 → 31 | 33 (exakt) |
| `(4,6,3)` | 87.337 → 88 | 87.409 → 88 | 94.890 → 95* | 95.977 → 96 | 95.981 → 96 | ≥ 99 (Lit.), ≤ 111 (Tab.) |
| `(4,6,4)` | 263.772 → 264 | 263.861 → 264 | 273.718 → 274 | 276.713 → 277 | 277.286 → 278 | B2 278, Tab. 340 |
| `(5,7,5)` | 3180.122 → 3181 | 3180.639 → 3181 | 3258.738 → 3259 | 3275.765 → 3276 | 3280.804 → 3281 | B2 3295, Tab. 4250 |

### 4.2 Ablation an den Zielzellen (Würfelziel)

`--no-hull`: ohne (H); `--no-face-psd`: ohne (N^F). Residuen: kleinster Eigenwert relativ zur Blocknorm über alle PSD-Blöcke / kleinster linearer Schnitt am gelieferten Punkt.

| Zelle | Variante | Wert | Status | min. Residuum PSD / linear | Wandzeit s |
|---|---|---|---|---|---|
| `(4,6,4)` | cube | 277.286 → 278 | optimal | -1.3e-09 / -3.8e-11 | 0.93 |
| `(5,7,5)` | cube | 3280.804 → 3281 | optimal | -7.4e-09 / -8.1e-11 | 1.85 |
| `(4,6,4)` | LP sq --no-hull | 260.037 → 261 | optimal | – / -6.0e-09 | 0.55 |
| `(4,6,4)` | cube --no-hull | 277.286 → 278 | optimal | -6.8e-09 / -2.3e-10 | 1.05 |
| `(4,6,4)` | cube --no-face-psd | 265.616 → 266 | optimal | -1.0e-09 / -3.8e-08 | 0.89 |
| `(4,6,4)` | cube --no-hull --no-face-psd | 264.672 → 265 | optimal | -8.3e-10 / -3.5e-09 | 1.17 |
| `(4,6,4)` | cube --solver SCS | 277.278 → 278 | optimal | -1.1e-05 / -9.1e-07 | 6.55 |
| `(5,7,5)` | LP sq --no-hull | 3153.810 → 3154 | optimal | – / -4.7e-08 | 0.6 |
| `(5,7,5)` | cube --no-hull | 3280.804 → 3281 | optimal | -4.6e-09 / -1.2e-10 | 1.77 |
| `(5,7,5)` | cube --no-face-psd | 3190.107 → 3191* | optimal_inaccurate | -3.3e-08 / -1.3e-06 | 1.72 |
| `(5,7,5)` | cube --no-hull --no-face-psd | 3184.847 → 3185* | optimal_inaccurate | -2.8e-08 / -4.2e-09 | 1.43 |
| `(5,7,5)` | cube --solver SCS | 3279.675 → 3280* | optimal_inaccurate | -1.9e-04 / -1.3e-06 | 61.38 |

Die Flächen-Lokalisierung (N^F) trägt fast den ganzen Gewinn über die LP-Stufe (`(4,6,4)`: 266 → 278; `(5,7,5)`: 3191 → 3281). (H) ändert auf der SDP-Stufe nichts, auf der LP-Stufe +3,8 bzw. +26,8.

### 4.3 Festes `N`

Zulässigkeit mit `|C| = N`, `|C|² = N²`, `|C|³ = N³` gleichzeitig. `infeasible` ist Löseraussage ohne Zertifikat. `solver_error` (Clarabel bricht numerisch ab) bei 3288, 3292, 3295 wird nicht gewertet.

| Zelle | `N` | Status | min. Residuum PSD / linear | Wandzeit s |
|---|---|---|---|---|
| `(4,6,4)` | 272 | infeasible |  | 1.27 |
| `(4,6,4)` | 273 | infeasible |  | 1.01 |
| `(4,6,4)` | 274 | infeasible |  | 1.04 |
| `(4,6,4)` | 275 | infeasible |  | 0.99 |
| `(4,6,4)` | 276 | infeasible |  | 1.08 |
| `(4,6,4)` | 277 | infeasible |  | 1.07 |
| `(4,6,4)` | 278 | optimal_inaccurate | -3.3e-10 / 1.3e-06 | 0.95 |
| `(4,6,4)` | 279 | optimal_inaccurate | -7.6e-11 / 8.0e-06 | 0.92 |
| `(4,6,4)` | 280 | optimal_inaccurate | -1.6e-10 / 1.2e-05 | 1.08 |
| `(5,7,5)` | 3278 | infeasible |  | 1.76 |
| `(5,7,5)` | 3279 | infeasible |  | 1.69 |
| `(5,7,5)` | 3280 | infeasible |  | 1.67 |
| `(5,7,5)` | 3281 | infeasible |  | 1.84 |
| `(5,7,5)` | 3282 | infeasible |  | 1.87 |
| `(5,7,5)` | 3283 | infeasible |  | 1.76 |
| `(5,7,5)` | 3284 | optimal_inaccurate | -3.6e-10 / 1.6e-07 | 1.71 |
| `(5,7,5)` | 3285 | optimal_inaccurate | -2.9e-09 / 4.3e-07 | 1.63 |
| `(5,7,5)` | 3286 | optimal_inaccurate | -4.1e-09 / 6.6e-07 | 1.6 |
| `(5,7,5)` | 3287 | optimal_inaccurate | -5.0e-10 / 8.4e-07 | 2.23 |
| `(5,7,5)` | 3288 | solver_error |  | 1.62 |
| `(5,7,5)` | 3289 | optimal_inaccurate | -5.4e-11 / 1.2e-06 | 1.66 |
| `(5,7,5)` | 3290 | optimal_inaccurate | -9.3e-10 / 1.5e-06 | 1.7 |
| `(5,7,5)` | 3291 | optimal_inaccurate | -1.1e-11 / 1.5e-06 | 1.63 |
| `(5,7,5)` | 3292 | solver_error |  | 1.5 |
| `(5,7,5)` | 3293 | optimal_inaccurate | -2.3e-10 / 1.6e-06 | 1.88 |
| `(5,7,5)` | 3294 | optimal_inaccurate | -3.3e-10 / 1.8e-06 | 2.22 |
| `(5,7,5)` | 3295 | solver_error |  | 1.76 |

### 4.4 Gesamtlauf

87 Läufe in einem Sammellauf, Summe der Wandzeiten 182 s, Gesamtlauf 3 min 02 s (`run_all.py`, 04.12.2026). Dazu Entwicklungsläufe mit denselben Programmen (ohne Zwischenspeicher, unter 15 min) und die Tests (unter 30 s).

## 5. Einordnung

- An `(4,6,4)` erreicht das SDP genau B2, und auch die feste-`N`-Variante sperrt 277 und lässt 278 zu. An `(5,7,5)` bleibt es darunter. Die SDP-Stufe ist an beiden Zellen deutlich stärker als die LP-Stufe (+14 bzw. +100), aber nicht stärker als B2.
- Den größten Beitrag liefert die Flächen-Lokalisierung (N^F), siehe §4.2.
- Das Paar-LP aus `can-464` (275) liegt über unserem S1 (264). Seine Kodierung wurde nicht gelesen; sie liegt in einem anderen Repo, außerhalb des Auftrags. Der Unterschied ist nicht geklärt.
- **Einschätzung (D):** Um B2 an `(5,7,5)` zu schlagen, bräuchte man Bedingungen, die B2 tatsächlich benutzt: Symbolschnitt mit seltenstem Symbol, Verrechnung der Löcher außerhalb des Schnitts, ganzzahliges Abschneiden der Flächenüberschüsse (`π_q`). Eine allgemeine Tripel-Relaxation sieht davon nur Mittelwerte. Die nächste Stufe der Hierarchie, mit 4-Mengen etwa für die `x_0`-lokalisierte Flächenmatrix, ist nicht gerechnet.

## 6. Abbruch und Wiederaufnahme

Das Kriterium greift: S2 kommt an `(4,6,4)` nicht über 278 und an `(5,7,5)` nicht über 3295. S3 entfällt, `TB-SDP` ist geparkt. Wiederaufnahme nur mit einer neuen Bedingungsklasse, die über Tripelmittel hinausgeht, etwa Stufe 2 mit 4-Mengen oder B2-artige Schnitte als lineare Ungleichungen, und mit einer Vorhersage, warum sie `(5,7,5)` über 3295 hebt.

## 7. Reproduktion

```bash
cd scripts/fernziel/tb_sdp
python3 test_blocks.py && python3 test_reduce.py && python3 test_valid.py
python3 tb_sdp_solve.py --t 4 --q 4 --level sdp --obj cube     # 277.286
python3 tb_sdp_solve.py --t 5 --q 5 --level sdp --obj cube     # 3280.80
python3 tb_sdp_solve.py --t 5 --q 5 --level sdp --fixN 3283    # infeasible
python3 tb_sdp_solve.py --t 5 --q 5 --level sdp --fixN 3284    # optimal(_inaccurate), residuals ~1e-10
cd ../../.. && python3 scripts/fernziel/tb_sdp/run_all.py docs/fernziel/tb_sdp/laeufe.jsonl
```

Abhängigkeiten: `pip install cvxpy clarabel scs scipy` (nicht im Repo gepinnt).

## 8. Prüfliste für die Abnahme

1. §2, Gültigkeit jeder Bedingung für Mengen ohne doppelte Zeilen, besonders (H): Ist die Tangentenform für jedes `d = 0..n−2` richtig, und ist `A_2 ≥ C(n − d', 2)` richtig gezählt (jedes Wort im Abstand 2 liegt in genau einer Fläche durch `v`)?
2. §3, Blockzerlegung: Die Bruteforce-Tests decken `n ≤ 5` ab; die Zielzellen haben `n = 6, 7`. Die Zerlegung ist allgemein (Tensorstruktur), getestet ist sie nur bis `n = 5`.
3. Zielfunktionen: `|C|^p` als Linearform; geprüft an echten Arrays (§3).
4. Der Negativbefund ist numerisch: Primalpunkte mit relativen Eigenwerten ≥ −7,4·10⁻⁹ und linearen Schnitten ≥ −8,1·10⁻¹¹. Die Gegenprobe mit SCS gibt 277,28 und 3279,68; die zweite ist `optimal_inaccurate`, Residuum −1,9·10⁻⁴.
5. Unterschied S1 (264) zum Paar-LP aus `can-464` (275) ist ungeklärt.
