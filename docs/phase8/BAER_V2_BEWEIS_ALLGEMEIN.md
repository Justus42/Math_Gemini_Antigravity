# Baer-v2: Korrektheit und Zählformel für alle `q = n^2`

- **Status / Belegart:** Argument (Claude Fable, 29.11.2026, Erzeuger dieses Textes). Am 29.11.2026 von einem unbeteiligten Modell gelesen (Regel 2d, `openai/gpt-6.2-sol`): Gesamturteil **„trägt“**, mit zwei Formulierungsbefunden, die in dieser Fassung eingearbeitet sind (Lemma B: Trägerbeschreibung nur für Nichtfüllvorkommen; §7: kein Grenzwert behauptet). Gutachten: [`../openrouter/PHASE8_BAER_V2_REVIEW_gpt-6.2-sol.md`](../openrouter/PHASE8_BAER_V2_REVIEW_gpt-6.2-sol.md). Kein formaler Beweis, kein Urteil eines Menschen vom Fach. Das Argument benutzt nur die Spezifikation [`BAER_V2_SPEZIFIKATION.md`](BAER_V2_SPEZIFIKATION.md) §1–§2 und Körperarithmetik in `F_q`, keine Literatur.
- **Gezählt:** (a) Für alle `21` Listen in `data/phase8_baer_v2/` stimmt die Zählformel aus §3 (`21/21`), und jedes Baer-Symbol hat auf beiden Seiten genau `q + n` Trägerpunkte (§5). (b) Eigener Nachbau der Spezifikation mit eigener Körperarithmetik ([`scripts/pruefer/baer_v2_nachbau.py`](../../scripts/pruefer/baer_v2_nachbau.py), reine Standardbibliothek, ca. `1 min`): `F_n` für jede Primzahlpotenz `n`, darüber `F_q = F_n[om]` mit `om^2 = e0 + e1*om` (deckt Charakteristik 2 ab). Für `n = 2, 3, 4, 5, 7, 8, 9` sind **alle** `181` zulässigen `(F, r)` gültig (Punktabdeckung, Geradentreffer beider Seiten, Paarabdeckung) mit `|R|` gleich Formel; für `v = q` ergibt das `22, 111, 336, 795, 2905, 4864, 7677`. Zusätzlich `q = 121` (`|R| = 16731`) und `q = 169` (`|R| = 32071`) für `v = q`, `r = floor(n/2)`, beide gültig. Neu gegenüber den Repo-Listen sind `q = 64, 81, 121, 169`. Der Nachbau nummeriert die Körperelemente anders als `GeneralGF`; verglichen werden Gültigkeit und Größe, nicht Bytes.
- **Geltungsbereich:** Modell `M(R)` mit `k = q + 2`. Die Aussage ist eine **obere Schranke für `min |R|` im Modell**, keine Aussage über `CAN(t, q+2, v)`.
- **Kein Neuheitsanspruch.** Nicht erfasst: Baer-v3 und der `q = 16`-Hybrid.

## 1. Aussage

**Satz B2.** Sei `n >= 2` eine Primzahlpotenz, `q = n^2`, `F in {0, ..., n}`, `r in {0, ..., min(F, n - 1)}` und `v = q - n + F`. Dann erfüllt die Liste `R(n, F, r)` aus der Spezifikation §2 die drei Bedingungen von `M(R)` (Punktabdeckung, Geradentreffer, Paarabdeckung aller `v^2` Symbolpaare), und es gilt

    |R(n, F, r)| = q*(q - 1) + (q - n)*(n + F) - n*r*(n - r) + max(n, F^2 + (n - F)*(F - r)).

**Folgerung (`v = q`).** Mit `F = n` und `r = floor(n/2)`:

    min |R| <= q^2 + 2*q*n - 2*q - n*floor(n/2)*ceil(n/2)
             = q^2 + (7/4)*q^(3/2) - 2*q + ((n mod 2)/4)*sqrt(q).

Zusammen mit Satz C.2 ([`NOTIZ_4_UNTERGRENZEN_C1_C2.md`](NOTIZ_4_UNTERGRENZEN_C1_C2.md) §3) ergibt das für jede Quadrat-Primzahlpotenz `q`, sofern beide Argumente tragen:

    q^2 + q^(3/2) - (9/8)*q  <=  min |R|  <=  q^2 + (7/4)*q^(3/2) - 2*q + ((n mod 2)/4)*sqrt(q).

## 2. Bezeichnungen und zwei Rechenregeln

`F_q = F_n + F_n*om` mit `om in F_q \ F_n`; `z = p1(z) + p2(z)*om`. Die nicht-waagerechten Geraden sind die Mengen `{(c, d) : c = beta - alpha*d}` mit `alpha, beta in F_q` (das Vorzeichen der Konvention ist unerheblich, weil `alpha` ganz `F_q` durchläuft). Auf `d != 0` setze `w = 1/d`; dann ist `c = beta - alpha/w`. Auf `d = 0` liegt genau der Punkt `(beta, 0)`.

- **(R1)** `p1` und `p2` sind `F_n`-linear: für `x in F_n` gilt `p1(x*z) = x*p1(z)`, `p2(x*z) = x*p2(z)`.
- **(R2)** Schreibe `om^2 = e0 + e1*om` mit `e0, e1 in F_n`. Dann ist `e0 != 0` (sonst `om*(om - e1) = 0`, also `om in F_n`). Folglich `p1(z*om) = e0*p2(z)` für alle `z`, und `p2(x*om) = x` für `x in F_n`.

## 3. Zählformel

- **Geraden `d != 0`:** je Punkt genau ein Vertreter, zusammen `q*(q - 1)`.
- **`d = 0`, `c2 != 0`:** Zu jedem `iota in {0, ..., n - 2}` gehören `n` Punkte mit je `n + s_loc` Vertretern, wobei `s_loc = F - 1` für `iota < r` und `s_loc = F - r` für `iota >= r`. Summe:

      n*[ r*(n + F - 1) + (n - 1 - r)*(n + F - r) ] = (q - n)*(n + F) - n*r*(n - r).

- **`d = 0`, `c2 = 0`** (`n` Punkte):
  - `F = 0`: je ein Vertreter, zusammen `n = max(n, 0)`.
  - `s = 0`, `F >= 1`: die `F^2` Paare werden verteilt, leere Punkte erhalten einen Füllvertreter; zusammen `max(n, F^2)`, und `(n - F)*(F - r) = 0`.
  - `s >= 1`: `F` Punkte mit je `F` Vertretern und `n - F` Punkte mit je `s = F - r`; zusammen `F^2 + (n - F)*(F - r) >= F + (n - F) = n`.

Addition ergibt die Formel in §1. Für `F = n` ist der letzte Term `q`, also `|R| = q^2 + 2*q*n - 2*q - n*r*(n - r)`; das Minimum über `r` **innerhalb dieser Familie** liegt bei `r = floor(n/2)`.

## 4. Wohldefiniertheit und Punktabdeckung

`s_loc <= n` gilt in beiden Fällen (`F - 1 <= n - 1`, `F - r <= n`), also sind die Positionen `l = 0, ..., n - 1` an jedem Punkt mit `c2 != 0` wohldefiniert. Jeder Punkt trägt mindestens einen Vertreter: auf `d != 0` genau einen, auf `d = 0` nach §3 mindestens einen.

## 5. Geradentreffer

**Lemma B (Baer-Symbole).** Für `i in Fn_nz` und `j in F_n` treffen der a-Träger und der b-Träger von `K(i, j)` jede nicht-waagerechte Gerade. Ohne Füllvorkommen haben beide Träger genau `q + n` Punkte.

*Füllvorkommen.* Nur bei `F = 0` ist `Fuell` ein Baer-Symbol, nämlich das Symbol `0 = K(Fn[1], Fn[0])`. Es steht dann zusätzlich auf den Geraden mit `w2 = 0` (a-Seite) bzw. `w1 = 0` (b-Seite) und an den Punkten mit `c2 = 0` auf `d = 0`. Diese Vorkommen vergrößern den Träger nur. Der folgende Beweis benutzt deshalb ausschließlich die Richtung „Bedingung erfüllt ⇒ Punkt liegt im Träger“; die Trägergröße `q + n` zählt die Nichtfüllvorkommen.

*a-Seite.* Auf `d != 0` trägt der Punkt `(c, d)` das a-Symbol `K(i, j)`, wenn `w2 = i` und `p2((c - i*om)*w) = j` (für Nichtfüllvorkommen gilt auch die Umkehrung). Sei `(alpha, beta)` eine Gerade und `gamma := beta - i*om`. Auf der Geraden ist `(c - i*om)*w = gamma*w - alpha`. Für `w = w1 + i*om` mit `w1 in F_n` liefert (R1):

    p2(gamma*w - alpha) = w1*p2(gamma) + p2(gamma*i*om) - p2(alpha).

Ist `p2(gamma) != 0`, gibt es genau ein `w1 in F_n` mit Wert `j`; das zugehörige `w` ist ungleich `0`, weil `i != 0`. Ist `p2(gamma) = 0`, so ist `p2(beta) = i`, und der Punkt `(beta, 0)` der Geraden liegt auf `d = 0` mit `c2 = i`. Dort erscheint jedes `K(i, j)` als a-Symbol (als Nichtfüllvorkommen genau einmal, an der Position `l` mit `(t + l) mod n = num(j)`).

*b-Seite.* Auf `d != 0` ist `b = K(i', j')`, wenn `w1 = i'` und `p1((c - i'*om)*w) = j'` (für Nichtfüllvorkommen gilt auch die Umkehrung). Mit `gamma' := beta - i'*om` und `w = i' + w2*om`, `w2 in F_n`:

    p1(gamma'*w - alpha) = i'*p1(gamma') + w2*p1(gamma'*om) - p1(alpha),

und nach (R2) ist `p1(gamma'*om) = e0*p2(gamma') = e0*(p2(beta) - i')`. Ist `p2(beta) != i'`, gibt es genau ein passendes `w2`. Ist `p2(beta) = i'`, liegt `(beta, 0)` auf `d = 0` mit `c2 = i'`, wo jedes `K(i', j')` als b-Symbol erscheint (als Nichtfüllvorkommen genau einmal).

*Trägergröße (Nichtfüllvorkommen).* a-Seite: `n` Geraden mit `w2 = i`, auf jeder `n` Punkte (die Abbildung `c -> p2((c - i*om)*w)` ist `F_n`-affin und surjektiv), dazu `n` Punkte auf `d = 0`; zusammen `q + n`. b-Seite analog.

**Vollgeraden-Symbole.**
- `V_m` mit `m < r`: a-Seite konstant `V_m` auf der Geraden `w = Fn_nz[m]` (`w2 = 0`, `iota1 = m < r`); b-Seite konstant `V_m` auf `w = Fn_nz[m]*om` (`w1 = 0`, `iota2 = m`). Eine volle Waagerechte trifft jede nicht-waagerechte Gerade.
- `V_m` mit `m >= r` (nur bei `s >= 1`): erscheint an **jedem** Punkt von `d = 0` auf beiden Seiten. Für `c2 != 0` liegt `V_m` in jedem `L(iota)` (bei `iota < r` ist `m >= r > iota`), und die beiden Vertreter `(c, 0, V_m, k_l)`, `(c, 0, k_l, V_m)` liefern beide Seiten. Für `c2 = 0`, `t < F` treten alle `(V_m', V_{(m' + t) mod F})` auf, also `V_m` als a-Symbol (`m' = m`) und als b-Symbol (`m' = m - t mod F`); für `t >= F` steht `(V_m, V_m)` da.
- `Fuell` ist für `F >= 1` das Symbol `V_0`, für `F = 0` das Baer-Symbol `0`; zusätzliche Vorkommen vergrößern einen Träger nur.

## 6. Paarabdeckung

**(K, K).** Für `(K(i, j), K(i', j'))` nimm die Gerade `w = i' + i*om` (beide Koordinaten ungleich `0`). Dort ist

    a = K(i, p2(c*w) - p2(i*om*w)),   b = K(i', p1(c*w) - p1(i'*om*w)).

Da `c -> c*w` bijektiv ist und `(p1, p2)` die Koordinaten sind, nimmt `(a, b)` jedes Paar `(K(i, j), K(i', j'))` genau einmal an.

**(V, K).** Sei `(V_m, K(i', j'))` gegeben, `iota' := nz_idx(i')`.
- *`m < r`, `iota' = m`:* Auf der Geraden `w = i'` (`w2 = 0`) ist `a = V_m` konstant und `b = K(i', p1((c - i'*om)*i')) = K(i', i'*p1(c))` nach (R1), weil `p1(i'^2*om) = 0`. Über `c` durchläuft `i'*p1(c)` ganz `F_n`.
- *`m < r`, `iota' >= r`:* Auf `w = i'` ist `a = V_{num(i'*p2(c))}`, falls dieser Index kleiner als `r` ist, und `b = K(i', i'*p1(c))`. Wähle `c` mit `i'*p2(c) = Fn[m]` und `i'*p1(c) = j'`.
- *alle übrigen Fälle* (entweder `m < r` und `iota' < r` mit `iota' != m`, oder `m >= r`): Dann liegt `V_m` in `L(iota')` an einer festen Position `l0`. An den `n` Punkten `c = c1 + i'*om` auf `d = 0` steht der Vertreter `(c, 0, V_m, K(i', Fn[(t + l0) mod n]))` mit `t = num(c1)`; über `t = 0, ..., n - 1` werden alle `j'` erreicht.

Die Fallunterscheidung ist vollständig: `m < r` mit `iota' = m`, `m < r` mit `iota' >= r`, `m < r` mit `iota' < r` und `iota' != m`, sowie `m >= r`.

**(K, V).** Symmetrisch für `(K(i, j), V_m)`, `iota := nz_idx(i)`:
- *`m < r`, `iota = m`:* Auf `w = i*om` (`w1 = 0`, `iota2 = m`) ist `b = V_m` konstant und `a = K(i, p2(c*i*om) - p2(i^2*om^2))`; `c -> p2(c*i*om)` ist `F_n`-linear und surjektiv.
- *`m < r`, `iota >= r`:* Auf `w = i*om` ist `b = V_{num(p1(c*w))}`, falls der Index kleiner als `r` ist, und `a = K(i, p2(c*w) - const)`. Da `c -> c*w` bijektiv ist, gibt es `c` mit `p1(c*w) = Fn[m]` und dem verlangten `p2`-Wert.
- *übrige Fälle:* über den Vertreter `(c, 0, k_l, L[l])` auf `d = 0`, wie oben.

**(V, V).** Alle `F^2` Paare stehen auf `d = 0`, `c2 = 0`: für `s = 0` ausdrücklich verteilt; für `s >= 1` liefert der Punkt `t` die Paare `(V_m, V_{(m + t) mod F})`, und `t` durchläuft `0, ..., F - 1` (möglich, weil `F <= n`).

Damit sind alle `(q - n + F)^2 = v^2` Paare gedeckt. ∎

## 7. Offen

1. Erledigt: Lesung durch ein unbeteiligtes Modell (Regel 2d, siehe Kopf). Weiter offen: Lesung durch einen Menschen vom Fach oder eine Formalisierung.
2. Für `v = q` liegt der normierte Überschuss `(min |R| - q^2) / q^(3/2)` damit, sofern Satz C.2 trägt, für jede Quadrat-Primzahlpotenz zwischen `1 - (9/8)/sqrt(q)` und `7/4 - 2/sqrt(q) + ((n mod 2)/4)/q`; `liminf` und `limsup` liegen also in `[1, 7/4]`. **Ob ein Grenzwert existiert, folgt daraus nicht.** Die Schranke `7/4` ist nur das Optimum innerhalb der Familie `R(n, F, r)`. Ob Baer-v3 und der `q = 16`-Hybrid den führenden Term senken oder nur den Term der Ordnung `q`, ist aus drei Datenpunkten (`108`, `334`/`332`, `791`) nicht zu entscheiden.
3. Der Statuskopf von `BAER_V2_SPEZIFIKATION.md` nennt blinden Nachbau und Regel-2d-Prüfung als ausstehend; er wurde hier nicht geändert.
