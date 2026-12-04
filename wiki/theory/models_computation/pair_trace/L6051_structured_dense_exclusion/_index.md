---
name: theory/models_computation/pair_trace/L6051_structured_dense_exclusion
desc: "Elementary substitution tilings force increasing repetition margins for two dense coded subshifts."
tags: []
sources: []
id: L6051
statement: |
  No positive integer has a T-parity tail in either of the following
  coded subshifts, including arbitrary parity-symbol shifts:
  (i) the Fibonacci substitution A->AB, B->A with A=110 and B=1110;
  (ii) the Thue-Morse substitution 0->01, 1->10 with h(0)=011 and h(1)=1.
  In the first coding, repeated factors of periods ell_k occur at times
  t<=6 ell_k with margin at least (17/2-21 log2(3)/4)ell_k-log2(3).
  In the second, periods ell=2^(k+1) occur at times t<=4ell with margin
  at least (6-15 log2(3)/4)ell-3log2(3). Both coefficients are positive.
status: proved
tier: 0
depends_on: [L6050]
created: 2026-10-27T23:58:00Z
updated: 2026-10-28T00:12:18Z
---

# theory/models_computation/pair_trace/L6051_structured_dense_exclusion

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6051_structured_dense_exclusion/_proof|_proof]]: Elementary substitution tilings force increasing repetition margins for two dense coded subshifts.

[[theory/models_computation/pair_trace/L6051_structured_dense_exclusion/evidence/_index|evidence/]]: Check Fibonacci and Thue-Morse coded repetitions and exact positive margin slopes.

***

The [proof](_proof.md) states the complete conventions, integer inputs, and scope. Standing is author-recorded, tier 0; no independent examination or Lean warrant is asserted.

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/source_entry/arithmetic_selection/_index|The arithmetic-selection sketch]] explains how this result constrains the still-open fixed-source JOIN construction.

## Roadmap

The stated result is established at author standing. The original-source supplier, the signed annular estimate and nontrivial positive-cycle exclusion remain open. The claim does not supply a universal gaining head.

Dependency roles: [[theory/models_computation/pair_trace/L6050_orbit_point_repetition/_index|L6050 supplies the orbit-point repetition inequality used in this proof]].
