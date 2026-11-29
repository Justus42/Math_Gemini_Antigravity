Title: Add submission jeserigk-phase9b-cphf-t6-2026-11 (2 CPHF certificates, t = 6)

Name: Justus Jeserigk
Email: j.jeserigk.dev@outlook.de
Affiliation: Independent researcher
ORCID: 

This adds `submissions/jeserigk-phase9b-cphf-t6-2026-11/`: `certificates.csv`, two family files and `HOW.md`. Nothing outside that folder changes.

| family | array | at the same N | table at commit 2be5ad6 for this k |
| --- | --- | --- | --- |
| CPHF(2; 20, 11, 6) | CA(3543111; 6, 20, 11) | one column more than CPHF(2; 19, 11, 6) (Bai, paper B) | 5300031 (row k = 21, CITED) |
| CPHF(2; 27, 17, 6) | CA(48275121; 6, 27, 17) | one column more than CPHF(2; 26, 17, 6) (Bai, paper B) | 72412673 (CITED) |

Construction: the strength-six analogue of Bai's two-row construction (paper B, `singer-cphf-bai2026`, Theorem 3.2 and Section 6), with other twist parameters and fewer deleted columns; affine expansion of Sherwood, Martirosyan and Colbourn (`cphf-smc2006`). Details, parameters and regeneration commands are in `HOW.md`.

Checks run locally: `tools/cphf/cphfcheck.c` (full and auto, 0 uncovered, negative controls fail), two programs of our own over all 6-sets, and `tools/check_certificates.py` on this folder (light and exact: every claim passed, both families estimated at well under one core-second).

AI tools used: yes (Gemini, Antigravity, Claude); see `HOW.md`.
