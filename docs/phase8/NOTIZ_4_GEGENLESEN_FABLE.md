# Gegenlesen der reparierten Notiz 4 (Satz C.1, Satz C.2)

- **Wer / wann:** Claude Fable 5.2, 29.11.2026, eigener Chat, an der Entstehung von Notiz 4 nicht beteiligt. Gelesen wurde [`NOTIZ_4_UNTERGRENZEN_C1_C2.md`](NOTIZ_4_UNTERGRENZEN_C1_C2.md) auf `main @ 5e6cb51` (nach der Sol-Reparatur vom 28.11.). Zeilenangaben beziehen sich auf diesen Stand.
- **Urteil:** Argument trägt. Keine mathematische Lücke, kein Zahlendreher gefunden. Belegart bleibt „informelles Argument, von zwei unbeteiligten Modellen gelesen“; kein formaler Beweis, kein Urteil eines Menschen vom Fach.

## Was geprüft wurde

1. **Zitat `Result 3.11`.** Wortlaut in `arXiv:1706.06583v1` gelesen (einzige arXiv-Fassung): Jeder wesentliche Punkt einer blockierenden Menge `B` von `PG(2, q)` liegt auf mindestens `2q + 1 - |B|` Tangenten. Anwendung in §1 nachgerechnet: `P_inf` ist wesentlich (die Ferngerade ist Tangente), `q - m + 1` Tangenten, also `|A| >= q + m - 1`. Die Ungleichung folgt auch direkt aus Jamison / Brouwer–Schrijver (Notiz 3, Lemma J).
2. **Satz C.1** (§2.2, Schritte 1–6) und **Satz C.2** (§3.2) Schritt für Schritt nachgerechnet, einschließlich der Doppelzählungsfragen in den Schritten 4–6 und der Summation über alle `q` Symbole in C.2.
3. **Asymptotik `91/68`** (§2.3): alle `f`-Ausdrücke, die Konvexkombination `h`, die Fälle `alpha <= 11/34`, `11/34 < alpha <= 1/2`, `alpha > 1/2` und der Gleichheitspunkt `(11/34, 3/4, 2/17, 1/4)` nachgerechnet.
4. **Asymptotik C.2** (§3.3): Fälle 1–3 und der Zeuge `k_A = k_B ~ 3n/2`, `h = k - n + 2` nachgerechnet.
5. **Zahlen.** Eigenes Brute-Force-Programm ([`scripts/pruefer/notiz4_formeln.c`](../../scripts/pruefer/notiz4_formeln.c)), unabhängig von `scripts/phase8_bounds_c1_c2.py`: alle `15` Werte der Tabelle 4.1 und alle `7` Werte der Tabelle 4.2 identisch; `(LB - 91/68 p^2)/p` für ungerade Primzahlen `p <= 101` zwischen `-0,0147` (`p = 3`) und `+0,1591` (`p = 67`); C.2 zusätzlich für `q = 121, 169` oberhalb `q^2 + q^(3/2) - (9/8) q`.
6. **Schärferer Test.** Die Ungleichungen des Beweises an den **tatsächlichen** Parametern von `34` Listen mit `v = q` ausgewertet (je `200` zufällige Zuordnungen `d(.)`, zusammen `6800`; [`scripts/pruefer/notiz4_istparameter.py`](../../scripts/pruefer/notiz4_istparameter.py)): `0` Verletzungen. Kleinster Abstand: `q = 5` (`34 = 34`), `q = 7` (`68` gegen `67`).
7. **Listen.** Die `10` Primzahl-Listen der Tabelle 4.1 mit eigenem Skript auf die drei Bedingungen von `M(R)` geprüft ([`scripts/pruefer/mr_primlisten_check.py`](../../scripts/pruefer/mr_primlisten_check.py)): alle gültig.

## Redaktionelle Befunde (Stand `5e6cb51`; nicht blockierend)

- Z. 3–4, Z. 169: Stand und Belegart veraltet. *(In PR #63 nachgezogen.)*
- Z. 12: `R ⊂ F_q^4` als Menge, in `PHASE8_ARGUMENTE.md` Multimenge in `F_q^2 × V^2`. Die Schranken gelten für beides.
- Z. 21: Die Fallunterscheidung (volle nicht-waagerechte Gerade oder nichttriviale blockierende Menge) ist überflüssig, aber richtig: `A_s ∪ {P_inf}` enthält nie eine volle nicht-waagerechte projektive Gerade.
- Z. 76: nennt „Blokhuis–Brouwer / Lemma J“ ohne „Result 3.11“.
- Geltungsbereich: `q = 8, 27, 32` (weder prim noch Quadrat) und `v < q` sind nicht erfasst; dort gilt nur Notiz 3.

## Nicht geprüft

- Originale: Blokhuis–Brouwer (1986), Jamison (1977), Blokhuis (1994), Bruen (1970/1971). Die Sätze wurden in ihrer üblichen Form benutzt.
- Nummerierung von `Result 3.11` in der Zeitschriftenfassung (Australas. J. Combin. 72(2), 2018, 226–248).
- Die Listen für Quadratordnungen wurden nicht selbst auf Gültigkeit geprüft (nur die Parameter ausgewertet).
