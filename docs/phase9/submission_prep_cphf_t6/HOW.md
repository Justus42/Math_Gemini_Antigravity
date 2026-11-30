Construction: two-row covering perfect hash families CPHF(2; k, q, 6) in the affine (Sherwood) form, expanded by the rule of Sherwood, Martirosyan and Colbourn (2006, `cphf-smc2006`) to covering arrays CA(2q^6 - q; 6, k, q). The construction follows the pattern of Bai's Theorem 3.2 (paper B, "Two-row covering perfect hash families from Singer cycles, and upper bounds for their length", `singer-cphf-bai2026`), carried from strength four to strength six with other parameters found by search: row 1 consists of two orbits of a symmetric power of a Singer cycle of PG(1, q), row 2 of two orbits of a cyclic group of order q + 1 in the two hyperplanes of a pencil (at strength four, two conics in a pencil of planes). A few 6-sets of type 3 + 3 stay uncovered, and a minimum set of columns meeting all of them is deleted, as Bai does for his strength-six families (paper B, Section 6).

Relation to Bai's strength-six families. Bai's CPHF(2; 19, 11, 6) and CPHF(2; 26, 17, 6) (`submissions/bai-xundi-2026-11-cphf/`, table rows (6, 19, 11) = 3543111 and (6, 26, 17) = 48275121) are described there as the strength-six analogue of his two-orbit Singer family T(rho, tau), that is, the pattern of his Theorem 6.2 with Singer orbits in both rows. They are not members of our parametrization and not obtained from ours by deleting columns: in every member of our parametrization the two orbits of row 2 lie in two hyperplanes, q + 1 points each, so any 19 of the 24 columns (q = 11) leave at least 10 points of row 2 in one hyperplane, and any 26 of the 36 columns (q = 17) at least 13; in Bai's families no hyperplane holds more than 8 (q = 11) or 9 (q = 17) points of either row. This count is unchanged by a change of basis in a row, by scaling single vectors and by permuting columns, and deleting columns can only lower it (computed with `scripts/pruefer/cphf_hyperebenen_invariante.py` at the pinned commit). Our families therefore differ from Bai's in row 2.

The two families (q prime, K = GF(q^2) = GF(q)[i] / (i^2 - p0), zeta a primitive element of K, eta = zeta^(q-1) of order q + 1; coordinates in the basis 1, i):
- Row 1, 2q + 2 columns: orbit A, w = zeta^j for j = 0..q, vector (w^5, w^(4+q), w^(3+2q)) in K^3 = GF(q)^6 (points of a normal rational curve, the fifth symmetric power of a Singer cycle of PG(1, q)); orbit B, the same with the three components multiplied by (g1, g2, 1).
- Row 2: orbit A, u = eta^j, vector (u^2, u, 1, 0); orbit B, u = eta^(m2 j), vector (alpha u^2, beta u, 0, 1) (two orbits of a cyclic group of order q + 1 in the two hyperplanes of a pencil of PG(5, q)).
- q = 11 (i^2 = 2, zeta = 2 + i): g1 = 6 + i, g2 = 3 + 2i, alpha = 5 + 2i, beta = 1 + 5i, m2 = 1; columns 0, 2, 17, 19 deleted, k = 20.
- q = 17 (i^2 = 3, zeta = 3 + i): g1 = 15 + i, g2 = 12 + 5i, alpha = 6 + 10i, beta = 1 + 14i, m2 = 1; columns 0, 2, 4, 6, 8, 10, 12, 14, 16 deleted, k = 27.
- Affine form: in each row the vectors avoid a hyperplane h_r; a fixed invertible change of basis with first row h_r and scaling of each vector to first coordinate 1 keep linear independence in that row, so the family stays a CPHF and gives N = 2(q^6 - q) + q.

The twist parameters were found by computer search: for q = 11 exhaustively over all parameters up to the equivalences used in the search, for q = 17 over one slice of the parameters (equal norm) only. The deleted columns form a minimum set meeting all uncovered 6-sets, which are all of type 3 + 3.

This submission consists of 2 families. Each gives a covering array with one column more than the two-row family of Bai at the same N, and smaller than the table at commit `ed85c95de881f8c8766b776c35cea578df5d0eb6` for that number of columns:
- CPHF(2; 20, 11, 6) gives CA(3543111; 6, 20, 11); table at k = 20: 5300031 (row k = 21); Bai's CPHF(2; 19, 11, 6) gives the same N with 19 columns.
- CPHF(2; 27, 17, 6) gives CA(48275121; 6, 27, 17); table at k = 27: 72412673; Bai's CPHF(2; 26, 17, 6) gives the same N with 26 columns.

Checked against `ca_table.csv.gz`, `ca_frame.csv` and `derived.csv` at that commit (these files are unchanged up to commit `7f522b458093adc09eda22310bd6a417fa0a7f74` of 30 November), against the pull requests open on 29 November (#98 to #101) and those not yet merged when read on 30 November (#116 to #121); none has a row with t = 6 and v = 11 or 17. Also checked against the open issues #85 and #86, read on 29 November (#86 lists sizes the table can only cite; both previous bests above are CITED). No claim of priority or of an improved asymptotic is made; the statements apply to these two cells.

Built from: nothing as starting arrays or ingredients. Published foundations:
- Sherwood, Martirosyan and Colbourn (2006, `cphf-smc2006`): covering perfect hash families and the affine expansion.
- Bai (2026, `singer-cphf-bai2026`, paper B, version 2 of 8 November 2026, read in the alphaXiv text; version 1 is doi:10.5281/zenodo.23787053): the two-row construction with Singer orbits in row 1 and a pencil in row 2 (Theorem 3.2, strength four), whose pattern we use at strength six, and the deletion of a minimum set of columns at strength six (Section 6, Section 7.2).

Program: Repository https://github.com/Justus42/covering-arrays-theory pinned at commit `d8020da938313adafc5c09a1682d2c61f60e0809` (C and Python 3 standard library). No code files are included in this submission folder.
- Families with parameters and both rows before the change of basis: https://github.com/Justus42/covering-arrays-theory/blob/d8020da938313adafc5c09a1682d2c61f60e0809/data/phase9_cphf_t6/cphf_q11_k20_punc.json and https://github.com/Justus42/covering-arrays-theory/blob/d8020da938313adafc5c09a1682d2c61f60e0809/data/phase9_cphf_t6/cphf_q17_k27_punc.json
- Rows from the parameters (`build_parametric_rows`) and our Python check: https://github.com/Justus42/covering-arrays-theory/blob/d8020da938313adafc5c09a1682d2c61f60e0809/scripts/phase9_cphf_t6_check.py
- Our separate C check (no code shared with the search): https://github.com/Justus42/covering-arrays-theory/blob/d8020da938313adafc5c09a1682d2c61f60e0809/scripts/phase9_cphf_t6_verify.c
- Search program: https://github.com/Justus42/covering-arrays-theory/blob/d8020da938313adafc5c09a1682d2c61f60e0809/scripts/phase9_t6_pencil_scan.c
- Conversion to the affine form and to this file format: https://github.com/Justus42/covering-arrays-theory/blob/d8020da938313adafc5c09a1682d2c61f60e0809/scripts/phase9_cphf_t6_to_catools.py

Exact regeneration (in the repository at the pinned commit):
- `python3 scripts/phase9_cphf_t6_to_catools.py data/phase9_cphf_t6/cphf_q11_k20_punc.json CPHF_2_20_11_6.txt --rebuild-check`
- `python3 scripts/phase9_cphf_t6_to_catools.py data/phase9_cphf_t6/cphf_q17_k27_punc.json CPHF_2_27_17_6.txt --rebuild-check`

`--rebuild-check` builds both rows again from the five parameters, deletes the listed columns and compares with the stored rows (equal for both families). The output files are byte-identical to the ones in this folder.

Documentation at the pinned commit:
- Search and checks: https://github.com/Justus42/covering-arrays-theory/blob/d8020da938313adafc5c09a1682d2c61f60e0809/docs/phase9/CPHF_T6_PENCIL_OPTIONB_REPORT.md (q = 11) and https://github.com/Justus42/covering-arrays-theory/blob/d8020da938313adafc5c09a1682d2c61f60e0809/docs/phase9/CPHF_T6_PENCIL_OPTION1_Q17_Q19.md (q = 17)

AI tools used: yes
Extent of AI use: The search, the programs, the checks and the text of this submission were produced by AI systems (Gemini, Antigravity and Claude; the description and the literature comparison were checked by Claude in a separate session). The submitter has no formal training in combinatorics. He directed the project, approved each step, and takes responsibility for the submission.

Verification: Each family was checked on all 6-sets of columns by three programs: `tools/cphf/cphfcheck.c` of this repository at commit `2be5ad698b2d84eed71d9bd1839c5d32d7153664` (modes full and auto, 0 uncovered), our C check `phase9_cphf_t6_verify.c` and our Python check `phase9_cphf_t6_check.py` at the pinned commit (both by rank over GF(q), 0 uncovered). Negative controls fail: in `cphfcheck` (row 2 replaced by row 1; the first entry of row 1 replaced by the second), in the C check (a duplicated column; a zero column) and in the Python check (a duplicated column). `tools/check_certificates.py` passes both claims locally, with array SHA-256 `2db2ad30a967bb9ce52b2e8be1885cc2b54a47da94c41d8009dc0889d567da99` (CA(3543111; 6, 20, 11)) and `858683b2d49bd8472fe7bcc6ba5746e9bd66d14fe2659a1b1f13361794f92cf2` (CA(48275121; 6, 27, 17)) from `cphfcheck expand ... affine`. The expanded arrays themselves were not checked with `ca_verify` (too large for our machine). The chain family -> affine form -> array (the same conversion script and `cphfcheck expand ... affine`) was checked end to end on two small families of the same construction, CA(31245; 6, 12, 5) and CA(235291; 6, 16, 7), with `ca_verify` and `verify_independent.py`, positive and negative (last run removed).

Open items:
- That Bai's strength-six families follow the pattern of his Theorem 6.2 is taken from their description in this repository; we checked only that they are not members of our parametrization (hyperplane count above).
- The literature check is not exhaustive.

Submitter: Justus Jeserigk, Independent researcher (j.jeserigk.dev@outlook.de). Released under CC BY 4.0.
