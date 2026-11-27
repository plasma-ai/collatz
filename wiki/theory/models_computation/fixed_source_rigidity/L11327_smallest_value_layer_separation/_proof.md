---
name: theory/models_computation/fixed_source_rigidity/L11327_smallest_value_layer_separation/_proof
title: "Proof of L11327"
desc: "The complete integral contact family reduces the smallest-value minimum to an exact two-breakpoint calculation."
tags: []
sources: []
created: 2026-10-30T07:06:38Z
updated: 2026-10-30T07:06:38Z
---

# Proof of L11327

***

The complete states are

    2385225571711, 4528201671296, 8596507860351,
    16319932891136, 30982372598016, 58818097979046.

Substitution verifies all five recurrences with digits 10100 and the
original identity 36*y0=115*746679309403+251. All states are positive
integers. The order-three digit Hankel matrix is

    [1 0 1]
    [0 1 0]
    [1 0 0],

whose determinant is -1. The one-column contact equation is
lambda_0+lambda_2=0. Thus every integral contact is (a,b,-a), and

    Phi/128=-48525642880*a+35376575557*b.                (1)

The identity

    -48525642880*11382028387
        +35376575557*15612597773=1

proves that the two coefficients in (1) are coprime and that the value
image is 128 Z. The row (0,1,0) has norm 1 and nonzero value y1.
No nonzero integral vector has smaller l1 norm, so the unrestricted
useful minimum is exactly 1.

Every solution of Phi=128 is

    a=11382028387+35376575557*t,
    b=15612597773+48525642880*t,   t in Z.

Both zero breakpoints lie strictly between -1 and 0. For t>=0 both
coordinates are positive and 2|a|+|b| increases with t. For t<=-1
both are negative and the norm decreases as t increases. It is therefore
enough to compare t=-1 and t=0. The latter gives the smaller value

    2*11382028387+15612597773=38376654547.

This is the complete minimum, not a bounded search. Negation gives the
same minimum for Phi=-128.

The zero-value lattice has primitive generator

    v=(35376575557,48525642880,-35376575557).

Coprimality above proves primitivity and completeness of this generator.
Direct evaluation gives

    alpha(v)=-42665*35376575557+31104*48525642880=115.

Consequently alpha(A)=115 Z, which is prime to 3. Every assertion uses
the same finite positive ordinary original and all five endpoints. No
claim about an infinite path or an eventual threshold follows.
