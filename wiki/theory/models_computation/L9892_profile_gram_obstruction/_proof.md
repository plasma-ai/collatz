---
name: theory/models_computation/L9892_profile_gram_obstruction/_proof
desc: "Author argument with literal-integer compatibility and explicit scope."
tags: []
sources: []
created: 2026-10-28T09:00:00Z
updated: 2026-10-28T09:00:00Z
---

# theory/models_computation/L9892_profile_gram_obstruction/_proof

***

## Definitions and literal transport

For h>=1 define

```text
P_h(n)=sum_(a,b>=0) (1-2*(floor(n/(2^a3^b)) mod 2))
                         *1_[bitlen(floor(n/(2^a3^b)))=h],
C_h(n)=#{b>=0:bitlen(floor(n/3^b))>=h}.
```

Zero values contribute nothing. Equivalently P sums signed binary words
of the ternary truncations, aligned at their most significant ends;
C is the unsigned population on those same positions. This definition
uses one canonical positive integer throughout.

Let A_h(n) be the signed final bit of its ternary truncation of height h,
or zero if none exists, and B_h(m) the signed h-th binary digit of m
from its most significant end. For n>1,
P(n)-P(Tn)=A(n)-1_[n odd]B(Tn). For even n the halved truncations lose
one last bit. For odd n, m=(3n+1)/2 satisfies
floor(m/3^b)=floor(n/(2*3^(b-1))) for b>=1: the odd remainder before
the division is strictly too small for the added 1/3 to cross an integer.
Thus the target has the halved source words and one new top word m.
Replacing every signed bit by 1 proves the identical unsigned transport.

For w>=1 and p=0,1, with zero padding, put

```text
v_h(n)=(P_h(n),...,P_(h+w-1)(n)),
G_(w,p)(n)=sum_(h=2)^H(n) h^p v_h(n)v_h(n)^t.
```

Let lambda comprise f=(q,H,b0,b1,b10), ternary length, six leading ternary
digits, and the transient entry path for
[[theory/models_computation/L9883_local_feature_circulation/_index|L9883's retained machine]].
The construction tested in the statement is

```text
R(n)=Phi(lambda(n),C(n))
      +sum_(p=0,1) tr(K_(lambda(n),C(n),p) G_(w,p)(n)),
```

with arbitrary Phi and arbitrary real PSD matrices K. No sign or lower
bound is imposed on Phi.

## Exact native witness

The shared evidence input `gram_return.json` gives a 1054-step path with
665 odd letters and both endpoints having

```text
f=(94,1119,0,1,0), L=706, leading six digits=201012,
transient path=((0,2),(2,0)).
```

The entire C-profile agrees. Every interior parity, positivity, unit and
halt condition is replayed. For each p=0,1 the exact integer matrix
G_(12,p)(m)-G_(12,p)(n) is positive definite: all twelve leading
principal determinants are positive. Their first three are

```text
p=0: 85916, 6771864192, 516559117103104;
p=1: 31680124, 920615967234556, 24768355427411209918608.
```

The checker recomputes the profiles, both complete matrices and all
leading minors; stored profiles and differences are cross-checks, not
its oracle. For w<=12 the corresponding difference is a principal
submatrix and remains positive definite.

## Consequence and exact escape

At these endpoints Phi and the K matrices agree. If A is PSD and B is
positive definite, tr(AB)>=0, by diagonalizing A as a nonnegative sum
of rank-one forms. Hence R(m)>=R(n), contradicting strict descent
on all edges of the path. Every coordinate of a finite tuple has the
same nonnegative endpoint difference, so a lexicographic tuple also fails.

This argument covers arbitrary dependence of K on the matched lambda
and C, but not dependence on P, other height weights, indefinite forms
with separately proved lower bounds, or widths exceeding twelve.

The scope matters. The natural complementary reserve
F(n)=sum_(h>=2)(C_h(n)^2-P_h(n)^2)/4 has endpoint drop +21479,
whereas sum P_h^2 has drop -85916. The numerator is divisible by four
because C_h and P_h have the same parity, and |P_h|<=C_h. Thus F has
a genuine lower bound and escapes this PSD obstruction. Its own finite
cone is tested separately in L9896.
