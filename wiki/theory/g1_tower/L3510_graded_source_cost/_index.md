---
name: theory/g1_tower/L3510_graded_source_cost
title: Paid source images at a regular dyadic slope
desc: Row-content removal and graded coefficient columns give inexpensive nonzero images when coefficient height and dyadic valuation share a subcritical rational slope.
tags: []
sources: []
id: L3510
statement: |
  Let p>=3 be odd, lambda=a/s>=0 with integers a>=0,s>=1, and
  f an integer formal power series. Suppose h(N)=o(N) bounds every nonzero f_n with n<=N by
  lambda*n-h(N)<=v2(f_n) and log2|f_n|<=lambda*n+h(N).
  Assume 2^(1+lambda)<p. If 1<c<1+D/s and
  (1+lambda)c>log2 p, then for each fixed b>=1 and all sufficiently
  large L there are integer sources Q(x,z) of x-degree ell<=L and
  z-degree at most D, with Q(2/p,z) nonzero, formal contact at least
  floor(cL)+1, log2 W_(ell,b)(Q)<=L log2 p+o(L), and certified
  dyadic order at least (1+lambda)cL-o(L). Thus their primitive paid
  gains tend to infinity. No prescribed-bank nonvanishing is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T12:05:55Z
updated: 2026-10-27T12:18:31Z
---

# Paid source images at a regular dyadic slope

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3510_graded_source_cost/_proof|_proof]]: Row-content removal and graded coefficient columns give inexpensive nonzero images when coefficient height and dyadic valuation share a subcritical rational slope.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent
review or Lean proof is claimed.

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/growing_sources/_index|whole-source argument]] explains this result's role and its limits in
the L527 sketch. The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/growing_sources/evidence/_index|exact evidence]] reconstructs finite sources,
their literal costs and arithmetic controls; finite checks do not replace
the infinite proof.

## Roadmap

The stated proposition has no remaining proof gap at its recorded standing.
Root separation at controlled integer source height on arbitrary H1 prefixes
remains a separate open obligation in the linked research argument.
