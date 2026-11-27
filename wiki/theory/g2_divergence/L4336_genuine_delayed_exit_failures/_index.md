---
name: theory/g2_divergence/L4336_genuine_delayed_exit_failures
title: Genuine delayed exit failures on a divergent integer orbit
desc: |
  Genuine delayed exit failures on a divergent integer orbit.
tags: []
sources: []
id: L4336
statement: |
  Let one ordinary positive ternary shortcut orbit from z>=2 tend to
  infinity. Given any cofinal subset of its actual exits, any time cutoff and
  any R>=0, there are at most R+3 exits beyond the cutoff and integer weights
  w_i with A=sum w_i*a_i^2 odd such that sum w_i*(a_i*X+b_i)^2=A*(X-z)^2,
  the same raw two-prefix weights have F_j(z)=0 for 0<=j<=R, and there is
  a finite first nonzero shift J>R. Here a_i,b_i are the actual exit forms
  and F_j shifts each original prefix by j without changing its weight.
  If every selected exit T_i>v2(z), then at every shift the full content
  of F_j has dyadic valuation v2(z); any nonzero primitive evaluation has
  precision at least min(T_i)+j. No bound on the selected span, J, odd
  content, price or primitive height is asserted.
status: proved
tier: 0
depends_on: [L4333, L4335, L4315]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T10:32:04Z
---

# Genuine delayed exit failures on a divergent integer orbit

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4336_genuine_delayed_exit_failures/_proof|_proof]]: Exact hypotheses, integer argument and control scope.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean verification is asserted.

**Dependency roles.** [[theory/g2_divergence/L4333_double_root_exit_kernels/_index|L4333 supplies the two-prefix square dictionary and exit valuations]]; [[theory/g2_divergence/L4335_recurrent_integral_shortcut_orbits/_index|L4335 rules out an identically vanishing shifted bank under divergence]]; [[theory/g2_divergence/L4315_cofinal_genuine_pd_forks/_index|L4315 supplies the permitted cofinal subset for the shallow-pd application]].

**How to verify.** Read [the proof](_proof.md). The exact finite witnesses and arithmetic identities are reconstructed by [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/charged_transport/moving_banks/cofinal_banks/evidence/_index|the cofinal-bank evidence]]. Finite histories do not establish divergence or replace the universal proof.

## Roadmap

The stated claim is closed at author standing. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/charged_transport/moving_banks/cofinal_banks/_index|The quantitative same-source sketch]] still owes useful primitive height. This result does not settle L528.
