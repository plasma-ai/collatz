---
name: theory/models_computation/L11208_polynomial_specialization/_proof
title: "Proof: Integral specialization quotient and exact value lifts"
desc: "The rational-point factor accounts for all zero evaluations, and polynomial lifts preserve every actual rational image direction."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-31T21:28:12Z
---

# Proof: Integral specialization quotient and exact value lifts

***

Write ell(Q)=6561Q-1024. If every P_j(q0)=0, each integral coordinate is
divisible by ell over Q[Q]. Since ell is primitive, Gauss's lemma gives
P_j=ell R_j with R_j integral. Every R_j has degree at most D-1 and

```text
ell*K*R=K*P=0
```

implies K*R=0 in the polynomial domain. The converse is immediate. Inverse
z0 column scaling is invertible over Q, so it does not change the zero kernel.
This proves exactness, including D=0. L11207's dimension formula gives
rank M_D-rank M_(D-1)=#{i:delta_i<=D}. It does not identify the average
of delta_i with their maximum.

For lifting, write K=[B,C] with B the left n columns and Delta=det B.
L13280 gives Delta(q0)!=0, since K(q0) is L11178's matrix A with its rows
scaled by z0^(-J-t) and its columns by z0^(-j). If lambda is an actual
rational kernel vector, put u_j=z0^j*lambda_j and define

```text
P_free(Q)=Delta(Q)*u_free,
P_pivot(Q)=-adj(B(Q))*C(Q)*u_free.
```

Then K*P=0 and P(q0)=Delta(q0)*u, because B(q0) is invertible.
Clear all rational coefficient denominators to obtain an integral polynomial
tuple. This multiplies the actual vector by one further nonzero rational
scalar. Removing a common integer polynomial coefficient content has the
same scalar effect. Both complete original coefficients are linear in the
actual vector, so the whole pair is multiplied by that same scalar. Clearing
the entire pair denominator and dividing its full gcd gives an identical
primitive pair up to sign whenever the pair is nonzero.

This proof does not control the polynomial degree or coefficient height of
an arbitrary chosen useful direction. Nor does rational-direction
surjectivity identify global integral lattices. The explicit quotient and
lift can coexist with an unaffordable useful coset.
