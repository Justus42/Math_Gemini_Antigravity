# Unabhängiger Nachbau der Primzahl-Bauart (`P8-PRIM-NACHBAU`)

- 2026-11-29, ca. 18:00–18:40 MEZ, Prüfer Claude (Opus 5.5), Basis `main @ da671a1`. Quelle: nur `docs/PHASE8_ARGUMENTE.md`, „Rahmen und Notation“, §1.2, §1.3, §1.4 bis Formel (a) und Obergrenze.
  `scripts/phase8/` nicht gelesen, nicht benutzt. Vorbild Körperbau: `scripts/pruefer/baer_v2_nachbau.py`.
- Skript: `scripts/pruefer/primzahl_nachbau.py`, SHA-256 `ca383573…c8a9712f`, nur Standardbibliothek; (ii) ruft
  `uncovered_pairs` aus `scripts/phase7_lift.py` auf. Aufruf ohne Argumente, Exit 0.
- **Belegart:** Rechnung (Nachbau nach Text, eigener Zähler plus `uncovered_pairs`), `v = q`. Kein Löser, keine Suche
  außer Stichprobe D. Keine Arrays geliftet, keine Listen im Repo.

## Ergebnis
Die Bauart lässt sich nach dem Text bauen, keine Textstelle scheitert. 95 Listen (B: 92, C: 3) erfüllen die drei Bedingungen;
`|R|` = Zählformel 1.3, in B auch = Formel (a), für beide `S`.

## A: Aussage 1.2
Alle 30 ungeraden Primzahlpotenzen `3 <= q <= 101`, jedes `e in F_q^x`, `n0` = kleinstes Nichtquadrat: Punkt 1
(`|A_0| = (q+1)/2`, `|A_Delta| = q`, `|A| = (3q+1)/2`), Punkt 2 (alle `q^2` Geraden getroffen), Punkt 3 (Schnitt `{O}` für
alle Klassenpaare) bestanden. Zusätzlich `A(e) = A(-e)` bestätigt.

## B und C: Bauart 1.3, Formel (a)
`(i)` = eigener Zähler (Verstöße), `(ii)` = `uncovered_pairs` auf `M(R)`; in **allen** Listen (i) = (ii) = 0. Je `j` zwei `S`
(erste und letzte `n` Klassen) mit gleichem `|R|`; C (`q = 7, 9, 11`) nur erstes `S`, ohne Formel (a). In jeder Zeile gilt
`|R|` = Zählformel 1.3 (mit ausgezähltem `adel(p)`), in B zusätzlich = Formel (a). Einträge `j: n -> |R|`.

| q | n0 | Einträge | q | n0 | Einträge |
|---:|---:|---|---:|---:|---|
| 7 | 3 | 0: 2 -> 72 | 47 | 5 | 0: 22 -> 3264; 2: 20 -> 3168 |
| 9 | 4 | 0: 3 -> 116 | 49 | 9 | 0: 23 -> 3552; 3: 20 -> 3408 |
| 11 | 2 | 0: 4 -> 172 | 53 | 2 | 0: 25 -> 4160; 3: 22 -> 4004 |
| 13 | 2 | 0: 5 -> 240 | 59 | 2 | 0: 28 -> 5160; 3: 25 -> 4980 |
| 17 | 3 | 0: 7 -> 416 | 61 | 2 | 0: 29 -> 5520; 4: 25 -> 5280 |
| 19 | 2 | 0: 8 -> 520 | 67 | 2 | 0: 32 -> 6664; 4: 28 -> 6392 |
| 23 | 5 | 0: 10 -> 768 | 71 | 7 | 0: 34 -> 7488; 4: 30 -> 7200 |
| 25 | 5 | 0: 11 -> 912; 1: 10 -> 888 | 73 | 5 | 0: 35 -> 7920; 5: 30 -> 7560 |
| 27 | 2 | 0: 12 -> 1064; 1: 11 -> 1036 | 79 | 3 | 0: 38 -> 9280; 5: 33 -> 8880 |
| 29 | 2 | 0: 13 -> 1232; 1: 12 -> 1204 | 81 | 3 | 0: 39 -> 9760; 5: 34 -> 9360 |
| 31 | 3 | 0: 14 -> 1408; 1: 13 -> 1376 | 83 | 2 | 0: 40 -> 10248; 5: 35 -> 9828 |
| 37 | 2 | 0: 17 -> 2016; 2: 15 -> 1944 | 89 | 3 | 0: 43 -> 11792; 6: 37 -> 11264 |
| 41 | 3 | 0: 19 -> 2480; 2: 17 -> 2400 | 97 | 5 | 0: 47 -> 14016; 7: 40 -> 13344 |
| 43 | 2 | 0: 20 -> 2728; 2: 18 -> 2640 | 101 | 2 | 0: 49 -> 15200; 7: 42 -> 14500 |

Schwere Gerade `d = 0` in jeder Liste: bipartiter Graph, Minimalgrad `>= h_b` geprüft, Knoten aufgespalten, echte
Kantenfärbung mit `h_b` Farben (selbst programmiert, alternierende Pfade) geprüft; jeder Hauptknoten sieht alle `h_b` Farben.
`M_0` stimmt in beiden Formen aus 1.3.

SHA-256 der Liste (`j = j_max`, erstes S, Zeilen `c d a b`, eigene Nummern = `GeneralGF` bei Primzahlen):
- `q = 19`: `dc7d87981771b8e84a74ec7f0c77f26f2e81ce82c848a0ab80e38b2fe5f3d5d3`
- `q = 43`: `19113f262a3248476e96e4101785d11f7b1f83fa575ec49b66756d203c39b86e`
- `q = 101`: `63969d9b89fa2dc553662990aa2b989840b0fe49ccd24eb2668a0cdc490d6472`

## D: Stichprobe zur Obergrenze (nur Plausibilität)
`j = floor((q-11)/10)`, 200 zufällige `S`, Seed `20261129`, Schranke `(7/5) q^2 + q^(3/2)/(4 sqrt 2) + 2q`.

| q | j | n | min \|R\| | Mittel | max | Schranke | Liste zum min: (i) / (ii) |
|---:|---:|---:|---:|---:|---:|---:|---|
| 19 | 0 | 8 | 520 | 520,0 | 520 | 558,0 | 0 / 0 |
| 31 | 2 | 12 | 1356 | 1359,5 | 1364 | 1437,9 | 0 / 0 |
| 43 | 3 | 17 | 2602 | 2608,2 | 2614 | 2724,4 | 0 / 0 |

Alle 600 Werte liegen unter der Schranke; bei `q = 19` geben alle 200 `S` denselben Wert.

## E: Negativkontrollen
- `q = 19`, `j = 0`, erster Vertreter `(0, 1, 0, 0)` entfernt: (i) 21 Verstöße, (ii) 191 ungedeckte Paare. Schlägt an.
- `n0 = 1` (Quadrat), `q = 13` und `q = 19`: Aussage 1.2 scheitert (`|Delta| = 6` bzw. `9` statt `7` bzw. `10`); die Bauart
  bricht ab (`(q-1)/2` statt `x_a + j` Geraden außerhalb `Delta ∪ {0}`). Schlägt an.

## Auslegungen
1. Symbole: `V \ H_a = {0..x_a-1}`, `H_a = {x_a..q-1}`, ebenso für `b`; `e -> a_e`: `i`-te Klasse in `S` → `i`-tes Symbol von `H_a`.
2. Klassenvertreter: `e` mit `e < -e` in Elementnummern, aufsteigend; „erste/letzte `n` Klassen“ in dieser Ordnung.
3. Die `j` zusätzlichen reinen b-Geraden: die `j` kleinsten `d ∉ Delta ∪ {0}`. Reine b-Symbole: `d0` zuerst, dann `Delta` aufsteigend, dann diese `j`.
4. „Rest beliebig“: freie Punkte aufsteigend in `c`, erst die offenen schweren Symbole in Reihenfolge, danach zyklisch `H_a`.
5. Erweiterung `A*(p)`: die kleinsten fehlenden Symbole aus `H_a`.
6. Knotenaufspaltung: Kanten in Listenreihenfolge, Blöcke zu `h_b`; der erste Block ist der Hauptknoten. Farbe `i` → `H_b[i]`.
7. `n0`: kleinstes Nichtquadrat in eigener Nummerierung. Körper `q = p^k` mit eigenem Polynom, Nummerierung kann von `GeneralGF` abweichen; (ii) läuft daher auf der eigenen `M(R)`.
8. Negativkontrolle `n0` Quadrat: `s = n0` ergibt Division durch 0. Der Text definiert `Delta` dafür nicht; übersprungen.
9. C: nur erstes `S`, (i)/(ii) zusätzlich. D: `S` per `random.sample`, „mittleres“ = arithmetisches Mittel. Schritt 1: `pi` = Identität.
10. `j_max` für (a): `floor((q-15)/12)` bei `q ≡ 3 mod 4`, `floor((q-13)/12)` bei `q ≡ 1 mod 4`; bei `q = 13, 17, 19, 23` ist `j_max = 0`, also nur `j = 0`.

## Laufzeit und Hardware
222 s und 226 s (zwei Läufe, Standardaufruf zuletzt; Budget 10 min), ein Thread. Python 3.13.18, Intel Xeon 2,10 GHz, 2 vCPU, 7 GB, Cloud-Sitzung.
