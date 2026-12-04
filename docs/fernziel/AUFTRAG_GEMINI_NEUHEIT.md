# Auftrag an Gemini (Deep Research): Neuheitsabgleich der Untergrenzen (`docs/fernziel/AUFTRAG_GEMINI_NEUHEIT.md`)

- **Datum:** 04.12.2026. Auftraggeber: Claude. Ausführung: Gemini Deep Research (App). Abnahme: Claude. Ergebnis legt Justus als PDF oder Text unter `docs/fernziel/` ab.
- **Tafel:** [`FERNZIEL.md`](FERNZIEL.md) §6. Der Text unten ist in sich vollständig; die App braucht keine Repo-Links. In zwei Teilen mit OK dazwischen.

---

**Teil 1 (Deep Research)**

Ich prüfe, ob die folgenden mathematischen Aussagen über Covering Arrays bereits in der Literatur stehen. Notation: `CAN(t, k, v)` ist die kleinste Zeilenzahl eines Covering Arrays der Stärke `t` mit `k` Spalten über `v` Symbolen; `Δ = CAN(t, k, q) − q^t` ist der Überschuss über die Größe eines orthogonalen Arrays mit Index 1. Untersucht wird `k` knapp jenseits der Länge, bei der ein solches OA (gleichwertig ein MDS-Code, auch nichtlinear) existieren kann.

Aussagen:

- **A1** (`t = 3`, `k = q + 2`, `q` ungerade): `Δ ≥ min{2q, ⌈q²(q−1)L / (C(q+1, 3) − L)⌉}` mit `L = ⌈q/4⌉`, insbesondere `Δ ≥ (3q − 1)/2`. Beweis über Paritätszählung in Symbolschnitten und einen Satz von Füredi (1989) über Überdeckungen von Paaren. Zusatz: Gibt es keine projektive Ebene der Ordnung `q`, dann `Δ ≥ 2q`.
- **A2** (wie A1): `Δ ≥ ((9/4)^{1/5} − o(1))·q^{7/5}`, ohne Annahme über projektive Ebenen. Dazu eine Grenze der Methode: Die benutzte Relaxation lässt `Δ ≈ 4q^{3/2}` zu.
- **A3** (`t = q − 1`, `k = q + 2`, `q` ungerade; Bezug zu erweiterten 1-perfekten Codes und der Parität ihrer Länge, Bespalov): `Δ ≥ (1 − o(1))·q^{t−2}`; zum Beispiel `CAN(6, 9, 7) ≥ 117649 + 1565`.
- **A4** (`t ≥ q`, `k = t + 2`): bei `t = q` gilt `Δ ≥ (2 − o(1))·q^{q−2}`, zum Beispiel `CAN(5, 7, 5) ≥ 3295`.
- **A5** (`k = t + 2`, `t → ∞`, `q` fest): `γ(q) = lim (CAN(t, t+2, q)/q^t − 1)` existiert, `(121/120 − o(1))/q ≤ γ(q) < 3`, und `CAN(t, t+2, q) ≤ ⌊q^{t+2}/⌊(q+1)²/4⌋⌋` für alle `t` und alle `q`. Gleichwertig: Mengen in `[q]^n`, die jeden 2-dimensionalen Koordinaten-Unterwürfel treffen.

- **A6** (`k = t + 2`, `q = s + 1`, `s` Primzahlpotenz): Ordnet man die `q` Symbole den Punkten der projektiven Geraden `PG(1, s)` zu, wählt lineare Abbildungen `T_i: F_s² → F_s^{t+3}` und nimmt ein Wort auf, wenn die `t + 2` Bildvektoren linear abhängig sind, so trifft die Menge jede 2-dim. Koordinatenfläche. Mit zufälligen `T_i` folgt `CAN(t, t+2, q) ≤ q^{t+2}(1 − ∏_{h=2}^{t+3}(1 − s^{−h}))`, also `Δ ≤ (3 + o(1))·q^{t−1}` für alle `t`. Angeregt von Ellis–Ivan–Leader, *Turán densities for daisies and hypercubes*, BLMS 2024 (binärer Fall, Unterwürfel).

Bekannte Bezüge, die ich schon habe (bitte prüfen, nicht nur wiederholen): Bush 1952; Colbourn–Kéri–Rivas Soriano–Schlage-Puchta 2010 (Thm. 8.1, `Δ ≥ 12` bei `t = 3`); Füredi 1989; Ball 2012; Ball–Csajbók 2019/20; Kounias–Petros 1975; Kokkala–Krotov–Östergård 2015; Bespalov 2020/2022; Johnson–Entringer 1989 (`q = 2`); Graham–Harary–Livingston–Stout 1993; Wang–Zhang–Feng 2012 (k-ary n-cubes, nur triviale Untergrenze); Chateauneuf–Colbourn–Kreher 1999.

Gesucht, je Aussage: (1) Steht sie oder eine stärkere oder gleichwertige Aussage schon irgendwo? (2) Welche Arbeiten kommen ihr am nächsten (genaue Fundstelle, Satznummer)? (3) Gibt es neuere Arbeiten (2015–2026) zu Untergrenzen für Covering Arrays jenseits der OA-Grenze, zu nichtlinearen MDS-Codes der Länge `q + 2`, zu Treffermengen für Unterwürfel in `q`-ären Hamming-Räumen (auch als Turán-Problem für Knoten), oder zu `CAN(t, t+2, v)` für `v ≥ 3`? Suche auch in Codierungstheorie, endlicher Geometrie und Netzwerk-Fehlertoleranz (k-ary n-cubes, „subcube fault tolerance“).

**Teil 1 nur recherchieren und berichten. Für jede Quelle angeben, ob du den Volltext, nur das Abstract oder nur eine Zusammenfassung Dritter gelesen hast.** Danach warten.

---

**Teil 2 (nach meinem OK)**

Erstelle eine Tabelle mit den Spalten: Aussage (A1–A6) | Urteil (bekannt / teilweise bekannt / nicht gefunden) | nächste Quelle mit Fundstelle | was genau dort steht | Lesestand | Sicherheit (hoch/mittel/niedrig). Danach höchstens fünf Sätze: welche Aussagen am ehesten neu sind und welche Quellen ich unbedingt selbst im Original lesen sollte. Keine Aussage als neu bezeichnen, die du nicht gegen Volltexte geprüft hast.
