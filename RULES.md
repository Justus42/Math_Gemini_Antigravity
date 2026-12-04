# Projektregeln & Governance (`RULES.md`)

Diese Regeln gelten verbindlich ab Abschluss von Phase 1 für alle weiteren Phasen, Skripte und Such-Agenten.

## 1. Integrität der Verifier (`verifiers/` ist READ-ONLY)

- Nach dem Phase-1-Commit auf `main` ist das Verzeichnis [`verifiers/`](verifiers/) **strikt READ-ONLY** für alle Such-Agenten.
- Änderungen an `verifiers/ca_verify.c`, `verifiers/verify_independent.py`, `verifiers/test_verifiers.py` oder `verifiers/SHA256SUMS` sind in Such-Branches verboten (das Binary `verifiers/ca_verify` wird lokal aus `verifiers/ca_verify.c` kompiliert und ist nicht versioniert).
- **Pflicht-Check vor jedem Audit / jeder Ergebnisabnahme:**
  ```bash
  sha256sum -c verifiers/SHA256SUMS
  ```
  Zusätzlich sind `git diff main -- verifiers/` (muss leer sein) und `python3 verifiers/test_verifiers.py` nachzuweisen.

## 2. Kanonisches Array-Format

Jede Kandidaten- und Baseline-Datei muss folgendes Format exakt einhalten:
- UTF-8-Klartext, genau `N` Zeilen (keine Leerzeilen, keine Kommentarzeilen).
- Jede Zeile enthält genau `k` Leerzeichen-getrennte ganze Zahlen in Basis 10 aus `{0, 1, ..., v - 1}`.
- Keine negativen Zahlen, keine Fließkommazahlen, keine `1..v`-Verschiebung, keine Wildcards (`-`, `*`, `NA`, `x`).

## 3. Dual-Verification & Dokumentationspflicht

Ein Kandidat gilt **nur dann** als gültiges Covering Array `CA(N; t, k, v)`, wenn:
1. **Verifier 1 (offizieller C-Verifier):**
   `./verifiers/ca_verify <array_file> <t> <v>` mit **Exit-Code 0** abschließt.
2. **Verifier 2 (unabhängiger Python-Verifier):**
   `python3 verifiers/verify_independent.py <array_file> <t> <v> -n <N> -k <k>` mit **Exit-Code 0** abschließt.
3. **Dokumentation unter `results/`:**
   Jeder verifizierte Kandidat wird zusammen mit folgenden Artefakten abgelegt:
   - die kanonische Array-Datei (`CA_<N>_<t>_<k>_<v>.txt`),
   - der SHA-256-Hash (`sha256sum`),
   - das vollständige Verifikations-Log beider Verifier (Befehle, Exit-Codes, Zeitstempel, Laufzeiten),
   - Reproduktionsmetadaten (Git-Commit des Solvers, Parameter, Seed, Laufzeit/Checkpoints).

Kandidaten, die nur einen Verifier bestehen oder ohne SHA-256-Hash und Verifikations-Log vorliegen, gelten als **ungültig**.

**CPHF-Zertifikate (seit 29.11.2026, Entscheidung Justus zu PR `#69`).** Wird ein Covering Array als covering perfect hash family (CPHF) eingereicht, gilt statt der Punkte 1–2 oben:
1. Prüfobjekt ist die Familie. Drei unabhängige Programme prüfen sie über alle `t`-Mengen von Spalten, mindestens eines davon fremd (z. B. `tools/cphf/cphfcheck.c` von `chrispbsmolen/ca-tools`), jeweils mit Negativkontrolle. Jedes Programm wird mit Commit (bei fremden Programmen Repo und Commit) und SHA-256 der Quelldatei genannt.
2. Der Vermerk jeder Einreichung sagt ausdrücklich, ob `ca_verify` auf dem ausgerollten Array lief, mit Ergebnis, oder dass es nicht lief, mit Grund.
3. `verify_independent.py` entfällt für diese Arrays.
4. Die Kette Familie → Array ist mit beiden Verifiern positiv und negativ an kleinen Fällen belegt (Brückentest). Die Brücke gilt nur für denselben Konverter-Commit und dieselbe Ausrollart (z. B. `affine`) wie die Einreichung; ändert sich eines davon, wird der Brückentest wiederholt.
5. Ablage: Familie, SHA-256 von Familie und Array und die Logs stehen im Einreichungsvermerk und im Paketordner; das Array selbst wird nicht unter `results/` abgelegt.

**Große Arrays (über 50 MiB als Klartext; seit 30.11.2026, Entscheidung Justus zu PR `#93`).** Für ein Covering Array, das als Lift `L_t(R)` einer Liste `R` (oder deren Fusion) entsteht und über 50 MiB groß ist, gilt statt der Punkte 2–3 oben:
1. Die Liste `R` ist mit zwei getrennt geschriebenen Programmen gegen `M(R)` geprüft (0 Lücken), mit Negativkontrolle; Liste und SHA-256 liegen unter `data/`.
2. `./verifiers/ca_verify` läuft auf dem vollen Array mit Exit 0 (lokal oder in GitHub Actions); eine Negativkontrolle (letzte Zeile gestrichen) gibt Exit 1. Reicht die Zeit nicht für einen Lauf, wird mit `SHARD/NSHARDS` geteilt und mit `tools/ca_shard_merge.py` von `chrispbsmolen/ca-tools` gezeigt, dass jede `t`-Menge genau einmal geprüft wurde.
3. Als zweiter, fremder Prüfer gilt `ca_count` aus `chrispbsmolen/ca-tools` (Commit und SHA-256 der Quelle genannt) auf dem vollen Array; `verify_independent.py` entfällt. Läuft keiner der beiden vollständig, ist das Array „nicht geprüft“ und wird nicht gemeldet.
4. Ablage: Array (gezippt) in einer öffentlichen Ablage, SHA-256 der kanonischen Form und Logs im Einreichungsvermerk; das Array selbst nicht unter `results/`.
5. Der Vermerk nennt für jedes Array, ob es durch die Teilläufe von ca-tools exakt geprüft wird oder nur SCREENED eingeht.

**Ausnahme `LIN2D-EXTERN` (04.12.2026, Entscheidung Justus zu PR `#127`).** Für `CA(20709376; 6, 18, 16)` und `CA(11640625; 5, 27, 25)` ersetzt eine zweite volle Zählung Punkt 2: `ca_verify` bricht nur am Arbeitsspeicher ab (171 bzw. 25 GiB). Statt dessen liefen `ca_count` (ca-tools, voll, Positiv- und Negativkontrolle) und `scripts/pruefer/zaehler.c` (voll über alle 18 564 bzw. 80 730 Spaltenmengen, 0 Fehler; Negativkontrolle als Ausschnitt). Belege: [`docs/p8rest/LIN2D_EXTERN.md`](docs/p8rest/LIN2D_EXTERN.md). Gilt nur für diese zwei Arrays.

## 4. Solver- & Branch-Workflow

- **Feature-Branches:** Jegliche Solver-Entwicklung und alle Suchläufe müssen auf einem dedizierten Feature-Branch stattfinden (z. B. `feat/<solver>-<cell>` oder `exp/<cell>-<run>`). Direkte Such-Commits auf `main` sind unzulässig.
- **Checkpointing (Pflicht):** Jeder Solver muss deterministisches/konsistentes Checkpointing für **5–20-Minuten-Läufe** unterstützen:
  - regelmäßiges Schreiben von Checkpoints (z. B. alle 60–120 s sowie bei jeder Verbesserung der Kostenfunktion / Zeilenanzahl),
  - sauberes Wiederaufsetzen (`--resume <checkpoint>`) ohne Verlust des besten bisher gefundenen Zustands.
- **Merge-Gate:** Ein Merge nach `main` erfolgt erst nach bestandener Dual-Verifikation, bestandener `verifiers/test_verifiers.py` und Freigabe.
- **Budget-Ausweis (Suche vs. Reproduktion):** Suchbudget (Wall-Clock für Erstläufe) und lokal deterministische Reproduktions-Wiederholungen (2× byte-identisch mit `--target-n`, `--threads 1`) werden getrennt ausgewiesen und getrennt budgetiert; in `docs/RUN_LOG.md` werden stets beide Zeiten (Erstlauf-Summe und Gesamt-Wall-Clock inkl. Repro) angegeben. Wird `--target-n` innerhalb des gesetzten Zeitlimits nicht erreicht, gilt der Reproduktionslauf als **`FAIL`**. Die Bezeichnung „rechnerunabhängig bestätigt“ ist ausschließlich Arrays mit bestätigter Fremd-Reproduktion auf einer zweiten Maschine vorbehalten.
- **Vorab-Prüfregel (Planung & Experimente):** Vor jedem neuen Konstruktions- oder Suchauftrag wird die erwartete Zeilengröße (Vorhersage) rechnerisch bestimmt und gegen die aktuelle `table/ca_frame.csv` (einschließlich größerer `k` derselben `(t, v)`-Reihe) geprüft, bevor ein Skript oder Solver geschrieben wird. Maßstab ist stets die aktuelle Tabelle, nicht eine Modellgrenze aus einem Einzelpaper.
  - **Vergleichswert** ist das Minimum aus der `ca-tools`-Tabelle im GitHub-Repo (`table/`, nicht die Webseite `coveringarraytools.org`, deren Stand hinterherhinken kann) und den Ergebnistabellen der in der Library zitierten Arbeiten (z. B. Bai2026d Tab. 3).
  - **Vorabtest für `M(R)`:** Ein Gewinn ist nur möglich, wo `(q'/q)^t > |R|/q^2`, mit `q'` dem nächsten Körper über `q`.

## Meldung nach außen

1. Kein Agent öffnet Pull Requests, Issues, Mails oder Posts außerhalb dieses Repos. Jede Meldung braucht Justus' ausdrückliche Freigabe für genau dieses Paket.
2. Vor der Freigabe, je Meldung neu:
   a) Live-Tabelle am aktuellen Commit holen, jede Zelle gegen die relevanten Tabellen-Dateien (`table/ca_table.csv` / `table/ca_table.csv.gz`, `table/ca_frame.csv`, `table/derived.csv`) prüfen, Commit notieren.
   b) Offene Pull Requests und Issues des Ziels durchsehen.
   c) Literaturprüfung mit schriftlichem Prüfvermerk in `docs/`.
   d) Jedes Array von einem dritten Programm oder einem unbeteiligten Modell nachrechnen lassen, zusätzlich zu den beiden Verifiern.
   e) Arrays mit dokumentiertem Befehl aus den Startdateien neu erzeugen, SHA-256 vergleichen.
3. Nur Arrays einreichen, die keine andere eigene Datei dominiert (gleiches oder kleineres N bei mehr Spalten).
4. Wortwahl: "kleiner als die Tabelle am Commit X". "Rekord" und "neu" nur mit Beleg. Die Bauart mit ihrer Herkunft nennen, fremde Vorarbeit zuerst.
5. KI-Einsatz offenlegen: in `HOW.md` die Zeile `AI tools used: yes`, dazu die Werkzeuge (Gemini, Antigravity, Gegenprüfung durch Claude).
6. Form bei `ca-tools`: ein Ordner `submissions/<slug>/` mit `claims.csv` (Kopf: `t,v,k,N,file,source_detail,construction,builds_on,credit,notes`), den Array-Dateien und `HOW.md`. Sonst ändert der Pull Request nichts. **Bauart `k = q + 2`, Coset-Lift (Aussage A): `builds_on` ohne `new`** (Wunsch des Maintainers zu ca-tools #145, Zustimmung Justus 01.12.2026; gleiche Methode wie `jeserigk-ckrs-coset-2026-11`, kein Neuheitsanspruch). Der Satz zur hinreichenden Bedingung mit Link bleibt in `HOW.md`.
7. Nach der Meldung: Link, Datum und Commit in `STATUS.md`. Bis zum Prüfbericht des Ziels keine weiteren Meldungen zur selben Bauart. Fehler sofort selbst korrigieren.
8. Im Laufprotokoll zählt nur die Belegart. Wörter wie "heiß" oder "Near-Miss" sind kein Befund.

## 5. Verbindliches `HANDOVER`-Format

Der Schlussbericht eines Auftrags endet mit einem kompakten `HANDOVER`-Codeblock (Pflicht nur dort, nicht nach jeder Zwischenantwort) (**max. 30 Zeilen, keine Adjektive**), der neben `branch`, `commit`, `target`, `live_record`, den letzten `3` Einträgen aus `docs/RUN_LOG.md` und `gate_status` verbindlich folgende Pflichtfelder enthält:

- `files`: `<n neu> / <n geaendert, Pfade> / geschuetzte Pfade: leer?`
- `deviations`: was vom Auftrag abwich oder nicht gemacht wurde, inkl. Budget (Erstlauf / Repro / gesamt); `"keine"` nur, wenn wirklich keine.
- `unverified`: Aussagen, die auf Argument statt Rechnung beruhen (Beweisskizzen, Verallgemeinerungen über gerechnete Fälle hinaus), je mit Belegart.
- `repro`: exakter Befehl + SHA-256 für das Hauptergebnis.
- `decision_question`: je Option explizit Formel, Vorhersage, Tabellenwert.



## 6. Ansatzregister

- Vor jedem neuen Auftrag [`docs/ANSAETZE.md`](docs/ANSAETZE.md) lesen.
- Ein PR, der einen Ansatz beginnt, parkt oder beendet, ändert dessen Zeile in `docs/ANSAETZE.md` im selben PR.
- Ein PR, der eine neue Aussage einführt oder ihre Belegart ändert, ändert ihre Zeile in [`docs/THEOREMS.md`](docs/THEOREMS.md) im selben PR.
- Erledigte Zeilen wandern nach [`docs/history/ANSAETZE_erledigt.md`](docs/history/ANSAETZE_erledigt.md); im Register bleibt nur die ID in der Liste „Erledigt“.
