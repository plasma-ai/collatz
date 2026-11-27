---
name: theory/g1_tower/L12375_filtered_value_coset_border/_proof
desc: Exact value cosets partition escaping contacts, and a complete border has an explicit value index and compatibility test.
tags: []
sources: []
created: 2026-10-29T12:20:23Z
updated: 2026-10-29T12:20:23Z
---

# theory/g1_tower/L12375_filtered_value_coset_border/_proof

***

The quotient L/L0 is identified with Z by phi/delta. A nonzero integer
has a unique binary valuation j and lies in 2^j+2^(j+1)Z. Pulling these
cosets back proves the disjoint partition and exact value valuations.

The image Gamma of (ell,phi) is a rank-two sublattice of Z^2. Its index
is the gcd Delta of all maximal minors. Its first-coordinate image is
dZ. A row HNF basis has the shape (d,b),(0,Delta/d). Intersecting Gamma
with the vertical axis proves the new value-ideal formula. Since ker ell
is a sublattice of L, delta_new/delta is a positive integer.

For W=2^j V+K with K in L0+2^(j+1)ZV, imposing ell(W)=0 is one
inhomogeneous integer equation. Its right-hand side belongs to the image
ideal of that correction lattice precisely under the stated divisibility
condition. Alternatively its possible values must intersect delta_new Z
with 2^j delta modulo 2^(j+1)delta. Division by delta reduces this to

    (delta_new/delta)m = 2^j mod 2^(j+1),

which is solvable exactly when v2(delta_new/delta)<=j. Odd factors are
invertible for this compatibility test but can affect the correction's
coefficient size. They are not discarded from its price.

For a zero border, no update is required. A rank-one image of (ell,phi)
can instead annihilate every nonzero value and is outside the stated
rank-two formula. These cases cannot be treated by dividing a zero minor
gcd as though it were a positive value ideal.

In a literal contact lattice take phi(Q,R)=3^h(CQ(2/3)+R(2/3)) and
ell equal to the next full contact convolution. The theorem applies
to the full original value, not the value at a freely chosen later bank.
The signed and quinary cycles can have phi identically zero on the full
contact lattice, in which case no escaping coset exists.
