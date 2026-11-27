---
name: theory/g2_divergence/L4809_fixed_radial_filter_failure
title: "Fixed radial moment order fails even on the positive cycle"
desc: "On source 1 the best fixed-degree polynomial resolvent lower bound tends to zero, although the actual resolvent is uniformly positive at each positive scale."
tags: []
sources: []
id: L4809
statement: |
  Let x_t alternate 1,2, let N=2m, Y_N=|sum_(t<N)s^t*u^x_t|^2,
  and X_N=Y_N/N^2. For fixed d>=0 and lambda>0 let L_N,d(lambda) be
  sup_q integral [2*Re q(X_N)-(1+lambda*Y_N)*|q(X_N)|^2], where q ranges
  over polynomials of degree at most d. Put
  b_r=2^(1-2*r)*binomial(2*r,r)/(2*r-1)! times
  sum_(k=0)^(r-1)(-1)^k*binomial(2*r,k)*(r-k)^(2*r-1), r>=1,
  and H_d=(b_(i+j+1))_(0<=i,j<=d). Then H_d is positive definite and
  N*L_N,d(lambda) tends to (H_d^(-1))_00/lambda. The actual resolvent
  integral (1+lambda*Y_N)^(-1) is at least
  1-2*sqrt(lambda)/sqrt(1+4*lambda)>0 for every even N.
  Consequently fixed radial polynomial degree cannot supply a uniform
  small-scale loss estimate even on this bounded positive source.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T11:50:00Z
updated: 2026-10-27T11:55:48Z
---

# Fixed radial moment order fails even on the positive cycle

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4809_fixed_radial_filter_failure/_proof|_proof]]: On source 1 the best fixed-degree polynomial resolvent lower bound tends to zero, although the actual resolvent is uniformly positive at each positive scale.

***

**Standing.** Author-recorded proof, tier 0. No independent examination or formal verification is claimed.

The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/source_phase_filters|source-phase filter argument]] explains how this proposition enters the logarithmic mass supplier and identifies the remaining arithmetic gap. It does not settle L528.

The [proof](_proof.md) gives the mathematical deductions. The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/evidence/_index|shared evidence]] recomputes the finite witnesses and exact certificates; finite checks do not prove the uniform or asymptotic assertions.

## Roadmap

The stated proposition is complete at author standing. The uniform actual-source estimate remains open in L4812.
