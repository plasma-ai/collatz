---
name: theory/g1_tower/L3511_prescribed_direction_guard
title: A prescribed low-degree part and its integer height obstruction
desc: Finite real sums certify a positive-bank sign guard, while a bounded digit-series control forces exponential height on cheap prescribed lifts.
tags: []
sources: []
id: L3511
statement: |
  Let f be a formal power series with nonnegative integer coefficients,
  q=2/3, b>=1,
  N>L>=J>0, and P(x,z)=c z+sum_(k=1..D,j=J..L) a_(k,j)x^j z^k-B(x)
  be integral, with c nonzero, B the truncation through L of the first
  two terms evaluated at f, and ord_x P(x,f(x))>=N+1.
  Set F_L=sum_(i<=L)f_i q^i and
  E_b=sum_(k,j)|a_(k,j)|q^j(b^k+sum_(i<=L-j)[f^k]_i q^i).
  If E_b<|c|(1+F_L), P(q,-Z) has sign -c for every real Z in [1,b].
  If its full primitive paid gain exceeds one, this excludes a positive
  integer original bank in that interval. For the bounded digit series
  defined by a_0=-7, c_n=a_n mod 2, a_(n+1)=3(a_n-c_n)/2, one has
  f(q)=-7 in Q_2. On this control, for b>=7 any degree-D integer
  source of formal contact N+1 whose image is nonzero at -7 has
  A-coefficient height H>=2^(N+1)/(3^L C_(D,b)), where
  C_(D,b)=3 sum_(k=1..D)(b^k+3^k). Thus an all-series inference of
  subexponential prescribed height from critical growth alone is false.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T12:05:55Z
updated: 2026-10-27T12:18:31Z
---

# A prescribed low-degree part and its integer height obstruction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3511_prescribed_direction_guard/_proof|_proof]]: Finite real sums certify a positive-bank sign guard, while a bounded digit-series control forces exponential height on cheap prescribed lifts.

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
