---
name: theory/g2_divergence/L585_regular_variation_capacity_package/evidence
desc: |
  Aggregate exact RV, sharpness, feasibility, and mutation-sensitive
  resolvent checks for L585.
tags: []
sources: []
created: 2026-07-29T00:00:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/L585_regular_variation_capacity_package/evidence

[[theory/g2_divergence/L585_regular_variation_capacity_package/_index|..]]

[[theory/g2_divergence/L585_regular_variation_capacity_package/evidence/main.py|main.py]]: ...

[[theory/g2_divergence/L585_regular_variation_capacity_package/evidence/verify/_index|verify/]]: Preserved structurally disjoint verifier leg for clauses 2a--2d, plus
claim-local execution plumbing and pinned dependencies.

***

`main.py` runs hardened copies of the three exact source legs and the repaired
N9 resolvent assertion leg.  It accepts `--output-dir`, defaulting to
`output/`.  All proof-relevant checks are explicit runtime checks and remain
active under optimized Python (`python -O`).

Full rerun:

```sh
python collatz/theory/g2_divergence/L585_regular_variation_capacity_package/evidence/main.py
```

The analytic universal statements are proved in `_proof.md`; finite
calculations support only their stated samples and exact finite witnesses.
