---
name: theory/spine_potential/paid_excursion/L12962_automatic_negative_fitted_source/_refutation
title: "L12962: Every fully live native finite bank has negative fitted source"
desc: "Every fully live native finite bank has negative fitted source."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# L12962: Every fully live native finite bank has negative fitted source

***

## A complete native counterexample

Take m=41727, h=2 and K=2. The first sixteen parity letters are
1111111101010100. All sixteen are admitted by this ordinary integer,
every coefficient prefix is at least one, and the last state is 112793.
The full primitive-row integer matrix and its primitive kernel vector are

    A=[[65,65,126],[65,126,486]],
    c=(15714,-23400,3965).

The rank is two. The three source states are
X_0=41727, X_1=211247 and X_2=1069442, and their normalized carry data are

    h_0=65/81, h_1=1040/6561,
    h_2=3584/59049, h_3=8192/177147.

Direct exact evaluation gives

    S=sum c_jX_j=-47144192=-184157*16^2,
    P=sum c_j lambda_j=-289251/256,
    r_*=m-S/P=663325/289251>0.

Both S and P are nonzero. At square width the kernel is one-dimensional,
so the reserve is a positive constant times (S+delta P)^2. Its unique
vertex is precisely the displayed positive r_*. This refutes the claim.
The exact definitions and source-reserve identity are those of
[[theory/spine_potential/paid_excursion/L12959_full_weighted_source_reserve/_index|L12959's full weighted bank]].

## Complete widening is a real repair of this example

Keep m and h unchanged and widen to K=3. Every paid prefix through the
new terminal time 20 remains coefficient-live. The fitted vertex is
negative (approximately -1.007945259). Three of the four primitive
cofactor-subset roots are negative; the old positive subset is still
included. Exact rational checks establish

    E_(2,2)>20000 E_(2,3),
    R_(2,3)>10^10 R_(2,2),
    nu_(2,2)/16^2=184157, nu_(2,3)/16^2=1.

Here E,R and nu have L12959's definitions. At K=2 the primitive-image
bound R is exactly E. At K=3 it discards a weighted mean-square source
quotient of about 3.41018e14. Widening improves true energy while making
that divisibility-only upper certificate much worse. An asymptotic
source-dependent bound retaining all quotients is not refuted.

## What sign and binary precision actually imply

For any primitive subset with P!=0 set r=m-S/P=A/B in lowest terms.
If r<0, m>0 and ell=v_2(S/P)>=0, then r is 2-adically integral, so B
is odd, and

    2^ell divides mB-A>0,
    B>=2^ell/(m-r).

The binary source gain gives only ell>=4h-v_2(P). This is a lower
denominator toll; a contradiction needs a strict independent upper
bound on B. A least-squares average need not retain the binary precision
of every individual root. The finite exact root-height tests pay every
denominator and provide no such upper estimate.

The deterministic finite search also tested the weaker r<m guess on
all 2114 coefficient-live length-16 words in this h=2,K=2 family and
found no counterexample. This is not adopted as a theorem or supplier.
The refuted universal finite-bank sign claim is distinct from an
eventual chosen-width assertion on a fixed infinite survivor. L12956
remains open, and the successful widening here remains a tested repair.
