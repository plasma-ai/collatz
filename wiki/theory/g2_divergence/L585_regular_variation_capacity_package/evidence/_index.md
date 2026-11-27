---
name: theory/g2_divergence/L585_regular_variation_capacity_package/evidence
desc: |
  Aggregate exact RV, sharpness, feasibility, and mutation-sensitive
  resolvent checks for L585.
tags: []
sources: []
created: 2026-07-29T00:00:00Z
updated: 2026-10-31T20:50:13Z
---

# theory/g2_divergence/L585_regular_variation_capacity_package/evidence

[[theory/g2_divergence/L585_regular_variation_capacity_package/_index|..]]

[[theory/g2_divergence/L585_regular_variation_capacity_package/evidence/main.py|main.py]]: ...

[[theory/g2_divergence/L585_regular_variation_capacity_package/evidence/verify/_index|verify/]]: The second refutation-charge review of clauses 2a--2d and its grade, which
carry the tier-1 warrant, and the earlier record of 2026-07-29: its
report, contract grade, structurally disjoint verifier leg, plumbing and
pinned dependencies.

***

`main.py` runs hardened copies of the three exact source legs and the repaired
N9 resolvent assertion leg.  It accepts `--output-dir`, defaulting to
`output/`.  All proof-relevant checks are explicit runtime checks and remain
active under optimized Python (`python -O`).

Full rerun:

```sh
python wiki/theory/g2_divergence/L585_regular_variation_capacity_package/evidence/main.py
```

The analytic universal statements are proved in `_proof.md`; finite
calculations support only their stated samples and exact finite witnesses.

`verify/refutation_review_2/` holds the review and grade of 2026-10-07 that
warrant tier 1.  `util/feasibility_check.py` asserts the finite values clause
2d pins: the level counts 1, 1, 2, 3, 5, 6, the antichain mass 316/243, the
proxy's infeasibility with its 46-node antichain of mass 5344744/4782969, and
the caterpillar's indicator failure from j = 11; the review's own legs assert
the antichain values independently.
