---
name: theory/g2_divergence/L4335_recurrent_integral_shortcut_orbits
title: Linearly recurrent integral shortcut orbits are eventually periodic
desc: |
  Linearly recurrent integral shortcut orbits are eventually periodic.
tags: []
sources: []
id: L4335
statement: |
  Let p>=3 be odd and beta be 1 or -1. Every ordinary integer orbit
  of y -> p*y/2 for even y and y -> (y+beta)/2 for odd y that satisfies
  a nontrivial constant-coefficient complex linear recurrence on a tail
  is eventually periodic. In particular an integral orbit tending to
  positive infinity satisfies no such eventual recurrence.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T10:32:04Z
---

# Linearly recurrent integral shortcut orbits are eventually periodic

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4335_recurrent_integral_shortcut_orbits/_proof|_proof]]: Exact hypotheses, integer argument and control scope.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean verification is asserted.

**Proof inputs.** The argument uses the elementary exponential-polynomial representation of a linear recurrence, a finitely generated torsion-free group algebra, and integrality of every later state. The required independence argument is included in the proof.

**How to verify.** Read [the proof](_proof.md). The proof is algebraic and uses no zero-set theorem or external Diophantine estimate. Cycle controls and its use in delayed banks are reconstructed by [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/charged_transport/moving_banks/cofinal_banks/evidence/_index|the cofinal-bank evidence]]. Finite histories do not establish divergence or replace the universal proof.

## Roadmap

The stated claim is closed at author standing. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/charged_transport/moving_banks/cofinal_banks/_index|The quantitative same-source sketch]] still owes useful primitive height. This result does not settle L528.
