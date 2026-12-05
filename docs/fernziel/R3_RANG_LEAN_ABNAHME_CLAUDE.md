# Abnahme Lean RA1/RA2 (`docs/fernziel/R3_RANG_LEAN_ABNAHME_CLAUDE.md`)

**Stand:** 05.12.2026, Claude (Opus), Prüfer; Formalisierung Claude Code. Bezug: [`R3_RANG_ALLGEMEIN.md`](R3_RANG_ALLGEMEIN.md) §1–2; Lean: `Justus42/open-conjecture-targets` PR #62, `ziele/can-464/lean/Can464/RangAllgemein.lean` @ `f16a528` (Lean 4.35.0, Mathlib `56a0058`, CI-Läufe 22/23 grün).

| Lean | Text | Vergleich | Beleg |
|---|---|---|---|
| `ra1` | RA1 | Für jeden Körper `K`, `r ≥ 1`, beliebige `T_i : K² → K^{t+2r−1}`, `F` mit `|F| = t`, `u_i ≠ 0` auf `F`: es gibt `u'` (überall ≠ 0, auf `F` gleich `u`) mit linear abhängiger Familie `T_i(u'_i)`. Entspricht RA1 mit Symbolen als Nichtnull-Repräsentanten; allgemeiner (jeder Körper). Beweis über einen Kernvektor von `K^F × (K²)^{frei} → K^{t+2r−1}` statt Fallunterscheidung; gleiche Aussage. | A |
| `linearIndependent_rep_iff` | Repräsentantenunabhängigkeit | stimmt | A |
| `ra1_fails_for_dim_t_add_two_r` | RA1-max | nur kleinster Fall `t = 0, r = 1`, `T = id`; Kontrolle, nicht RA1-max allgemein | A (Kontrolle) |
| `ra2` | RA2 | `|A|·s^{Dn} + |Q|^n·∏_{j<n}(s^D − s^j) ≤ |Q|^n·s^{Dn}`, `D = t+2r−1`, `n = t+r`, beliebige endliche Symbolmenge mit Repräsentanten ≠ 0; nach Division durch `s^{Dn}` genau RA2. Natürliche Subtraktion unkritisch (`j < n ≤ D`). | A |

Geprüft: Aussagen gegen den Text; Datei frei von `sorry`, `axiom`, `native_decide`, `implemented_by`, `unsafe`, `opaque`, `admit`. Axiomliste laut PR-Text (lokal): Standardaxiome; die CI prüft Axiome nicht.

**Nicht formalisiert (bleibt B):** die Brücke „jede Gerade von `K²` ist ein Symbol“ (`q = s+1` Repräsentanten decken alle Nichtnullvektoren bis auf Skalare), also die Verbindung `ra1` + `ra2` ⇒ `CAN(t, t+r, s+1) ≤ …`; RA3–RA5 und der Zusatz `Θ(q^{t−1})`.
