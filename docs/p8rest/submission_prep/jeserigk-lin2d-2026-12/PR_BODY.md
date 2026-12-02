Name: Justus Jeserigk
Email: j.jeserigk.dev@outlook.de
Affiliation: Independent researcher
ORCID: 

### Summary

This pull request adds seven covering arrays with `k = q + 2` and `v = q` for `q = 9, 16, 25`, each smaller than the table of `chrispbsmolen/ca-tools` at commit `b6af22138d3803d461559014b55ba3272ad9b05e`:

| cell | N | table |
| --- | ---: | ---: |
| `(3, 11, 9)` | 945 | 972 |
| `(4, 11, 9)` | 8505 | 8748 |
| `(5, 11, 9)` | 76545 | 78732 |
| `(6, 11, 9)` | 688905 | 708588 |
| `(4, 18, 16)` | 80896 | 83519 |
| `(3, 27, 25)` | 18625 | 19679 |
| `(4, 27, 25)` | 465625 | 494375 |

Five of them replace entries of our own earlier submissions. All files are below 50 MiB (largest 31.18 MiB).

### Notes

- Construction: the coset lift of `jeserigk-qplus2-t5-2026-12` (same method, same representative-list family: `F_s`-linear lists, cone over a Baer subplane, `m = q^2 + q*sqrt(q) - sqrt(q)`). No search. A general proof that the lists satisfy the sufficient condition is linked in `HOW.md`.
- `builds_on`: `oa-bush1952;fuse-ckrs2010;polychrome-bai2026;pgl-s2026` (no `new` entry; no novelty claimed for the method).
- Checked exhaustively before submission with `ca_verify`, the separate Python verifier `verify_independent.py` and the C counter `zaehler.c`, each with a failing negative control (last row deleted).
- AI tools were used (Gemini, Claude, Codex, Antigravity); `HOW.md` says so.
