Name: Justus Jeserigk
Email: <durch Justus vor Einreichung bestaetigen — gleicher oeffentlicher Dev-Alias wie PR #88>
Affiliation: Independent researcher
ORCID: 

### Summary (Package 1 of 3 — Pilot)

This pull request submits 3 deterministic covering arrays (`143.11 MiB` total, each file `<= 50 MiB`), all strictly smaller than `chrispbsmolen/ca-tools` at commit `2be5ad698b2d84eed71d9bd1839c5d32d7153664` (`2026-11-29T05:56:48Z`):

| Cell `(t, k, v)` | Submitted `N` | Table `N` (`2be5ad6`) | Table tier | Delta | Construction |
| --- | ---: | ---: | --- | ---: | --- |
| `(4, 29, 24)` | `672867` | `707271` | `CITED` / `VERIFIED` | `-34404` | Cubic `F_3`-trace blocking-set grid (`GF(27)`, `m = 923`, deterministic) |
| `(4, 29, 25)` | `691092` | `707273` | `CITED` / `VERIFIED` | `-16181` | Cubic `F_3`-trace blocking-set grid (`GF(27)`, `m = 948`, deterministic) |
| `(5, 18, 14)` | `1220608` | `1419851` | `CITED` / `VERIFIED` | `-199243` | Baer-subplane grid v3 (`GF(16)`, `m = 298`, deterministic) |

### Notes on submission scope, Issue #86, and staged submission (Rule 7)

- **Staged submission (pilot):** This is Package 1 of 3 from our Phase 8 coset-lift / blocking-set grid series (30 arrays total, split across 3 packages under the 200 MiB submission cap). Package 1 is submitted first as a pilot to confirm `Contact details`, `Consistency`, and automated check feedback before opening Packages 2 and 3.
- **Issue #86 (`CITED` rows):** All 3 cells in this package currently have `CITED` entries at the minimum in `ca_frame.csv` (alongside `VERIFIED` Bush-fusion rows in `ca_table.csv.gz`); these explicit arrays strictly improve all 3.
- **Own previous rows (PR #88/#91):** None of the 3 cells in Package 1 supersede our own earlier submissions.
- **AI disclosure:** `AI tools used: yes` (details in `HOW.md`).
- **Repository hygiene:** Only `submissions/<slug>/` (`claims.csv`, `HOW.md`, and the 3 `.txt` arrays) is added; no other repository files are modified.
