---
name: theory/g1_tower/L12596_primitive_order_saturation/_proof
title: "Primitive order bases can miss odd saturation — proof"
desc: |
  An explicit native m5 lattice has a primitive-shift sublattice of index131589792 and a short selected witness outside its binary saturation.
tags: []
sources: []
created: 2026-10-30T12:15:00Z
updated: 2026-10-30T12:15:00Z
---

# Primitive order bases can miss odd saturation — proof

***

The prefix is literal: one plus its successive partial sums is
`1,2,2,8,16,16,16,32`. Represent a triple as (P0,P1,P2), and set

    B0=(-81z^2+76z^3-558z^4, 81z-44z^2, -32z+72z^2),
    B1=(243z-228z^2+1742z^3, -243+132z-136z^2, 96-148z),
    B2=(339z-274z^2+2358z^3, -339+62z, 212-324z-204z^2).

Each row has primitive integer content and contact8. Their shifted degrees
are (4,3,3), so their allowed native shifts are exactly
`B0,B1,zB1,B2,zB2`. They are independent. The native high-contact matrix
has rank3 on eight P1/P2 coefficients, hence the native rational rank is5.
Thus these rows have the entire rational native span.

Let M be their 5 by15 integer coefficient matrix. Smith normal form gives
product of nonzero invariant factors131589792. The native contact lattice is
saturated in the ambient integer coefficient space, being an integer kernel.
Therefore that product is exactly the index of L in the full native lattice.
The shared exact evidence reconstructs M, every contact row, the rank and the
Smith product from the displayed prefix and rational discrepancy recursion.

Directly,

    A=-z^4+2z^3 X-z^2 X^2 = -(3B0+zB1)/68.

Since F-z has order3, A(z,F)=-z^2(F-z)^2 has contact8. Its norm is
`rho^4+2rho^3+rho^2=100/81`. At positive C,
`A(rho,-C)=-rho^2(C+rho)^2!=0`. Independence makes the displayed rational
coordinates unique. Their least common denominator is68=4*17, so no
power of two times A belongs to L. This proves the claim.

The example proves nonmembership of this witness in binary saturation,
not a lower bound for every selected form in that saturation. The index and
the odd denominator alone are not price obstructions. Full saturation recovers
A and leaves the cofinal selected-price question open.
