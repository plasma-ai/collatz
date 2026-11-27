---
name: theory/g2_divergence/L10293_finite_signed_refund_charges
title: "Finite signed refunds with summable approximation charges"
desc: "Exact rational Fourier conjugate gradients construct valid logarithmic charges with certified summable slack; their boundedness remains an arithmetic question."
tags: []
sources: []
id: L10293
statement: |
  For one original native positive shortcut orbit and N>=1 put
  b_N=1+|F_N|^2+|D_N|^2 and E_N(h)=integral b_N|h|^2.
  In the lexicographic Fourier space of L10292, from any finite rational
  predictor h_old of constant 1, exact conjugate gradients give finite
  rational predictors h_k with
  0<=E_N(h_k)-exp W_N<=4 E_N(h_old) r_N^(2k),
  where r_N=(2N-1)/(2N+1). Early zero residual is an exact optimum.
  Each step refunds ||g_l||^4/<p_l,D p_l>, where g_l is its projected
  gradient, p_l its conjugate direction and D=P_+ M_(b_N).
  For positive cuts N_j tending to infinity and tolerances delta_j=2^(-j-2), j>=0, refit to this
  certified error, and write A_j=E_(N_j)(h_j).
  The computed charges e_j=log(A_(j+1)/A_j)+delta_j satisfy
  W_(N_(j+1))-W_(N_j)<=e_j and
  sum_(j<J)e_j<=log(A_J/A_0)+1/2.
  No sourcewise upper bound for A_J on the shallow-return class is asserted.
status: proved
tier: 0
depends_on: [L10292]
created: 2026-10-28T19:50:00Z
updated: 2026-10-28T20:04:18Z
---

# Finite signed refunds with summable approximation charges

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L10293_finite_signed_refund_charges/_proof|_proof]]: Exact rational Fourier conjugate gradients construct valid logarithmic charges with certified summable slack; their boundedness remains an arithmetic question.

[[theory/g2_divergence/L10293_finite_signed_refund_charges/endpoint_slack|endpoint_slack]]: An original full-pd cycle window refutes an uncorrected difference-of-upper-bounds charge and isolates the certified slack needed by the refit.

***

**Standing.** Author-recorded proof, tier 0. No independent examination or formal verification is asserted.

Read the [argument](_proof.md) for definitions, quantifiers and limits.

**Dependency role.** [[theory/g2_divergence/L10292_lexicographic_density_optimizer/_index|L10292 identifies the full normalized optimum approximated by the algorithm]].

## How to verify

Read the argument. The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/signed_transport/evidence/_index|shared exact evidence]]
recomputes the stated finite controls with rational coefficients and native
integer orbits. It does not infer an infinite bound from sampled prefixes.

## Roadmap

The stated result is complete at author scope. The
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/signed_transport/_index|signed transport sketch]] locates its role and the remaining
quantitative supplier. No result here proves L528 or an ordinary-source
block exclusion.
