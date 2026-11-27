---
name: theory/g2_divergence/L4373_actual_column_source_budget
title: "A source budget including actual clock events"
desc: "Homogeneous aligned relations obey a uniform coefficient and remaining-deposit source bound, even on unclean banks; small source limits every later nonzero primitive surplus."
tags: []
sources: []
id: L4373
statement: |
  Let one positive shortcut Collatz orbit have finite c_infinity, with
  canonical normalization from L4358. Set C=1+c_infinity,
  R=(z_0+c_infinity)/C>=1, eta_a=c_infinity-c_a and epsilon=eta_a/C<=1/4.
  For a continued-fraction denominator q of rho=log_3(2), set
  J=1+floor(3R) and D=3J epsilon+(8J+36R+6)/q.
  With alpha'_t=3^O'_t/2^t and phi_t=u_t/alpha'_t, every t>=a satisfies
  |q^(-1) sum_(s<q) phi_(t+s)/C-mu_R|<=D, where
  mu_R=integral_0^1 floor(R 3^theta)/3^theta dtheta>=R/2.
  For arbitrary cuts t_i>=a and any homogeneous integer relation
  sum_i gamma_i 3^(M_s-[O'_(t_i+s)-O'_(t_i)]) u_(t_i+s)=0
  for 0<=s<q, with M_s at least every bracketed count, put
  S=sum_i gamma_i alpha'_(t_i), W=sum_i |gamma_i|alpha'_(t_i), H=sum_i |gamma_i|.
  Then |S|<=2DW/R<=6DH/[CR(1-epsilon)], without a span or cardinality bound.
  Thus H(epsilon+1/q)->0 forces S->0. At every nonzero later image with
  minimal alignment, the full primitive surplus sigma satisfies
  2^sigma<=1/(1-3z_0|S|) whenever 3z_0|S|<1. No constant column is allowed
  in the zero relations. No height bound for all growing coefficients follows.
status: proved
standing: stale
tier: 0
depends_on: ["L4358", "L4361", "L4365"]
created: 2026-10-27T00:02:51Z
updated: 2026-10-31T20:26:15Z
---

# A source budget including actual clock events

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4373_actual_column_source_budget/_proof|_proof]]: Homogeneous aligned relations obey a uniform coefficient and remaining-deposit source bound, even on unclean banks; small source limits every later nonzero primitive surplus.

***

**Standing.** Author-recorded proof, tier 0, stale. No independent examination
or Lean warrant is claimed. This result does not settle L528.
It is stale because it rests on
[[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358, which is refuted as stated]],
and on L4361 and L4365, which are stale for the same reason; only an
independent re-verification of the whole card lifts the mark.

The [proof](_proof.md) establishes the stated scope. Its dependencies are
[[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358]], [[theory/g2_divergence/L4361_finite_deposit_shadow_alignment/_index|L4361]], [[theory/g2_divergence/L4365_small_source_shifted_surplus/_index|L4365]]; their mathematical roles are stated in the proof.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/source_budget|The source and height analysis places the result in the whole-target sketch]].

**How to verify.** Read the proof and run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`
from the repository root. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/_index|evidence page gives the finite domains and limitations]].
The infinite conclusions rest on the written arguments, not the finite tests.

## Roadmap

The stated proposition is proved at author standing. Selected full primitive
height on an actual H2 history remains open.

Lifting the stale mark needs an independent re-verification of the whole
card, with L4358's clauses taken from
[[theory/g2_divergence/L13250_divergent_adaptive_residue_normalization/_index|L13250, which states them with their divergence hypotheses]],
once L4361 and L4365 are re-verified.
