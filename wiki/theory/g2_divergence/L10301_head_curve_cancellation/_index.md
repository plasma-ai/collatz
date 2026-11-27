---
name: theory/g2_divergence/L10301_head_curve_cancellation
title: "Linear cancellation of native head and curve contributions"
desc: "The ordinary source 4 has bounded full mass but opposite nonzero Cesaro limits for its separated curve and head increments."
tags: []
sources: []
id: L10301
statement: |
  For the positive shortcut 3x+1 orbit from n=4, let
  W_N(n)=integral log(1+|sum_(t<N)s^t u^(T^t n)|^2+|sum_(t<N)s^t|^2),
  Delta_N(n)=W_N(Tn)-W_N(n), eta_N(n)=W_(N+1)(n)-W_N(Tn).
  Then W_N(4)<=log12 for every N>=1 and every even cut N>=2 is full pd of
  depth 1. There exists rho>1/25 such that the Cesaro means of Delta_N(4)
  and eta_N(4) tend to -rho and rho respectively. Thus the separate
  cumulative terms are linearly unbounded although their sum telescopes
  to bounded mass. This refutes separate bounded-cost estimates, not the
  coupled original-source estimate of L10296. The quantitative sign uses
  the explicit numerical enclosure and arithmetic model in the proof.
status: proved
tier: 0
depends_on: [L10298]
created: 2026-10-28T22:53:06Z
updated: 2026-10-28T22:58:25Z
---

# Linear cancellation of native head and curve contributions

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L10301_head_curve_cancellation/_proof|_proof]]: The ordinary source 4 has bounded full mass but opposite nonzero Cesaro limits for its separated curve and head increments.

***

**Standing.** Author-recorded proof, tier 0. No independent examination or
formal verification is asserted.

Read the [argument](_proof.md) for the complete statement, proof and limits.

## How to verify

Read the argument and run the [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/signed_transport/evidence/_index|shared evidence]].
The finite tests supplement the proof; they do not establish an infinite
original-source mass bound.

## Roadmap

The stated result is complete at author scope. Its role and the remaining
quantitative gap are in the [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/signed_transport/joint_schur/_index|joint Schur sketch]].
Neither L528 nor any of the three full ordinary infinite block exclusions
is proved here.
