Name: Justus Jeserigk
Email: <durch Justus vor Einreichung bestaetigen — gleicher oeffentlicher Dev-Alias wie PR #88>
Affiliation: Independent researcher
ORCID: 

### Summary (Package 3 of 3)

This pull request submits 22 covering arrays (`117.40 MiB` total, each file `<= 50 MiB`), all strictly smaller than `chrispbsmolen/ca-tools` at commit `2be5ad698b2d84eed71d9bd1839c5d32d7153664` (`2026-11-29T05:56:48Z`):
- 11 deterministic Baer-v3 arrays (`q in {9, 16, 25}`)
- 1 deterministic trace-Baer hybrid array (`q = 16, v = 15, t = 4`)
- 10 deterministic lifts from 5 fixed Redei-type blocking-set / CP-SAT representative lists (`q in {11, 13, 17, 19, 23}`)

### Notes on submission scope, Issue #86, own superseded rows (Rule 3), and staged submission (Rule 7)

- **Staged submission:** This is Package 3 of 3 from our Phase 8 coset-lift / blocking-set grid series, intended to be submitted after Packages 1 (pilot) and 2 have completed their automated checks and review.
- **Issue #86 (`CITED` rows):** 5 cells in this package currently have `CITED` entries at the minimum in `ca_frame.csv`: `(3, 27, 22)` (`17700 < 19327`), `(3, 27, 23)` (`18325 < 19524`), `(3, 27, 24)` (`19050 < 19631`), `(4, 18, 15)` (`80640 < 83514`), and `(4, 25, 22)` (`381938 < 390619`).
- **Own previous rows superseded (17 of 22 cells: 16 from PR #91 + 1 from PR #88):**
  - 16 Coset-lift rows from PR `#91` are strictly improved: `(3, 11, 9)`, `(3, 13, 11)`, `(3, 15, 13)`, `(3, 21, 19)`, `(3, 27, 21)`, `(4, 11, 9)`, `(4, 13, 11)`, `(4, 15, 13)`, `(4, 18, 14)`, `(4, 19, 17)`, `(4, 21, 19)`, `(4, 27, 20)`, `(5, 11, 9)`, `(5, 13, 11)`, `(5, 15, 13)`, `(6, 11, 9)`.
  - 1 PGL(2,19)-orbit row (`k = 29`) from PR `#88` is strictly improved at `k = 27`: `(3, 27, 20)` (`17125 < 17670`).
  - Rationale: These 17 replacements arise from separate Phase-8 constructions (Baer-subplane packings, the `F_2`-trace-Baer hybrid in `BG(2, q)`, and Redei-type blocking-set classes without full horizontal lines) rather than incremental re-tuning of the earlier CP-SAT lists from PR `#91`.
- **AI disclosure:** `AI tools used: yes` (details in `HOW.md`).
- **Repository hygiene:** Only `submissions/<slug>/` (`claims.csv`, `HOW.md`, and the 22 `.txt` arrays) is added; no other repository files are modified.
