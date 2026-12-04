# Gegenlese R2-K und Sofortfolgerung S0 (`docs/fernziel/R2_GEGENLESE_CLAUDE.md`)

- **Datum:** 04.12.2026, Claude (Opus). Gegenstand: [`R2_R3_KOPPLUNG.md`](R2_R3_KOPPLUNG.md) (ChatGPT, 04.12.). Entwickler ≠ Prüfer.
- **Ergebnis:** Kein Fehler gefunden. (R2-K), (3.8) und `Δ(q−1, q+2, q) ≥ (1 − o(1)) q^{q−3}` tragen: **Belegart B**. S0 mit K3: B (Standardreduktion). R3-Negativbefund (§5): plausibel, als Einschätzung übernommen. Kein Neuheitsurteil.

## Geprüfte Schritte

| § | Schritt | Urteil |
|---|---|---|
| 1 | S0: `q^{t−3}` Schnitte partitionieren die Zeilen, jeder ist CA der Stärke 3 auf `k − t + 3` Spalten; Diagonale `k = q + t − 1`, nicht R4 bei `k = q + 2` | trägt |
| 3.1 | Punktierung (keine Symbolfixierung) behält alle `N` Zeilen und hat Stärke `n − 2` auf `n = q + 1` Spalten, Überschuss `x` | trägt |
| 7 | Lochschranke B2-H im Spezialfall `n = q + 1`: Doppelzählung besetzter Geraden, `1_{a>0} ≥ a − C(a,2)`, Kreuzungen je Fläche `a_F b_F − m_F`, `Σ_F(2m_F − a_F − b_F) = (n−1)L`, `(a−1)(b−1) ≤ min(z,s)²`, Teilungsargument `≤ se − π(e)`; Entdoppeln über die Monotonie (Zuwachs `2J − q² = q > 0`) | trägt, Schritt für Schritt nachgerechnet |
| 3.2 | Kugel vom Radius 1 hat `q²` Wörter; `Σ_v f_c(v) = q²N`; `D_c = q²x + 2H_c`; `D_c ≤ q³x − q(q+1)π(x)` | trägt |
| 3.3 | Zeile im Abstand 2 zählt in genau den zwei Punktierungen ihrer Abweichstellen; `Σ_c f_c(p_c(w)) = k(a₀ + a₁) + 2a₂`; für Radius-1-Löcher ist `Σ_c (f_c − 1) = 2a₂ − k` ungerade, also `Σ_c |f_c − 1| ≥ 1` | trägt |
| 3.4 | `|W₀| ≥ q^k − VN`; jedes punktierte Wort hat `q` Urbilder, also `Σ_w Σ_c |…| = q Σ_c D_c`; Umstellen mit `k = t + 3` | trägt |
| 3.5 | `π(x+1) − π(x) = s − 1 − 2r ≤ q − 2`; Monotonie `V + k²q² > 0`; (3.8) gilt für jedes zulässige `N`, ohne Grenzwertargument | trägt |
| 6 | Kontrollcode ausgeführt: q = 5 → 640, q = 7 → 119214, q = 9 → 43427984; Zählidentitäten an erzeugten CAs mit Wiederholungen (q = 3, 5) bestanden | gleich |

Probe: q = 3 liefert `CAN(2, 5, 3) ≥ 10`, verträglich mit dem bekannten Wert 11.

## Einordnung

Die Kopplung ist hier einfacher als in R1 und ohne Grenzwertargument: Ein voller Lochpunkt sieht in den `k` Punktierungen eine gerade Gesamtbelegung bei ungerader Spaltenzahl. Das ist die Paritätsidee der Nichtexistenz erweiterter 1-perfekter Codes (Bespalov u. a.), hier erstmals mit Mengenbilanz. Die B2-Lochschranke bezahlt die Abweichungen. Der Exponent der Untergrenze steigt von `t/2` (B3) auf `t − 2`; relativ `Δ/q^t ≥ (1 − o(1))/q²`, wie B2 in R3.

Neuheit vor Veröffentlichung im Original prüfen, besonders gegen Bespalov 2022 (JCTA) und Bespalov–Krotov.
