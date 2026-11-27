---
name: theory/g2_divergence/L4810_narrow_time_filter_barrier
title: "Sublogarithmic time width loses the resolvent gain"
desc: "Distinct actual histories have bounded same-lag multiplicities; even arbitrary spatial coefficients cannot rescue a filter whose time width satisfies 2^H/N tending to zero."
tags: []
sources: []
id: L4810
statement: |
  Let x_0,...,x_(N-1) be distinct states of one positive integer orbit
  of T_a,c with a>=3 odd and c=1 or -1, and put
  F_N=sum_(0<=t<N)s^t*u^x_t. For 1<=h<N let
  A_h(u)=sum_(t<N-h)u^(x_(t+h)-x_t). Then ||A_h||_2^2<=2^h*(N-h).
  Fix lambda>0 and an interval of integer time frequencies of width H
  containing zero. Allow arbitrary measurable spatial coefficients in q(s,u)
  with time support in that interval and finite weighted energy. The supremum
  of integral [2*Re q-(1+lambda*|F_N|^2)*|q|^2] over this class is at most
  2^(H+5)/N+1/(1+lambda*N/2). In particular it tends to zero whenever
  N tends to infinity and 2^H/N tends to zero. No conclusion is asserted
  for repeated-state histories or for the growing spans of L4807.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T11:50:00Z
updated: 2026-10-27T11:55:48Z
---

# Sublogarithmic time width loses the resolvent gain

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4810_narrow_time_filter_barrier/_proof|_proof]]: Distinct actual histories have bounded same-lag multiplicities; even arbitrary spatial coefficients cannot rescue a filter whose time width satisfies 2^H/N tending to zero.

***

**Standing.** Author-recorded proof, tier 0. No independent examination or formal verification is claimed.

The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/source_phase_filters|source-phase filter argument]] explains how this proposition enters the logarithmic mass supplier and identifies the remaining arithmetic gap. It does not settle L528.

The [proof](_proof.md) gives the mathematical deductions. The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/evidence/_index|shared evidence]] recomputes the finite witnesses and exact certificates; finite checks do not prove the uniform or asymptotic assertions.

## Roadmap

The stated proposition is complete at author standing. The uniform actual-source estimate remains open in L4812.
