---
name: theory/g2_divergence/L10296_original_shallow_prediction_gain
title: "Original shallow-return prediction gain supplier"
desc: "The open arithmetic gain needed by full signed prediction, with its exact L528 equivalence and retained ordinary-source block restrictions."
tags: []
sources: []
id: L10296
statement: |
  For every positive integer n and V>=0 whose ternary shortcut orbit has
  cofinally many full-pd times of depth at most V, there exist such times
  N_j tending to infinity and a constant C(n,V)<infinity with
  I_(N_j)>=log(2N_j+1)-C(n,V).
  Here d_t=v2(T^t(n)+1), a full-pd time k means
  d_(k+h)<=d_k+floor(2h/3) for all h>=0, and I_N is the full prediction
  gain -sum_(l>=1)integral_u log(1-|kappa_(N,l)(u)|^2) for the time
  Toeplitz symbol b_N=1+|sum_(t<N)s^t u^(T^t(n))|^2+|sum_(t<N)s^t|^2.
  The kappa are the scalar reflection coefficients of this positive symbol.
  Equivalently W_(N_j)=integral log b_(N_j) is bounded. This is open.
status: open
depends_on: [L4405, L10287, L10292, L10293]
created: 2026-10-28T19:50:00Z
updated: 2026-10-29T00:28:38Z
---

# Original shallow-return prediction gain supplier

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L10296_original_shallow_prediction_gain/_proof|_proof]]: The open arithmetic gain needed by full signed prediction, with its exact L528 equivalence and retained ordinary-source block restrictions.

***

**Standing.** Open. Neither the estimate nor any of its equivalent formulations is proved here.

Read the [argument](_proof.md) for definitions, quantifiers and limits.

**Dependency roles.** [[theory/g2_divergence/L4405_orbit_hardy_interpolation_criterion/_index|L4405 consumes bounded original mass to force a bounded orbit]]; [[theory/g2_divergence/L10287_anchored_source_transport/_index|L10287 compares that mass with W]]; [[theory/g2_divergence/L10292_lexicographic_density_optimizer/_index|L10292 identifies the full prediction optimum]]; [[theory/g2_divergence/L10293_finite_signed_refund_charges/_index|L10293 supplies finite charges with certified summable slack]].

## How to verify

Read the argument. The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/signed_transport/evidence/_index|shared exact evidence]]
recomputes the stated finite controls with rational coefficients and native
integer orbits. It does not infer an infinite bound from sampled prefixes.

## Roadmap

The
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/signed_transport/_index|signed transport sketch]] locates its role and the remaining
quantitative supplier. No result here proves L528 or an ordinary-source
block exclusion.

The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/signed_transport/joint_schur/residue_factors|complete complementary determinant]]
and [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/signed_transport/joint_schur/boundary_flux|native weighted boundary flux]]
are exact locations of this same unpaid estimate. Their generic
countermodels do not refute the original native statement.
