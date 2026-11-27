---
name: theory/g2_divergence/L4007_unmoved_cut_height_cap
title: A fixed-word height cap fails when backward cut movement is omitted
desc: |
  A repeated fixed word at one positive seed refutes the height cap that omits backward periodic cut movement.
tags: []
sources: []
id: L4007
statement: |
  At any complete depth-block cut t in a positive shortcut trajectory,
  if the next depth word is 23223233 and its endpoint difference is odd,
  then the complete-prefix primitive form has surplus at most 14.31 bits.
status: refuted
tier: 0
depends_on: []
created: 2026-10-26T07:00:00Z
updated: 2026-10-26T07:23:42Z
---

# A fixed-word height cap fails when backward cut movement is omitted

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4007_unmoved_cut_height_cap/_refutation|_refutation]]: Complete author-recorded refutation of L4007, with its precise scope.

***

**Standing.** Author-recorded refutation by Plasma AI, tier 0. No
independent examination or Lean warrant is claimed. L528 remains open.

The form at t=28 for the retained seed has surplus above 31 bits. The missing term is the length of the matching backward suffix; numerical period content alone remains bounded for a finite bank.

The [refutation](_refutation.md) states all conventions and deductions. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/evidence/_index|shared evidence checks the exact witnesses and declared finite reductions]].
Its finite trajectory tests are not an asymptotic theorem.

## Roadmap

The stated proposition is closed at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/_index|remaining content-to-occurrence problem]] asks for
coverage of one fixed positive integer history, beyond the specified forms
and formal tape classes.
