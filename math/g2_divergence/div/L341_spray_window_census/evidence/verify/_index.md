---
name: g2_divergence/div/L341_spray_window_census/evidence/verify
desc: |
  Independent second-route attack on the whole L341 spray-window census row.
tags: []
sources: []
created: 2026-07-27T00:00:00Z
updated: 2026-07-27T00:00:00Z
---

# g2_divergence/div/L341_spray_window_census/evidence/verify

[[g2_divergence/div/L341_spray_window_census/evidence/_index|..]]

[[g2_divergence/div/L341_spray_window_census/evidence/verify/main.py|main.py]]: Backward 3-adic preimage census cross-checked against a forward walk, exact integer brackets for the drift constants, and confinement and offset histograms over the recorded domain.

***

**Provenance.** Adopted byte-for-byte from the isolated fresh-context
verifier's delivered `independent_check.py` for the whole row frozen at commit
`ad19553d879e3e6fa09c922a75dd2da959ef9a69`.  The checker itself is unedited;
only this claim-local index and path provide its durable corpus home.

**Disposition.** The verifier verdict is refutation-failed and the report passed, but the row stays at tier 0: the census-core derivations of clauses (i)/(ii) were repaired at the grade (the repaired page awaits a fresh whole-row pass) and clauses (v)-(viii) are recorded at source standing.

**Running it.** From this directory run `python main.py --quick` and `python main.py`.  The script uses exact integer or rational
arithmetic on every verdict-bearing comparison, states its finite domain at
runtime, and exits nonzero on a detected falsifier.
