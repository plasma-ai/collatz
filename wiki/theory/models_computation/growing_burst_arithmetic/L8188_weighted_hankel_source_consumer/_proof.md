---
name: theory/models_computation/growing_burst_arithmetic/L8188_weighted_hankel_source_consumer/_proof
title: "A full weighted Hankel kernel prices its source \u2014 proof"
desc: "Exact author argument with its finite hypotheses and remaining source-height gap."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T05:12:07Z
---

# A full weighted Hankel kernel prices its source — proof

***

## Divisibility and the complete span

Write E_h(c)=sum_i c_i y_(i+h), for 0<=h<=t. Each kernel
equation gives Q E_(h+1)=P E_h. Thus Q^t E_t=P^t E_0.
Since P and Q are coprime and all states are integers, Q^t divides E_0.

Suppose E_0 vanishes for every member of the spanning family. The vector
(y_0,...,y_n) then belongs to the rational row space of M, so there are
rational a_0,...,a_(t-1) with

    y_i=sum_(h<t) a_h epsilon_(i+h),  0<=i<=n.

Using the recurrence for 0<=i<n gives a relation with polynomial

    f(z)=(Qz-P)sum_(h<t) a_h z^h-115.

Its degree is at most t<m, and f(P/Q)=-115, so it is nonzero. Since
n>=m, its first m translates yield H_m times its coefficient vector,
padded to length m, equal to zero. This contradicts det H_m nonzero.
Consequently at least one spanning row has E_0 nonzero. This argument
uses every direction of the rational kernel; it makes no assumption that
a selected shortest row escapes the source-zero subspace. Saturation of
the integer spanning family is sufficient but not necessary.

## The source price

The positive recurrence and 0<=epsilon_j<=1 give

    0<y_i<=rho^i(y_0+1)-1<rho^i(y_0+1).

For the nonzero row found above, with w(c)=sum_i |c_i|rho^i,

    Q^t<=|E_0(c)|<w(c)(y_0+1)<=B(y_0+1).

This proves every clause of the claim. It is a finite theorem: no estimate
on B as m grows is asserted.

## Full original pullback

In the native binary paired chart, y_0=(115x_0+251)/36 and
y_j=106 modulo 115. Digit zero denotes complete burst pair (3,1),(2,1),
and digit one denotes (2,1),(3,1). Their original endpoint maps are
(243x+251)/128 and (243x+287)/128, respectively. The exact guards
y_j=-epsilon_j modulo 128, together with this integer chart, retain
every prescribed intermediate valuation. The
[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/rational_base_limits|native dictionary]]
states the same convention. Finite witnesses are additionally replayed
under the original burst map, without inferring their guards from labels.

Write Q^i y_i=P^i y_0+C_i. Then 0<=C_i<P^i, and an integral
row c gives

    a=sum_i c_i P^i Q^(n-i),
    b=sum_i c_i C_i Q^(n-i),
    F(Y)=aY+b,             F(y_0)=Q^n E_0,
    G(X)=115aX+251a+36b,   G(x_0)=36Q^n E_0.

All coefficients are integers. The full binary certificate is at least
7(n+t)+2. Since |a|,|b|<=Q^n w(c), the original l1 coefficient
height is at most 402Q^n w(c). The conservative original gain is
therefore at least 7t-log2 w(c)-log2(402)+2. No denominator,
odd index, factor 36 or coefficient 115 has been omitted. Primitive
normalization, if performed, must divide both coefficients and the
certificate by the same content. Keeping these unnormalized integer
coefficients already proves the claim. The sharper source price is
log2(y_0+1)=log2((115x_0+287)/36).

## Scope and controls

Integrality is used in Q^t dividing E_0 and in |E_0|>=Q^t;
the positive real envelope uses the same finite positive source at all
indices. Formal binary words can be realized separately as finite native
prefixes, but that supplies no fixed infinite source. Cofinal existence
of good orders and an adequate growing bound on B are separate inputs.
The weighted-kernel argument extends to a fixed coprime P>Q>0 and
Qy_(j+1)=Py_j+b_j with 0<=b_j<=C, using the Hankel matrix of b.
The nonzero polynomial becomes (Qz-P)sum a_h z^h-1 and the weak
price is y_0+C/(P-Q)>=Q^t/B. It does not apply verbatim to signed
carries. Exact signed and quinary cycles remain controls, not excluded
orbits; the global source and cofinal good-order hypotheses must be checked
at their actual constants.
