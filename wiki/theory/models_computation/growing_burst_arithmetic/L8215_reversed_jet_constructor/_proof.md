---
name: theory/models_computation/growing_burst_arithmetic/L8215_reversed_jet_constructor/_proof
title: "A useful binary row from reversed-jet congruences"
desc: "Complete argument at the stated finite scope."
tags: []
sources: []
created: "2026-10-28T23:15:00Z"
updated: 2026-10-28T23:26:11Z
---

# A useful binary row from reversed-jet congruences

***

Write A=(pX-q)^s B with B(beta) nonzero. [[theory/models_computation/growing_burst_arithmetic/L8209_binary_root_removal/_index|L8209 supplies integral division, the norm bound and every extra predecessor equation]] under H<Rq^L. In particular B remains in the SAME kernel and

    R^s ||B||_1 <= ||A||_1 <= H.

The leading coefficient of A is a nonzero multiple of p^s. Thus p^s<=H
and s<=k, including when the degree of A is less than N.

Let rev_N A=X^N A(1/X), and use Hasse derivatives, so the j-th derivative
is the coefficient of Z^j in rev_N A(X+Z). Reversal gives

    rev_N A=(p-qX)^s rev_(N-s) B,
    J_j(A)=q^(N-j)(rev_N A)^[j](p/q),
    J_s(A)=(-q)^s p^(N-s)B(beta).

The integer J_s/q^s is nonzero and remains divisible by p^t_s, since
gcd(p,q)=1. Hence

    |B(beta)|>=p^(t_s-N+s),
    (p/q)^(N+1)|B(beta)|>H/R^s>=||B||_1.

[[theory/models_computation/growing_burst_arithmetic/L8210_binary_directional_source_price/_index|L8210 converts this strict value inequality and the full q-conductor into the unchanged-source bill]]. Its sign hypothesis holds because y_0>=1 and either positive or negative coefficient mass is at most ||B||_1. Finally H_beta(B)<=||B||_1<=H, since beta<1 and R>=1.

## Ambient index

Let T=max t_j. Reverse the coefficient vector and work over Z/p^T Z.
The denominators of p/q are units. Translation by p/q on Hasse
coefficients is triangular with unit diagonal; multiplication of the j-th
coefficient by q^(N-j) is also a unit. Thus the first k+1 jets can take
arbitrary residues independently. Imposing the stated congruences has
index p^(sum t_j). On Lambda the actual index can be smaller; equality
is not part of this assertion.

## Conductor and positivity

No polynomial value is identified with the full native Gamma. The proof
uses the original positive integer y_0, exact intermediate integrality,
the finite digit windows, and the positive carry R=p-q. It supplies a
useful row only IF a short vector in the congruence lattice is supplied.
It makes no assertion that such a row exists at one scale or cofinally.
