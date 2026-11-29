# Einreichung Paket 2 bei `ca-tools` (Lauf `P8-PREP-PKG2`)

- **Stand:** 2026-11-29, Prüferchat. **Eingereicht** als [`chrispbsmolen/ca-tools#111`](https://github.com/chrispbsmolen/ca-tools/pull/111) von Justus (ca. 19:40 MEZ), Kopf `Justus42/ca-tools:jeserigk-phase8-pkg2-2026-11 @ 3d6e3dad914141e23bb54148429c81e928151423` (`refs/pull/111/head` gleich, per `git ls-remote` geprüft), Basis `f5af2d9`; ein Commit, sieben neue Dateien. Text von Fable gelesen (PR #79, gemergt).
- **Inhalt:** `CA(431250; 4, 27, 21)`, `CA(442500; 4, 27, 22)`, `CA(458125; 4, 27, 23)`, `CA(476250; 4, 27, 24)`, `CA(494375; 4, 27, 25)`; Baer-Gitter v3 über `GF(25)`, `N = m · 25^2` mit `m = 690, 708, 733, 762, 791`. Ordner `submissions/jeserigk-phase8-pkg2-2026-11/` aus `docs/phase8/submission_prep/pkg2/` (`claims.csv`, `HOW.md`, fünf Arrays).
- **Ziel:** `chrispbsmolen/ca-tools @ f5af2d98cc3305c56a100a8aa3c006a5ad91bf27` (`2026-11-29T17:32:38Z`, Merge #105).

## Schritt 0

| Punkt | Ergebnis |
| --- | --- |
| Tabellen-Bot | Nach den Merges vom 29.11. (#98–#105, darunter #101 = Paket 1) **kein** Commit „Add submissions … to the table“; Tabellendateien seit `2be5ad6` unverändert. Deshalb 2a zusätzlich gegen die neuen Ordner (unten). |
| Regeln am HEAD | `submissions/README.md` seit `2be5ad6` nur um einen Absatz zur Zitierfähigkeit (Zenodo-Release) ergänzt (`7b231a1`); die Änderungen vom 29.11. früh (Kontaktpflicht, keine Pseudonyme, `builds_on`) liegen vor `2be5ad6` und galten schon für Paket 1. `tools/check_submission.py` unverändert. |
| Issue `#86` | gelesen (2. Abruf): offen, keine Kommentare, letzte Aktivität 24.11.; nennt keine Zellen. |

## Checkliste am Tag (`RULES.md`, „Meldung nach außen“)

| Punkt | Ergebnis |
| --- | --- |
| 2a Tabelle | `scripts/pruefer/tabelle.py` am HEAD (`k' >= k`), zusätzlich mit `v' >= v`: alle 5 Zellen kleiner (Tabelle unten). |
| 2a neue Ordner | `submissions/` am HEAD gegen `2be5ad6`: 8 neue Ordner (`ca22-3-33-2`, `jeserigk-phase8-pkg1-2026-11`, `kukuiev-2026-11`, `ozbudak-potapov-2026-11`, `ozbudak-potapov-2026-11-external`, `ozbudak-potapov-phf-2026-11`, `smolen-2026-11-cyclo-2`, `smolen-2026-11-sweep-six`), 100 Zeilen aus `claims.csv`, `constructions.csv`, `external.csv`: keine gleiche Zelle, keine Dominanz (`t` gleich, `k' >= k`, `v' >= v`, `N' <= N`) gegenüber den 27 Zellen von Paket 2 und 3. |
| 2b offene PRs | `#106` (Bai, 8 Zeilen, `t = 5, 6`), `#107` `CA(23; 3, 34, 2)`, `#108` `CA(584; 4, 18, 4)`, `#109` `CA(6855; 3, 20, 18)`, `#110` `CA(28476; 4, 14, 12)` (Köpfe per `git ls-remote`): keine gleiche Zelle, keine Dominanz. Ob `#107`–`#110` noch offen sind, ist ohne API nicht sichtbar; geprüft sind alle. |
| 2b Issues | Liste: 2 offene (`#85`, `#86`); `#85` sucht sechs Zellen `t = 5`, `v = 2`. |
| 2c Literatur | [`LITERATURE_CHECK_PHASE8.md`](../LITERATURE_CHECK_PHASE8.md) und [`LITERATURE_CHECK_OZBUDAK_POTAPOV.md`](../LITERATURE_CHECK_OZBUDAK_POTAPOV.md) liegen vor. **Tagesvermerk 29.11.:** Seit dem Vermerk zu Özbudak–Potapov kein neuer Ordner mit Nebenklassen- oder Baer-Bauart bei `t = 4`, `v >= 21`; `#106`–`#110` betreffen andere Zellen. `HOW.md` nennt Sitjar (`pgl-s2026`) und Özbudak–Potapov (ein Satz, nach dem Vermerk). |
| 2d Drittprüfung | [`THIRD_CHECK_PHASE8.md`](THIRD_CHECK_PHASE8.md) enthält alle 5 Zellen: `(4, 27, 21..24)` im Lauf `46252032700`, `(4, 27, 25)` lokal; je POS `rc=0`, NEG `rc=1`. |
| 2e Neu-Lift | `scripts/phase7_lift.py` aus `data/phase8_baer_v3/R_q25_v{21..25}_baer3_m*.txt` (`main @ da671a1`): SHA-256 `5/5` gleich `pkg2/SHA256SUMS`; zusammen `156956250` Bytes (`149,69 MiB`). |
| Regel 3 | 84 eigene Zeilen geprüft (50 eigene Tabellenzeilen aus PR #88/#91, die 30 Phase-8-Zellen, `M_3`-Zellen mit `k <= 16`): keine dominiert eine der 5 Zellen. |

| Zelle | Formel | `N` | Tabelle am `f5af2d9` | Etiketten am Minimum | Differenz |
| --- | --- | ---: | ---: | --- | ---: |
| `(4, 27, 21)` | `690 · 25^2` | `431250` | `523044` (`k' = 27`) | `VERIFIED` | `-91794` |
| `(4, 27, 22)` | `708 · 25^2` | `442500` | `531431` (`k' = 28`) | `CITED`, `VERIFIED` | `-88931` |
| `(4, 27, 23)` | `733 · 25^2` | `458125` | `531433` (`k' = 28`) | `CITED`, `VERIFIED` | `-73308` |
| `(4, 27, 24)` | `762 · 25^2` | `476250` | `531435` (`k' = 28`) | `CITED`, `VERIFIED` | `-55185` |
| `(4, 27, 25)` | `791 · 25^2` | `494375` | `531437` (`k' = 28`) | `CITED`, `VERIFIED` | `-37062` |

## Prüfung mit dem Werkzeug des Ziels

`tools/check_submission.py` von `ca-tools @ f5af2d9` auf genau dem Ordner, `--threads 2 --budget-minutes 15 --total-budget-minutes 300`, Maschine des Prüferchats (Linux x86-64, `ca_verify` mit `cc -O3 -pthread`): **5/5 PASS, `verified`, `exceeds_table`**; gesamt `269,52 s`; Credit-Check ohne Flags; Ähnlichkeit: kein Treffer; Hinweis an den Maintainer: `builds_on` nennt eine Methode mit `new` (wie bei Paket 1). `pr_contact.py` auf `pkg2/PR_BODY.md`: PASS.

| Datei | `ca_verify` | konstante Zeilen | gesamt |
| --- | ---: | ---: | ---: |
| `CA_431250_4_27_21.txt` | `20,77 s` | `26,66 s` | `58,71 s` |
| `CA_442500_4_27_22.txt` | `22,10 s` | `20,36 s` | `54,61 s` |
| `CA_458125_4_27_23.txt` | `24,20 s` | `15,92 s` | `52,63 s` |
| `CA_476250_4_27_24.txt` | `26,62 s` | `13,14 s` | `52,49 s` |
| `CA_494375_4_27_25.txt` | `26,06 s` | `12,00 s` | `50,71 s` |

## Textänderungen (Branch `claude/phase8-pkg2-text`)

- `HOW.md`: Sitjar-Zeile wie in `jeserigk-ckrs-coset-2026-11`, mit dem Satz, dass der Rahmen auch für `jeserigk-phase8-pkg1-2026-11` gilt; Satz „Related work“ zu Özbudak–Potapov (wörtlich wie beauftragt); Tabellenstand `f5af2d9`.
- `PR_BODY.md`: Tabellenstand `f5af2d9`; Werte und Differenzen unverändert.
- `claims.csv`: nur `notes` auf den Tabellenstand des Tages (`f5af2d9`), sonst unverändert (`builds_on` wie bei Paket 1).
- Lesung Fable (19:00 MEZ, Commit `37edc5e`): kein Einwand; der Satz „Related work“ nennt beide Ordner und die DOI `10.5281/zenodo.24653969` als „supplementary record“.
- **Lesung Fable (29.11.2026, 19:20 MEZ):** Textdiff `cdd9101` gelesen, Sitjar-Zeile und Tabellenstand ohne Befund. Der Satz „Related work“ nennt jetzt beide Ordner und führt die DOI als „supplementary record“. `claims.csv` (Spalte `notes`) nennt weiter `2be5ad6`; beim Bau des Fork-Branchs auf den Commit des Tages setzen. Nach dieser Änderung ist `check_submission` auf dem Ordner zu wiederholen.

## Gilt nur am Tag

Die Prüfung gilt für `f5af2d9`. Ändert sich der HEAD vor dem Öffnen des PR (zum Beispiel durch den Tabellen-Bot), sind 2a und 2b neu zu rechnen.

## Wiederholung auf dem endgültigen Ordner (19:15 MEZ)

- `ca-tools` HEAD weiter `f5af2d9`; höchste PR-Nummer `#110`; Köpfe `#106`–`#110` unverändert (`8804bcf`, `cca9caf`, `d7841c3`, `70b00d2`, `e2d5647`). 2a und 2b gelten weiter.
- Ordner mit `HOW.md` aus `37edc5e` und `claims.csv` mit neuen `notes`; Arrays SHA-256 `5/5` gleich.
- `check_submission.py` (`f5af2d9`, 2 Threads, 15 min): **5/5 PASS, `verified`, `exceeds_table`**, gesamt `266,48 s` (`ca_verify` `18,61 s`, `19,54 s`, `22,84 s`, `26,51 s`, `28,92 s`); Credit-Check ohne Flags; `pr_contact.py` PASS.
