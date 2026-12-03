# Lesevermerk zu Astras Antwort „Satz C.2 streng, Gleichheit für s >= 32“ (`docs/extern/ASTRA_C2_LESEVERMERK.md`)

Antwort: [`openrouter/ASTRA_C2_2026-12-02.md`](openrouter/ASTRA_C2_2026-12-02.md) (GPT 6.2 Astra, Batch über die Bridge, Denkstufe xhigh, 02.12.2026, 0,68 US-$). Auftrag: C.2 streng machen, Term in `q` schärfen.

**Behauptungen:** (1) Satz C.2 streng, ganzzahlige Form und `N(q) >= q^2 + qs - (9/8) q`. (2) Für `s >= 32` (`q >= 1024`) gilt `N(q) = q^2 + qs - s`, also LIN-2D optimal; neuer Baustein: `1 mod p`-Satz für kleine minimale Blocking Sets (Szőnyi). (3) `103 <= N(9) <= 105` per endlicher Parameterrechnung ohne Solver-Status.

**Gelesen (Claude Opus, 02.12.2026), Stand: teilweise.**
- §1 trägt: Bruen-Folgerung (1); Höhenzahl `m <= u + 1` (Ergänzung zu affinem Blocking Set, Jamison); Last einer nicht vollen Höhe `<= u` (die `q` Geraden durch den fehlenden Punkt brauchen `q` Trägerpunkte außerhalb).
- §3 Kernlemma trägt: `|C ∪ {P_∞}| = q + s + 2 < 3(q+1)/2` für `s >= 3`; bei Minimalität `|C| ≡ 0 mod p` aus einer nichtwaagerechten Parallelklasse, Widerspruch zu `|C| ≡ 1`; `P_∞` nicht entfernbar (Ferngerade). Voraussetzung des Satzes (Szőnyi 1997, `q = p^e`, minimal, `|B| < 3(q+1)/2`) passt.
- §2 (C.2) und §4 (Gleichheit, Ungleichungen (2)–(10), Iteration (9)) **nicht vollständig nachgeprüft**; Gegenlesen durch Fable am Sonntag.
- §5 gerechnet: [`scripts/p8lin/astra_q9_parameter.py`](../../scripts/p8lin/astra_q9_parameter.py) liefert bei `e <= 21` keine Parameter (Annahme widerlegt), bei `e = 26` Parameter (Test nicht trivial leer). **Beobachtung:** auch bei `e = 22` leer, erst `e = 23` gibt 65 Tupel; trügen die drei Tests, folgte `N(9) >= 104`. Die Gültigkeit der Tests (v. a. 2 und 3) ist ungeprüft.

**Belegart bis zum Gegenlesen:** Argument (Astra), teilweise gelesen. Keine THEOREMS-Zeile vor Fables Durchsicht.

## Nachtrag 03.12.2026

ChatGPT Dots hat die beiden hier offenen Zählschritte für q = 9 begründet und die Schwelle auf s ≥ 16 gesenkt: [DOTS_LIN2D_GEGENLESE_2026-12-03](DOTS_LIN2D_GEGENLESE_2026-12-03.md). Behauptet: 104 ≤ N(9) ≤ 105 und Gleichheit für alle Primzahlpotenzen s ≥ 16, nur im Modell. Skript reproduziert; Herleitungen nicht gegengelesen.
