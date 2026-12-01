# Covering Arrays aus Nebenklassen von Reed-Solomon-Arrays (`covering-arrays-theory`)

Arbeitsrepo von Justus Jeserigk. Verbindliche Regeln: [`RULES.md`](RULES.md) (Verifikation, Branches, Meldung nach außen) und [`AGENTS.md`](AGENTS.md). Laufender Stand: [`STATUS.md`](STATUS.md), Laufprotokoll: [`docs/RUN_LOG.md`](docs/RUN_LOG.md), Satzregister: [`docs/THEOREMS.md`](docs/THEOREMS.md), Literaturregister: [`docs/LITERATURE.md`](docs/LITERATURE.md), Listenregister: [`data/INDEX.csv`](data/INDEX.csv).

| Mitwirkende | Rolle |
|---|---|
| Codex | Theorie zu `M_3`, Beweis und Gegenbeispiel für [SOL-3, Ansatz 2](docs/extern/M3_UNTERGRENZE_codex.md). |

## 1. Worum es geht

Ein Covering Array `CA(N; t, k, v)` ist eine `N × k`-Matrix über `{0, …, v-1}`, in der für jede Wahl von `t` Spalten jedes der `v^t` Tupel mindestens einmal vorkommt. `CAN(t, k, v)` ist das kleinste solche `N`.

Das Repo untersucht eine Bauart für `k = q + 2` und `k = q + 3` (`q` Primzahlpotenz, `v <= q`):

1. **Gerüst.** Das Reed-Solomon-Array (Bush 1952, `OA(q^t; t, q+1, q)` aus Polynomauswertung) wird in Nebenklassen des Kerncodes zerlegt; jede Nebenklasse erhält zwei (oder drei) Zusatzspalten. Das ist der Sache nach CKRS (2010), Lemma 3.3.
2. **Reduktion auf Stärke 2.** Eine Vertreterliste `R` von Tupeln `(c, d, a, b)` bestimmt ein Stärke-2-Modell `M(R)`. Ist `M(R)` ein `CA(m; 2, q+2, q)`, dann ist der Lift ein `CA(m · q^(t-2); t, q+2, q)` für `2 <= t <= q + 2` ([`docs/PHASE7_T2_REDUCTION.md`](docs/PHASE7_T2_REDUCTION.md), [`scripts/phase7_lift.py`](scripts/phase7_lift.py)). Für `k = q + 3` hebt das dreidimensionale Modell `M_3(R_3)` mit `m` Vertretern auf ein `CA(m · q^(t-3); t, q+3, q)` für `3 <= t <= q` ([`docs/phase9/M3_DETERMINISTIC_CONSTRUCTION_PROOF.md`](docs/phase9/M3_DETERMINISTIC_CONSTRUCTION_PROOF.md), [`scripts/phase9_m3_lift.py`](scripts/phase9_m3_lift.py)).
3. **Klassen in der Ebene.** Kleine Listen `R` entstehen aus Punktmengen von `AG(2, q)`, die alle nicht-waagerechten Geraden treffen: volle Geraden, Rédei-Klassen, Baer-Unterebenen, Spur-Mengen ([`docs/phase8/NOTIZ_1_KLASSEN_OHNE_GERADE.md`](docs/phase8/NOTIZ_1_KLASSEN_OHNE_GERADE.md), [`docs/phase8/NOTIZ_3_UNTERGRENZE_BAER.md`](docs/phase8/NOTIZ_3_UNTERGRENZE_BAER.md)).

Herkunft in der Reihenfolge der Literaturprüfung ([`docs/LITERATURE_CHECK_PHASE8.md`](docs/LITERATURE_CHECK_PHASE8.md) §4): Bush (1952); CKRS (2010), Lemma 3.3, als direkte Vorarbeit für das Gerüst; Bai (2026), Satz 5.1, Prop. 5.4, Kor. 5.3 und Satz 6.2 für Überdeckungen von `AG(2, q)` durch blockierende Mengen; Sitjar (2026), Lemma 1, soweit Löserlisten beteiligt sind; Bruen (1970) und Bruck (1960) für die Geometrie. Eigener Schritt: Klassen müssen nur die `q` nicht-waagerechten Richtungen blockieren, daher gelten projektive statt affine Mindestgrößen; dazu die Packung solcher Klassen in `M(R)`.

Das Repo macht **keine** Aussage über eine Asymptotik von `CAN(t, q+2, q)`. Für festes `t` folgt `CAN(t, q+2, q) <= (1 + o(1)) q^t` schon aus Bush über der nächsten Primzahlpotenz mit Symbolfusion. Aussagen betreffen nur konkrete Zellen („kleiner als die Tabelle am Commit X“) und Schranken im Modell `M(R)`.

## 2. Ergebnisse nach Belegart

Vergleichsmaßstab ist die Tabelle von [`chrispbsmolen/ca-tools`](https://github.com/chrispbsmolen/ca-tools) am jeweils genannten Commit. „Dual-verifiziert“ heißt: `verifiers/ca_verify` und `verifiers/verify_independent.py` je Exit `0`, Negativkontrolle Exit `1` ([`RULES.md`](RULES.md) §3).

| Paket | Zellen | Bauart | Belegart | Stand |
| --- | --- | --- | --- | --- |
| `ca-tools` PR [`#88`](https://github.com/chrispbsmolen/ca-tools/pull/88) | 13 Arrays `t = 3`, `v = 10, 12, 14, 20` (23 Zellen) | `PGL(2, q)` + binäre CCL-Startmatrizen, Rust-Löser [`solvers/pgl_ccl_search`](solvers/pgl_ccl_search) | dual-verifiziert, Bot `13/13 PASS`; Arrays in [`results/`](results/) | gemergt (`ca-tools @ 0b79e3f`, Tabelle `e673ab4`) |
| `ca-tools` PR [`#91`](https://github.com/chrispbsmolen/ca-tools/pull/91) | 37 Arrays `k = q + 2`, `t = 3..6` | Coset-Lift über `M(R)`, geschlossene Listen und CP-SAT-Listen (Phase 6A/7) | dual-verifiziert, Bot `37/37 PASS`; Paket in [`staging/jeserigk-ckrs-coset-2026-11/`](staging/jeserigk-ckrs-coset-2026-11/) | gemergt (`ca-tools @ fef4f72`, Tabelle `697325b`) |
| `ca-tools` PR [`#101`](https://github.com/chrispbsmolen/ca-tools/pull/101) | 3 Arrays `t = 4, 5` (Phase 8, Paket 1) | Spur-Gitter `q = 27`, Baer-Gitter v3 | dual-verifiziert, Drittprüfung `zaehler.c`, Bot `3/3 PASS` | offen |
| Phase 8, Pakete 2 und 3 | 27 weitere Zellen `k = q + 2`, `t = 3..6`, je `<= 50 MiB` | Klassen ohne volle Gerade, Rédei-Klassen, Baer-Gitter v3, Spur-Baer-Hybrid `q = 16` | dual-verifiziert (Lauf `46141533293` u. a.), Drittprüfung `30/30` über alle drei Pakete; Stammliste [`docs/phase8/pareto_le50MiB_b689967.csv`](docs/phase8/pareto_le50MiB_b689967.csv) | nicht eingereicht; Paketdateien in [`docs/phase8/submission_prep/`](docs/phase8/submission_prep/) |
| Phase 9, `M_3` | 13 Zellen `k = q + 3`, `q = 7..13`, `t = 4..6`, je `<= 50 MiB` | Biaffines 3D-Modell, `k`-Block-PLS + PAWS-Nachoptimierung | dual-verifiziert `13/13` (10 lokal, 3 im Workflow [`verify-phase9-m3`](.github/workflows/verify-phase9-m3.yml), Lauf `46191417356` grün); kleiner als die Tabelle am Commit `b689967`. Die Konstruktionsbeschreibung ist „Argument mit offenen Lemmata `P1`–`P11`“ | nicht eingereicht; [`docs/phase9/LITERATURE_CHECK_M3.md`](docs/phase9/LITERATURE_CHECK_M3.md) |

Die Arrays der Phasen 8 und 9 liegen nicht im Repo (Größe); sie entstehen aus den Listen in [`data/`](data/) mit dem dokumentierten Lift-Befehl und werden über SHA-256 abgeglichen.

### Untergrenzen im Modell (keine Schranken für `CAN`)

Satz U / Aussage U' ([`docs/phase8/NOTIZ_3_UNTERGRENZE_BAER.md`](docs/phase8/NOTIZ_3_UNTERGRENZE_BAER.md)) sowie **Satz C.1** (ungerade Primzahlen `p`, `v = p`, Führungsterm `91/68 · p^2`) und **Satz C.2** (Quadrate `q = n^2`, `v = q`, `q^2 + q^(3/2) - (9/8) q`) in [`docs/phase8/NOTIZ_4_UNTERGRENZEN_C1_C2.md`](docs/phase8/NOTIZ_4_UNTERGRENZEN_C1_C2.md) sind **Untergrenzen für die Länge `|R|` einer Vertreterliste im Modell `M(R)`**. Sie begrenzen nur, was diese Bauart erreichen kann, und sind **keine** Untergrenzen für `CAN(t, q+2, q)`. Belegart: informelles Argument, rechnerisch gegen alle Listen im Repo geprüft (`0` Verletzungen), von einem unbeteiligten Modell gelesen; kein formaler Beweis. Geltungsbereich und Belegart je Aussage: [`docs/THEOREMS.md`](docs/THEOREMS.md).

## 3. Wegweiser durch die Ordner

| Ordner | Inhalt | Regel |
| --- | --- | --- |
| [`verifiers/`](verifiers/) | `ca_verify.c` (aus `ca-tools`, MIT), `verify_independent.py` (unabhängig, nur Standardbibliothek), `test_verifiers.py`, `SHA256SUMS` | **nur lesen** |
| [`baselines/`](baselines/) | Referenz-Arrays für die Testsuite | — |
| [`data/`](data/) | Vertreterlisten `R` (Phasen 7–9) und binäre Startmatrizen, je Ordner mit `SHA256SUMS`; Übersicht in [`data/INDEX.csv`](data/INDEX.csv) | Listen nicht von Hand ändern |
| [`results/`](results/) | im Repo abgelegte, dual-verifizierte Arrays mit Logs (PR `#88`, Phase 6A/7, `t = 4` Near-Bush, Phase 8 `t = 3`) | nur anhängen |
| [`scripts/`](scripts/) | Lift, Listen-Erzeuger, Scans, Schranken; [`scripts/pruefer/`](scripts/pruefer/) Werkzeuge der Prüfchats (`zaehler.c`, `tabelle.py`, `nachbau.py`), [`scripts/phase8/`](scripts/phase8/) Hilfsskripte Phase 8 | — |
| [`solvers/`](solvers/) | Rust-Löser (`std`-only) | nur auf Feature-Branches |
| [`docs/`](docs/) | Notizen, Beweisdarstellungen, Literatur- und Drittprüfungen; [`docs/phase8/`](docs/phase8/), [`docs/phase9/`](docs/phase9/), Gutachten unbeteiligter Modelle in [`docs/openrouter/`](docs/openrouter/) | — |
| [`submission/`](submission/) | Paket und Prüfskripte von PR `#88` | eingereicht, unverändert |
| [`staging/`](staging/) | Paket von PR `#91` | eingereicht, unverändert |
| [`.github/workflows/`](.github/workflows/) | manuell gestartete Verifikations-Workflows (Phase 8 Baer, Phase 8 final, Drittprüfung, Phase 9 `M_3`) | — |

## 4. Reproduktion

```bash
# Verifier prüfen und bauen
sha256sum -c verifiers/SHA256SUMS
gcc -O3 -pthread -Wall -o verifiers/ca_verify verifiers/ca_verify.c
python3 verifiers/test_verifiers.py

# Prüfsummen der Listen (je Ordner)
for d in data/*/; do [ -f "$d/SHA256SUMS" ] && (cd "$d" && sha256sum -c --quiet SHA256SUMS); done

# Beispiel k = q + 2: Liste prüfen und auf t = 3 heben
python3 scripts/phase7_lift.py --q 11 --reps data/phase8/R_q11_m170.txt --check-m --t 3 --out /tmp/CA_1870_3_13_11.txt
./verifiers/ca_verify /tmp/CA_1870_3_13_11.txt 3 11
python3 verifiers/verify_independent.py /tmp/CA_1870_3_13_11.txt 3 11 -n 1870 -k 13

# Beispiel k = q + 3: Liste prüfen und auf t = 4 heben
python3 scripts/phase9_m3_lift.py --q 7 --reps data/phase9_m3/R3_q7_fullbg3_opt_paws_m607.txt --check-m3 --mode full-bg3 --t 4 --lift --out /tmp/CA_4249_4_10_7.txt

# Listenregister gegen data/INDEX.csv prüfen (Exit 1 bei Abweichung)
python3 scripts/make_list_index.py --check

# Schranken C.1 / C.2 auswerten und gegen alle v = q Listen prüfen
python3 scripts/phase8_bounds_c1_c2.py
```

Für `v < q` nimmt `phase7_lift.py` zusätzlich `--v V`. Die genauen Befehle je eingereichtem Array stehen in den `HOW.md` der Pakete.

## 5. Wortwahl und Außenwirkung

Ergebnisse heißen „kleiner als die Tabelle am Commit X“. Das Repo behauptet nicht, dass Bauart oder Zellen in der Literatur fehlen; die Literaturprüfung ist nicht erschöpfend. Meldungen nach außen nur nach [`RULES.md`](RULES.md) „Meldung nach außen“ und mit ausdrücklicher Freigabe durch Justus. KI-Einsatz (Gemini, Antigravity, Claude, Gegenprüfung durch unbeteiligte Modelle) ist in den Paketen offengelegt.

Lizenz: [`LICENSE`](LICENSE).
