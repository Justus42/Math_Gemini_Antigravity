# Gegenlese R1-(c): Streuung, Grenzfall, Gegenzeugen (`docs/fernziel/R1_C_GEGENLESE_CLAUDE.md`)

- **Datum:** 04.12.2026, Claude (Fable). Gegenstand: [`R1_C_STREUUNG.md`](R1_C_STREUUNG.md) (ChatGPT, 04.12., zum Auftrag [`AUFTRAG_R1C_PERMUTATION.md`](AUFTRAG_R1C_PERMUTATION.md)). Die Vorüberlegungen §2 des Auftrags stammen von Claude; ihre Prüfung (§1 des Berichts) ist ChatGPTs Gegenlese dazu.
- **Ergebnis:** Kein Fehler gefunden. S0 (`q = 3`), S1 und S2 tragen; **Belegart B**. Abbruch (ii) ist zu Recht gezogen. Die Vermutung aus dem Auftrag §2.3 (Streubreite `w` erzwingt `d ≳ w·q^{3/2}`) ist **widerlegt**; das Maß war falsch gewählt (Fehler im Auftrag, nicht im Bericht). Kein Neuheitsurteil.

## 1. Geprüfte Schritte

| § | Schritt | Urteil |
|---|---|---|
| 1.1 | Punkte 1–6 zum Grenzfall `Ω = 0`; Präzisierung: OA-Voraussetzung bei `k ≤ q + 1`; leere Blöcke und Einermengen im linearen Raum | trägt; Auftrag §2.1 damit B |
| 1.2 | gleiche Mischung zweier disjunkter Permutationen hat Halbmasse-Breite 1, Trägerbreite 2 | trägt (Korrektur zu Auftrag §2.2) |
| 2.1 | `Ω = 0` ⇒ nicht konstante Zeilen überdecken jedes nicht konstante Tripelobjekt genau einmal; sechs Startfälle `(0,0,1,u,v)`, `u ≤ v`, vollständig (Spaltentausch 4↔5 erhält das Objekt) | trägt |
| 2.2 | Enumeration `q = 3`, `k = 5`: 349 Knoten, 0 Lösungen | Anhang A ausgeführt: gleich. **Eigenes Programm** ([`r1c_s0_exactcover.py`](../../scripts/pruefer/r1c_s0_exactcover.py), Mengen statt Bitmasken, ohne Symmetriereduktion): 162 Knoten, 0 Lösungen. Positivkontrolle `k = 4`: Lösung gefunden |
| 2.3 | Liste `𝒟(3, (4,1,1))`, `k = 4`, `N = 33` | nachgezählt: alle 4 Spaltentripel stimmen. MILP-Befund nicht geprüft und nicht benutzt |
| 2.4 | (S0-L) `d·(C(L,3) + L/2) ≥ A_q`; `Σ_{B∋p}(\|B\|−1) = q(q−1)` | trägt; `q ≥ 5` zu Recht „offen“ |
| 3 | Messung an `ca-tools @ 35de174`, vier Dateien (Blob-SHA gleich) | **eigenes Programm** ([`r1c_s1_messung.py`](../../scripts/pruefer/r1c_s1_messung.py), ungarische Methode): `d`, `B`, `L_max`, Anteile, größte Zelle, Träger gleich; die genannten Benennungen geben `G` = 24, 190, 832, 1620. Kontrollen §3.3 und Histogramme nicht nachgerechnet |
| 4.1 | Momente für `m₂ = 2m`, Typen `(3/4, 2, 24)√q`: Zielpunkt `(1, 8)` im Inneren (1,386 < 8 < 10,93); `H ≥ m·C(L₀,3) = (9/32 − o(1))q² > A_q`; genau zwei Paare mit gleicher Verschiebung | trägt |
| 4.2 | Skalierung mit `λ`: Überschüsse `λm·1 + (λ−1)·{q², q, 1}`; `w ≥ q/4 − 3d₀/(4q²)`; Außenanteil → 2/3 | trägt (nachgerechnet: `(3/2 − λ)(q³ + d₀) = (q³ − 3d₀)/2`) |
| 4.3 | `E = 2d₀` ganze Zeilen aus dem Träger; Vereinigungsschranke `C(k,2)·q²·C(E,10)·p_max^{10} = O(1/q)`; `w ≥ m/18` | trägt (Größenordnung `≈ 148/q` nachgerechnet; Wert 0,506 bei `q = 1001` passt mit `m = 127`) |
| 4.4 | Zuwächse `D, E, T*` um `h, C(h,2), C(h,3)`; (S2-LP) `4C(h,3) + 2h ≥ (2 + 2/q)C(h,2)` | trägt; gegen die Definition in [`R1_LOKALE_PARITAET_GRENZE.md`](R1_LOKALE_PARITAET_GRENZE.md) §5.1 gelesen |
| 4.5 | Anhang E | ausgeführt, Ausgabe gleich |
| 4.6 | (S2-M): `H(r) ≤ M·R(r)`, Mittelung von (4.1) mit den Budgets (2.5) | trägt; gilt für **echte** Arrays |

## 2. Einordnung

1. **Was widerlegt ist.** Die Gegenzeugen bestehen aus einem konzentrierten Kern (trägt `H`) und einem breit gestreuten Rest (trägt `w`). Jedes Maß, das nur fragt, wie breit die *Masse* liegt, lässt sich so bedienen. Das trifft `Ω`, `Ω_loc` und `w`. Nicht getroffen sind Aussagen über den schweren Teil des Überschusses.
2. **Was bleibt.** Für echte Arrays gilt `M·d ≥ (3/4 − o(1))·q²` mit `M = max δ_ij(a,b)`, `d = o(q²)`. Der fraktionale Zeuge hat `M = d/q`; über `3/2` käme man mit einem ganzzahligen Satz `M = o(d/q)` oder einer zeilengewichteten Fassung. Das ist die Mechanik von K3, schärfer benannt.
3. **Neu und belastbar:** Für `q = 3` hat kein `CA(N; 3, 5, 3)` den ganzen Paarüberschuss auf einer Permutation (`Ω > 0` für jedes `N`).
4. **Zusatz Claude (C, ungelesen).** Die exakte Überdeckung braucht die Gleichheit der konstanten Multiplizitäten nicht als Zusatzbedingung: aus `n_ij(a,a) = q − 1 + t_ijl(a)` folgt `t_ijl(a) = t(a)` für alle `i, j, l`. Exakte Überdeckung ist also gleichwertig zu `𝒟(q, m)` mit `m(a) ≥ −1`; ergänzt man für `m(a) = −1` je eine konstante Zeile, entsteht ein echtes `CA` mit `Δ = Σ_a max(m(a), 0)`.
5. **Folge (D).** Der Grenzfall ist zweischneidig. Existiert `𝒟(q, m)` für größere ungerade `q` mit `Σ m(a) = O(q^{3/2})`, wäre das eine Obergrenze weit unter der Tabelle. Existiert es nie, ist der fraktionale Zeuge ganzzahlig nicht einmal im Kern erreichbar. `q = 5` (4 200 Objekte, 78 120 Wörter) ist exakt entscheidbar und der nächste sinnvolle Test: [`AUFTRAG_R1D_Q5_EXAKT.md`](AUFTRAG_R1D_Q5_EXAKT.md).

## 3. Nicht geprüft

MILP-Läufe (Anhang B, C), Kontrollen §3.3, Histogramme §3.2, globale Optimalität der Benennungen für `q = 3, 5, 7` (im Bericht nicht behauptet), Neuheit.
