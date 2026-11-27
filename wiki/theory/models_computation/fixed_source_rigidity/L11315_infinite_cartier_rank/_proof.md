---
name: theory/models_computation/fixed_source_rigidity/L11315_infinite_cartier_rank/_proof
title: "Proof of L11315"
desc: "Complete author argument for infinite cartier rank of an ordinary survivor."
tags: []
sources: []
created: "2026-10-30T00:45:26Z"
updated: "2026-10-30T00:45:26Z"
---

# Proof of L11315

***

**Standing.** Author-recorded, without independent review.

Suppose y_0=s>=1 is an infinite integral binary path for coprime
p>q>1, and let theta=p/q. The recurrence gives

    s theta^j <= y_j <= (s+1)theta^j-1.

Thus F(z)=sum_j z^y_j is a 0/1 series, and the number C_L of its
exponents below q^L satisfies

    C_L=alpha L+O_s(1),       alpha=log(q)/log(theta).

The number alpha is irrational: alpha=a/b with positive integers a,b
would give p^a=q^(a+b), contradicting coprimality.

Suppose the set of all iterated q-Cartier sections of F were finite.
Index them and let M be the integer transition matrix whose (i,j) entry
counts residue sections taking the i-th series to the j-th. If v is
their vector of constant terms, C_L is a fixed matrix coefficient of
M^L v. Hence G(t)=sum_(L>=0) C_L t^L is rational over Q.
The displayed estimate implies

    lim_(t->1-) (1-t)^2 G(t)=alpha.

The limit of this rational function at the rational point 1, when finite,
is rational, which is impossible.

If the Q-linear span of the sections had finite dimension d, choose d
coefficient evaluations separating that space. Such evaluations exist by
linear algebra since all coefficient evaluations together separate series.
Every section has only 0/1 coefficients, so their evaluation vectors have
at most 2^d possible values. The separating property would make the set
of sections finite, the same contradiction. Its Q-linear span is therefore
infinite-dimensional.

The source 1 at p/q=3/2 supplies an actual infinite example. For native
q>2 the assertion is conditional on the hypothetical path: a separately
proved native finite-closure theorem would exclude it. This result does
not refute such a supplier or address a finite-dimensional space over
Q(z). It supplies no integer-height bound.
