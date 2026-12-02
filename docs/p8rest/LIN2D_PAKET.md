# LIN2D-PAKET: sieben Datei-Zellen `k = q + 2` aus den linearen Listen (`docs/p8rest/LIN2D_PAKET.md`)

- **Datum/Phase:** 02.12.2026, Phase-8-Rest. Lauf-ID `LIN2D-PAKET`. Claude (Opus), Branch `claude/lin2d-paket`. Vorbereitung, **nicht eingereicht** (Freigabe Justus, Checkliste 2a–2e am Tag).
- **Zellen** (alle unter jedem Wert an `ca-tools @ b6af221`, 2a am 02.12. erneut gerechnet mit `lin2d_vorpruefung.py`): `(3, 11, 9)` 945 (972), `(4, 11, 9)` 8505 (8748), `(5, 11, 9)` 76545 (78732), `(6, 11, 9)` 688905 (708588), `(4, 18, 16)` 80896 (83519), `(3, 27, 25)` 18625 (19679), `(4, 27, 25)` 465625 (494375). Größte Datei 31,18 MiB. Fünf ersetzen eigene Einträge.
- **Erzeugung:** `phase7_lift.py --check-m` je Zelle (`uncovered pairs = 0`), Listen aus `data/phase8_linear2d/`; keine doppelten Zeilen. SHA-256: [`SHA256SUMS`](submission_prep/jeserigk-lin2d-2026-12/SHA256SUMS).
- **Prüfung:** [`scripts/p8lin/run_verify_paket.sh`](../../scripts/p8lin/run_verify_paket.sh), 44 Läufe, **alle wie erwartet** (POS Exit 0, NEG Exit 1): `ca_verify`, `zaehler.c`, `verify_independent.py` (bei `(4, 27, 25)` und `(6, 11, 9)` in zwei Teilen, NEG auf einem Achtel). Längster Lauf: `verify_independent` `(4, 27, 25)` 2 × 2500 s. Gesamt 6170 s. Hardware: 2 vCPU, Intel Xeon 2,10 GHz.
- **ca-tools lokal (`@ b6af221`):** `check_submission.py --credit-offline`: **PASS 7/7, „No flags“**; `method_review.py`: „No claim says `new`“.
- **Texte:** [`submission_prep/jeserigk-lin2d-2026-12/`](submission_prep/jeserigk-lin2d-2026-12/) (`claims.csv`, `HOW.md`, `PR_BODY.md`), Links fest auf `5a1dc6d`; `builds_on` ohne `new` (RULES Nr. 6).
- **Offen vor Meldung:** Freigabe Justus; 2a–2e am Tag (2b offene ca-tools-PRs); Arrays auf Fork-Branch (liegen in der Sitzung, nicht im Repo).

## Belegart

Drei Prüfprogramme POS/NEG; Vergleich gerechnet; Konstruktion allgemein bewiesen (LIN-2D, #111).
