---
name: theory/g2_divergence/L4003_distinct_tail_three_content_bound
title: A distinct-tail selector and its all-span three-content bound
desc: |
  An all-phase matching removes equal tails; every whole-stage period then has a uniform three-primary surplus deficit.
tags: []
sources: []
id: L4003
statement: |
  In the eligible phase class of L4002 there exists an infinite formal
  DIV*/H2 tape with pairwise distinct terminal zero lengths e_j, constructed
  by the retained matching on every phase of each 51-stage block. At every
  stage start j>=1 and every k>=1, let (A0,B0) be the complete-prefix
  pair for its next k stages, g3 the greatest power of three dividing both,
  and h3=(abs(A0)+abs(B0))/g3. Its exact first-mismatch precision is
  M=t_(j+k)+D_j, and M-log2(h3)<15-(7/4-log2(3))j.
  Thus three-primary content alone cannot give unbounded surplus for this
  family. This does not bound full primitive content or other form families.
status: proved
tier: 0
depends_on: [L4000, L4002, L1019]
created: 2026-10-26T07:00:00Z
updated: 2026-10-26T07:23:42Z
---

# A distinct-tail selector and its all-span three-content bound

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4003_distinct_tail_three_content_bound/_proof|_proof]]: Complete author-recorded proof of L4003, with its precise scope.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. No
independent examination or Lean warrant is claimed. L528 remains open.

The existence reduction is finite and computational: all 1433 phase cells, including their boundary convention, are certified by retained matchings. No positive integer realization is asserted.

The [proof](_proof.md) states all conventions and deductions. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/evidence/_index|shared evidence checks the exact witnesses and declared finite reductions]].
Its finite trajectory tests are not an asymptotic theorem.

**Dependency roles.**

- [[theory/g2_divergence/L4000_complete_seed_pullback/_index|L4000]] separates the complete three-primary content from the remaining numerical divisor.
- [[theory/g2_divergence/L4002_phase_selected_primitive_supply/_index|L4002]] supplies only the phase-class availability and stage bounds, not a supplier for arbitrary selectors.
- [[theory/g2_divergence/L1019_original_seed_periodic_certificates/_index|L1019]] supplies the valuation at the first mismatch of each whole-stage period.

## Roadmap

The stated proposition is closed at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/_index|remaining content-to-occurrence problem]] asks for
coverage of one fixed positive integer history, beyond the specified forms
and formal tape classes.
