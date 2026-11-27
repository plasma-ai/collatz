---
name: theory/models_computation/pair_trace/L7501_split_supplier_equivalence
desc: "The fixed-source homogeneous and conductor suppliers are equivalent to two distinct first-descent obligations; together they are convergence-equivalent."
tags: []
sources: []
id: L7501
statement: |
  For the +1 shortcut map use the quantities of L7500 and fix t=h_N=log_2(N)+2
  for each N=2^k>=2. The assertion that there exists finite K_N>=0 with
  C_N(H)-mu0<=K_N*sqrt(mu0) for all integers H>h_N is equivalent to
  sigma_m<infinity for every m in I_N. The assertion that there exists
  finite K'_N>=0 with (S_N(H)-C_N(H))-(mu_A-mu0)<=K'_N*sqrt(mu_A)
  for all integers H>h_N is equivalent to the absence in I_N of a start
  with sigma_m<infinity=tau_m. Their conjunction is equivalent to a finite
  kappa_N>=0 satisfying S_N(H)-mu_A<=kappa_N*sqrt(mu_A) for all H>h_N,
  and to finite first descent of every m in I_N. Requiring this conjunction
  for every such N is equivalent to convergence of every positive integer
  to 1. These are equivalences; neither supplier is established here.
status: proved
tier: 0
depends_on: [L7000, L7500]
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T10:18:27Z
---

# theory/models_computation/pair_trace/L7501_split_supplier_equivalence

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7501_split_supplier_equivalence/_proof|_proof]]: Reference decay turns each proposed signed bound into its exact integer extinction condition; finite stopping times give the converses.

***

The split preserves both obligations. A coefficient dip does not by itself
provide an all-horizon theorem about actual first descent.

**Dependency role.**
[[theory/models_computation/pair_trace/L7000_quarter_horizon_reference_decay/_index|L7000 supplies fixed-t decay of the original reference]],
while [[theory/models_computation/pair_trace/L7500_source_cylinder_boundary_identity/_index|L7500 supplies the split and domination of the homogeneous reference]].

## Verification

Author-recorded, tier 0. [The proof](_proof.md) uses finite sets, integer
survival counts and the stated decay theorem. Finite experiments cannot
verify either all-horizon supplier. No independent strict-weakness ruling
for either separate obligation is asserted.

## Roadmap

The equivalences are proved at author standing. Both supplier inputs remain
open in the [[research/spine_potential/adjacent_pair_trace/arithmetic_correction/source_discrepancy/_index|source-discrepancy argument]].
