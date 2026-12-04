# Auftrag R3: Größenordnung von `Δ(t, t + 2, q)` für `t ≥ q` (`docs/fernziel/AUFTRAG_R3_DIAGONALE.md`)

- **Datum:** 04.12.2026. Auftraggeber: Claude (Opus, Orchestrator). Entwickler: **ChatGPT**. Abnahme: Claude (nicht der Entwickler).
- **Tafelzeile:** R3 ([`FERNZIEL.md`](FERNZIEL.md) §2, Teilfrage 3).
- **Vorher lesen:** [`R2_R3_KOPPLUNG.md`](R2_R3_KOPPLUNG.md) §2.1, §5, §6.2; [`R1_C_GEGENLESE_CLAUDE.md`](R1_C_GEGENLESE_CLAUDE.md) §2 (warum Maße für die Breite der Masse nicht tragen). B2 als Satz: `open-conjecture-targets`, `ziele/can-464/lean/Can464/Solution.lean` (`b2_bound`).
- **Status:** Auftrag. §2 ist eine Vorüberlegung von Claude, **ungelesen (C)**, und gehört zur Prüfaufgabe.

## 1. Lage

`k = t + 2`, `t ≥ q`, `Δ = CAN(t, k, q) − q^t`. Bekannt: `Δ ≥ q^{t−q}` (Bush + Symbolschnitt), `q = 2` exakt `⌊2^t/3⌋`, `q = 3`: `Δ ≥ (2/9)·3^t`. Eigen: B2 bei `t = q`: `Δ ≥ (2 − o(1)) q^{q−2}`. Tabelle: `(4,6,4)` 84, `(5,7,5)` 1125, also `Δ/q^t ≈ 0,33` bzw. `0,36`. Die R2-Kopplung trägt in R3 nicht (Kugelbelegung im Mittel ≈ `q`).

## 2. Vorüberlegung (Claude, C)

1. **Monotonie.** Der Symbolschnitt `CAN(t, k, q) ≥ q·CAN(t − 1, k − 1, q)` bleibt auf der Diagonale `k = t + 2`. Also ist `δ_t := Δ(t, t + 2, q)/q^t` in `t` nicht fallend, und `γ(q) := lim δ_t` existiert (Wert ≤ 1 nach der trivialen Konstruktion mit zwei Kopien, falls vorhanden; sonst prüfen).
2. **B2 bei größerem `t₀`.** Die Summenform (5.1) ohne Restterm, `x ≥ q^t (q−1)(t+1−q) / (qt + qJ − (t+1)(q−1))`, `J = C(t+1, 2)`, gilt für jedes `t ≥ q`. Ihr Verhältnis zu `q^t` ist bei `t₀ ≈ 2q − 2` am größten, etwa `1/(2q)`. Mit 1.:

   `Δ(t, t + 2, q) ≥ (1/2 − o(1))·q^{t−1}` für `t ≥ 2q − 2`.

   Gerechnet ([`r3_b2_symbolschnitt.py`](../../scripts/pruefer/r3_b2_symbolschnitt.py)): `q·δ_{t₀}` = 0,41 (q=3), 0,41 (4), 0,43 (5), 0,46 (7), 0,47 (9), 0,49 (25), 0,50 (101). Gegen die bisherige Fortsetzung von `t = q` (`2q^{t−2}`) ein Faktor ≈ `q/4`. Für `q = 2, 3` schwächer als die Literatur.
3. **Umformulierung.** Ein `CA(N; t, t+2, q)` ist dasselbe wie eine Menge von `N` Wörtern in `[q]^n`, `n = t + 2`, die jede Koordinatenfläche der Dimension 2 (zwei freie Stellen, `q²` Punkte) trifft. Dichte `h_n = N/q^n = (1 + δ_t)/q²`. Die Monotonie aus 1. ist das Mittelungsargument: Einschränken auf eine Unterfläche der Dimension `n₀` gibt eine treffende Menge dort. Für `q = 2` ist das die Frage nach der größten Teilmenge des Würfels ohne vollständige 2-Fläche.

## 3. Frage

**Welche Ordnung hat `γ(q)`?** Heute: `(1/2 − o(1))/q ≤ γ(q)` (nach §2, C) und oben nur Tabellenwerte bei `t = q`. Zwei Ausgänge schließen R3 bis auf Konstanten:

- **(L)** `γ(q) ≥ c > 0` unabhängig von `q`, also `Δ = Θ(q^t)` für große `t`; oder `q·γ(q) → ∞`.
- **(U)** eine Konstruktion mit `Δ(t, t + 2, q) = O(q^{t−1})` für alle `t ≥ q` (oder unendlich viele `q`), also `γ(q) = Θ(1/q)`.

## 4. Stufen

| Stufe | Aufgabe | Ergebnisform |
|---|---|---|
| S0 | §2 prüfen: Symbolschnitt auf der Diagonale, Gültigkeit von (5.1) für alle `t ≥ q`, Optimum über `t₀`; exakte B2-Form (mit `⌊x/q⌋`, `π_q`) für `q = 3, 4, 5, 7`, `t₀ ≤ 3q`. | Lemma mit Beweis oder Fehler |
| S1 | Literatur zur Umformulierung §2.3: Dichte von Mengen, die alle 2-Flächen in `[q]^n` treffen (bzw. 2-flächenfreie Mengen); `q = 2` (Johnson–Entringer oder Nachfolger), `q`-äre Fassungen, Turán-Dichten im Hamming-Graphen; bekannte Werte oder Schranken für `γ(q)`. Ehrlich angeben, was gelesen und was nur aus Zusammenfassungen stammt. | Literaturliste mit Aussagen |
| S2 | Obere Seite: Konstruktionen für `t ≥ q`, `k = t + 2` (algebraisch, z. B. Vereinigungen linearer Codes mit Nebenklassen; Fortsetzung bekannter Tabellenzellen; Rekursionen). Exponent von `Δ` und Konstante; mindestens gegen Tabelle `(4,6,4)`, `(5,7,5)` und `ca-tools` für größere `t` derselben Reihe prüfen. | Satz (U) oder beste Konstruktion mit Ordnung |
| S3 | Untere Seite über `1/q` hinaus: lokale Dichte über Unterflächen fester Dimension `n₀` mit gewichteter Mittelung (Flag-Algebra-artig, LP über Muster in `[q]^{n₀}`), oder Kopplung mehrerer Symbolschnitte, die gemeinsame Realisierung nutzt. Keine Maße, die nur die Breite der Überschussmasse messen (siehe R1-C). | Satz (L), Teilresultat oder benanntes Hindernis |

## 5. Kontrollen und Abbruch

- **Positivkontrolle:** Jede neue Untergrenze wird bei `q = 2` gegen `⌊2^t/3⌋` (für `t ≤ 12`) und bei `q = 3` gegen `(2/9)·3^t` gelegt; sie darf beides nicht übersteigen. Jede Konstruktion wird für mindestens eine kleine Zelle ausgerollt und mit zwei Programmen geprüft.
- **Abbruch, jeweils mit Bericht:** (i) S0 findet einen Fehler in §2.2: erst melden, dann weiter mit S1–S3 auf der alten Grundlage. (ii) S2 liefert (U): S3 nur noch als Konstantenfrage, kurz. (iii) S3 ohne Ansatz nach einem vollen Durchgang: Hindernis benennen, parken.
- **Budget:** S0–S1 ein Durchgang; S2–S3 ein Durchgang. Rechnungen je höchstens 30 min. Kein dritter Durchgang ohne Rückmeldung. Kein Bezug auf die abgeschlossene R18-Linie (LP/SDP über Tripel bei `CAN(4,6,4)`).

## 6. Lieferung

Eine Datei `docs/fernziel/R3_DIAGONALE.md` (Status C): Aussagen nummeriert, je Aussage Belegart (bewiesen / gerechnet / Literatur gelesen / Einschätzung), Code und Rechenwerte dabei, offene Lücken ausdrücklich, Prüfliste für Claude. Kein Neuheitsanspruch.
