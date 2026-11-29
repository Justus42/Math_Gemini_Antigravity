Name: Justus Jeserigk
Email: j.jeserigk.dev@outlook.de
Affiliation: Independent researcher
ORCID: 

### Summary (Package 3 of 3)

This pull request submits 22 covering arrays (`117.40 MiB` total, each file `<= 50 MiB`), all smaller than the table at commit `f5af2d98cc3305c56a100a8aa3c006a5ad91bf27` (`2026-11-29T17:32:38Z`):
- 11 deterministic Baer-v3 arrays (`q in {9, 16, 25}`)
- 1 deterministic trace-Baer hybrid array (`q = 16, v = 15, t = 4`)
- 10 deterministic lifts from 5 fixed Redei-type blocking-set / CP-SAT representative lists (`q in {11, 13, 17, 19, 23}`)

### Notes on submission scope, Issue #86, and own superseded rows

- **Earlier packages:** This is Package 3 of 3 from our Phase 8 coset-lift / blocking-set grid series. Package 1 was merged as #101; Package 2 was submitted as #111.
- **Sitjar line:** `HOW.md` and `builds_on` name Sitjar (`pgl-s2026`, coset-union framework of Lemma 1) for all 22 arrays. In the merged Package 1 (#101) this reference is missing; Package 2 (#111) names it in `HOW.md`.
- **Issue #86 (`CITED` rows):** 5 cells in this package currently have `CITED` entries at the minimum in `ca_frame.csv`: `(3, 27, 22)` (`17700 < 19327`), `(3, 27, 23)` (`18325 < 19524`), `(3, 27, 24)` (`19050 < 19631`), `(4, 18, 15)` (`80640 < 83514`), and `(4, 25, 22)` (`381938 < 390619`).
- **Own previous rows superseded (17 of 22 cells: 16 from PR #91 + 1 from PR #88):** 8 of the 17 replacing arrays come from the Baer-subplane grid (version v3, no search); 9 come from CP-SAT representative lists computed in Phase 8 in a different class than the PR `#91` lists (blocking-set classes without a full horizontal line: Redei-class packing for `q = 11, 13, 17`, line pairs through a common point for `q = 19`). The PR `#91` lists were CP-SAT strength-2 lists without this class restriction (for example `m = 175` against `m = 170` at `q = 11`). The trace-Baer hybrid replaces none of our own rows.

| `t` | `k` | `v` | old `N` | old row from | Phase-8 `N` | Delta | Phase-8 construction |
|---:|---:|---:|---:|---|---:|---:|---|
| 3 | 11 | 9 | 1044 | PR `#91` | 972 | -72 | Baer-v3 grid, `q = 9` |
| 3 | 13 | 11 | 1925 | PR `#91` | 1870 | -55 | CP-SAT list, Redei-class packing, `q = 11` |
| 3 | 15 | 13 | 3211 | PR `#91` | 3094 | -117 | CP-SAT list, Redei-class packing, `q = 13` |
| 3 | 21 | 19 | 10108 | PR `#91` | 9747 | -361 | CP-SAT list, line pairs through a common point, `q = 19` |
| 3 | 27 | 20 | 17670 | PR `#88` (`k = 29`) | 17125 | -545 | Baer-v3 grid, `q = 25` |
| 3 | 27 | 21 | 19025 | PR `#91` | 17250 | -1775 | Baer-v3 grid, `q = 25` |
| 4 | 11 | 9 | 9396 | PR `#91` | 8748 | -648 | Baer-v3 grid, `q = 9` |
| 4 | 13 | 11 | 21175 | PR `#91` | 20570 | -605 | CP-SAT list, Redei-class packing, `q = 11` |
| 4 | 15 | 13 | 41743 | PR `#91` | 40222 | -1521 | CP-SAT list, Redei-class packing, `q = 13` |
| 4 | 18 | 14 | 82432 | PR `#91` | 76288 | -6144 | Baer-v3 grid, `q = 16` |
| 4 | 19 | 17 | 122825 | PR `#91` | 119068 | -3757 | CP-SAT list, Redei-class packing, `q = 17` |
| 4 | 21 | 19 | 192052 | PR `#91` | 185193 | -6859 | CP-SAT list, line pairs through a common point, `q = 19` |
| 4 | 27 | 20 | 456250 | PR `#91` | 428125 | -28125 | Baer-v3 grid, `q = 25` |
| 5 | 11 | 9 | 84564 | PR `#91` | 78732 | -5832 | Baer-v3 grid, `q = 9` |
| 5 | 13 | 11 | 232925 | PR `#91` | 226270 | -6655 | CP-SAT list, Redei-class packing, `q = 11` |
| 5 | 15 | 13 | 542659 | PR `#91` | 522886 | -19773 | CP-SAT list, Redei-class packing, `q = 13` |
| 6 | 11 | 9 | 761076 | PR `#91` | 708588 | -52488 | Baer-v3 grid, `q = 9` |

- **AI disclosure:** `AI tools used: yes` (details in `HOW.md`).
- **Repository hygiene:** Only `submissions/<slug>/` (`claims.csv`, `HOW.md`, and the 22 `.txt` arrays) is added; no other repository files are modified.
