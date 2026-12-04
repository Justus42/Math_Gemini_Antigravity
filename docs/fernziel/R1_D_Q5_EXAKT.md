# R1-D: exakte Überdeckung bei `q = 5`, `k = 7` (`docs/fernziel/R1_D_Q5_EXAKT.md`)

- **Datum/Phase:** 04.12.2026, Fernziel R1, Zeile „Grenzfall `Ω = 0`“ ([`FERNZIEL.md`](FERNZIEL.md) §2). Auftrag: [`AUFTRAG_R1D_Q5_EXAKT.md`](AUFTRAG_R1D_Q5_EXAKT.md). Freigabe: Justus (Sitzungsauftrag 04.12.2026).
- **Ausführung:** Claude Code (Opus). **Abnahme:** offen (Claude Fable). Keine Selbstabnahme, nicht gegengelesen.
- **Lauf-ID:** `R1D-Q5-EXAKT`.
- **Zielzelle:** keine `CA`-Zelle im engeren Sinn; Frage nach einer Menge `F` nicht konstanter Wörter in `{0..4}^7`, die jedes nicht konstante Tripelobjekt genau einmal trifft (notwendig für `CA(N; 3, 7, 5)` mit `Ω = 0`, jedes `N`). Vergleich Tabelle: `CA(165; 3, 7, 5)`, `Δ = 40`.

## 0. Ergebnis

**Für `q = 5`, `k = 7` gibt es keine solche Menge `F`.** Damit hat kein `CA(N; 3, 7, 5)`, gleich welches `N`, den ganzen Paarüberschuss auf einer gemeinsamen Permutation (`Ω = 0`; Reduktion: [`R1_C_STREUUNG.md`](R1_C_STREUUNG.md) §2.1).

**Belegart:** Rechnung mit geprüftem DRAT-Zertifikat + Argument (Gleichwertigkeit der Kodierung, §3; nicht gegengelesen). Zweimal entschieden: (i) **monolithisch ohne jede Symmetriereduktion** (eine Formel, CaDiCaL `UNSAT` in 2 930 s, `drat-trim` `s VERIFIED` in 1 134 s); (ii) über 25 Symmetriefälle (§2), 25/25 `UNSAT`, 25/25 `s VERIFIED`; der schwerste Fall zusätzlich über 52 Unterfälle, 52/52 `s VERIFIED`. Weil (i) ohne Reduktion auskommt, hängt das Ergebnis nicht an §2.

**Was nicht erreicht wurde:** Der zweite, unabhängige Weg (Exact Cover, Algorithmus X) hat `q = 5`, `k = 7` im Budget **nicht entschieden** (§4). Das Ergebnis stützt sich nach Auftrag §3 („oder das Zertifikat geprüft ist“) auf die geprüften Zertifikate; eine Übereinstimmung mit Exact Cover liegt für `q = 5`, `k = 7` nicht vor. Beide Wege stimmen in allen Kontrollen überein (§1).

## 1. Gate 0 (Positivkontrollen), beide bestanden

| Kontrolle | Erwartung | DLX (`r1d_dlx`) | SAT direkt (`r1d_sat_encode.py`) | SAT hierarchisch (`r1d_sat_encode_hier.py`) |
|---|---|---|---|---|
| (a) `q = 3`, `k = 5` | keine Lösung | `UNSAT`, 174 Knoten, alle Zweige (`--all`) | `UNSAT` (0,01 s), `drat-trim` `s VERIFIED` | `UNSAT`, `drat-trim` `s VERIFIED` |
| (b) `q = 5`, `k = 6` | Lösung | Lösung, `|F| = 125`, 314 Knoten | Lösung, `|F| = 124` (0,5 s) | Lösung, `|F| = 124` (0,3 s) |
| Zusatz `q = 3`, `k = 4` | Lösung | 27 Lösungen (`--all`) | 27 Lösungen (Aufzählung mit Sperrklauseln) | 27 Lösungen |

- Referenz (a): [`scripts/pruefer/r1c_s0_exactcover.py`](../../scripts/pruefer/r1c_s0_exactcover.py) gibt ebenfalls keine Lösung (162 Knoten).
- Jede gefundene Lösung wurde mit dem eigenen Prüfer [`r1d_check_cover.py`](../../scripts/r1d/r1d_check_cover.py) nachgezählt: jedes nicht konstante Objekt genau einmal; `t(a)` je Spaltentripel gleich (`q = 5`, `k = 6`: `(1,1,1,1,1)` bzw. `(1,1,1,1,0)`, `(0,1,1,1,1)`; `q = 3`, `k = 4`: `(2,2,0)`).
- Rechenprobe für §3: Lösungszahl (bei SAT durch Aufzählen mit Sperrklauseln über die Wortvariablen) für `(q, k) = (2, 4), (2, 5), (2, 6), (3, 4)`: DLX `2, 1, 1, 27`, direkt `2, 1, 1, 27`, hierarchisch `2, 1, 1, 27`; `(3, 5)`: alle drei `0`.

## 2. Symmetrie und Fallteilung (Argument)

Erlaubt sind Spaltenpermutationen und **eine gemeinsame** Symbolpermutation `π` (Auftrag §2). Beide bilden nicht konstante Wörter auf nicht konstante Wörter und nicht konstante Tripelobjekte bijektiv auf nicht konstante Tripelobjekte ab; ist `F` Lösung, so auch `gF`.

**Fallteilung.** Sei `O0 = ({0,1,2}, (0,0,1))`. Jede Lösung enthält genau ein Wort `w = (0,0,1,x3,x4,x5,x6)`, das `O0` trifft. Die Untergruppe `H = S_4` (Spalten 3–6) × `S_3` (gemeinsame Umbenennung der Symbole 2, 3, 4; 0 und 1 fest) lässt `O0` fest. Für `g ∈ H` ist `gF` Lösung und `g(w)` das Wort von `gF`, das `O0` trifft. Also genügt je `H`-Bahn von `(x3, …, x6)` ein Vertreter. [`r1d_cases.py`](../../scripts/r1d/r1d_cases.py) wählt das lexikografisch kleinste Bild (Sortieren der vier Einträge unter allen 6 Umbenennungen) und liefert **25 Fälle**. Vollständigkeit: jedes Tupel in `{0..4}^4` wird auf genau einen der 25 Vertreter abgebildet (die Funktion ist auf ganz `{0..4}^4` definiert). Der Tausch der Spalten 0 und 1 wurde nicht benutzt (keine weitere Reduktion).

Je Fall wird das Wort `w` als Einheitsklausel gesetzt. Weitere Symmetriebrechung gibt es nicht.

## 3. SAT-Kodierungen

**Direkt** ([`r1d_sat_encode.py`](../../scripts/r1d/r1d_sat_encode.py)): eine Variable je nicht konstantem Wort (78 120); je Objekt (4 200) eine Klausel „mindestens eins“ über 625 Wörter und „höchstens eins“ als sequentieller Zähler (Sinz). 2 698 920 Variablen, 7 862 400 Klauseln. Bei `q = 5`, `k = 7` zu langsam (monolithisch nach 10 min offen; Fall `0010234` nach 240 s offen, Fall `0010000` nach 150 s offen). Für das Ergebnis nicht benutzt.

**Hierarchisch** ([`r1d_sat_encode_hier.py`](../../scripts/r1d/r1d_sat_encode_hier.py)), Grundlage des Ergebnisses. Variablen `z(K, v)` für Spaltenmengen `K` mit `4 ≤ |K| ≤ 7` und nicht konstantes `v ∈ {0..4}^K`; Bedeutung „ein Wort aus `F` hat `v` auf `K`“. Die Variablen mit `|K| = 7` sind die Wörter (gleiche Nummerierung wie die direkte Kodierung). Klauseln:

- (A) für jedes nicht konstante Tripelobjekt `(J, u)` und jede Spalte `c ∉ J`: genau ein `s` mit `z(J ∪ {c}, (u, s))`;
- (B) für jedes `z(K, v)` mit `4 ≤ |K| < 7` und jede Spalte `c ∉ K`: `z(K, v) ↔ ⋁_s z(K ∪ {c}, (v, s))`, dazu paarweise „höchstens eines der `s`“.

274 680 Variablen, 5 072 480 Klauseln (ohne Fallklausel).

**Gleichwertigkeit (Argument).** *Lösung ⇒ Belegung:* Setze `z(K, v)` = „ein Wort aus `F` hat `v` auf `K`“. (B), Richtung ↔: Ein Wort mit `v` auf `K` hat in `c` irgendein `s`; umgekehrt. (B), „höchstens eins“, und (A), „höchstens eins“: Zwei Wörter mit `v` auf `K` (bzw. `u` auf `J`), die sich in `c` unterscheiden, treffen beide das nicht konstante Tripelobjekt, das in `v` liegt (jedes nicht konstante `v` mit `|K| ≥ 3` enthält eines); Widerspruch zu „genau einmal“. (A), „mindestens eins“: das Wort, das `(J, u)` trifft, hat in `c` ein `s`. *Belegung ⇒ Lösung:* Sei `F` = Wörter mit wahrer Variable. Wiederholtes Anwenden von (B) nach oben (Spalten einzeln hinzufügen) zeigt: `z(K, v)` wahr ⇔ ein Wort aus `F` hat `v` auf `K`. Mindestens eins: nach (A) gibt es `s` mit `z(J ∪ {c}, (u, s))`, also ein Wort aus `F` mit `u` auf `J`. Höchstens eins: zwei verschiedene Wörter mit `u` auf `J` unterscheiden sich in einem `c ∉ J`, dann sind zwei der `z(J ∪ {c}, (u, ·))` wahr, Widerspruch zu (A). Konstante Wörter kommen als Variablen nicht vor. Rechenprobe: §1 (gleiche Lösungszahlen in fünf kleinen Fällen).

## 4. Exact Cover (Algorithmus X), zweiter Weg

[`r1d_dlx.c`](../../scripts/r1d/r1d_dlx.c): Dancing Links, Spalten = 4 200 Objekte, Zeilen = 78 120 Wörter, Wahl der kleinsten Spalte, keine Heuristik, keine Symmetriereduktion außer optionalem `--fix`. Unabhängig von der SAT-Kodierung geschrieben (eigene Objekt- und Wortnummerierung). Die Gate-0-Läufe nutzten den ersten Build, der die Zeitgrenze nur alle 65 536 Knoten prüfte; danach wurde nur diese Prüfung auf alle 256 Knoten geändert (Stand im Repo), die Suche ist gleich.

| Lauf | Grenze (CPU) | Knoten | Ergebnis |
|---|---|---|---|
| monolithisch | abgebrochen nach ≈ 16 min | – (Zähler nicht ausgegeben) | nicht entschieden |
| Fall `0010234` | 300 s | 185 344 | nicht entschieden |
| Fall `0010000` | 200 s | 83 200 | nicht entschieden |
| Fall `0010001` | 200 s | 99 328 | nicht entschieden |
| Unterfall `0010000,0021334` | 90 s | 42 496 | nicht entschieden |

Durchsatz ≈ 450–620 Knoten/s (1 Kern). Ursache: kein Lernen, jede Wahl deckt höchstens 35 der 4 200 Objekte; auch Fälle, die CaDiCaL hierarchisch in 3 s schließt, bleiben nach 200 s offen. Abgebrochen zugunsten der SAT-Läufe; **Belegart: vollständige Suche, nicht entschieden (Zeit)**.

## 5. Läufe `q = 5`, `k = 7` (SAT hierarchisch)

- **Fälle:** 25/25 `UNSAT` (CaDiCaL Exit 20), 25/25 `drat-trim` `s VERIFIED`. Tabelle mit Zeiten, SHA-256 von CNF und DRAT-Datei: [`r1d_q5/cases_q5k7.csv`](r1d_q5/cases_q5k7.csv). Summe Lösen 1 768,5 s, Summe `drat-trim` 656,8 s, DRAT gesamt 222 MB (nach Prüfung gelöscht, reproduzierbar). Schwerster Fall `0010000`: 1 206,9 s + 471,4 s.
- **Unterfälle von `0010000`** (zusätzlich, während `0010000` lief; zweites Objekt `O1 = ({0,1,3},(0,0,1))`, Gruppe: Tausch Spalten 0↔1, `S_3` auf Spalten 4–6, `S_3` auf Symbolen 2–4; [`r1d_subcases_0010000.py`](../../scripts/r1d/r1d_subcases_0010000.py), 52 Unterfälle): siehe §5a. Für das Ergebnis nicht nötig, weil `0010000` direkt geschlossen ist.
- **Monolithisch ohne Symmetriereduktion:** `UNSAT`, DRAT geprüft, siehe §5b.

### 5a. Unterfälle `0010000`

52/52 Unterfälle `UNSAT`, 52/52 `drat-trim` `s VERIFIED`; Summe Lösen 1 286,2 s, `drat-trim` 414,8 s (schwerster Unterfall `0010000+0001000`: 1 105,6 s). Tabelle: [`r1d_q5/subcases_0010000.csv`](r1d_q5/subcases_0010000.csv). Damit ist Fall `0010000` zweimal geschlossen: direkt und über eine zweite Fallteilung (eigene Begründung im Kopf von `r1d_subcases_0010000.py`; Unterfälle, deren zweites Wort mit `0010000` ein Objekt teilt, sind trivial unlösbar und mitgezählt).

### 5b. Monolithischer Lauf

Formel `h57.cnf` (hierarchische Kodierung, keine Fallklausel, keine Symmetriebrechung; SHA-256 `a4da5ab1cd65ef7e269076b2aa53b1d7a1386b5df7641a106a050c47a51ce830`), CaDiCaL `--seed=1` ohne Zeitgrenze, Start 09:35 UTC: Exit 20, `s UNSATISFIABLE`, 2 892,9 s Prozesszeit / 2 930,3 s Wand. DRAT 311 853 829 Byte, SHA-256 `f2d1d89ffa27099950a7da2a18b1ac4fa9ffaf2c8508431267578dfe3bbe32a6`. `drat-trim h57.cnf h57.drat -t 3300`: Exit 0, **`s VERIFIED`**, 1 133,6 s; Kern 598 582 von 5 072 480 Klauseln, 289 649 von 1 198 965 Lemmata, 0 RAT-Lemmata. DRAT-Datei nach der Prüfung gelöscht (reproduzierbar, §8).

## 6. Auftrag §4 („bei Lösung“)

Entfällt: keine Lösung. Kein Array, kein `N`, kein `Δ` gegen `CA(165; 3, 7, 5)` (`Δ = 40`). Kleinstes `|F|`: entfällt.

Nebenbefund (Argument, nicht gerechnet für `k = 7`): `t(a)` ist für jede Lösung von `J` unabhängig, denn für ein Spaltenpaar `(i, j)` gilt `n_ij(a, a) = (q − 1) + t_{ijℓ}(a)` für jedes dritte `ℓ`. Die Kontrollen in §1 bestätigen das an den gefundenen Lösungen.

## 7. Pflichtfelder (AGENTS §2)

- **Modus/Algorithmus:** SAT (CaDiCaL, DRAT, `drat-trim`), Fallteilung nach §2; Exact Cover (DLX).
- **Parameter & Seed:** CaDiCaL `--seed=1`, Zeitgrenze je Fall `-t 1800` (Unterfälle `-t 1200`), `drat-trim -t 20000`. DLX `--limit` wie in §4.
- **Werkzeuge:** CaDiCaL `github.com/arminbiere/cadical @ e4d9bd93af444c6575a908a24da2c4130cb2a1c7` (gebaut mit `./configure && make`); `drat-trim` `github.com/marijnheule/drat-trim @ 2e3b2dc0ecf938addbd779d42877b6ed69d9a985` (`gcc -O2`). Python 3, `gcc`.
- **Hardware:** Intel Xeon @ 2,10 GHz, 4 vCPU, 15 GB RAM; höchstens 4 Prozesse gleichzeitig.
- **Zeitbudget/Laufzeit:** Budget 2 h Wand (09:22–11:22 UTC). Erstlauf-Wandzeit gesamt 09:22–10:45 UTC ≈ 83 min (Bau der Löser, Kontrollen, Fälle, Unterfälle, Monolith und seine DRAT-Prüfung parallel auf 4 Kernen); CPU-Summe der zählenden Schritte: Fälle 1 768,5 + 656,8 s, Unterfälle 1 286,2 + 414,8 s, Monolith 2 892,9 + 1 133,6 s; DLX ≈ 33 min CPU. Reproduktion: 0 s (nicht wiederholt).
- **Durchsatz:** `moves/sec` entfällt (SAT); DLX ≈ 450–620 Knoten/s.
- **Bestwert:** entfällt (Entscheidungsfrage; Ergebnis „keine Lösung“).
- **Belegart:** Rechnung mit geprüftem DRAT-Zertifikat (monolithisch 1/1, Fälle 25/25, Unterfälle 52/52) + Argument (§3, ungelesen). Exact Cover: nicht entschieden.

## 8. Reproduktion

Hauptergebnis (monolithisch), vom Repo-Stamm, mit `CAD` = CaDiCaL-Binary, `DT` = `drat-trim`-Binary:

```bash
python3 scripts/r1d/r1d_sat_encode_hier.py 5 7 h57.cnf && sha256sum h57.cnf && $CAD --seed=1 h57.cnf h57.drat; $DT h57.cnf h57.drat
```

Erwartung: SHA-256 `a4da5ab1…e51ce830`, `s UNSATISFIABLE`, `s VERIFIED` (≈ 50 + 20 min auf 1 Kern). Fallweise:

```bash
for c in $(python3 scripts/r1d/r1d_cases.py); do python3 scripts/r1d/r1d_sat_encode_hier.py 5 7 case_$c.cnf --fix $c; $CAD -q --seed=1 case_$c.cnf case_$c.drat; $DT case_$c.cnf case_$c.drat; done
```

Erwartung: 25 × `s UNSATISFIABLE` und 25 × `s VERIFIED`; SHA-256 jeder CNF wie in [`r1d_q5/cases_q5k7.csv`](r1d_q5/cases_q5k7.csv) (die CNF ist deterministisch; die DRAT-Datei kann bei anderer CaDiCaL-Version abweichen). SHA-256 der monolithischen CNF `h57.cnf` (ohne Fall): `a4da5ab1cd65ef7e269076b2aa53b1d7a1386b5df7641a106a050c47a51ce830`. Kontrollen: `scripts/r1d/r1d_dlx 3 5 --all`, `scripts/r1d/r1d_dlx 5 6 --out F.txt` und `python3 scripts/r1d/r1d_check_cover.py 5 6 F.txt` (Binary: `gcc -O2 -o scripts/r1d/r1d_dlx scripts/r1d/r1d_dlx.c`).

## 9. Offene Punkte

- Gegenlese von §3 (Gleichwertigkeit der Kodierung); §2 nur für die Fall-Läufe nötig.
- Zweiter Weg (Exact Cover) für `q = 5`, `k = 7` nicht entschieden; ein schnellerer Exact-Cover-Löser oder eine zweite, getrennt geschriebene SAT-Kodierung mit Zertifikat wäre die Gegenprobe.
- `q ≥ 7` nicht gerechnet (Auftrag: keine Suche bei `q = 7`).
