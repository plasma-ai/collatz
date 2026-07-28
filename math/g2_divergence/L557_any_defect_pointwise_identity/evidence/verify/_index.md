---
name: g2_divergence/L557_any_defect_pointwise_identity/evidence/verify
desc: |
  Independent second-route attack on the complete L557 any-defect identity row.
tags: []
sources: []
created: 2026-07-27T15:17:25Z
updated: 2026-07-27T15:17:25Z
---

# g2_divergence/L557_any_defect_pointwise_identity/evidence/verify

[[g2_divergence/L557_any_defect_pointwise_identity/evidence/_index|..]]

[[g2_divergence/L557_any_defect_pointwise_identity/evidence/verify/main.py|main.py]]: Orbit-recovered carries, denominator-cleared representative identities, the factored unit and wrap exclusion, conductor disjointness, subgroup order, and certified rational enclosures of the displayed decimals.

***

**Provenance.** Adopted byte-for-byte from the isolated fresh-context
verifier's delivered `independent_check.py` for the whole row frozen at commit
`ad19553d879e3e6fa09c922a75dd2da959ef9a69`.  The checker itself is unedited;
only this claim-local index and path provide its durable corpus home.

**Disposition.** The verifier verdict is refutation-failed; after L548 is promoted first, the report passes clause (e) and the commissioning filing promotes L557 to tier 1.

**Running it.** From this directory run `python main.py --quick`, `python main.py`, and `python main.py --quick --selftest`.  The script uses exact
integer or rational arithmetic on every verdict-bearing comparison, states its
finite domain at runtime, and exits nonzero on a detected falsifier.
