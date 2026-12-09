---
name: theory/g2_divergence/L4348_fixed_fraction_return_price
title: Moving short-return price at a fixed quality fraction
desc: |
  Moving short-return price at a fixed quality fraction.
tags: []
sources: []
id: L4348
statement: |
  Fix an ordinary positive shifted shortcut source z>=2 and
  0<epsilon<=1/4. At an actual return E^e C E^r C from T, e,r>=1,
  put y=z_T, P_T=(a_T,E_T), C_T=E_T/a_T, S=e+1+r and L=T+S+1.
  Among all original weighted coefficient rows on T,...,T+S with
  zero initial evaluation, odd final coefficient, nonzero first failure
  and primitive quality Q>= (1-epsilon)z, the minimum price is
  comparable to y+1+C_T, with positive constants depending only on
  e,r,z,epsilon. At pd anchors of depth at most V the constants depend
  only on V,z,epsilon. The minimum includes every primitive direction,
  every admissible odd scalar and every original preimage. No bound
  uniform as epsilon tends to zero or DIV-dependent quality supplier
  is asserted.
status: proved
tier: 0
depends_on: [L4345]
created: 2026-10-27T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# Moving short-return price at a fixed quality fraction

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4348_fixed_fraction_return_price/_proof|_proof]]: All-direction and all-scalar lower bound with an explicit original-prefix upper lift.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
Lean verification is asserted.

**How to verify.** Read [[theory/g2_divergence/L4348_fixed_fraction_return_price/_proof|the complete proof]].
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/scalar_selection/evidence/_index|The finite evidence]] regenerates all specified
original coefficients, first failures, full contents and control witnesses.
These checks do not prove the universal statement or award an independent tier.

**Dependency roles.** [[theory/g2_divergence/L4345_single_c_paid_first_shift_image/_index|L4345]] supplies the complete short-return image and its two-sided all-preimage price comparison. The remaining deductions are given in the proof.

**Role in the target.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/scalar_selection/_index|The scalar-selection sketch]] keeps
the arbitrary DIV+H2 useful-height supplier open. This claim neither proves
nor refutes L528.

## Roadmap

The stated fixed-fraction moving short-return price is closed at author standing (tier 0; no independent review or Lean formalization). Supplying an arbitrary DIV+H2 useful-height selection theorem in [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/scalar_selection/_index|the scalar-selection sketch]] remains open.
