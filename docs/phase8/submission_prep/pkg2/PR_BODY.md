Name: Justus Jeserigk
Email: <durch Justus vor Einreichung bestaetigen — gleicher oeffentlicher Dev-Alias wie PR #88>
Affiliation: Independent researcher
ORCID: 

### Summary (Package 2 of 3)

This pull request submits 5 deterministic covering arrays for `q = 25, t = 4, k = 27, v in {21..25}` (`149.69 MiB` total, each file `<= 50 MiB`), all strictly smaller than `chrispbsmolen/ca-tools` at commit `2be5ad698b2d84eed71d9bd1839c5d32d7153664` (`2026-11-29T05:56:48Z`):

| Cell `(t, k, v)` | Submitted `N` | Table `N` (`2be5ad6`) | Table tier | Delta | Construction |
| --- | ---: | ---: | --- | ---: | --- |
| `(4, 27, 21)` | `431250` | `523044` | `VERIFIED` | `-91794` | Baer-subplane grid v3 (`GF(25)`, `m = 690`, deterministic) |
| `(4, 27, 22)` | `442500` | `531431` | `CITED` / `VERIFIED` | `-88931` | Baer-subplane grid v3 (`GF(25)`, `m = 708`, deterministic) |
| `(4, 27, 23)` | `458125` | `531433` | `CITED` / `VERIFIED` | `-73308` | Baer-subplane grid v3 (`GF(25)`, `m = 733`, deterministic) |
| `(4, 27, 24)` | `476250` | `531435` | `CITED` / `VERIFIED` | `-55185` | Baer-subplane grid v3 (`GF(25)`, `m = 762`, deterministic) |
| `(4, 27, 25)` | `494375` | `531437` | `CITED` / `VERIFIED` | `-37062` | Baer-subplane grid v3 (`GF(25)`, `m = 791`, deterministic) |

### Notes on submission scope, Issue #86, and staged submission (Rule 7)

- **Staged submission:** This is Package 2 of 3 from our Phase 8 coset-lift / blocking-set grid series, intended to be submitted after Package 1 (pilot) has completed its automated checks and review.
- **Issue #86 (`CITED` rows):** 4 of the 5 cells (`(4, 27, 22..25)`) currently have `CITED` entries at the minimum in `ca_frame.csv` (alongside `VERIFIED` rows in `ca_table.csv.gz`); all 5 cells are strictly improved.
- **Own previous rows (PR #88/#91):** None of the 5 cells in Package 2 supersede our own earlier submissions.
- **AI disclosure:** `AI tools used: yes` (details in `HOW.md`).
- **Repository hygiene:** Only `submissions/<slug>/` (`claims.csv`, `HOW.md`, and the 5 `.txt` arrays) is added; no other repository files are modified.
