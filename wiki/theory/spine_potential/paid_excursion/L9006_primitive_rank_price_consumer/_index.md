---
name: theory/spine_potential/paid_excursion/L9006_primitive_rank_price_consumer
desc: "A primitive rank price above 3/2 bounds coefficients at the unchanged source and excludes divergence conditionally."
tags: []
sources: []
id: L9006
statement: |
  Assume L8999 and L6001. If q>3/2 and C>=1 satisfy
  q^D(z)<=C(z+1) for every positive integer z, with D from L9003,
  then every live time of any one positive original satisfies
  lambda_u<=(C Gamma_u)^r, where Gamma_u=(x_u+1)/lambda_u and
  r=log(3/2)/log(q/(3/2)). Consequently no positive native-three
  orbit diverges.
status: proved
tier: 0
depends_on: [L9003, L8999, L6001]
created: 2026-10-28T07:13:00Z
updated: 2026-10-28T07:43:22Z
---

# theory/spine_potential/paid_excursion/L9006_primitive_rank_price_consumer

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L9006_primitive_rank_price_consumer/_proof|_proof]]: Proof of L9006.

***

**Dependency roles.** [[theory/spine_potential/paid_excursion/L9003_primitive_predecessor_rank/_index|L9003 bounds coefficients by the primitive rank]];
[[theory/spine_potential/paid_excursion/L8999_survivor_future_tail_bound/_index|L8999 supplies finite Gamma and unbounded survivor coefficients]],
conditional on its L6000/L6001 premises; and
[[theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge/_index|L6001 converts absence of survivors to absence of divergence]].
The antecedent, including [[theory/spine_potential/paid_excursion/L9005_primitive_rank_height_price/_index|the 8/5 candidate]], remains open.
This proves an implication at the stated premises, not L529 itself.


## Verification

Author-recorded proof, with the dependencies stated below; no independent
verification tier or whole-target conclusion beyond the stated implication
is asserted. Read [the argument](_proof.md). The
[[research/spine_potential/paid_excursion/primitive_rank/evidence/_index|exact evidence]] checks the retained finite
objects, comparisons and native controls, not unproved infinite statements.
From the repository root run
`uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/primitive_rank/evidence/main.py`.
The optional `--quick` reduces only the rank and cylinder-cover ranges.

## Roadmap

The stated proposition has no open proof obligation at author standing. The [[research/spine_potential/paid_excursion/primitive_rank/_index|rank route]] retains its open integer-height supplier.
