# SPALTENERWEITERUNG-VORVERSUCH: zwölfte Spalte auf das `q = 9`-Array (`docs/p8rest/SPALTENERWEITERUNG_VORVERSUCH.md`)

- **Datum/Phase:** 02.12.2026, 12:50–13:20 MEZ. Lauf-ID `EXT-Q9-T3`. Freigabe Justus (02.12., 12:45). Claude (Opus), Branch `claude/spaltenerweiterung`.
- **Frage:** Kostet eine zusätzliche Spalte auf `L_3(R_lin)` = `CA(945; 3, 11, 9)` weniger als der Spielraum zu `(3, 12, 9)` = `1185` (Tabelle), also `E <= 239` Zusatzzeilen? Vorbild: Spaltenerweiterung (`caex-tjaa2021`, ca-tools #148 Duvillard).
- **Verfahren:** [`scripts/p8ext/erweitern.py`](../../scripts/p8ext/erweitern.py): neue Spalte je Zeile per Simulated Annealing (fehlende Tupel mit der neuen Spalte minimieren), danach fehlende Tupel gierig zu Zusatzzeilen packen (Saat-Tupel, dann Spalte für Spalte nach Dichte). Strukturierte Variante [`strukturiert_t3.py`](../../scripts/p8ext/strukturiert_t3.py): neue Spalte `a0 + h(r)` je Vertreter (SA über 105 Werte `h`).
- **Hardware:** Intel Xeon 2,10 GHz, 1 Kern, Python 3. Seed 1. Rechenzeit gesamt < 10 min.
- **Abbruchkriterium (vorher genannt):** Positivkontrolle Bush `OA(729; 3, 10, 9)` → 11 Spalten muss in die Nähe bekannter Werte kommen; sonst taugt das Verfahren nicht.

| Lauf | Basis | fehlende Tupel nach SA | Zusatzzeilen | Ergebnis | Vergleich |
|---|---|---|---|---|---|
| Kontrolle, first fit | Bush `729 x 10` | 6237 | 805 | `CA(1534; 3, 11, 9)`, `ca_verify` OK | CKRS Lemma 3.3: 1368; Coset-Lift 945 |
| Kontrolle, Dichte | Bush `729 x 10` | 6237 | 1245 | `CA(1974; 3, 11, 9)`, OK | wie oben |
| LIN-2D, Dichte | `945 x 11` | 4062 | 812 | `CA(1757; 3, 12, 9)`, OK | Tabelle 1185 |
| LIN-2D, strukturiert `a0 + h(r)` | `945 x 11` | 2952 | (nicht gepackt) | — | Untergrenze `2952 / 55 = 54` Zeilen, Packdichte bisher 5–8 Tupel je Zeile |

## Ergebnis

**Erfolglos, Abbruch nach Kriterium.** Die Kontrolle verfehlt schon CKRS (1534 statt 1368). Die gierige Vervollständigung packt nur 5–8 der bis zu 55 Tupel je Zeile; die fehlenden Tupel sind zu unstrukturiert. Bei `q = 9`, `t = 3` liegt das Ergebnis 48 % über dem Tabellenwert; `t = 4` nicht gerechnet.

Was es bräuchte: gemeinsame Optimierung von neuer Spalte und Zusatzzeilen (Annealing über die Zusatzzeilen bei fester Zahl `E`, wie Duvillard), oder eine Spalte, deren Lücken in ganzen Nebenklassen liegen (strukturierte Variante: 27 % weniger Lücken, aber noch kein Packverfahren). Beides ist der „ernsthafte“ Aufwand (1–2 Tage). Schranke dafür: Satz C.1/Astra bindet nur Listen im Lift-Modell, nicht Erweiterungen mit freien Zusatzzeilen.

## Belegart

Heuristische Suche erfolglos (Ursache: Vervollständigung zu schwach, Kontrolle verfehlt); alle erzeugten Arrays mit `ca_verify` gültig.
