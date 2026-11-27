---
name: theory/spine_potential/paid_excursion/L11411_positive_periodic_source_price
title: "L11411: Positive periodic source price"
desc: "A periodic or eventually periodic finite prefix gives a positive integer state sum and a price at its actual original."
tags: []
sources: []
id: L11411
statement: |
  Let qZ_(i+1)=pZ_i+(p-q)e_i hold through N digits in positive
  integers, with p>q>=2 coprime and e_i binary. If the prefix agrees
  with a periodic binary sequence of reduced monic recurrence P
  of degree D<=N, then q^N<=(Z_0+1)(p+q)^D.
  If instead it agrees with an eventually periodic sequence whose
  preperiod is s and whose period is t-s, 0<=s<t<=N, then
  q^N<(Z_0+1)p^t. No integer admission beyond N is assumed.
status: proved
tier: 0
depends_on: ["L11408"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T16:46:16Z
---

# L11411: Positive periodic source price

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L11411_positive_periodic_source_price/_proof|_proof]]: A periodic or eventually periodic finite prefix gives a positive integer state sum and a price at its actual original.

***

This author-recorded price uses [[theory/spine_potential/paid_excursion/L11408_finite_binary_slab_and_carry/_index|the finite integer slab]]. It supplies a positive alternative to the periodic residue obstruction, while forcing the actual finite original to pay.

The [complete author argument](_proof.md) has not received independent verification.

## Verification

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/conic_prices/evidence/_index|exact local evidence]] recomputes the finite
witnesses and controls. It supplies no asymptotic estimate or independent tier.

## Roadmap

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/conic_prices/_index|whole-source sketch and remaining conic price]]
distinguishes this finite result from the unproved native exclusions and L529.
