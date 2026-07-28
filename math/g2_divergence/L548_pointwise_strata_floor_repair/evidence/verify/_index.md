---
name: g2_divergence/L548_pointwise_strata_floor_repair/evidence/verify
desc: |
  Independent second-route attack on the complete L548 NPT/BTF/K-TAIL/DIV/F1 package.
tags: []
sources: []
created: 2026-07-27T15:17:25Z
updated: 2026-07-27T15:17:25Z
---

# g2_divergence/L548_pointwise_strata_floor_repair/evidence/verify

[[g2_divergence/L548_pointwise_strata_floor_repair/evidence/_index|..]]

[[g2_divergence/L548_pointwise_strata_floor_repair/evidence/verify/main.py|main.py]]: Signed end-first pullbacks, realized-cycle classification, an independent bounded cycle census, BTF pivot-multiplicity invariance, expanding-tail/DIV identities, and exact F1 representatives, with convicting mutants.

***

**Provenance.** Adopted byte-for-byte from the isolated fresh-context
verifier's delivered `independent_check.py` for the whole row frozen at commit
`ad19553d879e3e6fa09c922a75dd2da959ef9a69`.  The checker itself is unedited;
only this claim-local index and path provide its durable corpus home.

**Disposition.** The verifier verdict is refutation-failed, the report passed with no consumed premises, and the commissioning filing promotes L548 to tier 1.

**Running it.** From this directory run `python main.py --quick`, `python main.py`, and the mutation demonstration `python main.py --falsify`.  The script uses exact
integer or rational arithmetic on every verdict-bearing comparison, states its
finite domain at runtime, and exits nonzero on a detected falsifier.
