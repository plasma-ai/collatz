---
name: theory/g2_divergence/L4381_refined_source_span_price
title: "The span price of a bounded refined source"
desc: "Under finite deposits, a fixed-support bounded nonzero refined source must pay in span, refinement spread or outside-prime coefficient content; bounded common-refinement coefficients force h/span to zero."
tags: []
sources: []
id: L4381
statement: |
  On one positive shortcut orbit with finite total normalized deposit c_infinity,
  use canonical levels ell_t, k_t=O(t)-ell_t, and integer refinements h_i>=0
  held fixed along each available window [t_i,t_i+m]. Put b=min t_i,
  n=max t_i, B=n-b, Omega=max_i(k_(t_i+m)-k_(t_i)),
  w_i=3^(k_(t_i)+h_i+Omega)/2^(t_i+m), and s=sum gamma_i w_i,
  with q fixed nonzero integer coefficients. For C=1+c_infinity,
  all sufficiently late banks have w_i>=3^h_i/(9C), and their source
  projective height is at most 3 Gamma 3^Delta_h 2^B, where
  Gamma=max |gamma_i| and Delta_h=max h_i-min h_i.
  If h_min tends to infinity and 0<|s|<=M for fixed M, then, with
  G=product_i f_3(gamma_i),
  [h_min log_2 3-log_2 G]_+/(B+Delta_h log_2 3+log_2 Gamma+1) tends to zero.
  For common refinement h and uniformly bounded coefficients this forces h/B
  to zero. No statement uniform in support q is asserted.
status: proved
standing: stale
tier: 0
depends_on: ["L4380", "L4358", "L4350"]
created: 2026-10-27T08:30:00Z
updated: 2026-10-31T20:26:15Z
---

# The span price of a bounded refined source

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4381_refined_source_span_price/_proof|_proof]]: Under finite deposits, a fixed-support bounded nonzero refined source must pay in span, refinement spread or outside-prime coefficient content; bounded common-refinement coefficients force h/span to zero.

***

**Standing.** Author-recorded proof, tier 0, stale.
No independent verification or Lean warrant is claimed. This does not settle L528.
It is stale because it rests on
[[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358, which is refuted as stated]];
only an independent re-verification of the whole card lifts the mark.

[[theory/g2_divergence/L4380_charged_rational_small_sum/_index|L4380 supplies the fixed-dimensional small-sum theorem]]. [[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358 supplies the canonical clock]], which its refutation as stated leaves standing; [[theory/g2_divergence/L4350_arbitrary_profile_integral_alignment/_index|L4350 supplies the exact aligned source]].

The [argument](_proof.md) states the exact hypotheses and limitations.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/selected_cosets|The selected-coset sketch explains the remaining whole-target input]].

**How to verify.** Read the argument and, from the repository root, run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/_index|The evidence page states the checked finite domains and arithmetic model]].
The infinite statements rest on the written deductions, not on finite samples.

## Roadmap

The fixed-support source-span bound is complete at author standing. Original-integer control of tuning accuracy and occurrence height remains open.

Lifting the stale mark needs an independent re-verification of the whole card, with L4358's clauses taken from [[theory/g2_divergence/L13250_divergent_adaptive_residue_normalization/_index|L13250, which states them with their divergence hypotheses]].
