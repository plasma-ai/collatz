---
name: theory/g2_divergence/L4349_pd_digit_kernel_quality_bound
title: Complete pd digit-window quality bound and delay price
desc: |
  Complete pd digit-window quality bound and delay price.
tags: []
sources: []
id: L4349
statement: |
  For K>=3 with K=3 modulo 6 let y=(16*2^K-2)/9 and H=K+1.
  This ordinary positive shifted shortcut source is globally pd of
  depth one and reaches 2 after ECCE C^K. For every integer coefficient
  row on P_0,...,P_H with zero initial evaluation and odd leading
  coordinate, let B be its unweighted original coefficient l1 price.
  If 6B<y, its first shifted evaluation is nonzero. Thus a second zero
  requires B>=y/6. For any budgets B_K=o(sqrt(y)), the limsup of the
  primitive quality of all such rows with price at most B_K is at most
  9/2 (over nonempty classes). Explicit rows of price O(K) approach
  9/2. The bound covers the whole H+1-column kernel and all odd initial
  multipliers, but not larger supports or a single divergent source.
status: proved
tier: 0
depends_on: [L4338]
created: 2026-10-27T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# Complete pd digit-window quality bound and delay price

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4349_pd_digit_kernel_quality_bound/_proof|_proof]]: Explicit full-kernel formulas, the high-precision exceptional class and a sharp cheap-row family.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
Lean verification is asserted.

**How to verify.** Read [[theory/g2_divergence/L4349_pd_digit_kernel_quality_bound/_proof|the complete proof]].
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/scalar_selection/evidence/_index|The finite evidence]] regenerates all specified
original coefficients, first failures, full contents and control witnesses.
These checks do not prove the universal statement or award an independent tier.

**Dependency roles.** [[theory/g2_divergence/L4338_pd_digit_source_roots/_index|L4338]] supplies the digit-root construction used for the sharpness witness. The universal bounds use only the explicit prefix pairs proved here.

**Role in the target.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/scalar_selection/_index|The scalar-selection sketch]] keeps
the arbitrary DIV+H2 useful-height supplier open. This claim neither proves
nor refutes L528.

## Roadmap

The stated pd digit-window quality bound and delay price are closed at author standing (tier 0; no independent review or Lean formalization). Supplying an arbitrary DIV+H2 useful-height selection theorem in [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/scalar_selection/_index|the scalar-selection sketch]] remains open.
