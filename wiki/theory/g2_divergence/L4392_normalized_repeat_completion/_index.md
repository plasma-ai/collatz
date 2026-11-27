---
name: theory/g2_divergence/L4392_normalized_repeat_completion
title: "Later normalized pd repeats complete an existing odd class"
desc: "An actual later normalized repeat supplies an odd-source zero-evaluation companion, giving full odd-saturated membership conditional on one odd-next class."
tags: []
sources: []
id: L4392
statement: |
  Fix integers m,h>=0 on one divergent positive shortcut orbit with cofinal
  original pd starts. All levels at shifts 0,...,m+1 are available late.
  After any prescribed finite bank there are pd starts j<T with equal
  codes (u_(t+s)^h, k_(t+s)-k_t)_(s=0,...,m+1).
  The vector e_T-e_j annihilates all these aligned value and innovation
  rows and has complete pair (C,-z_0 C), where
  C=3^(h+k_T)-2^(T-j)3^(h+k_j) is nonzero odd.
  If a preceding bank has an odd-next class at order m, the enlarged
  selected value-source image has odd index in Z^2. Its primitive
  odd-next images are all nonzero-evaluation primitive pairs with
  precision at most T+m. No occurrence, coefficient or odd-clearing
  cost bound follows. Equal normalized codes need not repeat the original
  parity word: on x_0=27, h=0, m=1, the actual global pd starts 27,46
  have code ((28,14,21),(0,0,1)) and parity words 110,001.
status: proved
standing: stale
tier: 0
depends_on: ['L4350', 'L4358', 'L4390']
created: 2026-10-27T11:13:00Z
updated: 2026-10-31T20:26:15Z
---

# Later normalized pd repeats complete an existing odd class

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4392_normalized_repeat_completion/_proof|_proof]]: An actual later normalized repeat supplies an odd-source zero-evaluation companion, giving full odd-saturated membership conditional on one odd-next class.

***

**Standing.** Author-recorded proof, tier 0, stale. No independent verification or Lean warrant is claimed. L528 remains open. It is stale because it rests on [[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358, which is refuted as stated]], and on L4390, which is stale for the same reason; only an independent re-verification of the whole card lifts the mark.

**Dependency roles.** [[theory/g2_divergence/L4350_arbitrary_profile_integral_alignment/_index|L4350]], [[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358]], [[theory/g2_divergence/L4390_selected_primitive_image/_index|L4390]] supply alignment, bounded normalized codes and the primitive-image classification.

The [proof](_proof.md) includes the exact scope and controls.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/selected_cosets|The selected-coset sketch records what remains necessary for L528]].

**How to verify.** Read the proof and, from the repository root, run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/_index|The evidence page states the finite domains and arithmetic model]].
The infinite conclusions use the written deductions, not the samples.

## Roadmap

The stated result is complete at author standing.
[[theory/g2_divergence/L4394_fixed_refinement_pd_completion/_index|L4394 supplies actual pd odd-next classes and charges this companion at critical height]].
The additional same-bank primitive-height saving remains open.

Lifting the stale mark needs an independent re-verification of the whole card, with L4358's clauses taken from [[theory/g2_divergence/L13250_divergent_adaptive_residue_normalization/_index|L13250, which states them with their divergence hypotheses]], once L4390 is re-verified.
