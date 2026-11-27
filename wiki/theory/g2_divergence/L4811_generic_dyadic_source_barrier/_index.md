---
name: theory/g2_divergence/L4811_generic_dyadic_source_barrier
title: "Generic dyadic sources have shallow returns and growing grid mass"
desc: "Biased product parity laws satisfy literal-depth H2(0) but have the minimal fourth moment and growing logarithmic mass on sufficiently fine primitive grids; fixed ordinary sources are outside the conclusion."
tags: []
sources: []
id: L4811
statement: |
  Let a>=3 be odd, c=1 or -1, and give the 2-adic shortcut map
  T_a,c the law whose parity sequence is independent with odd probability
  rho in (0,1). Put r=max(rho,1-rho), d_t=v2(xi_t+1), and define full pd
  by d_(k+h)<=d_k+floor(2*h/3) for every h>=0. Almost surely there are
  cofinally many full pd times of depth zero. For any integer Q(N)>=1 with
  sum_N N^3*r^(Q(N)-1)<infinity, average F_N(s,zeta)=sum_(t<N)s^t*zeta^xi_t
  over the time circle and primitive 2^Q(N)-th roots. Almost surely, for all
  sufficiently large N, its second and fourth moments are N and 2*N^2-N,
  and its logarithmic mean is at least log(1+N/2)/8. This law assigns zero
  mass to every fixed ordinary integer source; the statement does not
  refute a supplier requiring one literal positive-integer source at all cuts.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T11:50:00Z
updated: 2026-10-27T11:55:48Z
---

# Generic dyadic sources have shallow returns and growing grid mass

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4811_generic_dyadic_source_barrier/_proof|_proof]]: Biased product parity laws satisfy literal-depth H2(0) but have the minimal fourth moment and growing logarithmic mass on sufficiently fine primitive grids; fixed ordinary sources are outside the conclusion.

***

**Standing.** Author-recorded proof, tier 0. No independent examination or formal verification is claimed.

The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/source_phase_filters|source-phase filter argument]] explains how this proposition enters the logarithmic mass supplier and identifies the remaining arithmetic gap. It does not settle L528.

The [proof](_proof.md) gives the mathematical deductions. The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/evidence/_index|shared evidence]] recomputes the finite witnesses and exact certificates; finite checks do not prove the uniform or asymptotic assertions.

## Roadmap

The stated proposition is complete at author standing. The uniform actual-source estimate remains open in L4812.
