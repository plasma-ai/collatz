---
name: theory/g2_divergence/L806_primitive_factor_first_failure
title: Primitive-factor height and first-failure rational exclusion
desc: |
  L806: a short integer multiple bounds its primitive recurrence factor
  exponentially. A first later discrepancy not divisible by 256 then
  gives a rational-value lower bound without a triangular tail budget.
tags: []
sources: []
id: L806
statement: |
  Let a_j in {-1,1} for j>=0, F(X)=sum a_j X^j and
  F_2=sum a_j(128/243)^j in Z_2. Let r>=2 and H>=1. Suppose
  G in Z[X] is primitive, 1<=deg G<=r+1, G(0)!=0, G(1)=0,
  and [GF]_j=0 for r+2<=j<=3r. Suppose a nonzero q in Z[X]
  has degree at most 2r, coefficient sup norm at most H, and is
  divisible by G in Q[X]. Write W=||G||_1. Then
  W<=2^(r+1) sqrt(2r+1) H. If the source is not eventually
  periodic, there is a first N>=3r+1 with delta=[GF]_N!=0.
  Whenever such an N exists and 256 does not divide delta,
  set R=N-r-2 and t=v_2(delta), so 1<=t<=7. For every
  representation F_2=u/v with integers u,v and v!=0, one has
  2^(7R+t)<W(243/128)^(r+2)(|u|+(243/115)|v|), and hence
  |u|+(243/115)|v|>2^(12r-9)/(sqrt(2r+1)H).
  Consequently F_2 is irrational if these hypotheses with H<=2^r,
  a finite first N, and 256 not dividing delta hold at unbounded r
  of one fixed source. No occurrence of these inputs is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T06:22:32Z
---

# Primitive-factor height and first-failure rational exclusion

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L806_primitive_factor_first_failure/_proof|_proof]]: Multiplicative Mahler measure bounds a primitive factor of a short
integer polynomial. The integer peel and the even discrepancy tail
turn a first failure into an explicit rational-value lower bound.

[[theory/g2_divergence/L806_primitive_factor_first_failure/evidence/_index|evidence/]]: Exact checks of primitive factor extraction, relation indexing, rational
peels, the parity endpoint, a cancellation control and the retained
long-prefix source. No infinite source occurrence is certified.

***

**Standing.** Elementary author proof by Plasma AI, tier 0. The
factor estimate is classical; its derivation and the rational-value
argument are included in full. No independent verification is recorded.

The conclusion requires only one short nonzero multiple of the supplied
primitive G. A principal space of short sum-zero relations can supply
such a multiple, but existence of that space is not part of this claim.
The first-discrepancy condition is a separate hypothesis. Primitivity,
aperiodicity and low signed collision do not establish it here.

The relation-run argument extends the parity observation in L797:
G(1)=0 makes every subsequent discrepancy even, so the first term is
uniquely of least 2-adic valuation even at t=7. The proof rederives
the integer peel and its growth estimate and uses no outside theorem
about the source. The factor estimate is the Mignotte inequality
recorded in [[../library/abbott_2009_bounds_factors_zx/_index|Abbott,
section 3.2, printed page 7]];
the source statement was inspected, and the proof below supplies the
needed specialization independently of its cited literature.

This is a rational-value exclusion, not an integral modular selector.
In the original-sign application, the candidate SM0/U/I.5 interface
would give a rational value to a positive realizer. The claim supplies
no new 5-or-23 jump, no weighted-composition extension, and no proof
of P5 or full L528. The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/primitive_factor_failure/_index|principal-space
composition]] states the remaining source input and separates the
original selector from this alternative consumer.

## Roadmap

The conditional inequality is complete at author tier 0. The remaining
source obligation is unbounded supply of the short multiples and exact
prefixes with a first discrepancy not divisible by 256, or a different
noncancellation certificate when that divisibility holds.
