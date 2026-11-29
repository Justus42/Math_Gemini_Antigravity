# Laufprotokoll (`docs/RUN_LOG.md`)

Eine Zeile je abgeschlossenem Lauf, höchstens 300 Zeichen. Die Pflichtfelder aus [`AGENTS.md`](../AGENTS.md) §2, die nicht in die Zeile passen (Modus, Parameter und Seed, Hardware, Budget und Laufzeit, Durchsatz, Bestwert), stehen im verlinkten Detaildokument. Läufe bis 29.11.2026: [`history/RUN_LOG_bis_2026-11-29.md`](history/RUN_LOG_bis_2026-11-29.md).

Datum | Lauf-ID | Ziel | Ergebnis | Belegart | Detaildokument
--- | --- | --- | --- | --- | ---
2026-11-29 | `P8-PREP-N1-N4` | Paket-Texte `pkg1`–`pkg3` | N1–N4 aus Abnahme PR #64 umgesetzt | Doku | [Archiv](history/RUN_LOG_bis_2026-11-29.md), [THIRD_CHECK §5](phase8/THIRD_CHECK_PHASE8.md)
2026-11-29 | `P8-PILOT-PKG1` | Paket 1 bei ca-tools (#101) | `check_submission` 3/3 PASS `verified`; Tages-Check ohne Kollision, #86 ungelesen | eingereicht, Prüfung beim Ziel laut Justus grün | [EINREICHUNG_PKG1](phase8/EINREICHUNG_PKG1.md)
2026-11-29 | `P8-BAER-WINDOW` | Fenster `[1, 7/4]` in `M(R)`, `q = n^2` | Ganz-Baer-Muster nur `q = 4` gefunden; v1-Gerüst nicht ergänzbar; keine Liste | Rechnung + Argument, sauberer Stopp | `docs/phase8/BAER_WINDOW_ANALYSE.md` (Branch `exp/baer-window-1-74`)
2026-11-29 | `P9B-CPHF-PREP` | CPHF `t = 6`: `CA(3543111; 6, 20, 11)`, `CA(48275121; 6, 27, 17)` | Familien in drei Programmen `0` ungedeckt; `ca_verify` am Array nicht gelaufen; nicht eingereicht | deterministisch, keine Suche | [CPHF_T6_EINREICHUNG](phase9/CPHF_T6_EINREICHUNG.md)
