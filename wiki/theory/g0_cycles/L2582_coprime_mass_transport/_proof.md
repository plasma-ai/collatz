---
name: theory/g0_cycles/L2582_coprime_mass_transport/_proof
desc: A rational invariant subspace argument using the irreducibility of X^K-2.
tags: []
sources: []
created: 2026-10-27T09:07:01Z
updated: 2026-10-27T09:07:01Z
---

# theory/g0_cycles/L2582_coprime_mass_transport/_proof

***

We have R^K=2^E I. Choose integers u,v with uE+vK=1 and put
T=2^v R^u; R is invertible. Then T^K=2I. The polynomial X^K-2
is irreducible over Q: by the elementary monic form of Gauss's lemma,
a rational factorization gives a monic integral one; reducing modulo
two makes both positive-degree factors powers of X. Both constant
terms would be even, whereas their product is -2. For K=1 the
irreducibility assertion is immediate.

If a is nonzero, V=span_Q(a,Ra,...,R^(K-1)a) is nonzero and
R-invariant. Since R^K is a nonzero scalar, V is also invariant under
R^(-1), hence under T. The minimal polynomial of T restricted to V
divides X^K-2 and is nonconstant. Irreducibility forces its degree to
be K, so dim V>=K. If every listed mass vanished, V would lie in
the proper mass-zero hyperplane. This is a contradiction.
