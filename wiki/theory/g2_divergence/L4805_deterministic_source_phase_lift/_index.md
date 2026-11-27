---
name: theory/g2_divergence/L4805_deterministic_source_phase_lift
title: "Deterministic source-phase lift and its logarithmic baseline"
desc: "One extra source phase preserves both forcing endpoints and prefix compatibility; its mass is asymptotic to log N while the original specialization is retained separately."
tags: []
sources: []
id: L4805
statement: |
  For a positive integer orbit of T_a,c(x)=x/2 on even x and (a*x+c)/2
  on odd x, where a>=3 is odd and c is 1 or -1, let o_t count odd steps
  before t, n=x_0, F_N=sum_(0<=t<N)s^t*u^x_t,
  A_(N,t)=2^(N-t)*a^o_t for 0<=t<=N, and P_N=sum_(t<N)s^t*u^x_t*v^A_(N,t).
  Then P_N(s,u,1)=F_N(s,u), s*Lhat(P_N)=P_N+s^N*u^x_N*v^a^o_N-u^n*v^2^N,
  and P_(N+1)=P_N(s,u,v^2)+s^N*u^x_N*v^(2*a^o_N), with
  Lhat(u^x*v^A)=u^T_a,c(x)*v^(a^(x mod 2)*A/2) on the finite even-A support.
  The first N+1 states from n+2^N*h, h>=0 integer, are x_t+h*A_(N,t).
  Normalized torus moments satisfy integral |P_N|^2=N and
  integral |P_N|^4=2*N^2-N. Writing W_N=integral log(1+|P_N|^2),
  W_N/log N tends to 1 as N tends to infinity. This limit also holds
  for any deterministic choice of integer tapes and odd multiplier at each N,
  with A_(N,t) defined by their parity counts; forcing is asserted only for orbits.
  No additive bound W_N=log N+O(1) is asserted.
status: proved
tier: 0
lean: Collatz.L4805.claim
depends_on: []
created: 2026-10-27T11:50:00Z
updated: 2026-11-23T16:45:28Z
---

# Deterministic source-phase lift and its logarithmic baseline

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4805_deterministic_source_phase_lift/_proof|_proof]]: One extra source phase preserves both forcing endpoints and prefix compatibility; its mass is asymptotic to log N while the original specialization is retained separately.

***

**Standing.** Author-recorded proof, tier 0. The declaration named in the
`lean:` field, `Collatz.L4805.claim`, exists in the Lean corpus and passes the
axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, and no other independent
examination is claimed, so the tier stays as recorded.

The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/source_phase_filters|source-phase filter argument]] explains how this proposition enters the logarithmic mass supplier and identifies the remaining arithmetic gap. It does not settle L528.

The [proof](_proof.md) gives the mathematical deductions. The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/evidence/_index|shared evidence]] recomputes the finite witnesses and exact certificates; finite checks do not prove the uniform or asymptotic assertions.

## Roadmap

The stated proposition is complete at author standing. The uniform actual-source estimate remains open in L4812.
