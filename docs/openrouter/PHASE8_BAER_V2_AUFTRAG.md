# Auftrag: Prüfung des allgemeinen Korrektheitsarguments für Baer-v2 (Satz B2)

Du bekommst `docs/phase8/BAER_V2_BEWEIS_ALLGEMEIN.md` (verfasst von einem Sprachmodell, das das Argument selbst
aufgeschrieben hat) und als Grundlage `docs/phase8/BAER_V2_SPEZIFIKATION.md` §1–§2 (die Bauart) sowie
`docs/PHASE8_ARGUMENTE.md` (Modell `M(R)`: Punktabdeckung, Geradentreffer, Paarabdeckung). Du hast an nichts davon
mitgewirkt. Deine Aufgabe ist, Fehler zu finden. Ein Programm hat die Bauart für `n = 2, 3, 4, 5, 7, 8, 9, 11, 13`
bestätigt; das ersetzt keinen Beweis für alle `n` und darf dein Urteil nicht stützen.

1. **Vollständigkeit gegen `M(R)`.** Prüfe für jede der drei Bedingungen, ob sie für **alle** zulässigen
   `(n, F, r)` lückenlos aus der Spezifikation folgt. Gib je Schritt ein Urteil: korrekt / korrekt mit Lücke
   (welche) / falsch (wo, mit Gegenbeispiel wenn möglich). Achte besonders auf:
   - Lemma B, a-Seite und b-Seite: Stimmt die Umformung `(c - i*om)*w = gamma*w - alpha` auf der Geraden
     `c = beta - alpha/w`? Sind die Fälle `p2(gamma) = 0` bzw. `p2(beta) = i'` richtig behandelt, und liegt der
     Ausweichpunkt `(beta, 0)` wirklich auf der Geraden und im Träger?
   - die Fallunterscheidung in **(V, K)** und **(K, V)**: Sind die Fälle vollständig und disjunkt? Wird in jedem
     Fall die Regel der Spezifikation benutzt, die dort tatsächlich gilt (`w2 = 0` mit `iota1 < r` bzw. `>= r`)?
   - Ränder: `F = 0`, `F = n`, `r = 0`, `r = F` (also `s = 0`), `r = n - 1`, `n = 2`.
   - das Füllsymbol: Kann ein Füllvorkommen eine Bedingung verletzen oder eine Zählung verfälschen?
2. **Charakteristik 2 und nicht-prime `n` (`n = 4, 8, 9`).** Suche gezielt nach stillen Annahmen, die nur für
   ungerades oder primes `n` gelten: Division durch `2`, `om^2 in F_n`, Spur- oder Normargumente, eine bestimmte
   Wahl von `om`. Prüfe die Rechenregel (R2) (`om^2 = e0 + e1*om`, `e0 != 0`, `p1(z*om) = e0*p2(z)`) für
   beliebiges `om in F_q \ F_n`. Hängt irgendein Schritt von der Reihenfolge `Fn[0] < ... < Fn[n-1]` ab, außer
   `Fn[0] = 0`?
3. **Zählformel.** Leite `|R(n, F, r)|` selbst her und vergleiche mit §3. Zählt die Formel Vertreter (Listeneinträge)
   oder verschiedene Tupel? Können an einem Punkt zwei identische Tupel `(c, d, a, b)` entstehen, und wäre das für
   `M(R)` oder für die Zählung ein Problem? Rechne von Hand nach und sage, was du wirklich gerechnet hast:
   `v = q` für `n = 2, 3, 4` (laut Notiz `22, 111, 336`) und die Umformung
   `q^2 + 2qn - 2q - n*floor(n/2)*ceil(n/2) = q^2 + (7/4) q^(3/2) - 2q + ((n mod 2)/4) sqrt(q)`.
4. **Abgrenzung.** Bleibt die Notiz im Modell `M(R)`? Prüfe, ob irgendwo mehr behauptet wird, als das Argument
   trägt: eine Aussage über `CAN`, über Minimalität der Bauart, über Baer-v3 oder den `q = 16`-Hybrid, oder über
   `v < q` jenseits von `v = q - n + F`. Passt die Belegart im Kopf zu den Aussagen? Ist die Kombination mit
   Satz C.2 („sofern beide Argumente tragen“) korrekt formuliert?
5. Versuche ausdrücklich, ein Gegenbeispiel zu bauen: ein `(n, F, r)` und ein Symbolpaar oder eine Gerade, die nach
   der Spezifikation nicht gedeckt bzw. getroffen wird.
6. Kein Urteil über Neuheit oder Bedeutung. Du führst kein Programm aus; sage ausdrücklich, was du nicht prüfen
   konntest.

Antworte auf Deutsch, knapp, mit einer Tabelle der Urteile am Anfang und einem Gesamturteil für Satz B2:
„trägt“ / „trägt mit Lücke“ / „trägt nicht“.
