---
name: theory/g2_divergence/L4397_fixed_pd_critical_tuning
title: Sharp critical source tuning on original pd banks
desc: "A fully charged odd multiple of the later normalized companion makes the complete primitive height approach the fixed-seed ceiling, uniformly in the selected order."
tags: []
sources: []
id: L4397
statement: |
  Under the DIV/H2 hypotheses and notation of L4394, fix its refinement h.
  For every order m and onset, its selector before adding a later normalized
  companion can be completed by an odd integral multiple of that companion.
  At the resulting endpoint T the complete pair has gcd three, its primitive
  evaluation at the same positive seed z_0 is V=2^(T+m), and its height H obeys
  V/z_0 <= H <= V/z_0+(z_0+1)3^h 2^T. Consequently its surplus satisfies
  log_2 z_0-log_2(1+z_0(z_0+1)3^h 2^(-m)) <= T+m-log_2 H <= log_2 z_0.
  If the original pair is (A_0,B_0) and the companion is (C,-z_0 C), the
  exact minimum over odd multiples is attained at one of the two odd integers
  bracketing (V/z_0-A_0/3)/(C/3). The selector norm is exactly its old norm
  plus twice the absolute multiple; no free coefficient or occurrence bound
  is asserted. This gives sharp critical height, not unbounded surplus.
status: proved
standing: stale
tier: 0
depends_on: ['L4383', 'L4392', 'L4394']
created: 2026-10-27T16:47:25Z
updated: 2026-10-31T20:26:15Z
---

# Sharp critical source tuning on original pd banks

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4397_fixed_pd_critical_tuning/_proof|_proof]]: Odd progression rounding preserves the nonzero evaluation and all transport rows, with exact content three and an order-uniform normalized companion bound.

***

**Standing.** Author-recorded proof, tier 0, stale. The [proof](_proof.md)
optimizes a complete integer source progression on the actual selected bank.
It does not prove L528 or a strictly weaker keystone.
It is stale because it rests on L4392 and L4394, which are stale through
[[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358, which is refuted as stated]];
only an independent re-verification of the whole card lifts the mark.

[[theory/g2_divergence/L4394_fixed_refinement_pd_completion/_index|L4394 supplies every order at one fixed refinement]].
[[theory/g2_divergence/L4392_normalized_repeat_completion/_index|L4392 supplies the later seed-zero companion]].
[[theory/g2_divergence/L4383_fixed_bank_source_coset_norm/_index|L4383 supplies the source-rounding mechanism]];
the uniform companion bound here makes its error tend to zero as the order grows.

**How to verify.** Read the proof and run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`.
The finite tests rebuild literal original-pd masks, all residues, the full
pair, its entire gcd and the coefficient cost.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/selected_cosets|The whole-target sketch keeps the additional original-arithmetic height input open]].

## Roadmap

The stated tuning is proved at author standing. Lifting the stale mark
needs an independent re-verification of the whole card, once L4392 and
L4394 are re-verified.
