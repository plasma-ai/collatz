---
name: theory/models_computation/L9660_pair_triple_supplier_counterexample
desc: "A complete positive rational source defeats the pair-or-bounded-triple supplier but admits a guarded quadruple."
tags: []
sources: []
id: L9660
statement: |
  There is a primitive positive rational 3x+1 source with K=15601,
  A=24727, original D=2^24727-3^15601>0 and gcd(D,rho_0)=1.
  Its full list has 24646 coordinates, including all 9045 maximal-block
  quotients. All rotations exceed 90820 and all coordinates exceed 5676;
  4A<7K. Every nonzero pair difference has {2,3} product norm at least
  one. Every odd-sum vector with support at most three and nonzero
  coefficients in {-2,-1,1,2} has product norm at least one. All cyclic
  exponent-word factors of length L*=156 are distinct, where L* is the least integer
  with 2*3^L*>max_i x_i-min_i x_i. Nevertheless the balanced mass-four
  form F=x_161+q_181-x_159-x_167 is positive, v_2(F)=1, v_3(F)=7,
  and F<2*3^7, so its product norm is below one.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T20:20:00Z
updated: 2026-10-28T20:25:41Z
---

# theory/models_computation/L9660_pair_triple_supplier_counterexample

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9660_pair_triple_supplier_counterexample/_proof|_proof]]: A complete positive rational source defeats the pair-or-bounded-triple supplier but admits a guarded quadruple.

***

The [proof](_proof.md) specifies the hypotheses, argument and limits.

## Standing and verification

Author-recorded, tier 0. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/evidence/_index|retained evidence]] reconstructs the exact sources and checks the stated finite instances. No independent verification or proof of cycle exclusion is claimed.

## Role in the argument

The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/_index|guarded-transfer sketch]] separates this result from its open ordinary-source selection condition.

## Roadmap

Nothing is open on the stated result at author standing; the open
ordinary-source selection condition belongs to the guarded-transfer sketch.
