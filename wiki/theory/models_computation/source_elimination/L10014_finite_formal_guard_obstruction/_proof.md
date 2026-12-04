---
name: theory/models_computation/source_elimination/L10014_finite_formal_guard_obstruction/_proof
desc: "The blocked parameter set is closed and uncountable, so no finite clopen formal guard cover can cover all nonnegative original parameters; positive-integer avoidance remains open."
tags: []
sources: []
created: "2026-10-28T18:05:00Z"
updated: 2026-10-28T18:11:13Z
---

# theory/models_computation/source_elimination/L10014_finite_formal_guard_obstruction/_proof

***

## The parameter map

D=4*3^22 and A0=2 modulo 4. The elementary lifting-the-exponent
formula gives, for distinct nonnegative i,j,

    v2(3^(A0+D*i)-3^(A0+D*j))=4+v2(i-j).

Consequently the map extends continuously to Z_2, is injective, and
maps into 9+16Z_2. At every precision m+4 its 2^m parameter classes
give distinct elements of the 2^m target classes. Hence it is onto
at every finite quotient and, by completeness, onto 9+16Z_2. This
also proves continuity of its inverse.

## The blocked set

At each fixed t, the native first t letters depend on finitely many
binary digits of Y-10. The inequality S_t<9 is therefore a clopen
condition on the parameter. Their intersection U is closed.
[[theory/models_computation/source_elimination/L10007_rational_separation_blockers/_index|L10007 supplies an uncountable blocked subset of 9+16Z_2]],
whose inverse image is contained in U. For an ordinary nonnegative
integer j, its exponent is positive and its source is a positive
integer. [[theory/models_computation/source_elimination/L10001_monotone_floor_blocking/_index|L10001 proves that a forever-blocked positive source cannot be eventually periodic]].
A positive integer orbit visiting a finite interval infinitely often
repeats a state. Thus this orbit tends to infinity.

## Scope of the finite-cover obstruction

For the source, K_t=c_t+2^t=3^(o_t)(S_t-9), which is negative on U.
For a donor starting 3^d Y-1, the corresponding affine constant plus
2^t is a sum of nonnegative terms, one for each even step. Formal
equality of the coefficients and constants would equate these two
quantities. It is therefore impossible on U, irrespective of d.
These identities are the finite-word identities in L10001.

A guard in the statement certifies such an identity by bounded finite
words throughout its parameter cylinder, so it is disjoint from U.
If finitely many such clopen guards covered all nonnegative integers,
their union would be a closed subset containing a dense subset of Z_2,
hence all of Z_2. This contradicts the nonempty set U.

The same argument works for any clopen certificates proved disjoint
from U. It says nothing about an infinite family, or a theorem on a
residue class whose witness clock depends on the ordinary integer
parameter. Literal integer-specific meetings and rank comparisons are
not automatically certificates that extend to the 2-adic cylinder.

Nor does a lower bound on orbit value give a lower bound on canonical
rank. For example, 1457=2*3^6-1 has rank 128, below 130 although its
value exceeds 130. Under the induction hypothesis that every smaller
rank terminates, a positive integer in U would remain unpaid because
it diverges; that conditional statement is all that is needed here.
