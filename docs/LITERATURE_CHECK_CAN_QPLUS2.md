# Literaturkarte `CAN(t, q+2, q)`, `t >= 4`

- **Datum:** 2026-11-29. **Repo:** `main @ 73329c8`, Branch `docs/literatur-can-qplus2`.
- **Tabelle:** `chrispbsmolen/ca-tools @ 2be5ad6` (Git-Lesezugriff), gelesen: `tools/lower_bounds.py`, `table/lower_bounds.csv` (Kopf), `table/CONVENTIONS.md` (Stelle zu `lb`), `table/ca_frame.csv`, `table/references.csv` (nur die Schlüssel unten).
- **Belegart:** Literatur nur gelesen, keine Rechnung, kein Suchlauf. Die Quellen wurden über Websuche und Seitenabruf gelesen. Der Seitenabruf liefert den Text über ein Hilfsmodell. Wörtlich geprüft sind nur die zitierten Stellen, Tabelleninhalte sind abgelesen (siehe §6).
- **Lesestände:** je Quelle genau einer: „Volltext gelesen“, „nur Abstract oder Review gelesen“, „Suchspur, ungelesen“.

## 1. Regeln der Tabelle (`tools/lower_bounds.py`, `THEOREMS`)

Die Regel-IDs reichen von R0 bis R17. **R1, R4 und R11 gibt es nicht als eigene Regel.** „R1“ steht nur als Zusatz `; R1` im Ableitungstext von R5/R6 (Übernahme eines Seed-Werts auf größere `k`). Die vollen Angaben kommen aus `table/references.csv`.

| Regel | Aussage (ca-tools) | Schlüssel | volle Angabe laut ca-tools |
| --- | --- | --- | --- |
| R0 | `CAN(t,k,v) >= v^t` | — | — |
| R2 | `CAN(t,k,v) >= v CAN(t-1,k-1,v)` (fixing a symbol) | `lb-lkklf2011` (+ Schlüssel der Vorstufe) | Lawrence, Kacker, Lei, Kuhn, Forbes, A survey of binary covering arrays, Electron. J. Combin. 18 (2011) P84, doi 10.37236/571 |
| R3 | `CAN(2,k,2)` = kleinstes `N` mit `C(N-1, ceil(N/2)) >= k` | `binary-ks1973; binary-k1973` | Kleitman, Spencer, Discrete Math. 6 (1973) 255–262, Thm. 1; Katona, Period. Math. Hungar. 3 (1973) 19–26 |
| R5 | published value (Seed aus `table/lower_bound_seeds.csv`) | je Seed | je Seed; **kein Seed in der Spalte `k = v + 2`, `t >= 4`** |
| R6 | binär, `t = 3`, Treppenstufen | `lb-cko2012` | Choi, Kim, Oh, Discrete Math. 312 (2012) 2958–2968, Thm. 4.7, 4.8 |
| R7 | binär, `t >= 3`, Kleitman–Spencer (17) | `binary-ks1973` | Kleitman, Spencer 1973, (17) S. 261 |
| R8 | binär, `t >= 3`, Kleitman–Spencer (8) | `binary-ks1973` | Kleitman, Spencer 1973, (8) S. 259 |
| R9 | `CAN(2,k,v) >= v^2+2` für `k >= v+2`, `v >= 3` | `lb-smm1998` | Stevens, Moura, Mendelsohn, Des. Codes Cryptogr. 15 (1998) 279–299, §4.1, S. 291 |
| R10 | `k <= (1/2) C(floor(2N/v), floor(N/v))` | `lb-pt1989` | Poljak, Tuza, J. Combin. Theory A 51 (1989) 111–116, Thm. 1, S. 113 |
| R12 | `CAN(2,k,v) >= v^2+3` für `k >= v+2`, `v >= 4` | `lb-smm1998` | SMM 1998, Thm. 6, S. 292–293 |
| R13 | kein OA vom Index 1 mit so vielen Spalten: `v^t+1` falls (`v` ungerade, `t < v`, `k >= v+t-1`) oder (`v` gerade, `t < v`, `k >= v+t`) oder (`t >= v`, `k >= t+2`) | `oa-bush1952` | Bush, Orthogonal arrays of index unity, Ann. Math. Statist. 23 (1952) 426–434, S. 427 und 431 |
| R14 | kein OA vom Index 1: Thm. 2.2 (`t = 3`, `v ≡ 2 mod 4`, `v >= 6`, `k >= v+1`); Kor. 1 (`v` gerade, `36 ∤ v`, `4 <= t < v`, `k >= v+t-2`); Thm. 3.3 (`CAN(4,7,5) >= 626`) | `lb-kp1975` | Kounias, Petros, Orthogonal arrays of strength three and four with index unity, Sankhya Ser. B 37 (1975) 228–240 (ohne DOI) |
| R15 | `CAN(3,v+2,v) >= v^3 + c(v)`, `v` ungerade | `fuse-ckrs2010` | Colbourn, Kéri, Rivas Soriano, Schlage-Puchta, Discrete Appl. Math. 158 (2010) 1158–1180, Thm. 8.1 |
| R16 | `k <= (1/2) C(2 floor(N/v) + delta, floor(N/v))` | `lb-smm1998` | SMM 1998, Thm. 4, Gl. (4) |
| R17 | set packing bound | `lb-smm1998` | SMM 1998, Kor. 3, Gl. (7) |

In der Spalte kommen außerdem diese Schlüssel vor: `lb-kmnnos2020` (Kokkala, Meagher, Naserasr, Nurmela, Östergård, Stevens, J. Combin. Des. 28 (2020) 5–24) und `lb-khks2023` (Kampel, Hiess, Kotsireas, Simos, J. Combin. Des. 31 (2023) 205–261). Beide hängen über R2 an Vorstufen mit `v = 6`.

## 2. Spalte `k = q + 2`, `t >= 4` (`table/ca_frame.csv @ 2be5ad6`)

Kontrolle: **52 Zellen, R0 38, R2 7, R14 5, R13 2** (stimmt mit dem Auftrag überein). Die Spalte enthält auch Nicht-Primzahlpotenzen (PP = nein, 22 Zellen). Die Frage betrifft nur die 30 PP-Zellen (R0 25, R14 3, R13 2), die anderen sind der Vollständigkeit halber aufgeführt.

| t | q | PP | N | lb | Regel | N − lb | tier | Bauart laut Tabelle (gekürzt) |
| - | - | - | - | - | - | - | - | - |
| 4 | 3 | ja | 81 | 81 | R0 | 0 | CITED | Derive from strength 5 |
| 4 | 4 | ja | 340 | 257 | R13 | 83 | CITED | simulated annealing (CKRS) |
| 4 | 5 | ja | 825 | 626 | R14 | 199 | VERIFIED | Union of 33 cosets of a linear [7,2] code over… |
| 4 | 6 | nein | 1957 | 1476 | R2 | 481 | VERIFIED | Post-optimisation: delete a run and repair the… |
| 4 | 7 | ja | 3332 | 2401 | R0 | 931 | VERIFIED | Coset-lift refinement of CKRS Lemma 3.3 over B… |
| 4 | 8 | ja | 5824 | 4097 | R14 | 1727 | VERIFIED | Coset-lift refinement of CKRS Lemma 3.3 over B… |
| 4 | 9 | ja | 9396 | 6561 | R0 | 2835 | VERIFIED | Coset-lift refinement of CKRS Lemma 3.3 over B… |
| 4 | 10 | nein | 14562 | 10010 | R2 | 4552 | CITED | orthogonal array fuse postop NCK |
| 4 | 11 | ja | 21175 | 14641 | R0 | 6534 | VERIFIED | Coset-lift refinement of CKRS Lemma 3.3 over B… |
| 4 | 12 | nein | 28486 | 20737 | R14 | 7749 | CITED | orthogonal array fuse postop NCK |
| 4 | 13 | ja | 41743 | 28561 | R0 | 13182 | VERIFIED | Coset-lift refinement of CKRS Lemma 3.3 over B… |
| 4 | 14 | nein | 65393 | 38430 | R2 | 26963 | CITED | orthogonal array fuse fuse postop NCK |
| 4 | 15 | nein | 65534 | 50625 | R0 | 14909 | CITED | orthogonal array fuse |
| 4 | 16 | ja | 83519 | 65537 | R14 | 17982 | CITED | orthogonal array fuse |
| 4 | 17 | ja | 122825 | 83521 | R0 | 39304 | VERIFIED | Coset-lift refinement of CKRS Lemma 3.3 over B… |
| 4 | 18 | nein | 130319 | 104994 | R2 | 25325 | CITED | orthogonal array fuse |
| 4 | 19 | ja | 192052 | 130321 | R0 | 61731 | VERIFIED | Coset-lift refinement of CKRS Lemma 3.3 over B… |
| 4 | 22 | nein | 279839 | 234278 | R2 | 45561 | CITED | orthogonal array fuse |
| 4 | 24 | nein | 390623 | 331777 | R14 | 58846 | CITED | orthogonal array fuse |
| 5 | 4 | ja | 1024 | 1024 | R0 | 0 | CITED | orthogonal array |
| 5 | 5 | ja | 4250 | 3126 | R13 | 1124 | VERIFIED | Coset-lift refinement of CKRS Lemma 3.3 over B… |
| 5 | 6 | nein | 11664 | 8424 | R2 | 3240 | CITED | Xu-Ji-Dong |
| 5 | 7 | ja | 23324 | 16807 | R0 | 6517 | VERIFIED | Coset-lift refinement of CKRS Lemma 3.3 over B… |
| 5 | 8 | ja | 46592 | 32768 | R0 | 13824 | VERIFIED | Coset-lift refinement of CKRS Lemma 3.3 over B… |
| 5 | 9 | ja | 84564 | 59049 | R0 | 25515 | VERIFIED | Coset-lift refinement of CKRS Lemma 3.3 over B… |
| 5 | 10 | nein | 159639 | 100000 | R0 | 59639 | CITED | orthogonal array fuse postop NCK |
| 5 | 11 | ja | 232925 | 161051 | R0 | 71874 | VERIFIED | Coset-lift refinement of CKRS Lemma 3.3 over B… |
| 5 | 12 | nein | 371273 | 248832 | R0 | 122441 | CITED | orthogonal array fuse postop NCK |
| 5 | 13 | ja | 542659 | 371293 | R0 | 171366 | VERIFIED | Coset-lift refinement of CKRS Lemma 3.3 over B… |
| 5 | 15 | nein | 1048574 | 759375 | R0 | 289199 | CITED | orthogonal array fuse |
| 5 | 16 | ja | 1419855 | 1048576 | R0 | 371279 | CITED | orthogonal array fuse |
| 5 | 17 | ja | 2127329 | 1419857 | R0 | 707472 | VERIFIED | poly2 + pencil cover of AG(2,q) (certificates/… |
| 5 | 18 | nein | 2476097 | 1889568 | R0 | 586529 | CITED | orthogonal array fuse |
| 5 | 19 | ja | 3710719 | 2476099 | R0 | 1234620 | VERIFIED | poly2 + pencil cover of AG(2,q) (certificates/… |
| 5 | 22 | nein | 6436341 | 5153632 | R0 | 1282709 | CITED | orthogonal array fuse |
| 5 | 24 | nein | 9765623 | 7962624 | R0 | 1802999 | CITED | orthogonal array fuse |
| 6 | 5 | ja | 15625 | 15625 | R0 | 0 | CITED | orthogonal array |
| 6 | 6 | nein | 70761 | 47952 | R2 | 22809 | CITED | orthogonal array fuse postop NCK |
| 6 | 7 | ja | 163268 | 117649 | R0 | 45619 | VERIFIED | Coset-lift refinement of CKRS Lemma 3.3 over B… |
| 6 | 8 | ja | 372736 | 262144 | R0 | 110592 | VERIFIED | Coset-lift refinement of CKRS Lemma 3.3 over B… |
| 6 | 9 | ja | 761076 | 531441 | R0 | 229635 | VERIFIED | Coset-lift refinement of CKRS Lemma 3.3 over B… |
| 6 | 10 | nein | 1771559 | 1000000 | R0 | 771559 | CITED | orthogonal array fuse |
| 6 | 11 | ja | 2650021 | 1771561 | R0 | 878460 | VERIFIED | poly2 + pencil cover of AG(2,q) (certificates/… |
| 6 | 12 | nein | 4826807 | 2985984 | R0 | 1840823 | CITED | orthogonal array fuse |
| 6 | 13 | ja | 9253764 | 4826809 | R0 | 4426955 | CITED | extended OA (Colbourn) |
| 6 | 15 | nein | 16777214 | 11390625 | R0 | 5386589 | CITED | orthogonal array fuse |
| 6 | 16 | ja | 24137567 | 16777216 | R0 | 7360351 | CITED | orthogonal array fuse |
| 6 | 17 | ja | 46771760 | 24137569 | R0 | 22634191 | CITED | extended OA (Colbourn) |
| 6 | 18 | nein | 47045879 | 34012224 | R0 | 13033655 | CITED | orthogonal array fuse |
| 6 | 19 | ja | 91485342 | 47045881 | R0 | 44439461 | CITED | extended OA (Colbourn) |
| 6 | 22 | nein | 148035887 | 113379904 | R0 | 34655983 | CITED | orthogonal array fuse |
| 6 | 24 | nein | 244140623 | 191102976 | R0 | 53037647 | CITED | orthogonal array fuse |

### 2.1 Zellen mit `lb = N` (nichts offen)

`(t, q) = (4, 3)`: `CAN = 81`; `(5, 4)`: `CAN = 1024`; `(6, 5)`: `CAN = 15625`. In allen drei Fällen ist `t >= q` und `k = t + 1`. Bauart laut Tabelle: „Derive from strength 5“ bzw. „orthogonal array“. Exakt nach Tabelle, keine Literatur nötig.

### 2.2 Abgleich mit `docs/LITERATURE.md`

| ca-tools-Schlüssel | im Register? | Lesestand dort |
| --- | --- | --- |
| `oa-bush1952` | ja, `Bush1952` | ungelesen |
| `fuse-ckrs2010` | ja, `CKRS2010` | Volltext Preprint S. 1–5, 7, 9, 23, 25–35; ob Thm. 8.1 darunter fällt, vermerkt das Register nicht |
| `lb-kp1975` | nein | — |
| `lb-smm1998`, `lb-lkklf2011`, `lb-kmnnos2020`, `lb-khks2023`, `lb-pt1989`, `lb-cko2012`, `binary-ks1973`, `binary-k1973` | nein | — |
| Quellen der Bauart (`cphf-smc2006`, NCK) | `SMC2006` ungelesen; `NCK2013` ungelesen | — |

Die Quellen in §3 (KKO2015, KO2016, Ball2012, BDB2012) stehen nicht im Register. Laut Auftrag kommen keine neuen Registerzeilen dazu.

## 3. Antworten

### L1 Existenz von `OA(q^t; t, q+2, q)`

Ein `CA(q^t; t, k, q)` ist ein OA vom Index 1. Ein OA vom Index 1 mit `k` Spalten ist ein (eventuell nichtlinearer) MDS-Code `(k, q^t, k−t+1)_q` (KO2016, Einleitung: „given any k coordinates, each k-tuple … occurs … in exactly one codeword“). Fehlt das OA, gilt `CAN >= q^t + 1`. Diese Folgerung benutzt ca-tools selbst in R13/R14.

| Zellen (R0, PP) | Tabelle `lb` | linear | nichtlinear | Beleg |
| --- | --- | --- | --- | --- |
| `q = 7`, `t = 4, 5, 6` | `2401`, `16807`, `117649` | ausgeschlossen | **ausgeschlossen** | KKO2015 Thm. III.7 (jeder `(k+d−1, 7^k, d)_7`-Code mit `k, d >= 3` ist äquivalent zu einem linearen) und Kor. III.8 (MDS-Code existiert genau für `n <= q + 1`, `q = 5, 7`); KO2016 Tab. 2: Spalte `n = 9`, Einträge `0` für `k = 2..7` |
| `q = 8`, `t = 5, 6` | `32768`, `262144` | ausgeschlossen | **ausgeschlossen** (Tabellenablesung, siehe §6) | KO2016 Tab. 4: `n = 10`, `k = 5, 6`: `0` Klassen; Abschnitt 4: „all 8-ary MDS codes with d≥5 or k≥4, d=4 are equivalent to a linear code“ |
| `q = 11, 13, 17, 19`, `t = 4, 5, 6` (12 Zellen) | `q^t` | ausgeschlossen (`k = t <= p`) | **offen** in den gelesenen Quellen | Ball2012 Thm. 1.7, S. 735: Größe `<= q + k + 1 − min(k, p)`. Die Aussage gilt für Vektormengen, also lineare Codes. Für nichtlineare Codes beweist Ball2012 keine Schranke (Remark 9.5, S. 745) |
| `q = 9`, `t = 4` | `6561` | ausgeschlossen laut Abstract BDB2012 (`k <= 2p − 2 = 4`) | offen | Ball2012 Thm. 1.7 allein gibt `<= 11`, schließt also nicht aus |
| `q = 9`, `t = 5, 6`; `q = 16`, `t = 5, 6` | `q^t` | nicht entschieden (Ball2012 Thm. 1.7 gibt `<= 12`, `13`, `19`, `20`; BDB2012 deckt `k > 2p − 2` nicht ab) | offen | — |
| `t = 4`, `q = 3`; `t = 5`, `q = 4`; `t = 6`, `q = 5` | `= N` | OA existiert (§2.1) | — | Tabelle |

**Ergebnis L1:** In 5 der 25 R0-PP-Zellen ist das OA ausgeschlossen, auch nichtlinear: `(t, q) = (4, 7), (5, 7), (6, 7), (5, 8), (6, 8)`. Für diese Zellen liefert die Literatur `CAN >= q^t + 1`, die Tabelle nur `q^t`. Für `q >= 9` ist die nichtlineare Existenz in keiner gelesenen Quelle entschieden. Zum Abgleich der R13/R14-Zellen mit PP: `(4,5)` und `(5,5)` (`q = 5`, KKO2015 Thm. III.7 mit Ball2012) sowie `(4,8)` (KO2016 Tab. 4, `n = 10`, `k = 4`: `0`) passen zu den Tabellenwerten, ohne sie zu verbessern. `(4,4)` und `(4,16)` berühren die gelesenen Quellen nicht.

### L2 Jenseits von „+1“

**Nicht entschieden.** In den gelesenen Quellen steht keine Schranke `CAN >= q^t + c` mit `c > 1` für `t >= 4` in dieser Spalte und kein allgemeiner Satz, der eine liefert. Die einzige Regel der Tabelle mit `c > 1` jenseits von `t = 2` ist R15 (`t = 3`, CKRS2010 Thm. 8.1). R14 Thm. 3.3 (`626`) ist `+1`. Grund für „nicht entschieden“: KP1975 und SMM1998 sind ungelesen (§5), und die Suche nach `t = 4`-Schranken lieferte nur Arbeiten zu oberen Schranken.

### L3 Exakte Werte

**Nicht entschieden.** Außer den drei Zellen aus §2.1 ist in keiner gelesenen Quelle ein Wert der Spalte mit `t >= 4` exakt bestimmt. KKO2015/KO2016 geben nur `CAN >= q^t + 1`. Die kleinsten Abstände `N − lb` in PP-Zellen sind `83` (`(4, 4)`) und `199` (`(4, 5)`). Die Suche war nicht vollständig (keine Klassifikationsarbeit zu `CAN(4, 6, 4)` gefunden).

## 4. Bezug zu `M(R)`

Die Sätze U, U', C.1, C.2 und B2 aus `docs/THEOREMS.md` begrenzen `|R|` im Modell `M(R)` für `k = q + 2`, also nur Listen, deren Lift `L_t(R)` die Größe `|R| · q^(t−2)` hat. Sie sagen nichts über `CAN(t, q+2, q)`. Umgekehrt sagen KKO2015, KO2016 und Ball2012 nichts über `|R|`. Hier wird aus keiner Seite etwas über die andere abgeleitet. Der Abstand zwischen `q^t + 1` (Literatur) und den Modellgrößen bleibt ohne Aussage.

## 5. Quellen und Suchspuren

| Kürzel | Angabe | Lesestand | Fundstelle |
| --- | --- | --- | --- |
| KKO2015 | J. I. Kokkala, D. S. Krotov, P. R. J. Östergård, „On the classification of MDS codes“; Zeitschriftenangabe IEEE Trans. Inform. Theory 61(12) (2015) 6485–6492 nur sekundär (Katalogeintrag) | Volltext gelesen (arXiv-Fassung, abgerufen unter `arxiv.org/pdf/1411.5822`; Nummer im Text selbst nicht gesehen) | Abstract; Thm. III.7, Kor. III.8, §III |
| KO2016 | J. I. Kokkala, P. R. J. Östergård, „Further results on the classification of MDS codes“; Zeitschriftenangabe Adv. Math. Commun. 10(3) (2016) 489–498 nur sekundär | Volltext gelesen (arXiv-Fassung, abgerufen unter `arxiv.org/pdf/1504.06982` und `ar5iv`; Nummer im Text selbst nicht gesehen) | Einleitung; §4, Tab. 2 (`q = 7`), Tab. 4 (`q = 8`) |
| Ball2012 | S. Ball, „On sets of vectors of a finite vector space in which every subset of basis size is a basis“, J. Eur. Math. Soc. 14 (2012) 733–748, `doi:10.4171/JEMS/316` (auf dem PDF gesehen) | Volltext gelesen | Thm. 1.7 (S. 735), Lemma 1.3 (S. 734), Conj. 1.4 (S. 734), Remark 9.5 (S. 745) |
| BDB2012 | S. Ball, J. De Beule, „… every subset of basis size is a basis II“, Des. Codes Cryptogr. (2012) | nur Abstract oder Review gelesen (arXiv-Abstract, Suchtreffer) | Abstract: MDS-Vermutung für `k <= 2p − 2`, `q` keine Primzahl |
| Bush1952 | Ann. Math. Statist. 23 (1952) 426–434, `doi:10.1214/aoms/1177729387` (auf Project Euclid gesehen) | nur Abstract oder Review gelesen | Abstract: Schranke hängt von der Parität von `s` ab |
| KP1975 | Kounias, Petros 1975 | Suchspur, ungelesen | Suche ohne Volltreffer |
| SMM1998 | Stevens, Moura, Mendelsohn 1998 | Suchspur, ungelesen | — |
| CKRS2010 | Colbourn, Kéri, Rivas Soriano, Schlage-Puchta 2010 | Suchspur, ungelesen (in dieser Sitzung; Register siehe §2.2) | — |
| KMNNOS2020 | Kokkala, Meagher, Naserasr, Nurmela, Östergård, Stevens 2020 | Suchspur, ungelesen | laut ca-tools Thema `t = 2` |
| Fan2026 | X. Fan, MDS-Vermutung für ungerade Charakteristik, `arXiv:2610.03740` (Suchtreffer, nur linear) | Suchspur, ungelesen | — |
| BGL | Ball, Gamboa, Lavrauw, additive MDS-Codes (Suchtreffer: MDS-Vermutung „known to hold for all MDS codes over alphabets of size at most 8“) | Suchspur, ungelesen | — |

Die Suchspuren des Auftraggebers sind so eingeordnet: Bush 1952 (Abstract), Kounias–Petros 1975 (ungelesen), Ball 2012 (Volltext, gilt nur linear), Kokkala–Krotov–Östergård (Volltext; deckt `q = 5, 7`, mit KO2016 auch `q = 8`), Stevens–Moura–Mendelsohn 1998, CKRS 2010 und Kokkala u. a. 2020 (ungelesen).

## 6. Nicht gefunden / nicht zugänglich

- **KP1975:** kein Volltext und kein Abstract gefunden, also nicht zugänglich.
- **SMM1998, CKRS2010 Thm. 8.1, KMNNOS2020:** in dieser Sitzung nicht abgerufen (für L2/L3 nur Randbezug).
- **Ablesung KO2016 Tab. 4:** In der `ar5iv`-Fassung sind die Ziffern verdoppelt („*00“, „*11“). Gelesen ist das als `0` bzw. `1`. Ein Satz in §4 nennt die Nichtexistenz von `(10,3)_8`, während Tab. 4 dort `1` zeigt. Dieser Widerspruch betrifft `k = 3` und ist nicht aufgelöst. Die Einträge `k = 5, 6` bei `n = 10` stehen in beiden Abrufen als `0`, die Zeitschriftenfassung ist nicht gelesen.
- **Nichtlineare MDS-Codes der Länge `q + 2` für `q >= 9`:** keine Quelle gefunden, die sie ausschließt oder baut.

## 7. Hebel

1. **`(t, q) = (4, 7)`, `(5, 7)`, `(6, 7)`:** Tabelle `lb = 2401`, `16807`, `117649` (R0); Literatur `CAN >= q^t + 1`. Quelle: KKO2015 Thm. III.7 + Kor. III.8 (Volltext gelesen).
2. **`(t, q) = (5, 8)`, `(6, 8)`:** Tabelle `lb = 32768`, `262144` (R0); Literatur `CAN >= q^t + 1`. Quelle: KO2016 Tab. 4 und §4 (Volltext gelesen, Ablesung mit Vorbehalt §6).
3. **`q = 11, 13, 17, 19`, `t = 4..6`** (z. B. `(4, 11)`, Tabelle `lb = 14641`): Die Existenz des nichtlinearen OA ist in den gelesenen Quellen offen, linear ist es durch Ball2012 Thm. 1.7 ausgeschlossen.
