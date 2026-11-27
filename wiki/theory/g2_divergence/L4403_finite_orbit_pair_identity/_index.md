---
name: theory/g2_divergence/L4403_finite_orbit_pair_identity
title: A finite orbit pair identity with localized endpoints
desc: A valuation kernel gives an exact parity-energy identity at every finite orbit cut, with source and terminal contributions uniformly bounded after smooth time localization.
tags: []
sources: []
id: L4403
statement: |
  Let a and c be odd integers with a>=3, let T(x)=x/2 for even x and
  (a*x+c)/2 for odd x on Z_2, and let x_t=T^t(n). For
  s=rho*exp(i*theta), 0<rho<1, put q=rho^2 and
  J_q(x,y)=q^(v_2(x-y)) for x!=y, with J_q(x,x)=0.
  For N>=1 define A_N=sum_(t<N)(-1)^(x_t)*s^t,
  Z_N=sum_(t<N)s^t,
  D_N=sum_(t,u<N; x_t even,x_u odd)
      s^t*conjugate(s)^u*J_q(x_(t+1),x_(u+1)),
  R_N=sum_(1<=t<N)s^t*J_q(x_t,n), and
  V_N=sum_(1<=t<N)s^N*conjugate(s)^t*J_q(x_N,x_t).
  Then |A_N|^2+4*q*Re(D_N)+4*Re(R_N)=|Z_N|^2+4*Re(V_N).
  For every real smooth circle function eta, define
  eta_hat(h)=integral eta(theta)*exp(i*h*theta) dtheta/(2*pi).
  Both absolute integrals |integral eta*R_N| and
  |integral eta*V_N| are at most sum_(h>=1)|eta_hat(h)|,
  uniformly in N and rho. If eta is nonnegative and supported away
  from theta=0 modulo 2*pi, the integral of eta*|Z_N|^2 is also
  uniformly bounded. Repeated orbit states are allowed.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T15:30:00Z
updated: 2026-10-26T15:48:04Z
---

# A finite orbit pair identity with localized endpoints

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4403_finite_orbit_pair_identity/_proof|_proof]]: Parity splitting and the exact source-shift relation prove the finite identity; summable cutoff Fourier coefficients pay both endpoints.

***

**Standing.** Author-recorded proof, tier 0. The identity and endpoint
bounds do not estimate the mixed term D_N and do not prove L528.

The [proof](_proof.md) is finite coefficient algebra. Smooth time
localization bounds both endpoints because each positive Fourier lag
occurs at most once. No relation between the cut N and the Abel scale
1/(1-rho) is needed.

The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/localized_transfer|fixed-source
sketch applies this identity at shallow pd cuts and isolates a lower
bound on the localized mixed form]]. The
[[theory/g2_divergence/L4400_localized_original_source_bound/_index|earlier
dyadic telescope separately bounds its original-source term]]; that
result is context, not a premise of this identity. The
[[theory/g2_divergence/_index|divergence area records the remaining
pointwise exclusion problem]].

**How to verify.** Read the proof. From the repository root run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/coupled_operator/evidence/main.py`.
The pair-identity leg uses Gaussian rational arithmetic, with repeated
states, complete basin examples, signed cycles, and finite quinary
histories. Its endpoint-omission control has a nonzero exact residual.

## Roadmap

The stated identity and endpoint bounds are complete at author
standing. The localized mixed lower bound on an actual H2 orbit
remains open in the linked sketch.
