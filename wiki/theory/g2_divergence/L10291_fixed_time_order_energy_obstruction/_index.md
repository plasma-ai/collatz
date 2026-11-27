---
name: theory/g2_divergence/L10291_fixed_time_order_energy_obstruction
title: "Fixed time order cannot bound distinct-orbit energy"
desc: "A sourcewise displacement count forces the time degree of a bounded-energy predictor to grow, even with unrestricted spatial coefficients."
tags: []
sources: []
id: L10291
statement: |
  For a native positive shortcut orbit of T_(a,c), odd a>=3 and c in {-1,1},
  suppose x_0,...,x_(N-1) are distinct, N>=1. Put F_N=sum_(t<N)s^t u^(x_t),
  D_N=sum_(t<N)s^t and E_N(h)=integral(1+|F_N|^2+|D_N|^2)|h|^2.
  Let h=sum_(j=0)^p s^j h_j(u), where h_0 belongs to H^2(D) with h_0(0)=1,
  and the other coefficients are arbitrary square-integrable circle functions.
  For p>=1 put D_p=16p(2^(p+1)-2), and D_0=0. Then
  E_N(h)>=(1+N/2)^max(0,1-D_p/N).
  Consequently uniformly bounded energies on distinct prefixes require
  p_N>=log_2 N-O(log log N). For an infinite native ternary concatenation
  of blocks 1101110 and 1110110, the bound improves to
  p_N>=7 log_2 N-O(log log N). Neither conclusion excludes growing order.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T19:50:00Z
updated: 2026-10-28T20:04:18Z
---

# Fixed time order cannot bound distinct-orbit energy

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L10291_fixed_time_order_energy_obstruction/_proof|_proof]]: A sourcewise displacement count forces the time degree of a bounded-energy predictor to grow, even with unrestricted spatial coefficients.

[[theory/g2_divergence/L10291_fixed_time_order_energy_obstruction/covariance|covariance]]: Exact multiplier covariance can be made arbitrarily accurate without controlling full energy; the entire single-lag spatial class has an explicit optimum.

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
