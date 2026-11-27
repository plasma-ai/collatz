---
name: theory/g2_divergence/L4818_selected_correlation_energy_requirement
title: "Small coherent filter cost requires selected quadratic collision energy"
desc: "A necessary Schur condition forces order N squared selected autocorrelation energy at critical scale, even for the weaker bounded-sum mass supplier."
tags: []
sources: []
id: L4818
statement: |
  Let S_(N,r), a_N, lambda=4^(-r) and b_(N,r) be as in L4807,
  and put R_(N,r)=sum_(alpha=(h,delta) in S_(N,r),h>0) a_N(alpha)^2.
  If b_(N,r)<=epsilon<1, with epsilon>=0, then
  R_(N,r)>=[lambda*N-epsilon/(1-epsilon)]/(2*lambda^2).
  At N=4^r this is R_(N,r)>=N^2*(1-2epsilon)/(2*(1-epsilon)).
  Also b_(N,r) is nonincreasing in r. Therefore a uniform bound C
  for sum_(r<J)b_(N,r) implies b_(N,r)<=C/(r+1) whenever r<J.
  In particular along critical cuts N=4^r with r<J and r tending
  to infinity, such a bounded sum requires R_(N,r)>=(1/2-o(1))*N^2.
  This is a necessary condition, not a sufficient inverse-Gram estimate.
status: proved
tier: 0
depends_on: [L4807]
created: 2026-10-27T14:18:00Z
updated: 2026-10-27T14:29:14Z
---

# Small coherent filter cost requires selected quadratic collision energy

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4818_selected_correlation_energy_requirement/_proof|_proof]]: Author proof of L4818: A necessary Schur condition forces order N squared selected autocorrelation energy at critical scale, even for the weaker bounded-sum mass supplier.

***

**Standing.** Author-recorded proof, tier 0. No independent examination or formal verification is claimed.

[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/_index|The retained phase-bank argument]] explains this result's role in the open logarithmic mass supplier.

The [proof](_proof.md) gives the argument. The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/evidence/_index|shared exact evidence]] reconstructs the finite witnesses and controls; finite checks do not prove the uniform or asymptotic assertions.

## Roadmap

The stated proposition is complete at author standing. The uniform actual-source supplier remains open in L4817.
