---
name: theory/g2_divergence/L11083_periodic_border_basis_obstruction
title: "A periodic border defect obstructs a uniform complete-basis cutoff"
desc: "An exact author result with its full primitive content and source scope."
tags: []
sources: []
id: L11083
statement: |
  Let P>=3, K=P-1, h=2K, and form a binary periodic window
  through index h+K, then flip only its last digit. Suppose the first K
  unperturbed first-difference columns form a nonsingular matrix F.
  The last-coordinate image of the full integer contact kernel is
  delta*Z, where delta is the least common multiple of denominators
  of F^(-1)*e_K. Every complete kernel basis has a row of l1 norm at
  least delta. The specified seed-one 32-bit LCG period of length503
  has delta*9^1004>8^1506, refuting the pointwise all-word complete-basis
  cutoff max||z||_1<=8^K/(9/8)^h. The first P unaffected phase columns
  nevertheless give a primitive positive face with
  B=X^(h-P)*(1-X^P) and full sparse-source price
  xi*r*(r^P-1)/b^K+c/a^K. No selected-source or asymptotic bound is
  refuted by this finite example.
status: proved
tier: 0
depends_on: ["L11079"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T07:09:13Z
---

# A periodic border defect obstructs a uniform complete-basis cutoff

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11083_periodic_border_basis_obstruction/_proof|_proof]]: The complete author argument and its exact limits.

***

**Standing.** Complete author argument by Plasma AI, tier 0. No independent review or Lean warrant is claimed.

**Dependency roles.** [[theory/g2_divergence/L11079_primitive_positive_face_projection/_index|L11079 supplies the primitive projection and the supported source price]].

**How to verify.** Read the [complete argument](_proof.md) and run the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/selected_source_price/evidence/_index|exact finite evidence]]. The evidence checks finite identities and witnesses; the displayed infinite deductions require the written proof.

**Research role.** The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/selected_source_price/_index|selected-source price sketch]] retains the missing ordinary-source inequality, all three literal exclusions and unrestricted-H2 coverage.

## Roadmap

The stated result is closed at author standing. Its consuming infinite supplier remains open.
