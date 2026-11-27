---
name: theory/g2_divergence/L10292_lexicographic_density_optimizer
title: "Lexicographic optimizer and complete density refund"
desc: "Two explicit outer factors attain exp of the full logarithmic mass, and give the exact signed refund for an original window."
tags: []
sources: []
id: L10292
statement: |
  On T^2 let b be a real positive trigonometric polynomial with b>=1,
  W=integral log b, and S={(t,d):t>0,d in Z} union {(0,d):d>=0}.
  Let H_S be the closed L2 span of S. Among h in H_S with Fourier
  constant h_(0,0)=1, the minimum of integral b|h|^2 equals exp W
  and is attained uniquely by H_b with b|H_b|^2=exp W almost everywhere.
  For two such densities b_A,b_B, set r=b_B/b_A and E*_A=exp W_A.
  Then R*=integral b_B|H_A-H_B|^2
  =E*_A[integral r-exp(integral log r)]>=0,
  E*_B-E*_A=E*_A integral(r-1)-R*, and
  R*/E*_A=integral h(r)-h(exp(W_B-W_A)), h(r)=r-1-log r.
  These equalities apply to the full original densities
  1+|F_N|^2+|D_N|^2 and are not a cumulative bound.
status: proved
tier: 0
depends_on: [L10289]
created: 2026-10-28T19:50:00Z
updated: 2026-10-28T20:04:18Z
---

# Lexicographic optimizer and complete density refund

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L10292_lexicographic_density_optimizer/_proof|_proof]]: Two explicit outer factors attain exp of the full logarithmic mass, and give the exact signed refund for an original window.

***

**Standing.** Author-recorded proof, tier 0. No independent examination or formal verification is asserted.

Read the [argument](_proof.md) for definitions, quantifiers and limits.

**Dependency role.** [[theory/g2_divergence/L10289_original_density_variation/_index|L10289 supplies the full C+D-a curvature decomposition used to interpret the refund]].

## How to verify

Read the argument. The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/signed_transport/evidence/_index|shared exact evidence]]
recomputes the stated finite controls with rational coefficients and native
integer orbits. It does not infer an infinite bound from sampled prefixes.

## Roadmap

The stated result is complete at author scope. The
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/signed_transport/_index|signed transport sketch]] locates its role and the remaining
quantitative supplier. No result here proves L528 or an ordinary-source
block exclusion.
