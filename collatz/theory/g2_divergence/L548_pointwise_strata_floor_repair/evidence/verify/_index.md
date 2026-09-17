---
name: theory/g2_divergence/L548_pointwise_strata_floor_repair/evidence/verify
desc: |
  Independent second-route attack on the complete L548 NPT/BTF/K-TAIL/DIV/F1 package.
tags: []
sources: []
created: 2026-07-27T15:17:25Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/L548_pointwise_strata_floor_repair/evidence/verify

[[theory/g2_divergence/L548_pointwise_strata_floor_repair/evidence/_index|..]]

[[theory/g2_divergence/L548_pointwise_strata_floor_repair/evidence/verify/main.py|main.py]]: ...

***

**Provenance.** Adopted byte-for-byte from the isolated fresh-context
verifier's delivered `independent_check.py` for the whole row frozen at commit
`ad19553d879e3e6fa09c922a75dd2da959ef9a69`.  The checker itself is unedited;
only this claim-local index and path provide its durable corpus home.  Revision
`ad19553d879e3e6fa09c922a75dd2da959ef9a69` is not in the repository's history.
The reviewed pages at it are preserved as plain files under
`../assets/frozen_subject_ad19553d/`: `_index.md.txt`, `_proof.md.txt`,
`evidence__index.md.txt` and `evidence_main.py.txt`, each mapped to its original
path in `provenance.json` there.

**Disposition.** The verifier verdict is refutation-failed, the report passed
with no consumed premises, and the commissioning filing promotes L548 to
tier 1.

**Running it.** From this directory run `python main.py --quick`,
`python main.py`, and the mutation demonstration `python main.py --falsify`.
The script uses exact integer or rational arithmetic on every verdict-bearing
comparison, states its finite domain at runtime, and exits nonzero on a
detected falsifier.
