---
name: g2_divergence/div/L343_dwell_cap_theorem/evidence/verify
desc: |
  Independent second-route attack on the whole L343 dwell-cap row.
tags: []
sources: []
created: 2026-07-27T00:00:00Z
updated: 2026-07-27T00:00:00Z
---

# g2_divergence/div/L343_dwell_cap_theorem/evidence/verify

[[g2_divergence/div/L343_dwell_cap_theorem/evidence/_index|..]]

[[g2_divergence/div/L343_dwell_cap_theorem/evidence/verify/main.py|main.py]]:
Functional-graph census of both maps, a bisect-based counting-law recount, an
independent period-3 closed form for the hover constants, Terras
lift-splitting, language and path-count equality, and suffix-identity
re-simulation, each leg with a self-test that trips it.

***

**Provenance.** Adopted byte-for-byte from the isolated fresh-context
verifier's delivered `independent_check.py` for the whole row frozen at commit
`ad19553d879e3e6fa09c922a75dd2da959ef9a69`.  The checker itself is unedited;
only this claim-local index and path provide its durable corpus home.

**Disposition.** The verifier verdict is refutation-failed, the report passed
with every consumed premise at tier 1, and the commissioning filing promotes
L343 to tier 1.

**Running it.** From this directory run `python main.py --quick` and
`python main.py`.  The script uses exact integer or rational arithmetic on
every verdict-bearing comparison, states its finite domain at runtime, and
exits nonzero on a detected falsifier.
