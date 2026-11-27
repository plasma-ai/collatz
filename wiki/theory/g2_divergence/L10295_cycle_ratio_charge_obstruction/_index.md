---
name: theory/g2_divergence/L10295_cycle_ratio_charge_obstruction
title: "Positive asymptotic cost of the cycle ratio charge"
desc: "A particular time-outer Jensen charge has positive limiting cost on the fixed source-1 cycle, despite a uniform full-density mass bound."
tags: []
sources: []
id: L10295
statement: |
  For the original ternary source 1 with x_t=1,2,1,2,... put
  F_N=sum_(t<N)s^t u^(x_t), D_N=sum_(t<N)s^t,
  b_N=1+|F_N|^2+|D_N|^2 and W_N=integral_(T^2)log b_N.
  Then W_N<=log 10 for all N>=1. Nevertheless the valid upper charges
  q_K=integral_u log(integral_s b_(2K+2)/b_(2K)), K>=1,
  satisfy W_(2K+2)-W_(2K)<=q_K and
  lim_(K->infinity)q_K>=log(81/80)>1/100.
  Thus their partial sums grow linearly on this one allowed positive cycle.
  This refutes only the specified charges, not full signed transport.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T19:50:00Z
updated: 2026-10-28T20:04:18Z
---

# Positive asymptotic cost of the cycle ratio charge

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L10295_cycle_ratio_charge_obstruction/_proof|_proof]]: A particular time-outer Jensen charge has positive limiting cost on the fixed source-1 cycle, despite a uniform full-density mass bound.

***

**Standing.** Author-recorded proof, tier 0. No independent examination or formal verification is asserted.

Read the [argument](_proof.md) for definitions, quantifiers and limits.



## How to verify

Read the argument. The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/signed_transport/evidence/_index|shared exact evidence]]
recomputes the stated finite controls with rational coefficients and native
integer orbits. It does not infer an infinite bound from sampled prefixes.

## Roadmap

The stated result is complete at author scope. The
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/signed_transport/_index|signed transport sketch]] locates its role and the remaining
quantitative supplier. No result here proves L528 or an ordinary-source
block exclusion.
