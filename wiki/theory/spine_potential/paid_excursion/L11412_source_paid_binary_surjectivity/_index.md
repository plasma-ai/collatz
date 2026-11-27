---
name: theory/spine_potential/paid_excursion/L11412_source_paid_binary_surjectivity
title: "L11412: Source-paid binary integral surjectivity"
desc: "An explicit source-paid width forces the binary Hankel columns to generate the entire integer lattice, without controlling inverse height."
tags: []
sources: []
id: L11412
statement: |
  Let p>q>=2 be coprime, h,K>=1, N=K+h-1, and suppose
  qZ_(i+1)=pZ_i+(p-q)e_i holds through N digits in positive
  integers with e_i in {0,1}. If
  q^K>(Z_0+1)p^(2^(h-1)), then the columns of
  A=(e_(i+j))_(0<=i<h,0<=j<K) generate Z^h over Z.
status: proved
tier: 0
depends_on: ["L11411"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T16:46:16Z
---

# L11412: Source-paid binary integral surjectivity

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L11412_source_paid_binary_surjectivity/_proof|_proof]]: An explicit source-paid width forces the binary Hankel columns to generate the entire integer lattice, without controlling inverse height.

***

The author proof uses [[theory/spine_potential/paid_excursion/L11411_positive_periodic_source_price/_index|positive eventual-period payment]]. It supplies surjectivity at a generally expensive width, not an asymptotic lifting price.

The [complete author argument](_proof.md) has not received independent verification.

## Verification

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/conic_prices/evidence/_index|exact local evidence]] recomputes the finite
witnesses and controls. It supplies no asymptotic estimate or independent tier.

## Roadmap

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/conic_prices/_index|whole-source sketch and remaining conic price]]
distinguishes this finite result from the unproved native exclusions and L529.
