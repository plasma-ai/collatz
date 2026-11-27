---
name: theory/models_computation/L11209_polynomial_value_consumer/_proof
title: "Proof: A fully paid polynomial useful-direction consumer"
desc: "A useful polynomial relation with a quadratic coefficient surcharge below the explicit threshold would force irrationality of the complete source."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Proof: A fully paid polynomial useful-direction consumer

***

Put h=8log2(3), v=10, g=h-v, and L_j=C(j)+Jj. Specialize and clear the
polynomial tuple by L11207's full multiplier. Its integral vector lambda
satisfies, for H the polynomial coefficient supremum,

```text
log2 max_j |q0^(-L_j)*lambda_j|
 <= log2 H+hD+gL_d+27d log2(3)-log2(1-q0).
```

Let g_lambda be its integer coordinate gcd. The hypothesis on the primitive
vector and L11178 give a finite exact tail valuation

```text
v2(Lambda)=nu+v2(g_lambda),
nu=10[C(J+n)+C(n)]+38(J+2n)+E_(J+n)+n*epsilon_(J+n).
```

In particular Lambda is nonzero. No value-zero exception or common-root
removal is assumed away.

Let U=sum_j q0^(-L_j)lambda_j, V=sum_j q0^(-L_j)lambda_j H_(J+j).
Keep both original coordinates (27U,35U+cV), where c=2^11/3^7.
L11178's common denominator is 2^D2*3^D3, with

```text
D2=10L_d,
D3=8C(J)+22(J+d-n-1)+E_(J+d-n-1)+22.
```

Clear by this whole denominator, then divide the entire integer pair gcd G.
This gives exactly the same primitive pair as using its individual least
denominator. The identity a_raw*xi+b_raw=-c*Lambda gives exact finite
precision K=D2+11+nu+v2(g_lambda)-v2(G).
The positive real complete heads are bounded uniformly in binary tapes,
because 0<r,q0,z0,z1<1. Thus the primitive pair height H_pair satisfies

```text
log2 H_pair <= D2+D3 log2(3)+log2 ||mu||_infinity
              +O(log(n+1))-log2 G.
```

The binary denominator cancels in K-log2 H_pair. The remaining content term
log2 G-v2(G) is nonnegative and is discarded only as a lower-bound gain.
The exact integer-vector content term v2(g_lambda) is also nonnegative.
Since D3 log2(3)=hC(J)+O(n), the coefficient bit height differs from the
logarithmic height by at most one, and the claimed margin is at least

```text
v[C(J+n)+C(n)]-g[C(d)+Jd]-h[D+C(J)]
-log2 H-O(n+log(n+1)).
```

For d=3n/2+O(1), J=9n/4+O(1), D=21n^2/25+O(1), the leading coefficient
before log2 H is

```text
v*((9/4+1)^2+1)/2-g*((3/2)^2/2+(9/4)*(3/2))
-h*(21/25+(9/4)^2/2)
=1645/16-(6297/100)log2(3).
```

The exact inequality 3^41<2^65 gives
1645/16-(6297/100)(65/41)=9781/3280. This proves the price statement.

If xi=p/q is rational in lowest terms, q is odd because xi is dyadically
integral. The integer ap+bq is nonzero and has valuation K; hence

```text
2^K<=|ap+bq|<=(|p|+q)*H_pair.
```

The growing margin contradicts this fixed cost. In particular, at one
positive ordinary original M the full price is M+1. No changing finite
lift of M is substituted. The signed and quinary control cycles have no
proved representation by this quadratic source with the useful supplier;
the generic nonzero-integer inequality does not exclude them.
