# Abgleich gegen Bai2026d Tab. 3 (`docs/BAI2026D_TAB3_ABGLEICH.md`)

- **Stand:** 30.11.2026, Claude, ab `main @ 71eab59`. Rein intern, keine Aktion bei `ca-tools`.
- **Quelle der Bai-Werte:** Bai2026d, Tab. 3, Fassung `v1` (alphaXiv), Werte abgelesen von Fable am 30.11.2026 und im Auftrag übergeben. Unbegutachteter Preprint; die Bai-Werte sind von uns nicht nachgerechnet (Eintrag in [`LITERATURE.md`](LITERATURE.md)).
- **Bai-Zeilen:**
  - Elliptisch (Kor. 3.3): `N = 2q^t - q^(t-1)`, Spalten `k(q)`: `7:13, 8:14, 9:16, 11:18, 13:21, 16:25, 17:26, 19:28, 23:33, 25:36, 27:38`; `t = 5, 6` alle, `t = 4` nur `q = 16, 17, 23, 25`.
  - Genus 2 (Thm. 5.2 / Kor. 6.5): `N = 2q^t - q^(t-2)`, Spalten `k(q)`: `7:16, 11:24, 13:26, 17:32, 19:36, 23:42`; `t = 5, 6` alle, `t = 4` nur `q = 19, 23`.
  - Büschel-Spalte (Thm. 4.1), `(t, k, v) N`: `(5, 17, 9) 166617`, `(5, 37, 24) 27930000`, `(6, 17, 9) 1499553`, `(6, 37, 25) 717390625`.
  - Fusion: `v = q - j` kostet `2j` Zeilen weniger.
- **Dominanz:** gleiche Stärke, Bai mit mindestens so vielen Spalten und Symbolen und höchstens so vielen Zeilen. Zusätzlich ist die Fusion auf genau `v` Symbole geprüft.
- **Rechnung:** [`scripts/pruefer/bai2026d_tab3_abgleich.py`](../scripts/pruefer/bai2026d_tab3_abgleich.py) erzeugt die Tabelle unten. Für die `M_3`-Zellen gilt dort die Gegenprobe `N = m · q^(t-3)`.
- **Zellen:** 30 Phase-8-Zellen (Pakete 1–3, `claims.csv` unter `docs/phase8/submission_prep/pkg{1,2,3}/`, bei `ca-tools` gemergt in `#101`, `#111`, `#113`) und 13 `M_3`-Zellen ([`LITERATURE_CHECK_M3.md`](phase9/LITERATURE_CHECK_M3.md) §2).
- **Vorprüfung `LITERATURE_CHECK_M3.md`:** Der Vermerk gleicht die 13 Zellen nur gegen den Tabellenstand `ca-tools @ b689967` ab (Bai2026d dort „Sekundärangabe“, Voll-PDF offen, §3 Punkt 1). Ein Abgleich gegen Tab. 3 fehlte; deshalb sind die 13 Zellen hier mitgerechnet. Die elliptischen Werte für `t = 5, 6` und `q = 7, 8, 9, 11, 13` stimmen mit den dortigen `N_table` überein.
- **Spalte „in ca-tools“:** ob die eigene Zelle in `ca-tools` steht (Phase 8: gemergt; `M_3`: nicht eingereicht).

## Ergebnis

**Keine der 43 Zellen ist dominiert**, weder direkt noch mit Fusion. Für `t = 3` (9 Phase-8-Zellen) hat Tab. 3 keine Zeile. Den kleinsten Abstand haben die `M_3`-Zellen `t = 5, 6` gegenüber den elliptischen Zeilen gleichen `q` (unser `N` etwa `0,95`-fach). Belegart: gerechnet gegen abgelesene Tabellenwerte.

| # | Gruppe | Zelle `(t, k, v)` | unser `N` | Bai-Zeile ohne Fusion (kleinstes `N`) | dominiert | mit Fusion auf `v` | dominiert (Fusion) | in ca-tools |
|---:|---|---|---:|---|---|---|---|---|
| 1 | Phase 8 | `(4, 29, 24)` | `672867` | `765625` (ell. q=25, k=36, v=25) | nein | `765623` (ell. q=25) | nein | ja |
| 2 | Phase 8 | `(4, 29, 25)` | `691092` | `765625` (ell. q=25, k=36, v=25) | nein | `765625` (ell. q=25) | nein | ja |
| 3 | Phase 8 | `(5, 18, 14)` | `1220608` | `2031616` (ell. q=16, k=25, v=16) | nein | `2031612` (ell. q=16) | nein | ja |
| 4 | Phase 8 | `(4, 27, 21)` | `431250` | `547515` (ell. q=23, k=33, v=23) | nein | `547511` (ell. q=23) | nein | ja |
| 5 | Phase 8 | `(4, 27, 22)` | `442500` | `547515` (ell. q=23, k=33, v=23) | nein | `547513` (ell. q=23) | nein | ja |
| 6 | Phase 8 | `(4, 27, 23)` | `458125` | `547515` (ell. q=23, k=33, v=23) | nein | `547515` (ell. q=23) | nein | ja |
| 7 | Phase 8 | `(4, 27, 24)` | `476250` | `765625` (ell. q=25, k=36, v=25) | nein | `765623` (ell. q=25) | nein | ja |
| 8 | Phase 8 | `(4, 27, 25)` | `494375` | `765625` (ell. q=25, k=36, v=25) | nein | `765625` (ell. q=25) | nein | ja |
| 9 | Phase 8 | `(3, 11, 9)` | `972` | – | nein | – | nein | ja |
| 10 | Phase 8 | `(3, 13, 11)` | `1870` | – | nein | – | nein | ja |
| 11 | Phase 8 | `(3, 15, 13)` | `3094` | – | nein | – | nein | ja |
| 12 | Phase 8 | `(3, 21, 19)` | `9747` | – | nein | – | nein | ja |
| 13 | Phase 8 | `(3, 27, 20)` | `17125` | – | nein | – | nein | ja |
| 14 | Phase 8 | `(3, 27, 21)` | `17250` | – | nein | – | nein | ja |
| 15 | Phase 8 | `(3, 27, 22)` | `17700` | – | nein | – | nein | ja |
| 16 | Phase 8 | `(3, 27, 23)` | `18325` | – | nein | – | nein | ja |
| 17 | Phase 8 | `(3, 27, 24)` | `19050` | – | nein | – | nein | ja |
| 18 | Phase 8 | `(4, 11, 9)` | `8748` | `126976` (ell. q=16, k=25, v=16) | nein | `126962` (ell. q=16) | nein | ja |
| 19 | Phase 8 | `(4, 13, 11)` | `20570` | `126976` (ell. q=16, k=25, v=16) | nein | `126966` (ell. q=16) | nein | ja |
| 20 | Phase 8 | `(4, 15, 13)` | `40222` | `126976` (ell. q=16, k=25, v=16) | nein | `126970` (ell. q=16) | nein | ja |
| 21 | Phase 8 | `(4, 18, 14)` | `76288` | `126976` (ell. q=16, k=25, v=16) | nein | `126972` (ell. q=16) | nein | ja |
| 22 | Phase 8 | `(4, 18, 15)` | `80640` | `126976` (ell. q=16, k=25, v=16) | nein | `126974` (ell. q=16) | nein | ja |
| 23 | Phase 8 | `(4, 19, 17)` | `119068` | `162129` (ell. q=17, k=26, v=17) | nein | `162129` (ell. q=17) | nein | ja |
| 24 | Phase 8 | `(4, 21, 19)` | `185193` | `260281` (Genus 2 q=19, k=36, v=19) | nein | `260281` (Genus 2 q=19) | nein | ja |
| 25 | Phase 8 | `(4, 27, 20)` | `428125` | `547515` (ell. q=23, k=33, v=23) | nein | `547509` (ell. q=23) | nein | ja |
| 26 | Phase 8 | `(4, 25, 22)` | `381938` | `547515` (ell. q=23, k=33, v=23) | nein | `547513` (ell. q=23) | nein | ja |
| 27 | Phase 8 | `(5, 11, 9)` | `78732` | `111537` (ell. q=9, k=16, v=9) | nein | `111537` (ell. q=9) | nein | ja |
| 28 | Phase 8 | `(5, 13, 11)` | `226270` | `307461` (ell. q=11, k=18, v=11) | nein | `307461` (ell. q=11) | nein | ja |
| 29 | Phase 8 | `(5, 15, 13)` | `522886` | `714025` (ell. q=13, k=21, v=13) | nein | `714025` (ell. q=13) | nein | ja |
| 30 | Phase 8 | `(6, 11, 9)` | `708588` | `1003833` (ell. q=9, k=16, v=9) | nein | `1003833` (ell. q=9) | nein | ja |
| 31 | M_3 | `(4, 10, 7)` | `4249` | `126976` (ell. q=16, k=25, v=16) | nein | `126958` (ell. q=16) | nein | nein |
| 32 | M_3 | `(5, 10, 7)` | `29743` | `31213` (ell. q=7, k=13, v=7) | nein | `31213` (ell. q=7) | nein | nein |
| 33 | M_3 | `(6, 10, 7)` | `208201` | `218491` (ell. q=7, k=13, v=7) | nein | `218491` (ell. q=7) | nein | nein |
| 34 | M_3 | `(4, 11, 8)` | `7312` | `126976` (ell. q=16, k=25, v=16) | nein | `126960` (ell. q=16) | nein | nein |
| 35 | M_3 | `(5, 11, 8)` | `58496` | `61440` (ell. q=8, k=14, v=8) | nein | `61440` (ell. q=8) | nein | nein |
| 36 | M_3 | `(6, 11, 8)` | `467968` | `491520` (ell. q=8, k=14, v=8) | nein | `491520` (ell. q=8) | nein | nein |
| 37 | M_3 | `(4, 12, 9)` | `11871` | `126976` (ell. q=16, k=25, v=16) | nein | `126962` (ell. q=16) | nein | nein |
| 38 | M_3 | `(5, 12, 9)` | `106839` | `111537` (ell. q=9, k=16, v=9) | nein | `111537` (ell. q=9) | nein | nein |
| 39 | M_3 | `(6, 12, 9)` | `961551` | `1003833` (ell. q=9, k=16, v=9) | nein | `1003833` (ell. q=9) | nein | nein |
| 40 | M_3 | `(4, 14, 11)` | `26587` | `126976` (ell. q=16, k=25, v=16) | nein | `126966` (ell. q=16) | nein | nein |
| 41 | M_3 | `(5, 14, 11)` | `292457` | `307461` (ell. q=11, k=18, v=11) | nein | `307461` (ell. q=11) | nein | nein |
| 42 | M_3 | `(4, 16, 13)` | `52338` | `126976` (ell. q=16, k=25, v=16) | nein | `126970` (ell. q=16) | nein | nein |
| 43 | M_3 | `(5, 16, 13)` | `680394` | `714025` (ell. q=13, k=21, v=13) | nein | `714025` (ell. q=13) | nein | nein |
