Name: Justus Jeserigk
Email: j.jeserigk.dev@outlook.de
Affiliation: Independent researcher
ORCID: 

### Summary

This pull request submits 13 covering arrays (77,998,308 bytes in total, each file at most 50 MiB), all smaller than the table of `chrispbsmolen/ca-tools` at commit `cdd9d91963f9f8829518b53d820b9833dc20f7a8` (smallest `N` at the same `t` and `v` and any `k' >= k`):

| Cell `(t, k, v)` | `N` | Table `N` (`cdd9d91`) | Difference | Construction |
| --- | ---: | ---: | ---: | --- |
| `(4, 10, 7)` | `4249` | `4459` | `210` | coset lift, three extra columns |
| `(4, 12, 9)` | `11871` | `12393` | `522` | coset lift, three extra columns |
| `(4, 14, 11)` | `26587` | `27544` | `957` | coset lift, three extra columns |
| `(4, 16, 13)` | `52338` | `54925` | `2587` | coset lift, three extra columns |
| `(5, 10, 7)` | `29743` | `31213` | `1470` | coset lift, three extra columns |
| `(5, 11, 8)` | `58496` | `61440` | `2944` | coset lift, three extra columns |
| `(5, 12, 9)` | `106839` | `111537` | `4698` | coset lift, three extra columns |
| `(5, 14, 11)` | `292457` | `307461` | `15004` | coset lift, three extra columns |
| `(5, 16, 13)` | `680394` | `714025` | `33631` | coset lift, three extra columns |
| `(6, 10, 7)` | `208201` | `218491` | `10290` | coset lift, three extra columns |
| `(6, 11, 8)` | `467968` | `491520` | `23552` | coset lift, three extra columns |
| `(6, 12, 9)` | `961551` | `1003833` | `42282` | coset lift, three extra columns |
| `(4, 11, 8)` | `7056` | `7680` | `624` | Bai's two-new-columns construction (polychrome-bai2026, Thm. 6.2), post-optimized |

### Notes

- Checked today (2026-12-01) against the table at `cdd9d91` and the open pull requests (#132, #136, #138–#141): none has a smaller or equal value at any of the 13 cells.
- Every array was checked exhaustively over all `t`-sets of columns by three programs (`ca_verify`, a separate Python verifier, a separate C counter), each with a negative control; all 13 files were regenerated today from the pinned commit and match their recorded SHA-256.

- `HOW.md` describes both constructions. The twelve coset-lift arrays are claimed as individual arrays, each checked exhaustively by three programs; no general theorem is claimed.
- `builds_on` of the coset-lift rows uses `new` with a link to the method note at a fixed commit of our repository.
- AI tools used: yes (details in `HOW.md`).
- Only `submissions/jeserigk-qplus3-2026-12/` is added (`claims.csv`, `HOW.md`, 13 array files).
