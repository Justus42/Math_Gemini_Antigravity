# M3-Einreichung, Stufe 1: Vorprüfung der `M_3`-Zellen (`docs/m3einreichung/M3_VORPRUEFUNG.md`)

- **Stand:** 01.12.2026, Claude (Opus), Branch `claude/m3-einreichung` ab `main @ eec0793`. Nur gelesen und gerechnet; kein Array erzeugt, nichts nach außen. Stufe 2 erst nach OK von Justus.
- **Tagescommit `ca-tools`:** `cdd9d91963f9f8829518b53d820b9833dc20f7a8` (unverändert seit der Lage vom Vormittag). Offene PRs: #132, #136, #138, #139, #140, #141 (neu: Bai, Zweiblock-CPHF `t = 5, 6`, `q >= 16`).
- **Skript:** [`scripts/pruefer/m3_vorpruefung.py`](../../scripts/pruefer/m3_vorpruefung.py) (SHA-256 `03204b75…`), nutzt die Vergleichswerte von `p8rest_vorpruefung.py` und ergänzt die Zweiblock-Formeln für alle `t = 4..6` und alle `k` bis zur Punktzahl der Kurve, die Zeilen der offenen PRs und alle eigenen Arrays in `results/`. Rohdaten [`zellen.csv`](zellen.csv) (`3c23460e…`).
- **Positivkontrolle:** `(4, 10, 7)`: `N = 4249` gegen Tabelle **`4459`** (`ca_frame`, `k' = 15`), unverändert.

## Ergebnis

1. Alle 15 Zellen liegen unter der Tabelle und unter jedem gelesenen Wert a)–e); Abstand 3,47 bis 4,88 %. Kleinster Vergleichswert ist überall die Tabelle (meist gleichauf mit Bais elliptischer Zweiblock-Zeile `2q^t - q^(t-1)`).
2. **`(4, 11, 8)` nein:** eigene Dateien `results/t4_nearbush/CA_7056_4_11_8.txt` und `CA_7070_4_11_8.txt` haben weniger Zeilen (Regel „Meldung nach außen“ Nr. 3). Nebenbefund: beide liegen selbst unter der Tabelle (`7680`) und stehen nicht darin.
3. **Vorschlag ja: 8 Zellen** `t = 5, 6` bis 50 MiB.
4. **Offen: 4 Zellen `t = 4`** (`(4,10,7)`, `(4,12,9)`, `(4,14,11)`, `(4,16,13)`), Grund d): Die CPHF-/SCPHF-Quellen (Colbourn–Lanus 2018 u. a.) und NCK-Postoptimierung sind nur über ihre Tabellenzeilen gelesen, die Arbeiten selbst nicht (Colbourn–Lanus 2018 nicht im alphaXiv-Index, nicht frei gefunden). Ein Argument, das sie schließen würde, steht unten; es ist nicht gegengelesen.
5. **Offen: 2 Zellen über 50 MiB** `(6, 14, 11)` (89,8 MiB) und `(6, 16, 13)` (301,1 MiB): unter jedem Wert, aber nie ausgerollt, keine Verifier-Logs (`check_m3 = 0` nur für die Liste). Weg: `external.csv` mit Teilläufen, Ausnahme `RULES.md` §3 für große Arrays.

## Quellen

| Quelle | gelesen | Ergebnis für die 15 Zellen |
|---|---|---|
| a) `ca_frame`, `ca_table`, `derived` @ `cdd9d91`, Treppe `k' >= k` und Fusion `v' >= v` | maschinell, vollständig | Minimum in allen Zellen |
| b) Zeilen außerhalb der Tabelle: 0; offene PRs: 34 Zeilen (#140 Hashimoto, #141 Bai u. a.), PR-#136-Tabelle | maschinell | nirgends kleiner (kleinster b-Wert z. B. `(4,10,7)`: `7189`) |
| c) `bai_records_t56.csv` (Auszug, s. P8-Vorprüfung), Bai2026c Tab. 3/4 und Kor. 3.8, 5.3, Bai2026-Singer Thm. 6.2 und §6, Bai2026d (ell. `2q^t - q^(t-1)` für `k <= #E`, Genus 2 `2q^t - q^(t-2)` für `k <= #C`, je `t = 4..6`, mit Fusion), Büschel | wie in der P8-Vorprüfung | gleich der Tabelle oder größer |
| c) Bai2026c Thm. 6.2/Kor. 6.3 (zwei neue Spalten, `k = q + 3`) | Satz gelesen | Für `q = 7..13` größer (z. B. `q = 7, t = 4`, `c1 = c2 = 3`: `5929`); Nicht-Rekorde liegen nie unter der Tabelle |
| d) `t = 4`: CPHF-/SCPHF-Zeilen der Tabelle (`cphfCA`, `scphfCA`, `3-Restricted SCPHF RE (CL)`), NCK-Zeilen (`postop NCK`) | über die Tabelle | in a) enthalten |
| d) Originalarbeiten Colbourn–Lanus 2018, Walker–Colbourn 2009, Nayeri–Colbourn–Konjevod 2013 | **nicht gelesen** | → `t = 4` offen |
| e) Bush über dem nächsten Körper mit Fusion; Ableitung `floor(N/v)` aus `t + 1`; eigene Arrays in `results/` und eigene Lift-Zellen | gerechnet | nur `(4, 11, 8)` dominiert |

**Argument zu d) (nicht gegengelesen):** Ein CPHF mit einer Zeile ist ein Bogen in `PG(t-1, q)`, für `t = 4` höchstens `q + 1 < k = q + 3` Spalten. Also braucht jede CPHF-Konstruktion an diesen Zellen mindestens zwei Zeilen. Zwei Zeilen liefern zwei Orthogonal Arrays `OA(q^t)`, deren gemeinsame Zeilen höchstens einen Unterraum der Dimension `t - 1` bilden; mehr als `q^(t-1)` Zeilen spart keine Einschränkung. So ist jedes solche Array mindestens `2q^t - q^(t-1)` groß: `4459, 12393, 27951, 54925` für `q = 7, 9, 11, 13`, jeweils über unserem `N`. NCK-Postoptimierung startet von Tabellenarrays; ihre Ergebnisse stehen als `postop NCK` in der Tabelle.

## Tabelle

Größe aus der Ziffernzahl der Liste (Lift von `scripts/phase9_m3_lift.py`, je Vertreter `q^(t-3)` Zeilen); stimmt bei den 5 protokollierten Dateien byte-genau. SHA-256: aus den Protokollen ([`M3_46_27_IMPROVEMENT_REPORT`](../phase9/M3_46_27_IMPROVEMENT_REPORT.md) §3.1, [`M3_DETERMINISTISCH_LOG`](../phase9/M3_DETERMINISTISCH_LOG.md) §6.2, §7); **keine der Dateien liegt unter `results/`**, sie wurden in `/tmp` bzw. in GitHub Actions (`46191417356`) erzeugt und geprüft. „Logs“: beide Verifier POS/NEG im Protokoll.

| Zelle `(t, k, v)` | `N` | Liste (`data/phase9_m3/`) | kleinster Vergleich | Quelle | Abstand % | MiB | CA-SHA-256 | beide Logs | Paket | Vorschlag |
|---|---:|---|---:|---|---:|---:|---|---|---|---|
| `(4, 10, 7)` | 4249 | `R3_q7_fullbg3_opt_paws_m607.txt` | 4459 | a: Tabelle frame (4,15,7) 4459 | 4.71 | 0.0810 | 5a1243a2bb01f3f5… | ja (Protokoll, /tmp) | A | offen (d: CPHF-/SCPHF-Quellen nur über Tabelle) |
| `(5, 10, 7)` | 29743 | `R3_q7_fullbg3_opt_paws_m607.txt` | 31213 | a: Tabelle frame (5,13,7) 31213 | 4.71 | 0.5673 | 0ada022c05c540eb… | ja (Protokoll, /tmp) | A | ja |
| `(6, 10, 7)` | 208201 | `R3_q7_fullbg3_opt_paws_m607.txt` | 218491 | a: Tabelle frame (6,13,7) 218491 | 4.71 | 3.9711 | 52f7706d45d4f459… | ja (Protokoll, /tmp) | A | ja |
| `(4, 11, 8)` | 7312 | `R3_q8_fullbg3_opt_paws_m914.txt` | 7680 | a: Tabelle frame (4,15,8) 7680 | 4.79 | 0.1534 | 5fc8b4a2c45e2b4c… | ja (Protokoll, /tmp) | — | nein (eigene Datei dominiert) |
| `(5, 11, 8)` | 58496 | `R3_q8_fullbg3_opt_paws_m914.txt` | 61440 | a: Tabelle frame (5,14,8) 61440 | 4.79 | 1.2273 | bfb0def6281d2945… | ja (Protokoll, /tmp) | A | ja |
| `(6, 11, 8)` | 467968 | `R3_q8_fullbg3_opt_paws_m914.txt` | 491520 | a: Tabelle frame (6,14,8) 491520 | 4.79 | 9.8184 | 8641ebb329c74131… | ja (Protokoll, /tmp) | A | ja |
| `(4, 12, 9)` | 11871 | `R3_q9_fullbg3_opt_paws_m1319.txt` | 12393 | a: Tabelle frame (4,17,9) 12393 | 4.21 | 0.2717 | 774bff33af29ecfb… | ja (Protokoll, /tmp) | A | offen (d: CPHF-/SCPHF-Quellen nur über Tabelle) |
| `(5, 12, 9)` | 106839 | `R3_q9_fullbg3_opt_paws_m1319.txt` | 111537 | a: Tabelle frame (5,16,9) 111537 | 4.21 | 2.4454 | c8515e10248c1772… | ja (Protokoll, /tmp) | A | ja |
| `(6, 12, 9)` | 961551 | `R3_q9_fullbg3_opt_paws_m1319.txt` | 1003833 | a: Tabelle frame (6,16,9) 1003833 | 4.21 | 22.0082 | b0a9ff6ab9367658… | ja (Protokoll, /tmp) | A | ja |
| `(4, 14, 11)` | 26587 | `R3_q11_fullbg3_opt_paws_m2417.txt` | 27544 | a: Tabelle frame (4,14,11) 27544 | 3.47 | 0.7422 | 7ff2e3c747d8d637… | ja (Protokoll, /tmp) | A | offen (d: CPHF-/SCPHF-Quellen nur über Tabelle) |
| `(5, 14, 11)` | 292457 | `R3_q11_fullbg3_opt_paws_m2417.txt` | 307461 | a: Tabelle frame (5,18,11) 307461 | 4.88 | 8.1646 | d3d861ee8e6a8999… | ja (Protokoll, /tmp) | A | ja |
| `(6, 14, 11)` | 3217027 | `R3_q11_fullbg3_opt_paws_m2417.txt` | 3382071 | a: Tabelle frame (6,18,11) 3382071 | 4.88 | 89.8109 | — | nein | B (external.csv) | offen (nicht ausgerollt, keine Verifier-Logs) |
| `(4, 16, 13)` | 52338 | `R3_q13_fullbg3_opt_paws_m4026.txt` | 54925 | a: Tabelle frame (4,21,13) 54925 | 4.71 | 1.7814 | 8db4c6c94cf87174… | ja (Protokoll, /tmp) | A | offen (d: CPHF-/SCPHF-Quellen nur über Tabelle) |
| `(5, 16, 13)` | 680394 | `R3_q13_fullbg3_opt_paws_m4026.txt` | 714025 | a: Tabelle frame (5,21,13) 714025 | 4.71 | 23.1583 | bf34433ae9aca6b1… | ja (Protokoll, /tmp) | A | ja |
| `(6, 16, 13)` | 8845122 | `R3_q13_fullbg3_opt_paws_m4026.txt` | 9282325 | a: Tabelle frame (6,21,13) 9282325 | 4.71 | 301.0583 | — | nein | B (external.csv) | offen (nicht ausgerollt, keine Verifier-Logs) |
## Pakete (`submissions/README.md` „Size limits“: Datei bis 50 MiB, Einreichung bis 200 MiB)

- **Paket A (Dateien):** die 12 Zellen bis 50 MiB außer `(4, 11, 8)`, zusammen 74,24 MiB (`77843076` B): passt in **eine** Einreichung. Bleiben die 4 `t = 4`-Zellen offen, sind es 8 Zellen mit 71,36 MiB.
- **Paket B (`external.csv`):** `(6, 14, 11)` (Teilläufe mit `ca_verify`, Schätzung 3 Teile) und `(6, 16, 13)` (Teilläufe mit `ca_count`). Vorher nötig: Ausrollen und Prüfung nach der Ausnahme zu `RULES.md` §3, Ablage nach dem Pilot-Muster.

## Belegart

`N`, Größe, Abstände: gerechnet aus den Listen; Vergleichswerte: T (a, b), Auszug/Primärquellen wie in der P8-Vorprüfung (c), Tabelle (d), F (e); Weg: Schätzung (Kostenmodell der P8-Vorprüfung). Die Gültigkeit der Lifts ruht je Zelle auf `check_m3 = 0` und, für 13 Zellen, auf der Dual-Verifikation des ausgerollten Arrays; die Lemmata `P1`–`P11` bleiben offen.

## Nachtrag Zweitprüfer (Claude Fable, 01.12.2026)

1. **Argument zu d) gelesen: trägt, mit genauem Geltungsbereich.** Ein Array aus einer CPHF über `GF(q)` ist die Vereinigung linearer Codes der Dimension `t`, einer je CPHF-Zeile. Ob eine Zeile eine `t`-Menge von Spalten abdeckt, hängt nur an ihrem Code. Ein einzelner Code deckt bei `t = 4` höchstens `q + 1` Spalten vollständig ab (Bogen in `PG(3, q)`), also braucht `k = q + 3` mindestens zwei verschiedene Codes. Deren Schnitt ist ein echter Unterraum, höchstens `q^(t-1)` Zeilen; jede Vereinigung hat mindestens `2 q^t - q^(t-1)` Zeilen. Das gilt für jede CPHF-, SCPHF- oder „restricted“-Variante über `GF(q)` **ohne Nachoptimierung** und trifft die Tabellenwerte `4459`, `7680`, `12393`, `54925` genau (auch Bais Zweiblock-Formel). Es gilt **nicht** für nachoptimierte Arrays (`postop NCK`, Tabelle `(4, 14, 11) = 27544`); die stehen in der Tabelle und sind über a) verglichen. Belegart: Argument (Opus), einmal gelesen (Fable). Damit sind die vier Zellen `t = 4` für mich „ja“.
2. **`(4, 11, 8)`: `CA(7056; 4, 11, 8)` aus `results/t4_nearbush/` ist unser bester Wert und nicht eingereicht.** Nachgerechnet mit `scripts/pruefer/tabelle.py` am `ca-tools @ cdd9d91`: Tabelle `7680`, also 624 Zeilen (8,1 %) darunter; SHA-256 `b18c1742…` in `results/t4_nearbush/SHA256SUMS`, beide Verifier laut `VERIFICATION_LOG.md`. Die anderen fünf Near-Bush-Zellen (`(4,9,7)`, `(4,10,8)`, `(4,11,9)`, `(4,13,11)`, `(4,15,13)`) sind durch unsere gemergten Phase-7/8-Arrays unterboten (Tabelle kleiner). Vorschlag: `CA(7056; 4, 11, 8)` anstelle der `M_3`-Zelle einreichen, mit eigener Bauartbeschreibung.
3. **Vorschlag Paket A:** 8 Zellen `t = 5, 6`, 4 Zellen `t = 4`, dazu `CA(7056; 4, 11, 8)`; zusammen 13 Arrays. Paket B (`(6, 14, 11)`, `(6, 16, 13)`) später über `external.csv`.
4. **Für Stufe 2:** Keine `M_3`-Datei liegt im Repo. Jedes Array neu erzeugen, mit beiden Verifiern prüfen und den SHA-256 mit dem Wert aus den Protokollen vergleichen; ungleich heißt Stopp.

