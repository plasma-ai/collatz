---
name: theory/models_computation/growing_burst_arithmetic/L8192_scaled_native_dual_condition/_proof
title: "Proof of L8192"
desc: "Primitive-lattice duality, exact divisibility and finite tail projection at the native scale."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T07:07:29Z
---

# Proof of L8192

***

## Integral divisibility

For c in Lambda set E_h=sum_i c_i y_(i+h). The recurrence and the
Hankel equations give Q E_(h+1)=P E_h for h<t. Since gcd(P,Q)=1
and the E_h are integers, Q^t divides E_0.

The lattice Lambda=V intersect Z^(n+1) is primitive: if a nonzero
integer multiple of an integer vector lies in V, the vector lies in
V. Every integer homomorphism on this primitive lattice extends to
Z^(n+1), by extending an integer basis of the lattice to a basis of
the ambient integer lattice. Orthogonal projection represents the
restriction of the ambient dot product. Thus

    Lambda*=pi_V(Z^(n+1)).

For every c in Lambda, dot(c,w)=E_0/Q^t is integral, proving w is
in the dual lattice. This does not prove w is nonzero.

## The finite tail and its projection

Extend the digits after J by zero and put

    u_i=C rho^i-y_i=(115/P) sum_(h>=0) (Q/P)^h epsilon_(i+h).

The sum is finite and 0<=u_i<1, because 115=P-Q. In particular
y_0<=C<y_0+1. Write lambda=Q/P. The identity

    u_i=(115/P)sum_(h<t)lambda^h epsilon_(i+h)+lambda^t u_(i+t)

expresses its first term as a linear combination of the rows of M.
Projection onto V removes that term. Orthogonal projection is a
Euclidean contraction, so

    ||pi_V(u)||_2 <= lambda^t sqrt(n+1).

Finally w-(C/Q^t)f=-pi_V(u)/Q^t and lambda^t/Q^t=P^(-t), proving
the claimed estimate. The coefficient of f is C/Q^t, not C; both
normalizations are essential.

## Verification and limits

This is an author proof with no independent review claimed. The
finite recurrence and ordinary integrality suffice; no asymptotic
orbit premise is used. The necessary condition gives neither a
converse nor directional separation. A good-order rank hypothesis
can separately ensure w is nonzero, but is not assumed in this
claim. In the native paired chart y=(115x+251)/36, all original
coefficients and guards must still be retained when using the dual
point to derive an estimate for the unchanged x.
