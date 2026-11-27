---
name: theory/g2_divergence/L4002_phase_selected_primitive_supply
title: Cofinal primitive supply for two phase selectors
desc: |
  Exact phase intervals force cofinal full-prefix primitive supply for the least-offset and adjacent-avoidance selectors.
tags: []
sources: []
id: L4002
statement: |
  Set beta=log2(3), D_j=j+8, and encode the depths D,D+1,D+2,D+c,
  then (110)^(D+1) and e zeros, where 3<=c<=66,
  e=floor((6D+c+6)beta)-(7D+c+10)-2. Require e even and
  fractional_part((6D+c+6)beta)>=3/4. There are at least two eligible
  offsets at every stage. Either choose the least eligible c, or choose
  the least eligible c whose e differs from the preceding stage, starting
  with the least eligible c. Each of these two formal DIV*/H2 tapes has
  cofinally many nonzero complete-prefix primitive period forms of surplus
  at least (3beta-2)j+8+16beta-log2(C_k), with k=1,C_k=14 or
  k=3,C_k=148 respectively. Both two-adic seeds are irrational.
status: proved
tier: 0
depends_on: [L4001, L4000, L1019]
created: 2026-10-26T07:00:00Z
updated: 2026-10-26T07:23:42Z
---

# Cofinal primitive supply for two phase selectors

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4002_phase_selected_primitive_supply/_proof|_proof]]: Complete author-recorded proof of L4002, with its precise scope.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. No
independent examination or Lean warrant is claimed. L528 remains open.

The least-offset and adjacent-avoidance selectors are the entire scope of the supplier conclusion. Arbitrary eligible selectors are not covered.

The [proof](_proof.md) states all conventions and deductions. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/evidence/_index|shared evidence checks the exact witnesses and declared finite reductions]].
Its finite trajectory tests are not an asymptotic theorem.

**Dependency roles.**

- [[theory/g2_divergence/L4000_complete_seed_pullback/_index|L4000]] supplies full original-prefix coefficient and content accounting.
- [[theory/g2_divergence/L4001_distinct_depth_primitive_supply/_index|L4001]] supplies its four-deep affine-constant estimate, which uses only the minimum depth.
- [[theory/g2_divergence/L1019_original_seed_periodic_certificates/_index|L1019]] supplies exact mismatch precision and nonvanishing.

## Roadmap

The stated proposition is closed at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/_index|remaining content-to-occurrence problem]] asks for
coverage of one fixed positive integer history, beyond the specified forms
and formal tape classes.
