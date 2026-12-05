# Gegenlese R2-LOCH-DATEN (`docs/fernziel/R2_LOCH_GEGENLESE_CLAUDE.md`)

**Stand:** 05.12.2026, Claude (Opus), Prüfer; Rechnung ChatGPT. Bezug: [`R2_LOCH_DATEN.md`](R2_LOCH_DATEN.md).

## Unabhängige Nachrechnung

Eigener Code (Claude Science, Lauf `run_197qg2sr0c0mnbbytqpr8rd1zm`, 19 s): Arrays aus der kompakten Darstellung in §7 rekonstruiert, SHA-256 gegen ca-tools geprüft (alle drei gleich); Stärke-`t`-Überdeckung, Belegungen `b_i` mit Vielfachheit (eigene Implementierung), `H_i`, `D_i`, K1, `|W|`, Paritätsprüfung auf ganz `W`.

| q | N | x | H_i | H̄/q^{t+1} | max H_i/(q²x) | K1 | \|W\| / `q^k − VN` | Paritätsverstöße |
|---:|---:|---:|---|---:|---:|---|---|---:|
| 3 | 11 | 2 | 4 ×5 | 4/27 | 2/9 | 0 | 122 / 122 | 0 |
| 5 | 825 | 200 | 1400, 1500, 1400, 1600, 1500, 1400, 1400 | 408/875 | 8/25 | 0 | 54200 / 54200 | 0 |
| 7 | 163268 | 45619 | 405769, 400967, 396165, 408170, 412972, 398566, 403368, 67228, 86436 | 1241/3087 | 172/931 | 0 | 31537135 / 31373867 | 0 |

Alle Werte stimmen exakt mit §3/§4 überein. Rang-Instanzen und Reduktionen nicht nachgerechnet.

| Teil | Urteil | Belegart |
|---|---|---|
| Tabellen-Arrays `q = 3, 5, 7`: Kennzahlen, K1, K2 | bestätigt (zwei unabhängige Programme) | Rechnung, doppelt |
| Rang-Instanzen, Reduktionen | nicht nachgerechnet | Rechnung (fremd) |
| Einordnung §5 | trägt; nur Aussagen über diese Instanzen | — |

## Einordnung

- R2-K-Identitäten (3.1), (3.4)–(3.6) an echten Arrays bestätigt (K1, K2 fehlerfrei).
- Globale Lochschranke `H_i ≤ C q² x`: an allen echten Arrays mit `C = 8/25` erfüllt. Die Daten sprechen **nicht** gegen sie; sie ist ein legitimes Zwischenziel (stärker als die Zielschranke, nicht tautologisch). Unter ihr folgte asymptotisch `x ≥ (1/(1+2C) − o(1)) q^{t−1}`.
- Die `x`-freie Form `H̄ ≤ (1/2 − ε)q^{t+1}` ist ohne Regime falsch (Rang-Instanzen `q = 5`); sie ist nur als Kleinregime-Form sinnvoll und dann tautologisch.
- Alle Tabellen-Arrays liegen bei `x/q^{t−1} ≥ 2/3`, also außerhalb des Kleinregimes; über dieses sagen die Daten nichts.
- Auffällig `q = 7`: zwei Punktierungen mit etwa sechsmal weniger Löchern (Struktur des Coset-Lifts).
