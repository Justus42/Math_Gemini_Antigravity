Name: Justus Jeserigk
Email: j.jeserigk.dev@outlook.de
Affiliation: Independent researcher
ORCID: 

<!-- Beschreibung von ca-tools #145 nach dem Ersatz (01.12.2026, von Justus eingesetzt). -->

### Summary

Updated on 2026-12-01 (replaces the first version of this pull request, as agreed in the comments): this pull request names one covering array in `external.csv`, `CA(1294336; 5, 18, 16)`, smaller than the table of `chrispbsmolen/ca-tools` at commit `26d8de811e29504801aa681c966da59b19d35be5` (`table/ca_frame.csv`: `1419855` at `(5, 18, 16)`, difference `125519`). The first version named `CA(1359872; 5, 18, 16)` from a longer list; it is withdrawn.

The array is 55,345,152 bytes as text (52.78 MiB), above the 50 MiB limit per file, so it is kept as the attachment of a GitHub release of our repository:
`https://github.com/Justus42/covering-arrays-theory/releases/download/p8-pilot-lin316-2026-12/CA_1294336_5_18_16.zip::CA_1294336_5_18_16.txt`, SHA-256 of the canonical form `fdccb49f04a7d3a615720bdc004e28d35245b918aec3e6c54222fb886ada3118`. The attachment was fetched again without login with `download` and `canonicalize_stream` from `tools/external_array.py` and gave the same hash.

### Notes

- Construction: the coset lift of our merged submission `jeserigk-phase8-pkg3-2026-11` (refinement of CKRS Lemma 3.3 over the Bush OA in `GF(16)`), with a deterministic `F_4`-linear representative list (cone over a Baer subplane), `m = 316 = q^2 + q*sqrt(q) - sqrt(q)` for `v = 16`, `t = 5`. No search.
- `builds_on`: `oa-bush1952;fuse-ckrs2010;polychrome-bai2026;pgl-s2026` (no `new` entry, as requested; the method is the one of `jeserigk-ckrs-coset-2026-11`, without a novelty claim).
- Checked exhaustively before submission with `ca_verify`, the separate Python verifier `verify_independent.py` (in six parts of the column sets) and the C counter `zaehler.c`, each with a failing negative control (last row deleted).
- AI tools were used (Gemini, Claude, Codex, Antigravity); `HOW.md` says so.
