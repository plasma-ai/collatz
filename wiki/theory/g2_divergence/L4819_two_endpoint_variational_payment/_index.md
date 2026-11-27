---
name: theory/g2_divergence/L4819_two_endpoint_variational_payment
title: "Both source endpoints cost a summable variational error"
desc: "A bounded endpoint perturbation changes a quadratic variational minimum by a summable scale error, paying both original orbit endpoints once at each cut."
tags: []
sources: []
id: L4819
statement: |
  Let V be a finite-dimensional space of trigonometric polynomials on a
  normalized torus containing 1. For trigonometric polynomials P,Q and
  lambda>0 put beta_V(P,lambda)=min_(q in V)
  (||1-q||_2^2+lambda||Pq||_2^2). If |P-Q|<=2 everywhere, then
  |beta_V(P,lambda)-beta_V(Q,lambda)|<=min(1,2 sqrt(lambda)+4 lambda).
  For one original shortcut integer history, put F_N=sum_(t<N)s^t u^(x_t)
  and Q_N=s L F_N=F_N+s^N u^(x_N)-u^(x_0). In any prescribed spaces
  V_(N,r) containing 1, use the same space for F_N and Q_N, with minima
  v_(N,r) and w_(N,r) at lambda=4^(-r). For every integer J>=0,
  |sum_(r<J)v_(N,r)-sum_(r<J)w_(N,r)|<=10/3 and
  M_N<=log(4)*(sum_(r<J)w_(N,r)+10/3)+N4^(-J).
  All time and spatial phases, and both endpoint monomials, are retained.
status: proved
tier: 0
depends_on: [L4807]
created: 2026-10-27T17:05:33Z
updated: 2026-10-27T17:05:33Z
---

# Both source endpoints cost a summable variational error

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4819_two_endpoint_variational_payment/_proof|_proof]]: Author proof of L4819: A bounded endpoint perturbation changes a quadratic variational minimum by a summable scale error, paying both original orbit endpoints once at each cut.

***

**Standing.** Author-recorded proof, tier 0. No independent examination or formal verification is claimed.

The dependence on [[theory/g2_divergence/L4807_positive_mixed_filter_budget/_index|L4807's full-mass variational bound]] is only in the final mass inequality; the perturbation lemma is proved directly. The statement applies to the entire polynomial and therefore includes both source-phase components without a sign assumption on their correction. It also holds for signed-three and quinary histories, so it supplies no ternary arithmetic gain by itself.

The successor does not define a new bank: eligibility, past columns and their coefficients still come from the original history. [[theory/g2_divergence/L4820_positive_scale_dissipation_budget/_index|L4820 uses this endpoint payment in a positive scale budget]].

The [proof](_proof.md) is complete at author standing. The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/evidence/_index|shared exact evidence]] checks the stated finite witnesses and algebraic identities; it does not establish an infinite conclusion by extrapolation.

## Roadmap

The stated proposition is complete at author standing. [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/_index|The same-source budget sketch]] identifies the remaining arithmetic estimate needed for L528.
