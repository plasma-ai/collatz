---
name: theory/g0_cycles/L2632_primitive_singular_mass_matrix/_proof
desc: "A primitive positive exponent word can have a singular mass matrix, with an explicit kernel of dimension forty-eight. Argument and scope."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2632_primitive_singular_mass_matrix/_proof

***

The exponents are positive, and telescoping gives total 150. Since
2^150>3^90, the carry gives a positive rational cycle. Primitivity is checked
on the explicit 90-letter word: for every proper divisor d of 90 there is
an index j with e_j!=e_(j mod d). The retained checker performs every one
of those finite comparisons.

Multiplication by rho_e on Q[X]/(X^90-2^150) represents M up to a reversal
of the coefficient basis and invertible diagonal powers of two. For any
polynomials r,F with F separable, the nullity of multiplication by r modulo
F is deg gcd(r,F); this follows by factoring F into distinct irreducibles
over Q and separating the components on which r vanishes. Thus the required
exact calculation is

```text
deg gcd(rho_e, X^90-2^150)=48.
```

The same Euclidean polynomial calculation for rho_e modulo X^(90/p)-2^(150/p)
gives degrees 24,0,0 for p=2,3,5. The evidence rebuilds the word from S and
computes these gcds over Q, without floating-point rank decisions.

The construction's source is visible at roots X^3=32*zeta, where zeta is a
primitive thirtieth root. Its block prefix powers are 2^(5j+B_j), with
B_0=0. The sums over all thirty roots, the three-cycle of roots and the
five-cycle of roots vanish. Since 2^B_j=1+B_j, the indicated modes vanish.
The exact gcd computation establishes their full total multiplicity.

This is not an ordinary integer source and does not refute ordinary-only
nonsingularity. In contrast, when gcd(K,A)=1, X^K-2^A is irreducible over Q:
a monic integral factor of degree d would have constant-term absolute value
2^(Ad/K), since all roots have modulus 2^(A/K). Integrality forces K|d.
There is no proper factor, so a carry of degree K-1 is coprime to it and M
is nonsingular. This removes singularity in that case, not the selector gap.
