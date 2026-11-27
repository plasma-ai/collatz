---
name: theory/models_computation/L10895_finite_binary_recurrence_height/_proof
title: "Uniform height of a minimum binary recurrence: proof"
desc: "A primitive convolution lattice and binary shift volume bound the full recurrence height uniformly in degree."
tags: []
sources: []
created: 2026-10-28T22:54:28Z
updated: 2026-10-28T22:54:28Z
---

# Uniform height of a minimum binary recurrence: proof

***

Write F(X)=sum_i F_i X^i, M=B-h+1, m=M-h and H(F)=||F||_1.
Here M(F) denotes Mahler measure, distinct from the integer M:
it is |leading F| times the product of max(1,|alpha|) over all roots.

**Independent binary shifts.** Extend F's recurrence forward over Q.
Let v_i=(b_i,...,b_(i+M-1)), 0<=i<h. A dependence between these h vectors
would give a polynomial G of degree below h whose filtered sequence
G(S)b starts with M>=h zeros. That sequence obeys F's recurrence, so
it stays zero. G would annihilate the entire original prefix, contrary
to minimum degree. Thus the v_i are independent. This argument permits
zero roots of F; its leading coefficient is nonzero so forward extension
is still well defined.

**Primitive convolution lattice.** Let T be the m by M matrix whose
rows are the coefficient vectors of X^j F, 0<=j<m. Modulo any prime,
choose the first nonzero coefficient of primitive F. The consecutive
pivot columns beginning there give a triangular m by m minor with
nonzero diagonal. Thus T has full row rank modulo every prime, and the
gcd of its maximal integer minors is one. Its row lattice is saturated.
The integral orthogonal kernel has covolume sqrt(det(T T^t)).

An elementary version of this last identity suffices. The complementary
maximal minors of the matrix V with rows v_i are proportional, up to
their usual signs, to those of T, because the row spaces are orthogonal.
Primitivity of T's minors makes the proportionality factor an integer
I!=0. Cauchy--Binet gives

    det(V V^t)=I^2 det(T T^t).

Since the v_i are binary, Hadamard gives det(V V^t)<=M^h. Consequently
det(T T^t)<=M^h. This is the place where the entire bounded binary
prefix, not only a small coefficient estimate for F, is used.

**Mahler lower bound for the Gram determinant.** Identify coefficient
Euclidean norm with L2 norm on the unit circle. Gram--Schmidt on
F,XF,...,X^(m-1)F produces F G_j with G_j monic of degree j. The identity

    mean log|P(e^(it))| = log(|leading P| product max(1,|root|))

follows by factoring P and expanding log(1-z) inside the unit disk;
unit-circle roots follow by a limit. Applying the integral arithmetic-geometric mean inequality gives ||F G_j||_2>=M(F)M(G_j)>=M(F).
Therefore det(T T^t)>=M(F)^(2m), proving the first inequality of MH.
Finally H(F)<=|leading F| product(1+|root|)<=2^h M(F), proving the second.
No quantitative S-unit theorem, asymptotic Toeplitz theorem, or imported
unrefereed statement is used in this derivation.

Minimum degree is essential. The all-one word is annihilated by
(X-1)(A X+1) for arbitrarily large A; its two shift vectors have rank one.
An arbitrary annihilator cannot be substituted into MH. The h=0 case is
exactly the zero word and is handled directly in the source consumer.
