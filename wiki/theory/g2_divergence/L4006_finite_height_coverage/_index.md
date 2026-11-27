---
name: theory/g2_divergence/L4006_finite_height_coverage
title: Finite growth does not force the proposed one-period height bound
desc: |
  An exact distinct positive trajectory refutes the proposed growth-to-one-period-height bound with constant eleven.
tags: []
sources: []
id: L4006
statement: |
  For every finite distinct positive shortcut trajectory z_0,...,z_T,
  let h_(t,s) be the full primitive original-seed period-form height for
  [t,s). The maximum of s-log2 h_(t,s) over 0<=t<s<=T is at least
  log2(max_(i<=T) z_i / z_0)-11.
status: refuted
tier: 0
depends_on: []
created: 2026-10-26T07:00:00Z
updated: 2026-10-26T07:23:42Z
---

# Finite growth does not force the proposed one-period height bound

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4006_finite_height_coverage/_refutation|_refutation]]: Complete author-recorded refutation of L4006, with its precise scope.

***

**Standing.** Author-recorded refutation by Plasma AI, tier 0. No
independent examination or Lean warrant is claimed. L528 remains open.

The retained 342-step positive trajectory refutes this finite strengthening. It is not a divergent H2 counterexample.

The [refutation](_refutation.md) states all conventions and deductions. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/evidence/_index|shared evidence checks the exact witnesses and declared finite reductions]].
Its finite trajectory tests are not an asymptotic theorem.

## Roadmap

The stated proposition is closed at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/_index|remaining content-to-occurrence problem]] asks for
coverage of one fixed positive integer history, beyond the specified forms
and formal tape classes.
