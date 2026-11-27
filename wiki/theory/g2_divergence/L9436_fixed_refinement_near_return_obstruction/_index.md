---
name: theory/g2_divergence/L9436_fixed_refinement_near_return_obstruction
title: "Fixed-refinement near-return obstruction"
desc: "At fixed refinement and limiting ratio, two-row rotation near-returns make the simultaneous three-digit annihilator mass tend to one."
tags: []
sources: []
id: L9436
statement: |
  Fix h>=0 and R>0 in the ideal ternary phase formulas. Let J_0
  bound the total discontinuities of the three row-zero digit parity
  functions at refinements h,h+1,h+2. For the character selecting rows
  0 and q, the simultaneous digit-zero phase measure is at least
  1-J_0 ||q log_3(2)||. It tends to one along a sequence of rotation
  near-returns q. Thus no fixed h gives a uniform bound below 2/5
  at every order and nonzero character. This does not exclude cofinal
  original-pd completion or a growing, rotation-charged refinement.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T03:48:09Z
updated: 2026-10-28T03:48:09Z
---

# Fixed-refinement near-return obstruction

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9436_fixed_refinement_near_return_obstruction/_proof|_proof]]: At fixed refinement and limiting ratio, two-row rotation near-returns make the simultaneous three-digit annihilator mass tend to one.

***

**Standing.** Author-recorded proof, tier 0. No independent examination,
keystone classification or proof of L528 is claimed.

Fix h>=0 and R>0 in the ideal ternary phase formulas. Let J_0
bound the total discontinuities of the three row-zero digit parity
functions at refinements h,h+1,h+2. For the character selecting rows
0 and q, the simultaneous digit-zero phase measure is at least
1-J_0 ||q log_3(2)||. It tends to one along a sequence of rotation
near-returns q. Thus no fixed h gives a uniform bound below 2/5
at every order and nonzero character. This does not exclude cofinal
original-pd completion or a growing, rotation-charged refinement.



The [proof](_proof.md) gives the complete argument at this scope.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/evidence/_index|finite evidence owner]] states
its exact inputs, command and limits. From the repository root run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/evidence/main.py`.
Finite checks do not replace the written all-order deductions.

## Roadmap

The fixed-refinement obstruction is complete at author standing. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/short_intervals|The growing-refinement weighted estimate remains open]].
