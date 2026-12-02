# LIN2D-PAKET: sieben Datei-Zellen `k = q + 2` aus den linearen Listen (`docs/p8rest/LIN2D_PAKET.md`)

- **Datum/Phase:** 02.12.2026, Phase-8-Rest. Lauf-ID `LIN2D-PAKET`. Claude (Opus), Branch `claude/lin2d-paket`. **Gemeldet als [ca-tools #150](https://github.com/chrispbsmolen/ca-tools/pull/150)** (02.12.2026, 14:38 MEZ, Justus; Freigabe 14:32).
- **Zellen** (alle unter jedem Wert an `ca-tools @ b6af221`, 2a am 02.12. erneut gerechnet mit `lin2d_vorpruefung.py`): `(3, 11, 9)` 945 (972), `(4, 11, 9)` 8505 (8748), `(5, 11, 9)` 76545 (78732), `(6, 11, 9)` 688905 (708588), `(4, 18, 16)` 80896 (83519), `(3, 27, 25)` 18625 (19679), `(4, 27, 25)` 465625 (494375). Größte Datei 31,18 MiB. Fünf ersetzen eigene Einträge.
- **Erzeugung:** `phase7_lift.py --check-m` je Zelle (`uncovered pairs = 0`), Listen aus `data/phase8_linear2d/`; keine doppelten Zeilen. SHA-256: [`SHA256SUMS`](submission_prep/jeserigk-lin2d-2026-12/SHA256SUMS).
- **Prüfung:** [`scripts/p8lin/run_verify_paket.sh`](../../scripts/p8lin/run_verify_paket.sh), 44 Läufe, **alle wie erwartet** (POS Exit 0, NEG Exit 1): `ca_verify`, `zaehler.c`, `verify_independent.py` (bei `(4, 27, 25)` und `(6, 11, 9)` in zwei Teilen, NEG auf einem Achtel). Längster Lauf: `verify_independent` `(4, 27, 25)` 2 × 2500 s. Gesamt 6170 s. Hardware: 2 vCPU, Intel Xeon 2,10 GHz.
- **ca-tools lokal (`@ b6af221`):** `check_submission.py --credit-offline`: **PASS 7/7, „No flags“**; `method_review.py`: „No claim says `new`“.
- **Texte:** [`submission_prep/jeserigk-lin2d-2026-12/`](submission_prep/jeserigk-lin2d-2026-12/) (`claims.csv`, `HOW.md`, `PR_BODY.md`), Links fest auf `5a1dc6d`; `builds_on` ohne `new` (RULES Nr. 6).
- **Meldung:** 2a am Tag: Tabelle seit `b6af221` unverändert; 2b: offene ca-tools-PRs #148 (Duvillard), #149 (Flowers) ohne Bezug zu diesen Zellen; 2c: Literatur ([LIN2D_VORPRUEFUNG](LIN2D_VORPRUEFUNG.md) §4); 2d/2e: oben. Fork `Justus42/ca-tools:claude/lin2d-2026-12` @ `eb202da` (ab `b6af221`, SHA der Arrays gleich `SHA256SUMS`), PR-Text [`PR_BODY.md`](submission_prep/jeserigk-lin2d-2026-12/PR_BODY.md).

## Belegart

Drei Prüfprogramme POS/NEG; Vergleich gerechnet; Konstruktion allgemein bewiesen (LIN-2D, #111).

## Merge (Nachtrag 02.12.2026)

ca-tools #150 gemergt (`6746b24`, 02.12. 09:17 −06:00). Stand `@ 6746b24`: Tabelle noch alt (`(3, 11, 9)` 972), Eintrag folgt mit dem nächsten Tabellenlauf.
