---
name: theory/g2_divergence/L4402_coupled_resolvent_space
title: A coupled radial and dyadic space for integer resolvents
desc: A Hilbert norm with bounded shortcut transfer and full dyadic projectors, explicit monomial cost, and proper separation of distinct positive integer monomials.
tags: []
sources: []
id: L4402
statement: |
  On complex polynomials with positive integer exponents define
  E_q(p)=2^(-q) sum_(zeta^(2^q)=1)|p(zeta)|^2 and
  R_q(p)=2^(-q) sum_(zeta^(2^q)=1) integral_0^infinity
  (1+|log z|)^2 |p(zeta*exp(-z))-p(zeta)*exp(-z)|^2 dz/z,
  for q>=0. Put beta_q=1/[(q+1)(q+2)] and
  ||p||_X^2=sum_(q>=0) beta_q*(E_q(p)+R_q(p)). This is a
  finite Hilbert norm on these polynomials. On its completion the
  transfer L_a(u^m)=u^(T_a(m)), where T_a(m)=m/2 for even m
  and (a*m+1)/2 for odd m, is bounded for each odd integer a>=3.
  The projector Pi_q selecting exponents -1 modulo 2^q has norm
  at most q+1 for every q>=0. With
  I_2(X,Y)=integral_0^infinity (1+|log z|)^2
  |exp(-X*z)-exp(-Y*z)|^2 dz/z,
  every positive integer n satisfies
  ||u^n||_X^2=1+I_2(n,1)<=C*(1+log(n+1))^3 for an absolute C.
  For distinct positive integers X,Y and v=v_2(X-Y),
  ||u^X-u^Y||_X^2=(1-1/(v+2))*I_2(X,Y)
  +(2+I_2(X,1)+I_2(Y,1))/(v+2), and this is at least
  c*(1+log(max(X,Y)))^2 for an absolute c>0.
  Consequently a positive integer sequence N_t has only finitely
  many nonzero errors N_t != T_a(N_(t-1)) if the analytic series
  sum_(t>=1) s^t*(u^(N_t)-u^(T_a(N_(t-1)))) has uniformly bounded
  global time-circle squared X norm for 0<|s|<1.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T15:30:00Z
updated: 2026-10-26T15:48:04Z
---

# A coupled radial and dyadic space for integer resolvents

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4402_coupled_resolvent_space/_proof|_proof]]: Corrected radial profiles give bounded operators and an exact norm formula that makes nonzero integer orbit errors uniformly separated.

***

**Standing.** Author-recorded proof, tier 0. The norm and operator
statements do not give a local resolvent bound or prove L528.

The [proof](_proof.md) uses the same polynomial at every dyadic angle
and on its inward radial ray. The source remains the original monomial
u^n. The arithmetic gain is the bound v_2(X-Y)<=log_2(max(X,Y)) for
one nonzero ordinary integer difference, inside an exact joint norm.

The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/coupled_operator/_index|coupled
operator argument uses this space to retain the forcing and the full
depth projectors]]. The
[[theory/g2_divergence/L4401_sparse_integer_resolvent_errors/_index|sparse
integer error construction illustrates why weaker, separately measured
errors do not suffice]]; it is a comparison, not a premise of this proof.
The [[theory/g2_divergence/_index|divergence area distinguishes such
operator tools from a pointwise exclusion of divergent orbits]].

**How to verify.** Read the proof. From the repository root run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/coupled_operator/evidence/main.py`.
The finite controls check corrected transfer, residue orthogonality,
projectors, and the failed coercivity candidates. Numerical quadrature
tests examples; it supplies no premise of the analytic proof.

## Roadmap

The norm construction and its stated consequences are complete at
author standing. A source-dependent, time-localized coercive estimate
for an actual H2 orbit remains open in the linked research argument.
