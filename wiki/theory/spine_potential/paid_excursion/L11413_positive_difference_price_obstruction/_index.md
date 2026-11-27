---
name: theory/spine_potential/paid_excursion/L11413_positive_difference_price_obstruction
title: "L11413: An all-width positive-difference price obstruction"
desc: "Exact increasing binary-window scores rule out every positive-difference filter that could meet the slab price at four stated parameter choices."
tags: []
sources: []
id: L11413
statement: |
  For h define A=h^2+1, w_i=A(i+1)(h-i)+i for 0<=i<h.
  Start from h zero digits and append zero if it strictly increases
  the w-weighted sliding score, otherwise append one if it strictly
  increases that score, and stop if neither does. The resulting words
  have K=166,2326,135546 increasing transitions at h=32,128,1024.
  For (p,q,h,K) equal to (9,8,128,2326), (243,128,128,2326),
  (2187,2048,1024,135546), or (25,8,32,166), take any infinite
  binary extension of the corresponding finite word. Every nonzero
  integer b>=0 for which c=(x-1)b kills the first h residual rows
  satisfies 2c(p/q)>=q^h, regardless of its finite width.
  Therefore no such c can satisfy the positive-source slab
  (Z_0+1)c(p/q)+delta(c)(q/p)^h<q^h for any integer Z_0>=1.
status: proved
tier: 0
depends_on: ["L11408"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T16:46:16Z
---

# L11413: An all-width positive-difference price obstruction

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L11413_positive_difference_price_obstruction/_proof|_proof]]: Exact increasing binary-window scores rule out every positive-difference filter that could meet the slab price at four stated parameter choices.

***

This is an author-recorded finite obstruction to one restricted supplier. The price is the complete [[theory/spine_potential/paid_excursion/L11408_finite_binary_slab_and_carry/_index|source-paid slab]]; it is not an obstruction to all sign-certified filters.

The [complete author argument](_proof.md) has not received independent verification.

## Verification

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/conic_prices/evidence/_index|exact local evidence]] recomputes the finite
witnesses and controls. It supplies no asymptotic estimate or independent tier.

## Roadmap

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/conic_prices/_index|whole-source sketch and remaining conic price]]
distinguishes this finite result from the unproved native exclusions and L529.
