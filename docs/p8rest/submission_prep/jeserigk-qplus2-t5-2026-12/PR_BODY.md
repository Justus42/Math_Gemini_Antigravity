Name: Justus Jeserigk
Email: j.jeserigk.dev@outlook.de
Affiliation: Independent researcher
ORCID: 

<!-- ENTWURF. Erst mit Freigabe von Justus und Checkliste 2a-2e am Tag der Meldung. Tabellen-Commit am Tag neu eintragen. -->

### Summary

This pull request names one covering array in `external.csv`, `CA(1359872; 5, 18, 16)`, smaller than the table of `chrispbsmolen/ca-tools` at commit `5b033514c40862e9c13f50920c1d2e1327c23df5` (`table/ca_frame.csv`: `1419855` at `(5, 18, 16)`, difference `59983`).

The array is 58,195,968 bytes as text (55.50 MiB), above the 50 MiB limit per file, so it is kept as the attachment of a GitHub release of our repository:
`https://github.com/Justus42/covering-arrays-theory/releases/download/p8-pilot-2026-12/CA_1359872_5_18_16.zip::CA_1359872_5_18_16.txt`, SHA-256 of the canonical form `78a54efeca901232b8147c79d7ac0cac65e2ff7d1ed7d003e31d23443fd03837`. As far as we can see, this is the first `external.csv` submission with a GitHub release instead of Zenodo. <!-- OFFEN bis zum Upload (Schritt 4): Satz erst einsetzen, wenn --fetch den Hash bestaetigt hat: The attachment was fetched again without login with `python3 tools/external_array.py --fetch LOCATION SHA256 OUT` and gave the same hash. -->

### Notes

- Construction: the coset lift of our merged submission `jeserigk-phase8-pkg3-2026-11` (refinement of CKRS Lemma 3.3 over the Bush OA in `GF(16)`), with the deterministic trace-Baer hybrid representative list `m = 332` for `v = 16`, `t = 5`. No search.
- `builds_on`: `oa-bush1952;fuse-ckrs2010;polychrome-bai2026;pgl-s2026;new <link>`. The `new` link points to the description of the method (sufficient condition on the representative table) at a fixed commit, not to a run log. `tools/method_review.py` run locally gave no hint of a known method; we understand that the claim waits for the label `method-confirmed`.
- Checked exhaustively before submission with `ca_verify`, the separate Python verifier `verify_independent.py` and the C counter `zaehler.c`, each with a failing negative control (last row deleted).
- AI tools were used (Gemini, Claude, Antigravity); `HOW.md` says so.
