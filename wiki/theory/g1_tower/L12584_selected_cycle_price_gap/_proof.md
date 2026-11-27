---
name: theory/g1_tower/L12584_selected_cycle_price_gap/_proof
title: "Joint source values beat the primitive-value fiber \u2014 proof"
desc: |
  At ordinary C4099,m4 the exact selected minimum is20/9, while the primitive-value minimum is50/9.
tags: []
sources: []
created: 2026-10-30T08:26:28Z
updated: 2026-10-30T08:26:28Z
---

# Joint source values beat the primitive-value fiber — proof

***

Put rho=2/3, N=2m-2 and

    A=P0+P1 X+P2 X^2,
    deg(P0,P1,P2)<=(m-1,m-2,m-2),
    A(z,F)=O(z^N),
    ||A||_w=sum_(j,a)|P_j[a]|rho^a.

Write Lambda_m for this native integral contact lattice, and gamma=log2(4/3).
For a binary word, a complete even block of length r after E earlier even
letters and at odd ordinal j contributes c_j=2^E(2^r-1); c_j=0 if no block
occurs there. These are its complete literal coefficients.

These are the native integral contact forms. The fixed positive cone means
(P0(rho),-P1(rho),P2(rho)) is coordinatewise nonnegative and nonzero.
It is sufficient for selection at every negative argument -C with C>0.

[[theory/g1_tower/L12579_positive_cone_normal_updates/_index|The ordinary cone-strictness control]] supplies the C4099 prefix and the empty positive cone. The complete selected and primitive-value minima can nevertheless be computed.

At C4099,m4, F agrees with 1/(1-2z) through order6. Every native form
is therefore divisible, integrally, by L=(1-2z)X-1. The degree bounds
give exactly

    A=L(a+bz+cX+dzX),      a,b,c,d in Z,
    I_4(A)=(3*2^12)[3a+2b-C(3c+2d)].             (SP)

Divisibility follows by clearing (1-2z)^2: the numerator has degree at
most5 and order at least6, hence is zero, and the primitive polynomial
L divides A by Gauss's lemma. Its integral quotient has the displayed
caps. Thus (SP) describes the entire native lattice.

Its full norm is

    |a|+rho|b|+|a-c|+rho|b-2a-d|+2rho^2|b|
           +|c|+rho|d-2c|+2rho^2|d|.             (SN)

If a or c is nonzero, the constant contributions total at least2.
If b or d is also nonzero, the degree2 contributions add at least8/9;
otherwise the degree1 contributions add at least4/3. Hence such forms
are more expensive than20/9. If a=c=0, (SN) is

    (14/9)(|b|+|d|)+(2/3)|b-d|,

whose nonzero minimum is20/9, attained when just one of b,d is +-1.
Those forms are selected for C4099. The ENTIRE selected minimum is20/9.

For primitive value |I|=g=3*2^12, there is a witness of price50/9,
namely L(1-z), up to sign. A competing form of price <=50/9 must have
|a|,|c|<=2, |b|<=3 and |d|<=6, directly from (SN). Since C=4099,
equation |3a+2b-C(3c+2d)|=1 forces 3c+2d=0 and |3a+2b|=1.
The possibilities c=+-2,d=-3c/2 already have their P2 norm28/3,
so c=d=0. The remaining small possibilities give minimum50/9.
The shared evidence also exhausts the proved finite box exactly.

Thus

    min_selected ||A||_w=20/9 < 50/9=min_(|I|=g)||A||_w.

This is a finite ordinary control supporting joint source-value freedom.
It is not an H1 counterexample or an unbounded-ratio assertion.

The argument is author-recorded. [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/evidence/_index|The shared evidence checks the finite constructions and exact arithmetic at their stated scope]].
