---
name: theory/g2_divergence/L4376_refined_pd_unit_completion
title: Refined unit completion on actual present-dominated starts
desc: "Finite refinement turns positive pd phase density into unit row interpolation on one orbit; bounded coefficients tune the complete image to critical height only."
tags: []
sources: []
id: L4376
statement: |
  Assume a positive integer shortcut Collatz orbit is divergent and has
  cofinal present-dominated times of bounded depth. Assume explicitly that
  its normalized deposits c_t converge to a finite c_infinity. Write
  z_0=x_0+1, C=1+c_infinity, xi=z_0+c_infinity, R=xi/C and
  p=ceil(100 xi/z_0). For every m>=2 and every positive tolerance there
  exist arbitrarily late original pd starts, a common nonnegative integer
  refinement h, and integer coefficients gamma with sum gamma_i=0, such
  that all residual levels ell_(t_i+s)-h are nonnegative through s=m,
  the canonical modified clocks have the same increments, and the
  minimally aligned refined quotient rows satisfy N_0=...=N_(m-1)=0,
  N_m=1. Unit completion alone needs at most four starts and coefficient
  l1 norm at most four. With at most six starts and l1 norm at most
  4+2p, the first scaled source can be made arbitrarily close to 1/z_0.
  These coefficients are primitive. For their complete integer pair
  (A_m,B_m), evaluated on that same seed, the odd gcd is one and the
  primitive surplus tends to log_2 z_0 as the tolerance tends to zero.
  Along orders tending to infinity, nonzero primitive source coefficients,
  heights and precisions can all tend to infinity, with this same critical
  surplus limit. There is no bound on h or on occurrence time relative to
  the original levels. Full column weights, residues and their corrections
  remain charged; no unbounded-surplus conclusion is asserted.
status: proved
standing: stale
tier: 0
depends_on: ["L4358", "L4360", "L4361", "L4367"]
created: 2026-10-27T02:37:52Z
updated: 2026-10-31T20:26:15Z
---

# Refined unit completion on actual present-dominated starts

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4376_refined_pd_unit_completion/_proof|_proof]]: A dominated phase submeasure, finite refinement, a two-jump inverse and exact source tuning give actual-pd critical images.

***

**Standing.** Author-recorded conditional proof, tier 0, stale. The finite-deposit
premise is explicit. No independent verification, keystone classification,
or proof of L528 is claimed.
It is stale because it rests on
[[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358, which is refuted as stated]],
and on L4360, L4361 and L4367, which are stale for the same reason; only
an independent re-verification of the whole card lifts the mark.

The [proof](_proof.md) uses
[[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358's exact normalization]] (which L4358's refutation as stated
leaves standing),
[[theory/g2_divergence/L4361_finite_deposit_shadow_alignment/_index|L4361's fixed-order shadow]],
[[theory/g2_divergence/L4367_clean_pd_bank_extraction/_index|L4367's pd density]],
and [[theory/g2_divergence/L4360_first_failed_shift_primitive_content/_index|L4360's complete content identity]].
It bypasses canonical full-phase coverage by enlarging the family through
a charged finite refinement.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/refined_completion|The research account retains the exact correction and the remaining level-relative question]].

**How to verify.** Read the proof, then run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`.
The checks cover the finite jump identities and complete transport; they do
not establish the measure-theoretic or infinite-orbit premises.

## Roadmap

Selected height beyond the critical limit remains open. Bounded coefficients
alone do not control the refinement or the original residues.

Lifting the stale mark needs an independent re-verification of the whole
card, with L4358's clauses taken from
[[theory/g2_divergence/L13250_divergent_adaptive_residue_normalization/_index|L13250, which states them with their divergence hypotheses]],
once L4360, L4361 and L4367 are re-verified.
