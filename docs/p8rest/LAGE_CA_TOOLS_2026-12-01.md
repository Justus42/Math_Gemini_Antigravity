# Lage bei ca-tools seit `4f06702` für den Pilot P8-REST (`docs/p8rest/LAGE_CA_TOOLS_2026-12-01.md`)

Stand 01.12.2026, Claude (Opus), Branch `claude/lage-ca-tools` ab `main @ eec0793`. Nur gelesen. **Tagescommit `ca-tools`: `cdd9d91963f9f8829518b53d820b9833dc20f7a8`** (2026-11-30T22:02:17−06:00), 41 Commits nach `4f06702`. Offene PRs (`refs/pull/*/merge`): #132, #136, #138, #139, #140. Rohdaten: [`zellen_cdd9d91.csv`](zellen_cdd9d91.csv) (Skript [`p8rest_vorpruefung.py`](../../scripts/pruefer/p8rest_vorpruefung.py) unverändert, zweites Argument die Tabelle aus PR #136).

**Positivkontrolle:** `(5, 18, 16)`: `N = 1359872` gegen Tabellenwert **`1419855`**, unverändert.

## 1. Konkurrenz

- Neulauf am Tagescommit: dieselben 38 Zellen, **keine fällt weg, keine hat einen neuen kleinsten Vergleichswert.** Einzige Verschiebung: Bais `deposit-t5t6` (8 Zeilen) und Özbudak–Potapov `external` (4) stehen jetzt in der Tabelle (`0229841`, VERIFIED); sie wechseln von b) nach a), mit denselben Werten. Bei `(5,25,20..22)`, `(5,27,20)`, `(5,27,24)` ist die Tabelle a) damit auf den Bai-Wert gefallen, den die Vorprüfung schon als Minimum führte.
- b) ist leer: keine eingereichte Zeile ohne Tabelleneintrag; `NOT_APPLIED` nur noch `sitjar-v19-2026-11-exact` (Upgrade-Antrag, nichts Neues).
- Offene PRs: #132, #138 (Smolen, veröffentlichte Konstruktionen), #140 (Hashimoto, CPHF `t = 4`), #139 (Regeln), #136 (Gutschriften; keine `(t,v,k,N)` für `t = 5, 6`, `v >= 10`). Keine Zeile mit `t = 5, 6`, `v >= 10`.
- **Die 22 Kandidaten und die 5 Pilotzellen sind unverändert:** `(5,18,15)` 1419853, `(5,18,16)` 1419855, `(5,19,17)` 2127329, `(6,13,10)` 2483623, `(6,13,11)` 2650021 (Abstände 9,13 / 4,22 / 4,85 / 7,45 / 6,08 %).

## 2. Vorgaben

- `tools/external_array.py`, Kostenmodell (`check_submission.py`, `check_upgrades.py`): **unverändert.** `submissions/README.md` „Size limits“ und `external.csv`-Abschnitt: unverändert.
- Neu in `submissions/README.md` (gemergt): Ordner `smolen-*` und die in `ENTERED_BY_MAINTAINER.txt` sind dem Maintainer vorbehalten (Workflow prüft das). **`new` nur für eigene Methode**; Ausgangsarrays mit `CA(N; t, k, v)` oder Dateiname nennen. **Regel 8 (Gutschrift-Prüfung):** Maintainer prüft Gutschriften vor und nach dem Merge, kontaktiert per E-Mail oder PR-Kommentar, ändert nach 30 Tagen ohne Antwort; Einreichen heißt zustimmen.
- **Offen, PR #139 (Maintainer):** Prüfung „New method review“: Jede Zeile mit `new` in `builds_on` scheitert, bis der Maintainer das Label `method-confirmed` setzt; Hinweis u. a. bei „einem `new`-Link, der auf Laufprotokolle zeigt“. **Unsere Pakete 1–3 verlinken `new` auf Laufprotokolle** (z. B. `docs/phase8/SPRINT_BAER3_PRIME_LOG.md`).
- `CHANGES.md`: nur `report:`-IDs in `references.csv` und `lower_bounds.csv` über alle `k`; nichts für Einreicher.
- Gutschrift-Korrekturen (`CREDIT_CORRECTIONS.csv`, auch PR #136): keine Zeile zu `jeserigk-*`.
- **Nicht gelesen:** Issues und PR-Kommentare (kein API-Zugriff auf `ca-tools` in dieser Sitzung, Webseite per `robots` gesperrt). Im Repo-Inhalt nennt nur unser eigener Ordner `jeserigk-*` Justus42.

## 3. Erfahrungen mit dem Weg `external.csv`

- Alle 10 `external.csv`-Einreichungen anderer stehen vollständig in der Tabelle (VERIFIED): Bai (`external` 12, `external2` 29, `external3` 9, `deposit-t5t6` 8), Özbudak–Potapov (4), Sitjar (`v110`, 3), Smolen (`engine-deposit-1` 42, `-2` 30, `engine-ties-2-deposit` 38, `oa-5-6-20` 1). Kein `NOT_APPLIED` mehr.
- **Alle liegen auf Zenodo.** Eine GitHub-Release-Ablage gab es noch nicht; `external_array.py` erlaubt `github.com` und `objects.githubusercontent.com` als Host der `location`.
- **„return code 2“ bei Özbudak–Potapov:** betroffen `CA(14428125; 6, 8, 15)` und `CA(102102525; 6, 8, 21)` (Text etwa 0,23 bzw. 1,7 GB, aus `N · k · 2` Zeichen geschätzt). Ursache: `ca_verify` brach ab (Grund im Bericht nicht genannt; vermutlich Speicher, nicht geprüft); der Ersatz, die exakte Zählung im selben Lauf, ist auf `C(k, t) · N <= 4 · 10^8` begrenzt (`check_submission.py` `COUNT_MAX_CELLS`), hier `28 · N` darüber. **Behoben** durch PR #126 (`1073939`, 30.11.): `NOT_APPLIED.md` gelöscht, Nachprüfung auf `main` mit `ca_count` aus `certificate-check.yml`; Eintrag `0229841` mit „verified exactly on main … ca_count, every one of the … column sets“. Dasselbe für Bai `deposit-t5t6` (u. a. `CA(12687420; 5, 27, 20)`, 15,2 GB-Fall).
- Folgerung: Für Arrays über dem Zählbudget im PR-Lauf ist der Weg die Nachprüfung auf `main` mit `ca_count`; er hat zweimal funktioniert. Er setzt voraus, dass `NOT_APPLIED.md` gelöscht und der Workflow neu gestartet wird (Maintainer).

## 4. Was der Pilot braucht

- `external.csv`, Kopfzeile wörtlich: `t,v,k,N,location,sha256,source_detail,construction,builds_on,credit,notes`. `location`: `https://`-URL der Datei oder eines Zip mit `::Mitglied`. `sha256`: SHA-256 der **kanonischen Form** (Symbole ab 0, einzelne Leerzeichen, `NA` für don't-care, Zeilenvorschub nach jeder Zeile). Übrige Felder wie `claims.csv`.
- `HOW.md` mit `Construction:`, `Built from:` (Basis per Tabellen-Dateiname oder offen lizenzierte Quelle), `Program:` (Link oder Befehle, mit Seeds) und `AI tools used: yes`. Fehlt ein Teil, scheitert die Prüfung.
- `builds_on`: wie bisher `oa-bush1952;fuse-ckrs2010;polychrome-bai2026;new <Link>`, den `new`-Link aber auf eine Methodenbeschreibung (Aussage A, `THEOREMS.md`) statt auf ein Laufprotokoll setzen (wegen PR #139).
- **GitHub-Release-Grenzen (nachgelesen, docs.github.com „About releases“):** bis 1000 Anhänge je Release, **jede Datei unter 2 GiB**, keine Grenze für Gesamtgröße und Bandbreite. Die 5 Pilotzellen (51–90 MiB Text) passen auch ungezippt. Unser Repo ist öffentlich.
- Ungeprüft: ob `external_array.py` die Weiterleitung von `github.com/…/releases/download/…` auf den aktuellen Asset-Host und Bereichsabfragen (Zip-Mitglied) ohne Fehler verarbeitet; es gibt dafür keinen Präzedenzfall.

## Ergebnis

**Pilot mit Änderung möglich.** Konkurrenz, Größengrenzen und Prüfweg sind unverändert; der Weg `external.csv` mit Nachprüfung auf `main` hat bei zwei großen Einreichungen funktioniert. Zu ändern: (1) `new`-Link in `builds_on` auf eine Methodenbeschreibung statt auf ein Laufprotokoll, und mit dem Label `method-confirmed` rechnen, falls PR #139 gemergt wird; (2) für die GitHub-Release-Ablage gibt es keinen Präzedenzfall: entweder eine Pilotzelle zuerst allein ablegen und den Bericht abwarten, oder auf Zenodo ausweichen, das alle bisherigen `external.csv`-Einreichungen nutzen.

## Nachtrag Zweitprüfer (Claude Fable, 01.12.2026): was die neuen Commits sonst für uns bedeuten

Gelesen: Commit-Titel `4f06702..cdd9d91`, `submissions/README.md` (Regeln zu `new`), `fusion-gf13-gf19-2026-11/HOW.md`, erste Zeile unserer `claims.csv` in Paket 1. Gerechnet: `python3 scripts/pruefer/landkarte.py PFAD/table/ cdd9d91` (nur Vergleich mit `docs/landkarte/zellen.csv`, Datei nicht überschrieben).

1. **Landkarte am Tagescommit.** Im Fenster der Landkarte (676 Zellen) haben sich 17 Tabellenwerte geändert, alle durch Bais Ablage (`t = 5, 6`, `k >= q + 3`). Alle 27 Zellen, in denen ein eigenes Modell unter der Tabelle lag, liegen weiter darunter. Die 15 `M_3`-Zellen (`k = q + 3`) haben jetzt 3,5 bis 4,9 % Abstand; bei `(6, 14, 11)` und `(6, 16, 13)` hat er sich etwa halbiert (neue Tabellenwerte `3382071` und `9282325`).
2. **Bais Formeln als Maßstab** (an je zwei Tabellenwerten nachgerechnet, Arbeiten dafür nicht gelesen): bei `k = q + 2`, `q` prim, `(3 q^t - q^(t-2)) / 2`, also rund `1,5 q^t`; die „elliptic two-block“-Zeilen bei `k >= q + 3` folgen `(2q - 1) q^(t-1)`, also `(2 - 1/q) q^t` (`31213 = 13 · 7^4`, `9282325 = 25 · 13^5`). Unsere Werte: rund `1,42 q^t` bei `k = q + 2`, `1,77` bis `1,83 q^t` bei `k = q + 3`.
3. **Methode von Tang (`tianqitang1`):** Bush-OA, ein Symbol fusioniert, die frei gewordenen Einträge per SAT neu belegt und Zeilen gestrichen: 14 Zeilen weniger statt 2 (`CA(6845; 3, 20, 18)`), nach Nayeri–Colbourn–Konjevod. Unsere Arrays mit `v < q` haben ebenfalls freie Einträge (Anteil `(q - v)/q` der Auswertungsspalten); die Duplikatzeilen aus `P8-KORR` sind der einfachste Fall davon. Größenordnung bei Tang: 0,2 %.
4. **Gutschrift:** Unsere Ordner bei ca-tools sind seit `4f06702` unverändert. `new` ist laut Anleitung für eine eigene Methode erlaubt, auch mit Link auf ein Code-Repository; eine Prüfung markiert aber „plain web links“ zur Bestätigung durch den Maintainer. Für den Pilot: `new` auf eine Methodenbeschreibung an festem Commit zeigen lassen, bekannte Zutaten (Bush, CKRS-Fusion) über ihre Referenz-IDs nennen.
5. **Für das Projekt can-464:** Untere Schranken stehen jetzt bei jedem `k` (`26d37b7`, `03295fc`); Zählungen aus `lower_bounds.csv` von vor dem 30.11. können sich verschoben haben.

