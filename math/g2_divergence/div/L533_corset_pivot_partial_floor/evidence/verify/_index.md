---
name: g2_divergence/div/L533_corset_pivot_partial_floor/evidence/verify
desc: |
  Independent second-route attack on the complete L533 corset-pivot row.
tags: []
sources: []
created: 2026-07-27T15:17:25Z
updated: 2026-07-27T15:17:25Z
---

# g2_divergence/div/L533_corset_pivot_partial_floor/evidence/verify

[[g2_divergence/div/L533_corset_pivot_partial_floor/evidence/_index|..]]

[[g2_divergence/div/L533_corset_pivot_partial_floor/evidence/verify/main.py|main.py]]: Exact tail and suppression identities, exhaustive all-floor block censuses, the three certified C(a) caps, hover-ledger arithmetic, fixed-slope fences, and orbit channel envelopes.

***

**Provenance.** Adopted byte-for-byte from the isolated fresh-context
verifier's delivered `independent_check.py` for the whole row frozen at commit
`ad19553d879e3e6fa09c922a75dd2da959ef9a69`.  The checker itself is unedited;
only this claim-local index and path provide its durable corpus home.

**Disposition.** The verifier verdict is refutation-failed and the report passed; the consumed premises L343(a) and L343(c) stand at tier 1 by the same filing's preceding grade (the adopted leg independently re-derives L343(b)'s exact constant), so the whole row holds at tier 1.

**Running it.** From this directory run `python main.py --quick` and `python main.py`.  The script uses exact
integer or rational arithmetic on every verdict-bearing comparison, states its
finite domain at runtime, and exits nonzero on a detected falsifier.
