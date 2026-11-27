---
name: theory/g2_divergence/L4380_charged_rational_small_sum
title: "A rational small-sum bound with the full exterior prime charge"
desc: "Fixed-dimensional Subspace-Theorem induction controls every nonzero rational linear sum using the minimum coordinate, projective height and the full outside-prime product."
tags: []
sources: []
id: L4380
statement: |
  Fix a prime p!=2, q>=1, nonzero rational coefficients c_1,...,c_q,
  and epsilon>0. For a rational tuple x with all coordinates nonzero,
  let Y be its primitive integer representative, H=max_i |Y_i|,
  C_p=product_i f_p(Y_i), where f_p removes every factor 2 and p,
  and R=min_i |x_i|. There exists K>0, depending only on these fixed
  data, such that every x with L(x)=sum c_i x_i!=0 satisfies
  |L(x)| C_p>=K R H^(-epsilon). No effective K or uniformity in q is asserted.
  For coordinate forms at 2 and p, and at infinity with coordinate j
  replaced by L (c_j!=0), the normalized local product is exactly
  (|L(x)|/|x_j|) C_p H^(-q), using the sup norm.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T08:45:09Z
---

# A rational small-sum bound with the full exterior prime charge

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4380_charged_rational_small_sum/_proof|_proof]]: Fixed-dimensional Subspace-Theorem induction controls every nonzero rational linear sum using the minimum coordinate, projective height and the full outside-prime product.

***

**Standing.** Author-recorded proof, tier 0.
No independent verification or Lean warrant is claimed. This does not settle L528.

The only external theorem used is the published [[../library/adamczewski_bugeaud_2007_digit_complexity/_index|Subspace Theorem stated as Theorem E in Adamczewski--Bugeaud (2007)]]. Its digit-complexity theorem is not applied to a parity tape.

The [argument](_proof.md) states the exact hypotheses and limitations.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/selected_cosets|The selected-coset sketch explains the remaining whole-target input]].

**How to verify.** Read the argument and, from the repository root, run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/_index|The evidence page states the checked finite domains and arithmetic model]].
The infinite statements rest on the written deductions, not on finite samples.

## Roadmap

The fixed-dimensional bound is complete at author standing. Its constant is ineffective here, and no uniformity as the support grows is asserted.
