# Literaturprüfung Özbudak–Potapov (Regel 2c) (`docs/LITERATURE_CHECK_OZBUDAK_POTAPOV.md`)

- Datum: 2026-11-29, 17:20–18:00 MEZ. Prüfer: Claude (Opus 5.5), eine Sitzung, nur lesen.
- Eigenes Repo: `main @ 6a17720` (STATUS.md nennt noch `5ea6a20`). `ca-tools`: `main @ 2be5ad6`; PR `#102` `aa96e2c`,
  `#103` **`5407082`** (Auftrag nannte `f7540cb`, nicht mehr abrufbar; Dateien jetzt unter
  `submissions/ozbudak-potapov-phf-2026-11/`), `#104` `b8223ab`.
- Belegart: Lesen (git, Seitenabruf, Anhänge) plus ein Tabellenvergleich (F3). Kein Löser, kein Nachbau, keine Arrays geöffnet.
- Kürzel: **OP** = Özbudak–Potapov; **HOW102/103/104** = `HOW.md` der drei PRs; **SUPP** = `supplementary_systems.txt`.

## F1 Bauart (a) und (b)

**(a) über Gruppen** (HOW102 „Construction“, gleichlautend HOW104): `G` endliche abelsche Gruppe, `|G| = v`; `B` ganzzahlige
`r × s`-Matrix, `k = r + s`, `H = [-B^T I_s]`; Liste `X = (x_1, …, x_m)` aus `G^s` („Syndrome“). Zeilen
`(y, B^T y + x_z)`, `y ∈ G^r`, `z = 1..m`: Vereinigung von `m` Nebenklassen von `ker H = {(y, B^T y)}` in `G^k`,
`N = m · v^r`, Stärke `t = r + 1`. Also `N = m · v^(t-1)`. In SUPP heißen die Listen `K_4`, `K_5`, `K_6`, `K'_5`-Systeme
(Funktionen `rho_i(z)`), SUPP Z. 15–19.

**(b) über sechs Symbolen** (HOW102 „(b)“; SUPP Part 2, Z. 116–123): Alphabet `F_3 × {0,1}`, Symbol `xi + 3·eta`.
`B` über `F_3`, `r × s`, `k = r + s`; `m` Paare `(x_z, eta_z)`, `x_z ∈ F_3^s`, `eta_z ∈ {0,1}^k`. Eintrag in Spalte `j`:
`(xi_j, eta_{z,j})` mit `xi = (y, B^T y + x_z)`, `y ∈ F_3^r`. `N = m · 3^r`. Hier ist **`r` nicht `t - 1`**: z. B.
`t = 6`, `r = 2` (Mixed system 7, 8), `r = 3` (6), `r = 5` (3–5).

**(c) PR #103** ist keine Nebenklassen-Bauart: Potenzkonstruktion mit `PHF(4; 10816, 104, 3)` aus `F_8`, `F_13`, Zutat
zyklotomisches `CA(624; 3, 104, 6)`, `N = 6 + 4·618 = 2478` (HOW103 „Construction“, „Program“).

**Bewiesen vs. gesucht** (nach eigener Angabe, Manuskript ungelesen):
- explizit: System 1 (`Z_14`, `m = 15`) = „System von Satz 1.1 für `n = 7`, `omega = 2`“ (SUPP Z. 22; claims102 Zeile 1
  „explicit construction of the paper, no search“); PR #103 explizit.
- per Suche: Systeme 2–18 (Tabelle 3) und alle acht Mixed systems (SUPP Z. 10; HOW102 vorletzter Absatz).
- Geprüft haben OP alle Arrays durch volles Auszählen (HOW102 „Checks“, README Abschn. 4). Welche Bedingung an `X`
  die Stärke sichert, steht nur im Manuskript: **nicht entschieden**.

## F2 Verhältnis zu `L_t(R)` (Aussage A, `docs/PHASE7_T2_REDUCTION.md` §2–3)

Unsere Form: `L_t(R) = ⋃_{(c,d,a,b) ∈ R} [ (ev(c x^(t-2) + d x^(t-1)), a, b) + C ]` mit
`C = {(ev f, 0, 0) : deg f ≤ t-3} ⊂ GF(q)^(q+2)`, `GF(q)`-linear, Rang `t - 2`, `N = |R| · q^(t-2)`, `k = q + 2`.

Vergleich mit (a), `ker H` vom Rang `t - 1`, `N = m · v^(t-1)`, `k = t - 1 + s`:
1. **Kein Sonderfall von (a) in der Form `t = r + 1`** (Zählargument; Fassung nach Gegenlesen durch Claude Fable,
   29.11.2026). Ein Array der Form (a) mit `|G| = q` und Stärke `t` hat `m · q^(t-1)` verschiedene Zeilen (verschiedene
   Syndrome geben verschiedene Nebenklassen), `L_t(R)` hat `|R| · q^(t-2)`. Gleichheit verlangt `q | |R|`.
   Gegenbeispiele: `|R| = 34` bei `q = 5` (§1), `m = 690, 708, 733, 762, 791` bei `q = 25` (Paket 2). Die erste Fassung
   setzte einen Kern `K ⊃ C` voraus; das war unbegründet und ist gestrichen.
   **Gleiche Gestalt mit `r = t - 2`, wenn `q` prim ist** (Argument Fable, von keinem Dritten gelesen): `C` ist ein
   MDS-Code, also systematisch in den ersten `t - 2` Spalten, `C = {(y, B^T y)}` mit `B` über `F_p`, also ganzzahlig.
   Dann ist `L_t(R) = A(H, X)` in der Schreibweise von OP mit `r = t - 2`, `s = q + 4 - t`, `m = |R|`. HOW102 nennt für
   (a) nur Stärke `r + 1`; unsere Arrays haben Stärke `r + 2`. Für `q = p^e`, `e > 1`, ist `B` nicht ganzzahlig
   (`GF(q)`-Multiplikation ist kein ganzzahliger Skalar), dort passt die Schreibweise von (a) nicht.
2. **(a) ist kein Sonderfall von uns**: (a) läuft über beliebige abelsche `G` (`v = 12, 14, 15, 20, 21, 22, 24`, keine
   Primzahlpotenzen), beliebiges `k = r + s` ohne Polynomstruktur; wir brauchen `GF(q)`, `k = q + 2`.
3. **Gemeinsam**: beide sind Vereinigungen von Nebenklassen einer Untergruppe von `G^k` („syndrome construction“).
   Das allgemeine Prinzip steht bei uns bereits als Sitjar (2026), Lemma 1 (L7 §4 Nr. 5, L8 §4 Nr. 4).
4. **(b) ist näher an uns als (a)** (Argument, nicht im Manuskript geprüft): In (b) ist jede Zeilenmenge
   `(C' + x_z) × {eta_z}`, also eine Nebenklasse von `C' × {0}` in `(F_3 × Z_2)^k`, mit Rang `r` unter `t - 1` und
   freien Etiketten je Nebenklasse. Bei uns: Rang `t - 2`, zwei freie Etikettenspalten `a, b`. Verschieden bleiben
   Alphabet (`F_3 × {0,1}` gegen `GF(q)`), Lage der Etiketten (alle Spalten gegen zwei Zusatzspalten) und `k`.

Urteil F2: **verwandt**, weder Sonderfall noch Verallgemeinerung von (a) mit `t = r + 1`, soweit HOW und SUPP reichen; für
primes `q` dieselbe Schreibweise `A(H, X)`, aber mit `r = t - 2` (Nr. 1). Der Hinweis des
Auftraggebers stimmt für (a) (`m · v^(t-1)`, z. B. `N = 15·14^3`, `t = 4`), **nicht für (b)** (`N = m · 3^r`, `r` frei).

## F3 Zellenvergleich (einzige Rechnung)

OP: 19 Zellen (claims102: 14, external104: 4, constructions103: 1). Eigene: 13 `M_3`-Zellen
(`docs/phase9/LITERATURE_CHECK_M3.md` §2) und 50 gemergte Zellen bei `ca-tools @ 2be5ad6`
(`jeserigk-pgl-ccl-2026-11`: 13, PR `#88`; `jeserigk-ckrs-coset-2026-11`: 37, PR `#91`).

| Prüfung | Ergebnis |
|---|---|
| gleiche Zelle `(t, k, v)` | keine |
| Dominanz, gleiches `t`, `v`: `k ≥`, `N ≤` | keine, in beide Richtungen |
| Dominanz erweitert (`t' ≥ t`, `v' ≥ v`, `k' ≥ k`, `N' ≤ N`) | keine, in beide Richtungen |
| gemeinsame `(t, v)` | `(4,14)`: wir `k = 18`, `N = 82432`; OP `k = 6`, `N = 41160`. `(4,20)`: wir `k = 25/27`, `N = 351785/456250`; OP `k = 6`, `N = 176000`. `(5,12)`: wir `k = 15`, `N = 492128`; OP `k = 7`, `N = 290304` |

Belegart: Rechnung (Python, `t, k, v, N` aus den `claims.csv`/`external.csv` per git und aus L9 §2). Paket 2/3 und
Phase 9B wurden laut Auftrag schon verglichen und hier nicht wiederholt.

## F4 Von OP genannte Vorarbeit

- HOW102 und HOW104, „Built from“: „nothing“; ohne Namen der Satz, die Tabelle enthalte andere Vereinigungen von
  Nebenklassen linearer Codes, „none of them was used here“. Spalte `builds_on` in claims102 und external104:
  nur `new <Link auf HOW.md>`.
- **Nicht genannt**: CKRS 2010, der Tabelleneintrag „Coset-lift refinement of CKRS Lemma 3.3“, Sitjar 2026, Bai 2026,
  Bush 1952, unsere PRs `#88`/`#91`.
- HOW103 nennt Colbourn–Torres-Jiménez 2010 (heterogene Hashfamilien), Colbourn 2010 (Zyklotomie), Colbourn–Zhou
  2012; dazu das Tabellen-`CA(624; 3, 104, 6)` von C. Smolen als „nicht benutzt“.
- SUPP und README nennen keine Literatur. Das Literaturverzeichnis des Manuskripts: **nicht zugänglich**.

## F5 Folge für Paket 2 und 3

Stand der Pakete (`docs/phase8/submission_prep/pkg2|pkg3`, nur gelesen): `construction` = „Coset-lift refinement of
CKRS Lemma 3.3 …“; `builds_on` = `oa-bush1952;fuse-ckrs2010;polychrome-bai2026;[pgl-s2026;]new …`; `credit` = Justus
Jeserigk. Paket 2 nennt Sitjar nicht (Paket 3 nur für die zehn CP-SAT-Arrays).

Was für „keine Änderung“ spricht: OP bauen nicht auf uns, wir nicht auf OP; nach HOW/SUPP ist `L_t(R)` kein Sonderfall
von (a); öffentlich prüfbar sind OP erst seit 29.11. (Zenodo-Record angelegt 15:18 UTC laut JSON-Export; PR-Commits ab 19:20 +0300), unsere Bauart seit PR `#91`
(gemergt, `builds_on` verlinkt `PHASE7_T2_REDUCTION.md`) und seit 26.11. im Repo.

Was offen bleibt: (i) Der Titel spricht allgemein von „surjections over finite abelian groups“; ob das Manuskript einen
allgemeinen Satz enthält, der Nebenklassen kleineren Rangs mit freien Etikettenspalten umfasst (wie (b), F2 Nr. 4),
und damit Aussage A, ist ohne Text nicht zu sagen. (ii) Der SETA-Vortrag (Wuhan, September 2026, laut HOW102) liegt
vor unseren Daten; Inhalt und Folien: nicht zugänglich.

Formulierungsvorschlag, **nur falls** (i) oder (ii) sich bestätigt (Paketdateien nicht geändert):
- `HOW.md`, nach dem CKRS-Satz: „Arrays of the same type (unions of cosets of a subgroup, with free labels per coset)
  are also constructed by F. Ozbudak and V. N. Potapov, Covering arrays from surjections over finite abelian groups
  (manuscript, 2026), doi:10.5281/zenodo.24653969; our list `R` and the reduction to `M(R)` were found independently.“
- `builds_on`: kein Kürzel ergänzen, solange OP nicht gemergt sind und keinen Tabellenschlüssel haben.
- Zusätzlich unabhängig von OP: in Paket 2 `pgl-s2026` (Sitjar, Lemma 1) für das Nebenklassen-Prinzip prüfen.

## F6 Abdeckung der 19 Zellen (nur Beschreibung)

| Form | `t` | `k` | `v` |
|---|---|---|---|
| (a) | 4 | 6 | 14, 20, 22, 24 |
| (a) | 5 | 7 | 12 (`Z_2×Z_2×Z_3`), 14, 22 |
| (a) | 5 | 8 | 22 |
| (a) | 6 | 8 | 15, 21 |
| (b) | 4 | 6 | 6 |
| (b) | 5 | 10 | 6 |
| (b) | 6 | 9, 10, 11, 12, 18, 20 | 6 |
| PHF | 3 | 10816 | 6 |

Dazu ohne eigene Zelle: SUPP-Systeme 2, 3, 5, 8–11, 15 (`v = 5, 6, 10, 12, 15, 18, 21`), nicht eingereicht; Schranken
für `CAN(6, 17, 6)`, `CAN(6, 19, 6)` und `CAN(3, k, 6)`, `k < 10816`, durch Spaltenstreichen (README Abschn. 2).

## Quellen mit Lesestand

| Quelle | Lesestand |
|---|---|
| ca-tools PR `#102` `aa96e2c`: HOW.md, claims.csv | im Repo gelesen (git) |
| ca-tools PR `#103` `5407082`: HOW.md, constructions.csv, phf10816.json (Kopf) | im Repo gelesen (git); `f7540cb` nicht zugänglich |
| ca-tools PR `#104` `b8223ab`: submissions/HOW.md, external.csv | im Repo gelesen (git) |
| ca-tools `main @ 2be5ad6`: claims.csv von `#88`, `#91` | im Repo gelesen (git) |
| Zenodo-Record `24653969` (Metadaten) | JSON-Export von Justus angehängt, gelesen: `created` 2026-11-29T15:18:49Z, Version v1, Dataset, CC BY 4.0, keine `related_identifiers`/`references`; Seitenabruf selbst gescheitert |
| Zenodo `README.txt` | von Justus angehängt, gelesen; MD5 `14d7e998…8561899` = MD5 im Record (Screenshot) |
| Zenodo `supplementary_systems.txt` | von Justus angehängt, Z. 1–135 und Kopfzeilen gelesen; MD5 `e73a2dab…bde5af` = MD5 im Record (Screenshot) |
| Manuskript „Covering arrays from surjections over finite abelian groups“ | nicht zugänglich (Websuche, kein Treffer) |
| SETA-2026-Vortrag | nicht zugänglich (Websuche, kein Treffer) |
| Eigenes Repo: PHASE7_T2_REDUCTION §1–3, L7 §4, L8 §4, pkg2/pkg3, L9 §2 | im Repo gelesen (git) |

## Urteil

**(3) Ohne Manuskript nicht entscheidbar.** Nach HOW, SUPP und README ist `L_t(R)` weder Sonderfall noch
Verallgemeinerung von (a); das spräche für (1). Es fehlen: (i) der Text des Manuskripts, v. a. Satz 1.1, die
allgemeine Bedingung an die Syndrome und Abschnitt 9 (Form (b) mit Etiketten), mit Literaturverzeichnis; (ii) Datum und
Inhalt des SETA-Vortrags. Bestätigt keiner von beiden einen allgemeinen Satz, der Aussage A enthält, gilt (1).

## Nachtrag 02.12.2026: SETA-Vortrag (Lücke (ii) teilweise geschlossen)

Quelle: Tagungsheft *SETA 2026, The 13th International Conference on Sequences and Their Applications, Conference Program* (Hubei University; PDF von Justus, Hinweis von ChatGPT bei der Suche nach Konkurrenz), Abschnitt 4.4. **Keynote Ferruh Özbudak, Dienstag 22.09.2026, 09:00–10:00**, „Bounds and Constructions for Orthogonal and Covering Arrays“. Der letzte Teil des Abstracts betrifft die gemeinsame Arbeit mit V. Potapov: Covering Arrays aus Abbildungssystemen über endlichen abelschen Gruppen; die Überdeckung jeder ausgewählten Projektion wird als Surjektivitätsbedingung in einem passenden Quotienten ausgedrückt; einige explizite Beispiele, Vergleich mit Tabellenwerten (Wiedergabe sinngemäß).

- **Datum:** Der allgemeine Rahmen (Vereinigung von Nebenklassen, Überdeckung = Surjektivität im Quotienten) war damit spätestens am 22.09.2026 öffentlich, vor unseren Einreichungen zum Coset-Lift (November 2026).
- **Inhalt:** Das Abstract nennt keinen Satz, der Aussage A (Stärke-2-Bedingung an `M(R)` reicht für Stärke `t` des Lifts über Bush) enthält; es beschreibt das Grundprinzip, das auch Sitjar Lemma 1 und unsere Beweise (LIN-2D, LIN-3D: Kerne und Surjektivität je Projektion) tragen.
- **Urteil bleibt (3)**, Lücke (i) (Manuskript) offen. Folge für uns: kein `new` für den Coset-Lift (so seit ca-tools #145), und in jeder eigenen Methodenbeschreibung Özbudak–Potapov (Vortrag 22.09.2026, Manuskript) als Vorarbeit für den Rahmen nennen.
