---
name: theory/models_computation/L9587_two_phase_divisor_selector/_proof
title: "Proof of L9587"
desc: "Monomial normalization leaves k-1 directions; a changed power coordinate fixes finitely many weights, and the actual phase difference supplies the full native test."
created: 2026-10-28T06:45:34Z
updated: 2026-10-28T06:45:34Z
---

# Proof of L9587

Use the algebra and native identity of
[[theory/models_computation/L9586_positive_height_transport/_index|L9586]].
Every Laurent monomial is a positive dyadic scalar times one basis
monomial. Inverting one term of a positive two-term transport, then
normalizing coordinate zero, gives exactly the segment in the statement.
Multiplication by a common monomial merely changes the height origin and
cyclic phase; it preserves decoding, native labels, and their complete
maximum. There are exactly k-1 nontrivial relative phase directions.

If V=C for a nonzero direction, write T C=lambda C with
lambda=(TC)_0. Since K-mI is invertible and commutes with T, the identity
(K-mI)U=sC gives TU=lambda U. Dividing coordinates implies that the
source odd phase list is invariant under a nonzero cyclic shift. This
contradicts primitivity. Thus a changed coordinate always exists.

At such a coordinate, a convex combination of 2^a and 2^b lies strictly
between them. It is a dyadic power exactly when it is 2^h for an integer
h strictly between a and b. Solving the linear equation gives the stated
t. The set is finite, and testing the other coordinates gives exactly
all power closures in that direction. An adjacent pair of exponents has
no intermediate exponent. Choosing the changed coordinate with smallest
|a-b| is an optimization, not a further hypothesis.

For a surviving t=A/B in lowest terms, C'_0=1 and

    U'_0=n_0+(A/B)(n_(-nu)-n_0).

Both source labels are ordinary integers, and are distinct by
primitivity. This is an integer if and only if B divides their difference.
By L9586 this single integer phase makes the entire decoded cycle native.
Its decoder, positivity and complete cap are already paid by the positive
transport. A native denominator therefore cannot exceed the nonzero
absolute phase difference, itself below the source maximum.

This is a finite source-dependent divisor construction. For a rational
source, the last divisibility equivalence has different denominators;
dividing an offset cycle's labels by its offset does not preserve this
ordinary-integer hypothesis. No argument here forces one of the finite
candidates to pass at unit offset.
