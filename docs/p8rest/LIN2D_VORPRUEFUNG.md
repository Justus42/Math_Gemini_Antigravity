# LIN-2D-VORPRÜFUNG: Zellen `k = q + 2`, `q = 9, 16, 25`, mit den linearen Listen (`docs/p8rest/LIN2D_VORPRUEFUNG.md`)

- **Datum/Phase:** 01.12.2026, Phase-8-Rest. Claude (Opus), Branch `claude/lin2d-register`. Keine Suche, kein Array (außer dem Ersatz-Pilot, eigener PR). Nichts nach außen.
- **Listen:** [`data/phase8_linear2d/`](../../data/phase8_linear2d/) aus PR #103, `|R| = q^2 + q s - s` für `q = s^2`: `105` (`q = 9`), `316` (`16`), `745` (`25`). Mit dem Erzeuger aus #103 neu erzeugt, SHA-256 gleich `SHA256SUMS`; `q = 16` zusätzlich mit `phase7_lift.py --check-m`: 0 Lücken. In [`data/INDEX.csv`](../../data/INDEX.csv) eingetragen (bester Stand bei `v = q`).
- **Regel:** Justus' Regel „unter jedem bekannten Wert“, Muster [`P8_REST_VORPRUEFUNG`](P8_REST_VORPRUEFUNG.md): Klassen a) Tabelle (`ca_frame`, `ca_table`, `derived`), b) eingereichte Zeilen ohne Tabelleneintrag, c) Bai (Ablage, Singer, 2026c, 2026d), d) Sitjar v1.4 Tab. 1, e) Bush über dem nächsten Körper und Ableitung aus `t + 1`; jede mit Treppe über `k` und Fusion über `v`.
- **Programm:** [`scripts/pruefer/lin2d_vorpruefung.py`](../../scripts/pruefer/lin2d_vorpruefung.py) führt `p8rest_vorpruefung.py` unverändert aus und ändert nur die Auswahl (alle Zellen mit `q = 9, 16, 25`, alle `v`). Ergebnis: [`lin2d_zellen_460daa0.csv`](lin2d_zellen_460daa0.csv) (188 Zellen).
- **ca-tools:** `460daa0a910e4e6f59e56a56ed1b909e8a92d048` (2026-12-01T12:44:04−06:00, Merge #146). 59 eingereichte Zeilen ohne Tabelleneintrag (b). Offene PRs bei ca-tools (2b) **nicht gelesen** (Lesezugriff auf die PR-Seiten in dieser Sitzung nicht freigegeben).

## 1. Zellen `v = q`

| `(t, k, v)` | eigen `N` | kleinster Vergleichswert (Quelle) | Abstand | MiB | Weg (Schätzung) |
|---|---|---|---|---|---|
| `(3, 11, 9)` | 945 | 972 (a, eigene Einreichung Paket 1–3) | 2,78 % | 0,02 | Datei |
| `(4, 11, 9)` | 8505 | 8748 (a, eigen) | 2,78 % | 0,18 | Datei |
| `(5, 11, 9)` | 76545 | 78732 (a, eigen) | 2,78 % | 1,61 | Datei |
| `(6, 11, 9)` | 688905 | 708588 (a, eigen) | 2,78 % | 14,45 | Datei |
| `(3, 18, 16)` | 5056 | 4096 (a, OA) | **darüber** | — | — |
| `(4, 18, 16)` | 80896 | 83519 (a, Bush `GF(17)`) | 3,14 % | 3,30 | Datei |
| `(5, 18, 16)` | 1294336 | 1419855 (a, Bush `GF(17)`) | 8,84 % | 52,78 | extern, Teilläufe `ca_verify` |
| `(6, 18, 16)` | 20709376 | 24137567 (a, Bush `GF(17)`) | 14,20 % | 844,50 | extern, Teilläufe `ca_count` |
| `(3, 27, 25)` | 18625 | 19679 (a, Bush `GF(27)`) | 5,36 % | 1,25 | Datei |
| `(4, 27, 25)` | 465625 | 494375 (a, eigen) | 5,82 % | 31,18 | Datei |
| `(5, 27, 25)` | 11640625 | 14348903 (a, Bush `GF(27)`) | 18,87 % | 779,41 | extern, Teilläufe `ca_count` |
| `(6, 27, 25)` | 291015625 | 366015625 (c, Bai-Ablage) | 20,49 % | 19485,13 | über Teillauf-Budget (SCREENED) |

**11 von 12 Zellen liegen unter jedem gelesenen Wert**, keine wird von einer anderen eigenen Datei dominiert. Duplikatzeilen: bei `v = q` keine Symbolabbildung, also keine (Lift ohne `pi`); für `(5, 18, 16)` am Array gezählt: `1294336` Zeilen, keine doppelt (Ersatz-Pilot).

## 2. Zellen `v < q`

- **Direkt (Symbolabbildung `pi` auf `a`, `b`, Duplikate in `R` entfernt):** die lineare Liste bleibt gültig (`--check-m` mit `--v`, 0 Lücken, `q = 9: v = 4..8`, `q = 16: v = 11..15`, `q = 25: v = 20..24`), schrumpft aber kaum (`q = 25, v = 24`: 745; `q = 16, v = 15`: 316). Die eigenen `v`-Listen sind kleiner, außer bei `q = 25, v = 24` (762).
- **`q = 25, v = 24`:** bester Weg ist Fusion aus `v = 25` (`N - 2`); direkt mit `pi` gäbe `745 · 25^(t-2) - 1` (Duplikate gezählt bei `t = 3, 4`: je **1**, Muster wie [`P8_KORREKTUR`](../phase8/P8_KORREKTUR.md)). Beide Fassungen sind Fusionsableitungen der Zelle `v = 25`, **nicht einzureichen**; ca-tools leitet sie selbst ab.
- **Übrige `v < q`:** unverändert die Listen aus `P8-REST` (`(5, 18, 15)`, `(6, 18, 14)`, `(6, 18, 15)`, `(t, 27, 20..23)`), alle weiter unter jedem Wert.

## 3. Folgen für `P8-REST`

- Abgelöst durch lineare Listen (alte Form **nicht mehr einreichen**): `(5, 18, 16)` (332 → 316), `(6, 18, 16)`, `(5, 27, 25)` (791 → 745), `(6, 27, 25)`; dazu `(5, 27, 24)` und `(6, 27, 24)` (Liste 762), jetzt von der eigenen Zelle `v = 25` dominiert (`RULES.md`, „Meldung nach außen“ Nr. 3).
- Neu, unter 50 MiB (Datei-Weg): `(3, 11, 9)`, `(4, 11, 9)`, `(5, 11, 9)`, `(6, 11, 9)`, `(4, 18, 16)`, `(3, 27, 25)`, `(4, 27, 25)`. Fünf davon verbessern eigene gemergte Einträge (`q = 9` aus Paket 1–3, `(4, 27, 25)`).
- Gemeldet ist nur der Pilot `(5, 18, 16)` mit `m = 332` (ca-tools #145). Bis zum Prüfbericht keine weitere Meldung dieser Bauart (Nr. 7); der Ersatz `m = 316` erst nach Antwort auf Justus' Kommentar in #145.

## 4. Literatur (2c, Stand dieser Sitzung)

- **Was die Listen sind:** `U = {(x0 + x1 w, y, y + x0 w, y + x1 w)}` ist eine `F_s`-lineare Menge vom Rang 3; ihr `F_q`-Erzeugnis ist 3-dimensional (Basisbilder `(1, 0, w, 0)`, `(w, 0, 0, w)`, `(0, 1, 1, 1)`). Die `q + s + 1` Punkte von `R \ {0}` (`|R| - 1 = (q - 1)(q + s + 1)`) bilden damit eine Baer-Unterebene einer Ebene von `PG(3, q)`; `R` ist der Kegel darüber. Belegart: eigene Rechnung (Zählung und Rang), nicht gelesen von Dritten.
- **Bekannt?** Im Repo: [`LITERATURE_CHECK_PHASE8.md`](../LITERATURE_CHECK_PHASE8.md) fand keine Baer-Unterebenen in der Covering-Array-Literatur (nicht erschöpfend). ca-tools `@ 460daa0`: Werte der Tabelle bei diesen Zellen sind Bush, OA oder eigene Einreichungen; keine Bauart mit kleinerem Wert. Eine Websuche („covering arrays Baer subplane linear set“) ohne Treffer zur Sache. **Nachtrag 02.12.2026 (Gemini, PDFs von Justus geladen; Antwort von Gemini 4 Hydrogen high statt Neon):** Bai „polychrome“ (`doi:10.5281/zenodo.23787051`) und Sitjar (`pgl-s2026`, neueste Zenodo-Fassung) enthalten **keine** Baer-Unterebenen, `F_s`-linearen Mengen oder Kegel, keine Listen 105/316/745 und nicht die Formel; Bai nutzt nur `F_q ⊂ F_(q^2)` (Lemma 3.4, Bem. 3.6(ii)), Sitjar `PGL(2, q)`-Bahnen und Nebenklassen linearer Codes über `GF(5)`, `GF(7)`. Werte für `k = q + 2`: Bai `q = 9`: 1089, 9801, 88209, 793881 (`t = 3..6`), `(6, 27, 25)`: 366015625; Sitjar keine. Gegen die Spalte c hier abgeglichen: gleich, alle eigenen Werte darunter. Schritt 1 (allgemeine Literatur, arXiv): nichts außer unseren eigenen ca-tools-Einträgen; Nachbarn Aguglia–Giuzzi u. a. (quasi-hermitesch, `OA` Stärke 2), Shokri–Moura–Stevens (Ovoide in `PG(3, q)`). Belegart: Lesung durch Gemini, von uns nicht wiederholt; Fundstellen in der Antwort.
- **`builds_on` (Vorschlag, wie Pilot):** `oa-bush1952;fuse-ckrs2010;polychrome-bai2026;pgl-s2026;new <Methodenlink>`. `HOW.md`-Entwurf für den Ersatz-Pilot im PR „Ersatz-Pilot“; dort zusätzlich Codex (3D-Fassung) und Gemini (2D-Übertragung) als KI-Herkunft der Liste.

## Belegart

Vergleich gerechnet (Programm und CSV im Repo). Gültigkeit der Listen: `--check-m` 0 Lücken (#103; `q = 16` hier wiederholt). Weg: Schätzung nach dem nachgeschriebenen Kostenmodell. Literatur: Teilprüfung, Lücken benannt.
