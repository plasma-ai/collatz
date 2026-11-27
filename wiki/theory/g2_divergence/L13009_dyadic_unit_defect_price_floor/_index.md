---
name: theory/g2_divergence/L13009_dyadic_unit_defect_price_floor
title: "A pure dyadic unit defect has only logarithmic price saving"
desc: "The order of2 modulo powers of3 gives the complementary unit-defect obstruction without removing native endpoint factors."
tags: []
sources: []
id: L13009
statement: |
  Let a,b,v be positive integers with gcd(v,6)=1 and2^a-v3^b=1.
  For R=2^a,S=v3^b,H=R and rho=non6(RS(R-S))/H,
  a>=2*3^(b-1) and rho=(1-2^(-a))/3^b>=1/(2a).
  Consequently H<=2X^4 implies rho>=1/(2+8log_2 X), and no
  fixed B,delta>0 permit rho<=B X^(-delta) at unbounded X.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T12:18:36Z
updated: 2026-10-30T12:26:40Z
---

# A pure dyadic unit defect has only logarithmic price saving

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13009_dyadic_unit_defect_price_floor/_proof|_proof]]: Complete author-recorded proof of L13009, with the finite and source-conditioned scopes separated.

***

**Standing.** Author-recorded, tier0. The [proof](_proof.md) is elementary.
This is the pure2^a maximum orientation; it is distinct from the
u2^i versus3^j orientation in
[[theory/g2_divergence/L13003_unit_defect_one_reset_limit/_index|L13003's dyadic-valuation obstruction]].

## How to verify

Read the short exact proof. No computation or external logarithmic theorem is
required, and no numerical effective onset is asserted.

## Roadmap

The stated family is settled. Varying a nontrivial incoming divisor or defect
falls outside its hypotheses and remains part of the source-selection problem.
