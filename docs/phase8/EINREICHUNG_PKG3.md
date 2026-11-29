# Einreichung Paket 3 bei `ca-tools` (Lauf `P8-PREP-PKG3`)

- **Eingereicht** als [ca-tools#113](https://github.com/chrispbsmolen/ca-tools/pull/113) von Justus (29.11.2026, vor 22:13 MEZ), Kopf `24dcfba` (`refs/pull/113/head` gleich), Basis `f5af2d9`; Prüfbericht offen.
- **Stand davor:** 2026-11-29, Prüferchat. Bot zu `#111` PASS (Angabe Justus), Freigabe Paket 3 von Justus (ca. 21:17 MEZ). Fable hat PR `#81` gelesen, kein Einwand. **Fork-Zweig** `Justus42/ca-tools:jeserigk-phase8-pkg3-2026-11 @ 24dcfba1e98b53d2596da2d03c4d76927d868f9a`, Basis `f5af2d9`, ein Commit, 24 neue Dateien, nichts außerhalb des Ordners (Compare-API). PR öffnet Justus.
- **Inhalt:** 22 Arrays aus `docs/phase8/submission_prep/pkg3/` (11 Baer-Gitter v3, 1 Spur-Baer-Hybrid, 10 Lifts aus 5 festen CP-SAT-Vertreterlisten), `N = m · q^(t-2)`; Ordner `submissions/jeserigk-phase8-pkg3-2026-11/`.
- **Ziel:** `chrispbsmolen/ca-tools @ f5af2d98cc3305c56a100a8aa3c006a5ad91bf27` (`2026-11-29T17:32:38Z`).

## Schritt 0

| Punkt | Ergebnis |
| --- | --- |
| HEAD | `f5af2d9`, unverändert seit 18:50 MEZ; Tabellen-Bot weiter nicht gelaufen (2a deshalb auch gegen die neuen Ordner). |
| Regeln | wie bei Paket 2 ([EINREICHUNG_PKG2](EINREICHUNG_PKG2.md), Schritt 0): seit `2be5ad6` nur der Absatz zur Zitierfähigkeit. |
| Issue `#86` | erneut gelesen (ca. 20:00 MEZ): offen, keine Kommentare, keine Zellen; offene Issues weiter nur `#85`, `#86`. |

## Text (Branch `claude/phase8-pkg3-prep`)

- `HOW.md`: Sitjar-Zeile (`pgl-s2026`, Form wie in `jeserigk-ckrs-coset-2026-11`) jetzt „for all 22 arrays“; Satz „Related work“ wie in Paket 2 (beide Ordner, DOI als „supplementary record“); Tabellenstand `f5af2d9`.
- `claims.csv`: `builds_on` nennt `pgl-s2026` in allen 22 Zeilen (bisher 10; ergänzt bei 11 Baer-v3-Zeilen und der Hybrid-Zeile, Stelle wie bei den 10); `notes` auf `f5af2d9`. Sonst kein Feld geändert, Quoting gleich.
- `PR_BODY.md`: Tabellenstand `f5af2d9`; Abschnitt ohne „Rule“-Verweise; Paket 1 als `#101` gemergt, Paket 2 als `#111` eingereicht; ein Punkt zur ergänzten Sitjar-Zeile.
- Hinweis: In Paket 2 (`#111`) nennt nur `HOW.md` Sitjar, `builds_on` nicht; im gemergten `jeserigk-ckrs-coset-2026-11` ebenso.

## Checkliste am Tag (`RULES.md`, „Meldung nach außen“)

| Punkt | Ergebnis |
| --- | --- |
| 2a Tabelle | `scripts/pruefer/tabelle.py` am HEAD: 22/22 kleiner; auch mit `v' >= v`. |
| 2a neue Ordner | 8 Ordner, 100 Zeilen (wie bei Paket 2): keine gleiche Zelle, keine Dominanz gegenüber den 22 Zellen. |
| 2b offene PRs | `#106`–`#110` (Köpfe unverändert) und `#111` (Paket 2, Kopf `3d6e3da`): keine gleiche Zelle, keine Dominanz. Nachtrag 21:20 MEZ: `#112` (`kukuiev-2026-11-t2-ext`, Kopf `8e98b4e`, 13 Zellen, alle `t = 2`): keine gleiche Zelle, keine Dominanz; `HOW.md` nennt jetzt „open PRs `#106` to `#112`“. Kein PR nach `#112`. |
| 2b Issues | `#85`, `#86`; kein Bezug (21:20 MEZ erneut: nur diese zwei offen). |
| 2c Literatur | Vermerke [`LITERATURE_CHECK_PHASE8.md`](../LITERATURE_CHECK_PHASE8.md), [`LITERATURE_CHECK_OZBUDAK_POTAPOV.md`](../LITERATURE_CHECK_OZBUDAK_POTAPOV.md). **Tagesvermerk:** seit dem Vermerk von Paket 2 kein neuer Ordner und kein neuer PR beim Ziel. |
| 2d Drittprüfung | [`THIRD_CHECK_PHASE8.md`](THIRD_CHECK_PHASE8.md): 22/22 Zellen enthalten (21 lokal, `(4, 27, 20)` im Lauf `46252032700`). |
| 2e Neu-Lift | Befehle wörtlich aus `claims.csv` (`source_detail`), Skripte und Listen aus `main`: SHA-256 `22/22` gleich `pkg3/SHA256SUMS`; zusammen `123099756` Bytes (`117,40 MiB`). |
| Regel 3 | 104 eigene Zeilen (50 eigene Tabellenzeilen, 30 Phase-8-Zellen einschließlich der 5 Zellen von Paket 2, `M_3`-Zellen, CPHF `t = 6`): keine dominiert eine der 22 Zellen. |

| Zelle | Formel | `N` | Tabelle am `f5af2d9` | Etiketten am Minimum | Differenz |
| --- | --- | ---: | ---: | --- | ---: |
| `(3, 11, 9)` | `108 · 9^1` | `972` | `1044` (`k' = 11`) | `VERIFIED` | `-72` |
| `(3, 13, 11)` | `170 · 11^1` | `1870` | `1925` (`k' = 13`) | `VERIFIED` | `-55` |
| `(3, 15, 13)` | `238 · 13^1` | `3094` | `3211` (`k' = 15`) | `VERIFIED` | `-117` |
| `(3, 21, 19)` | `513 · 19^1` | `9747` | `10108` (`k' = 21`) | `VERIFIED` | `-361` |
| `(3, 27, 20)` | `685 · 25^1` | `17125` | `17670` (`k' = 29`) | `VERIFIED` | `-545` |
| `(3, 27, 21)` | `690 · 25^1` | `17250` | `19025` (`k' = 27`) | `VERIFIED` | `-1775` |
| `(3, 27, 22)` | `708 · 25^1` | `17700` | `19327` (`k' = 27`) | `CITED` | `-1627` |
| `(3, 27, 23)` | `733 · 25^1` | `18325` | `19524` (`k' = 27`) | `CITED` | `-1199` |
| `(3, 27, 24)` | `762 · 25^1` | `19050` | `19631` (`k' = 27`) | `CITED` | `-581` |
| `(4, 11, 9)` | `108 · 9^2` | `8748` | `9396` (`k' = 11`) | `VERIFIED` | `-648` |
| `(4, 13, 11)` | `170 · 11^2` | `20570` | `21175` (`k' = 13`) | `VERIFIED` | `-605` |
| `(4, 15, 13)` | `238 · 13^2` | `40222` | `41743` (`k' = 15`) | `VERIFIED` | `-1521` |
| `(4, 18, 14)` | `298 · 16^2` | `76288` | `82432` (`k' = 18`) | `VERIFIED` | `-6144` |
| `(4, 18, 15)` | `315 · 16^2` | `80640` | `83514` (`k' = 18`) | `CITED` | `-2874` |
| `(4, 19, 17)` | `412 · 17^2` | `119068` | `122825` (`k' = 19`) | `VERIFIED` | `-3757` |
| `(4, 21, 19)` | `513 · 19^2` | `185193` | `192052` (`k' = 21`) | `VERIFIED` | `-6859` |
| `(4, 27, 20)` | `685 · 25^2` | `428125` | `456250` (`k' = 27`) | `VERIFIED` | `-28125` |
| `(4, 25, 22)` | `722 · 23^2` | `381938` | `390619` (`k' = 26`) | `CITED`, `VERIFIED` | `-8681` |
| `(5, 11, 9)` | `108 · 9^3` | `78732` | `84564` (`k' = 11`) | `VERIFIED` | `-5832` |
| `(5, 13, 11)` | `170 · 11^3` | `226270` | `232925` (`k' = 13`) | `VERIFIED` | `-6655` |
| `(5, 15, 13)` | `238 · 13^3` | `522886` | `542659` (`k' = 15`) | `VERIFIED` | `-19773` |
| `(6, 11, 9)` | `108 · 9^4` | `708588` | `761076` (`k' = 11`) | `VERIFIED` | `-52488` |

## Prüfung mit dem Werkzeug des Ziels

`tools/check_submission.py` von `ca-tools @ f5af2d9` auf genau dem Ordner, Maschine des Prüferchats (Linux x86-64, `ca_verify` mit `cc -O3 -pthread`), drei Läufe:

1. Mit den Bedingungen beim Ziel (`--threads 2 --budget-minutes 15 --total-budget-minutes 300`, konstante Zeilen 10 min je Array): nach 60 min vom Zeitlimit der Sitzung abgebrochen. Bis dahin 8 Dateien `PASS verified exceeds_table` (`(3, 11, 9)`, `(3, 13, 11)`, `(3, 15, 13)`, `(3, 21, 19)`, `(3, 27, 20)` bis `(3, 27, 23)`). Die Zeit ging fast ganz in die Zählung konstanter Zeilen der Zellen `(3, 27, v)`: je etwa 10 min, also das volle Budget. Beim Ziel ist das kein Fehler (das Feld bleibt leer), verlängert aber die Prüfung von Paket 3 dort auf schätzungsweise 60–70 min (Gesamtbudget 300 min).
2. Ganzer Ordner, gleiche Einstellungen, nur konstante Zeilen `0,1` min je Array (diese Zählung entscheidet nicht über PASS): **22/22 PASS, `verified`, `exceeds_table`**; gesamt `279,88 s`; `ca_verify` je Datei `0,0`–`32,4 s`, zusammen `101,6 s`; Credit-Check ohne Flags; Ähnlichkeit 22× kein Treffer; Hinweis an den Maintainer 22×: `builds_on` nennt eine Methode mit `new`. `pr_contact.py` auf `pkg3/PR_BODY.md`: PASS.
3. Endgültiger Ordner (mit `HOW.md` „#106 to #112“), 21:20 MEZ, HEAD weiter `f5af2d9`, Einstellungen wie Lauf 2: **22/22 PASS, `verified`, `exceeds_table`**, `problems` leer, gesamt `307,59 s`; SHA-256 22/22 gleich `pkg3/SHA256SUMS`; `pr_contact` PASS. Dieser Ordner liegt unverändert im Fork-Zweig (`diff -r` leer).

## Gilt nur am Tag

Die Prüfung gilt für `f5af2d9`. Ändert sich der HEAD vor dem Öffnen des PR (Tabellen-Bot, weitere Merges), sind 2a und 2b neu zu rechnen; `HOW.md`, `PR_BODY.md` und `claims.csv` (`notes`) nennen dann den neuen Commit.
