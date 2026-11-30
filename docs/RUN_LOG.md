# Laufprotokoll (`docs/RUN_LOG.md`)

Eine Zeile je abgeschlossenem Lauf, höchstens 300 Zeichen. Die Pflichtfelder aus [`AGENTS.md`](../AGENTS.md) §2, die nicht in die Zeile passen (Modus, Parameter und Seed, Hardware, Budget und Laufzeit, Durchsatz, Bestwert), stehen im verlinkten Detaildokument. Läufe bis 29.11.2026: [`history/RUN_LOG_bis_2026-11-29.md`](history/RUN_LOG_bis_2026-11-29.md).

Datum | Lauf-ID | Ziel | Ergebnis | Belegart | Detaildokument
--- | --- | --- | --- | --- | ---
2026-11-29 | `P8-PREP-N1-N4` | Paket-Texte `pkg1`–`pkg3` | N1–N4 aus Abnahme PR #64 umgesetzt | Doku | [Archiv](history/RUN_LOG_bis_2026-11-29.md), [THIRD_CHECK §5](phase8/THIRD_CHECK_PHASE8.md)
2026-11-29 | `P8-PILOT-PKG1` | Paket 1 bei ca-tools (#101) | `check_submission` 3/3 PASS `verified`; Tages-Check ohne Kollision, #86 ungelesen | eingereicht, Prüfung beim Ziel laut Justus grün | [EINREICHUNG_PKG1](phase8/EINREICHUNG_PKG1.md)
2026-11-29 | `P8-BAER-WINDOW` | Fenster `[1, 7/4]` in `M(R)`, `q = n^2` | Ganz-Baer-Muster nur `q = 4` gefunden; v1-Gerüst nicht ergänzbar; keine Liste | Rechnung + Argument, sauberer Stopp | `docs/phase8/BAER_WINDOW_ANALYSE.md` (Branch `exp/baer-window-1-74`)
2026-11-29 | `P9B-CPHF-PREP` | CPHF `t = 6`: `CA(3543111; 6, 20, 11)`, `CA(48275121; 6, 27, 17)` | Familien in drei Programmen `0` ungedeckt; `ca_verify` am Array nicht gelaufen; nicht eingereicht | deterministisch, keine Suche | [CPHF_T6_EINREICHUNG](phase9/CPHF_T6_EINREICHUNG.md)
2026-11-29 | `P8-Q4-MIN22` | `M(R)`, `q = 4`: `|R| <= 21`? | unlösbar in 32 Fällen, 32/32 DRAT `s VERIFIED`; Eichung `q = 3` (12 ja, 11 nein) bestanden | Rechnung mit Zertifikat + Argument, behauptet | [NOTIZ](phase8/q4_min22/NOTIZ.md)
2026-11-29 | `P8-Q4-GEGENPROBE` | `M(R)`, `q = 4`: `|R| <= 21`? | eigene Kodierung: 32/32 unlösbar (CaDiCaL 1.9.5, Glucose 4); Schranke 22: 29 lösbar; Abschnitt 4 gelesen, trägt | Löseraussage ohne Zertifikat, gelesenes Argument | [NOTIZ §9](phase8/q4_min22/NOTIZ.md)
2026-11-29 | `P8-PRIM-NACHBAU` | Primzahl-Bauart §1.2–1.4, `v = q`, `q <= 101` | 1.2 für 30 `q` bestätigt; 95 Listen: Bedingungen 0, `uncovered_pairs` 0, `|R|` = Formel (a) und Zählformel; Negativkontrollen schlagen an | Rechnung (Nachbau nach Text) | [Bericht](phase8/PRIMZAHL_NACHBAU.md)
2026-11-29 | `P8-PREP-PKG2` | Paket 2, `CA(431250..494375; 4, 27, 21..25)` | Tages-Check an `f5af2d9` ohne Kollision, Neu-Lift 5/5 SHA, `check_submission` 5/5 PASS `verified` | nicht eingereicht, wartet auf Freigabe | [EINREICHUNG_PKG2](phase8/EINREICHUNG_PKG2.md)
2026-11-29 | `P8-SUBMIT-PKG2` | Paket 2 bei ca-tools ([#111](https://github.com/chrispbsmolen/ca-tools/pull/111)) | eingereicht von Justus, Kopf `3d6e3da`, Basis `f5af2d9` | eingereicht, Prüfbericht offen | [EINREICHUNG_PKG2](phase8/EINREICHUNG_PKG2.md)
2026-11-29 | `P8-PREP-PKG3` | Paket 3, 22 Zellen `t = 3..6` | Tages-Check an `f5af2d9` ohne Kollision (auch gegen #111), Neu-Lift 22/22 SHA, `check_submission` 22/22 PASS `verified` | nicht eingereicht | [EINREICHUNG_PKG3](phase8/EINREICHUNG_PKG3.md)
2026-11-29 | `P8-SUBMIT-PKG3` | Paket 3 bei ca-tools ([#113](https://github.com/chrispbsmolen/ca-tools/pull/113)) | eingereicht von Justus, Kopf `24dcfba`, Basis `f5af2d9` | eingereicht, Prüfbericht offen | [EINREICHUNG_PKG3](phase8/EINREICHUNG_PKG3.md)
2026-11-30 | `P8-MERGE-PKG2` | Paket 2 bei ca-tools ([#111](https://github.com/chrispbsmolen/ca-tools/pull/111)) | gemergt 01:11 MEZ, Merge-Commit `09dbc40` | Angabe Justus, Merge-Commit gelesen | [EINREICHUNG_PKG2](phase8/EINREICHUNG_PKG2.md)
2026-11-30 | `P8-MERGE-PKG3` | Paket 3 bei ca-tools ([#113](https://github.com/chrispbsmolen/ca-tools/pull/113)) | gemergt 01:12 MEZ, Merge-Commit `b4bfc95` | Angabe Justus, Merge-Commit gelesen | [EINREICHUNG_PKG3](phase8/EINREICHUNG_PKG3.md)
