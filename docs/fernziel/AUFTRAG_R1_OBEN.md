# Auftrag R1-OBEN: Konstruktionen für `CA(N; 3, q+2, q)`, `q` ungerade (`docs/fernziel/AUFTRAG_R1_OBEN.md`)

- **Datum:** 04.12.2026. Auftraggeber: Claude (Opus, Orchestrator). Entwickler: **ChatGPT**. Abnahme: Claude.
- **Tafelzeile:** R1 „Obergrenze“ ([`FERNZIEL.md`](FERNZIEL.md) §2).
- **Vorher lesen:** Tafel R1 (alle Zeilen); [`R3_OBEN.md`](R3_OBEN.md) O4 (Rang-Konstruktion); [`R1_GEGENLESE_K_CLAUDE.md`](R1_GEGENLESE_K_CLAUDE.md) §2 (fraktionaler Zeuge); [`R1_C_STREUUNG.md`](R1_C_STREUUNG.md) §3 (Struktur der Tabellen-Arrays); [`R1_D_Q5_EXAKT.md`](R1_D_Q5_EXAKT.md) §0.
- **Status:** Auftrag. §2 ist Vorüberlegung von Claude (D) und gehört zur Prüfaufgabe.

## 1. Lage

`Δ = CAN(3, q+2, q) − q³`, `q` ungerade (für gerade `q` gibt es ein OA über Hyperovale). Unten (B): `Δ ≥ (c − o(1)) q^{7/5}`; die benutzte Relaxation lässt `Δ ≈ 4q^{3/2}` zu. Oben: Tabelle `Δ ≈ 5q²` bis `7q²` (`q = 7, 9, 13, 23, 25`), für Quadrate `Δ ≤ q^{5/2} − q^{3/2}` (LIN-2D). Der starre Grenzfall (ganzer Paarüberschuss auf einer Permutation) ist für `q = 3, 5` unmöglich.

**Frage:** Gibt es für unendlich viele ungerade `q` Konstruktionen mit `Δ = o(q²)`, im besten Fall `O(q^{3/2})`? Teilziel: eine allgemeine Familie mit `Δ ≤ c q²` und kleinerem `c` als die Tabelle.

## 2. Vorüberlegung (Claude, D)

1. **Direkte Übertragung der Rang-Konstruktion scheitert wohl.** Mit Symbolen als Punkten von `PG(1, s)`, `q = s + 1`, und der Regel „die `k` Bildvektoren spannen `F_s^m` nicht auf“ entsteht für jedes `m` ein Covering Array der Stärke `m − 1` (Fixieren von `t` Stellen, dann trifft jede Hyperebene des Quotienten jede Gerade). Die Dichte ist aber etwa `s^{m−1−k}/(s−1)`, also `N ≈ c·q^k s^{−k}·s^{m−1}`; bei `k = q + 2` ist `(q/s)^k ≈ e`, also `N ≈ e·q³`. Der Verlust sitzt im Faktor `(1 + 1/s)^k`. Bitte prüfen; falls richtig, ist das die zu umgehende Stelle.
2. **Hinweis aus dem fraktionalen Zeugen:** Der Überschuss sitzt dort auf Wörtern, in denen ein Symbol an `L ≈ c√q` Stellen wiederholt wird, und paarweise auf einer Permutation. Echte Tabellen-Arrays streuen dagegen 50–86 % außerhalb (R1-C). Ein Bau, der einen orthogonalen Kern (Reed–Solomon, `q + 1` Spalten, Kegelschnitt) mit wenigen strukturierten Zusatzzeilen für die neue Spalte kombiniert, ist der naheliegende Ort für `o(q²)`.

## 3. Stufen

| Stufe | Aufgabe | Ergebnisform |
|---|---|---|
| S0 | Stand oben: welche **allgemeinen** Familien gibt es (CKRS 2010, Bai 2026, Coset-Lift aus diesem Repo, LIN-2D), mit `Δ` als Funktion von `q`; Tabellenwerte `Δ/q²` für alle ungeraden `q ≤ 49` aus `ca_frame.csv`. §2.1 prüfen. | Tabelle, Lemma |
| S1 | Kern: Konstruktion für `t = 3`, `k = q + 2`, `q` ungerade, mit Beweis. Ansätze frei; Vorschläge: Reed–Solomon-Kern plus Zusatzspalte nach Lage zum Kegelschnitt (Sekante, Tangente, Passante; quadratischer Charakter), Korrekturzeilen nach dem Muster des fraktionalen Zeugen, Rang- oder Quotientenprinzip nur auf der Zusatzspalte. | Satz mit `Δ(q)` oder benanntes Hindernis |
| S2 | Ausrollen für `q = 7, 9, 11, 13` (und größer, wenn billig), Prüfung mit zwei Programmen, Vergleich mit `ca-tools`. | Zellen, SHA-256 |
| S3 | Falls `o(q²)` nicht erreicht: Was hindert strukturierte Bauten (z. B. Untergrenze in der Klasse „OA-Kern plus Zusatzzeilen“)? | Einschätzung oder Satz |

## 4. Kontrollen und Abbruch

- **Positivkontrolle:** Für `q = 3` muss jede Konstruktion `≥ 33` Zeilen haben (`CAN(3,5,3) = 33`), für `q = 5` `≥ 135` (bekannte Untergrenze), für gerade `q` darf sie das OA nicht unterbieten. Jede Zelle mit zwei unabhängigen Programmen auf alle Spaltentripel prüfen.
- **Keine Einreichung:** Zellen unter `ca-tools` nur melden (Zelle, `N`, Tabellenwert, Commit).
- **Abbruch, jeweils mit Bericht:** (i) Fehler in §2.1 zuerst melden. (ii) `o(q²)` erreicht: S3 entfällt. (iii) S1 ohne Ansatz nach einem Durchgang: Hindernis benennen, parken.
- **Budget:** S0–S1 ein Durchgang, S2–S3 ein Durchgang; Rechnungen je höchstens 30 min. Kein dritter Durchgang ohne Rückmeldung.

## 5. Lieferung

Eine Datei `docs/fernziel/R1_OBEN.md` (Status C): Aussagen nummeriert mit Belegart, Code, Rechenwerte, ausgerollte Zellen mit SHA-256, Prüfliste für Claude. Kein Neuheitsanspruch.
