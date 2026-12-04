Name: Justus Jeserigk
Email: j.jeserigk.dev@outlook.de
Affiliation: Independent researcher
ORCID: 

### Summary

This pull request adds two covering arrays with `k = q + 2` and `v = q` (`q = 16, 25`) via `external.csv`, each smaller than the table of `chrispbsmolen/ca-tools` at commit `35de174ce89b4c3ab5991b08f1dea1a899a9fa0d`:

| cell | N | table | source |
| --- | ---: | ---: | --- |
| `(6, 18, 16)` | 20709376 | 24137567 | `table/ca_frame.csv` (Bush `GF(17)` fuse) |
| `(5, 27, 25)` | 11640625 | 14348903 | `table/ca_frame.csv` (Bush `GF(27)` fuse) |

Both files exceed the 50 MiB per-file limit (`844.50 MiB` and `779.41 MiB` as plain text), so they are kept as attachments of GitHub release `lin2d-extern-2026-12` of our repository:
- `https://github.com/Justus42/covering-arrays-theory/releases/download/lin2d-extern-2026-12/CA_20709376_6_18_16.zip::CA_20709376_6_18_16.txt` (member SHA-256 `d3434f138db8aaf300de6fa2a026fdb2014c84c93d8fee3358c6b76d70972f93`, zip `228,955,071` bytes SHA-256 `7662b44c3ce001369255b023356c17d3828a209f5f539ac5bc7b9fe095591d71`)
- `https://github.com/Justus42/covering-arrays-theory/releases/download/lin2d-extern-2026-12/CA_11640625_5_27_25.zip::CA_11640625_5_27_25.txt` (member SHA-256 `5603a35e39af6e9da895b05c52d57d802a9621165a801d952f7fece167f14726`, zip `225,769,990` bytes SHA-256 `4518dc02512d2174858684130d5f96ca934f484e1fa68f35e34ef6cf15dfa6da`)

In `ca-tools`, both arrays fit the exact `ca_count` plan (1 shard, 4 threads, `<= 2.25 GiB` RAM; plan: exact via `ca_count` in `certificate-check.yml`, not `SCREENED`).

### Notes

- Construction: the coset lift of our merged submissions `jeserigk-qplus2-t5-2026-12` (#145) and `jeserigk-lin2d-2026-12` (#150), with deterministic `F_s`-linear representative lists (cone over a Baer subplane, `m = q^2 + q*sqrt(q) - sqrt(q)` = `316` for `q = 16`, `745` for `q = 25`). No search. A general proof is linked in `HOW.md`.
- `builds_on`: `oa-bush1952;fuse-ckrs2010;polychrome-bai2026;pgl-s2026` (no `new` entry; no novelty claimed for the method).
- Checked exhaustively across all column sets before submission with `ca_count` (`ca-tools @ 35de174`, POS and NEG) and on the full arrays (POS) plus column slices (NEG, `k = 8` / `k = 7`) with `zaehler.c`.
- De-duplicated versions of 14 earlier cells (2–27 rows fewer each) available on request.
- AI tools were used (Gemini, Antigravity, Claude, Codex); `HOW.md` says so.
