---
name: theory/models_computation/burst_compression/L4471_rectangular_evaluation_rank
title: "Two-dimensional evaluation of the full rectangular kernel"
desc: "A Newton-polygon zero-block bound proves full row rank and rank-two evaluation without total positivity."
tags: []
sources: []
id: L4471
statement: |
  For every infinite binary sequence epsilon, put C_j=sum_{i<j} epsilon_i,
  q=8/9, z=128/243, a_j=q^(j*(j-1)/2+C_j), and F(X)=sum a_j*X^j.
  For n>=1 set M=8n and d=2n, and let K be the rational vectors r
  for which Q=sum_{k=0}^d r_k*q^(kM)*X^k and P=[QF]_(degree<=M)
  satisfy ord_0(QF-P)>=M+n+1. Then dim_Q(K)=n+1.
  For n>=2 the map r -> (P(z),Q(z)) from K to Q^2 has rank two.
  The proof uses the zero-block statement: for every integer h>=0 and nonzero U in Q[X]
  of degree at most h, the coefficient sequence of U*F has no h+2
  consecutive zeros beyond its first nonzero coefficient.
status: proved
tier: 0
lean: Collatz.L4471.claim
depends_on: []
created: 2026-10-27T23:06:14Z
updated: 2026-11-10T01:57:08Z
---

# Two-dimensional evaluation of the full rectangular kernel

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4471_rectangular_evaluation_rank/_proof|_proof]]: Exact two-adic slopes bound zero blocks of polynomial multiples and force the rectangular image to have dimension two.

***

**Statement.** For every infinite binary sequence epsilon, put C_j=sum_{i<j} epsilon_i, q=8/9, z=128/243, a_j=q^(j*(j-1)/2+C_j), and F(X)=sum a_j*X^j. For n>=1 set M=8n and d=2n, and let K be the rational vectors r for which Q=sum_{k=0}^d r_k*q^(kM)*X^k and P=[QF]_(degree<=M) satisfy ord_0(QF-P)>=M+n+1. Then dim_Q(K)=n+1. For n>=2 the map r -> (P(z),Q(z)) from K to Q^2 has rank two. The proof uses the zero-block statement: for every integer h>=0 and nonzero U in Q[X] of degree at most h, the coefficient sequence of U*F has no h+2 consecutive zeros beyond its first nonzero coefficient.

**Current verification record.** Author-recorded, tier 0, by the [complete argument](_proof.md), which has no independent review. The declaration named in the `lean:` field, `Collatz.L4471.claim`, exists in the Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide); it states the kernel dimension, the rank-two evaluation for n>=2, and the zero-block statement, and proves them along the argument. No `Fidelity.lean` pins and no independent whole-statement fidelity audit of that declaration are retained, so the tier stays as recorded (tier 0).

**Evidence.** The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/evidence/_index|exact finite checks]] retain the original local equations, full evaluated denominators and gcds, and the precise finite coverage. They do not independently verify the infinite arguments.

## Roadmap

The stated author argument has no unresolved step. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/_index|selection sketch]] identifies the separate short source-avoiding vector gap and the remaining implications toward L4465 and L528.
