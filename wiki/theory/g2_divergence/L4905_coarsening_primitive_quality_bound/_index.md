---
name: theory/g2_divergence/L4905_coarsening_primitive_quality_bound
title: Uniform primitive-quality bound for odd coarsenings
desc: Complete odd content cannot remove the ternary source floor of an arbitrary signed coarsening bank.
tags: []
sources: []
id: L4905
statement: |
  For the complete two-channel coarsening dictionary at one ordinary
  positive shortcut Collatz source n, let the palette be any finite set of
  distinct positive odd integers prime to 3 containing 1. Negative levels
  are allowed with their full numerator charge. At a shift ending at T
  assume O'_1(T)>=1 and let J_s be a nonzero integral row evaluation.
  If its complete source coefficient A_s is nonzero, its primitive quality
  satisfies Q<=3 K_n(T) 2^v2(J_s) 3^v3(J_s), where
  K_n(T)=2^T(T^T(n)+1)/3^O_n(T). If A_s=0 then Q=1.
  The bound is uniform in the size and choice of the palette and in every
  integral coefficient vector. Hence unit firings cannot have unbounded
  quality on one source with bounded K_n.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T09:50:00Z
updated: 2026-10-27T10:03:01Z
---

# Uniform primitive-quality bound for odd coarsenings

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4905_coarsening_primitive_quality_bound/_proof|_proof]]: Complete odd content cannot remove the ternary source floor of an arbitrary signed coarsening bank.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. No independent
examination, grade or Lean warrant is asserted. The [complete proof](_proof.md)
establishes exactly the statement above.

The palette may grow or depend on the actual history. This bound concerns the stated coarsenings; it makes no identification with genuine ternary refinement or a different raw-bank coefficient cost.

**How to verify.** Read the [proof](_proof.md) and the
[[research/spine_potential/g2_prime_top_density_kill_l528/coarsening_phase_banks/dictionary|complete original-source dictionary]]. The
[[research/spine_potential/g2_prime_top_density_kill_l528/coarsening_phase_banks/evidence/_index|shared exact finite evidence]] checks the stated
finite domains and arithmetic witnesses. Its computations do not establish
the infinite conclusions in place of their written proofs.

## Roadmap

The displayed result is proved at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/proper_source_descent|whole-target sketch]] keeps its original-source
coverage and full-depth exit obligations open.
