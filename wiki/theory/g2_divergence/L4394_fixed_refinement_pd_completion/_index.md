---
name: theory/g2_divergence/L4394_fixed_refinement_pd_completion
title: Fixed-refinement completion on original pd returns
desc: "Every order on a hypothetical divergent H2 orbit has an actual pd-supported odd-next selector at one fixed refinement, with critical coefficient cost and exact full content three."
tags: []
sources: []
id: L4394
statement: |
  Suppose one positive shortcut Collatz orbit diverges and has cofinal
  original pd times of bounded depth (H2). Write z_t=x_t+1 and
  2^t z_t=3^O(t) z_0+E_t. Set ell_t=floor(log_3 w_t),
  w_t=(3^O(t)+E_t)/2^t, k_t=O(t)-ell_t and K_s=ceil(s log_3 2).
  There is a fixed integer h>=0 such that, for every m>=0 and every
  onset, a finite bank of later original pd times t_i<=T admits integer
  coefficients gamma_i of sum zero and l1 norm at most
  36(m+1)2^m+2. All levels ell_(t_i+s)-h are nonnegative for
  0<=s<=m+1. With u_t=floor(z_t/3^(ell_t-h)) and
  N_s=sum_i gamma_i 3^(K_s-k_(t_i+s)+k_(t_i))u_(t_i+s), one has
  N_s=3^(K_s+1)2^(m-s) for 0<=s<=m and N_(m+1)=0.
  Thus the first m innovations vanish, the next is odd and N_0=3*2^m.
  The complete original prefix pair satisfies A z_0+B=3*2^(T+m),
  A odd and gcd(A,B)=3. Its primitive pair has evaluation 2^(T+m)
  and height at most (4*3^h/3)2^T[36(m+1)2^m+2]. The support has
  at most 4(m+1)+2 starts and can be embedded in the full intervening
  original-pd mask by zero coefficients. No finite-deposit assumption,
  occurrence rate, unbounded primitive surplus or conclusion L528 follows.
status: proved
standing: stale
tier: 0
lean: Collatz.L4394.claim
depends_on: ['L4350', 'L4358', 'L4385', 'L4392']
created: 2026-10-27T14:10:00Z
updated: 2026-11-06T20:43:05Z
---

# Fixed-refinement completion on original pd returns

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4394_fixed_refinement_pd_completion/_proof|_proof]]: A limiting pd phase interval supplies local integral three-unit jumps at every finite order; their transport combination has exact nonzero evaluation and fully charged critical cost.

***

**Standing.** Author-recorded proof, tier 0, stale. The result is conditional on
the hypothetical integer H2 orbit. The declaration named in the `lean:` field,
`Collatz.L4394.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide); it proves
within its own module the normalization, pd-window, alignment and repeat facts
that the prose proof takes from L4358, L4385, L4350 and L4392. No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of that
declaration are retained, so the tier stays as recorded. No independent
verification, keystone classification or proof of L528 is claimed.
It is stale because it rests on
[[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358, which is refuted as stated]],
and on L4385 and L4392, which are stale for the same reason; only an
independent re-verification of the whole card lifts the mark.

**Dependency roles.**
[[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358 supplies the vanishing phase error, exact residues and full column weight]], which its refutation as stated leaves standing.
[[theory/g2_divergence/L4385_bounded_gap_pd_preconditioning/_index|L4385 supplies the deposit-free pd depth dichotomy]].
[[theory/g2_divergence/L4350_arbitrary_profile_integral_alignment/_index|L4350 supplies integral alignment and innovation transport]].
[[theory/g2_divergence/L4392_normalized_repeat_completion/_index|L4392 supplies the later odd-source companion with zero aligned values]].
The [proof](_proof.md) combines these with a local integral interpolation
argument whose refinement is independent of the order.

**How to verify.** Read the proof and run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/_index|The evidence owner separates ideal phase checks from literal integer checks]].
The occurrence theorem is a written deduction, not a finite experiment.

## Roadmap

The stated completion is complete at author standing. Its surplus lower
bound is only minus O(log m). The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/selected_cosets|whole-target sketch retains the same-bank primitive-height saving as its open step]].

Lifting the stale mark needs an independent re-verification of the whole card, with L4358's clauses taken from [[theory/g2_divergence/L13250_divergent_adaptive_residue_normalization/_index|L13250, which states them with their divergence hypotheses]], once L4385 and L4392 are re-verified.
