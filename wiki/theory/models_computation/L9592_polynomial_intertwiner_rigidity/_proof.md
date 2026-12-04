---
name: theory/models_computation/L9592_polynomial_intertwiner_rigidity/_proof
title: "Proof of L9592"
desc: "Two infinite parity classes force a monomial and then exclude every degree greater than one."
created: 2026-10-28T09:40:00Z
updated: 2026-10-28T09:40:00Z
---

# Proof of L9592

Let d>=1 and c!=0 be the degree and leading coefficient of H. Among
infinitely many positive even inputs, some length-r parity word for
H(n) occurs infinitely often. If it has b odd steps, the two sides of
the intertwining identity agree with fixed rational polynomials on
that infinite set. Their leading coefficients give

    2^(-d)=3^b 2^(-r).

Unique prime factorization forces b=0 and r=d. The output word is
all zeros, so the full polynomial identity is

    H(x/2)=2^(-d) H(x).

Comparing coefficients forces H(x)=c x^d.

An infinite class of positive odd inputs also has one fixed output
word. Comparing leading coefficients now gives

    3^d=3^b 2^(d-r).

Thus b=d=r and the word is all ones. The affine numerator of r
consecutive odd steps is 3^r-2^r, so

    c[(3x+1)^d-3^d x^d]=3^d-2^d.

For d>1 the coefficient of x^(d-1) on the left is c d 3^(d-1),
which is nonzero; the right is constant. Hence d=1, and the constant
terms force c=1. Conversely H(x)=x,r=1 satisfies the hypothesis.

Integrality of H(n) is used to assign actual finite parity words to
T^r(H(n)). A formal rational affine branch choice does not suffice.
For comparison, replacing the offset by -1 gives the same nonconstant
rigidity argument; this is a restriction on global polynomials and
does not assert the absence of native 3x-1 cycles.
