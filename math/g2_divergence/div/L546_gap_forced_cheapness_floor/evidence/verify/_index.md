---
name: g2_divergence/div/L546_gap_forced_cheapness_floor/evidence/verify
desc: |
  Independent second-route attack on the complete L546 returned-window row.
tags: []
sources: []
created: 2026-07-27T15:17:25Z
updated: 2026-07-27T15:17:25Z
---

# g2_divergence/div/L546_gap_forced_cheapness_floor/evidence/verify

[[g2_divergence/div/L546_gap_forced_cheapness_floor/evidence/_index|..]]

[[g2_divergence/div/L546_gap_forced_cheapness_floor/evidence/verify/main.py|main.py]]:
Cross-multiplied identities on exhaustive returned windows, a word-first
cross-census, coefficient and logarithm certificates, exact floor comparisons,
and every finite-census disclosure.

***

**Provenance.** Adopted byte-for-byte from the isolated fresh-context
verifier's delivered `independent_check.py` for the whole row frozen at commit
`ad19553d879e3e6fa09c922a75dd2da959ef9a69`.  The checker itself is unedited;
only this claim-local index and path provide its durable corpus home.

**Disposition.** The verifier verdict is refutation-failed and the report
passed; L546 remains tier 0 because clause (c) consumes tier-0 L341(iv)/(vi).

**Running it.** From this directory run `python main.py --quick`,
`python main.py`, and the level-23 census `python main.py --full`.  The
script uses exact integer or rational arithmetic on every verdict-bearing
comparison, states its finite domain at runtime, and exits nonzero on a
detected falsifier.
