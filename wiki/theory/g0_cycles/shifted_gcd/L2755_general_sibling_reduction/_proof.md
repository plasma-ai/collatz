---
name: theory/g0_cycles/shifted_gcd/L2755_general_sibling_reduction/_proof
title: "Sibling reduction in every failure cell"
desc: "Author-recorded argument for L2755."
tags: []
sources: []
created: 2026-10-27T17:10:00Z
updated: 2026-10-27T17:10:00Z
---

# Sibling reduction in every failure cell

***

Write t_j=(B^j-1)/(B-1). If delta is odd then B=-1 modulo three and 3 divides t_2. If delta is even then B=1 modulo three and 3 divides t_3. Hence c is integral. Directly,

    3M(B^s U-c)-d=B^s(3M U-d).

The physical numerator is n=2M U-d, so its exact exponent is 1+v2(3M U-d). The displayed identity raises this exponent by delta s and leaves the successor unchanged. Both inputs are positive, since c<(B^s-1)/3.

For the reduction put r=d/M, l'=l-s and a'=(a-c)/B^s. The lower crossing inequality becomes exactly

    a'>r(B^l'-1)/3.

The upper inequality gives

    a'<r(B^l'-1)/2+(r/6)(1-B^(-s)).

If l'=0, this interval is contained in (0,1/6), and contains no integer. If l'>0, the first upper term is d*t_l'/2, a proper half-integer because d and t_l' are odd. The excess is less than 1/6. An integer below this enlarged bound is therefore strictly below the original upper bound. Thus the new pair is a strict crossing at positive level. Positivity follows from u>=1 and r<1.

In (delta,d)=(3,5), s=2,c=15. Any base (l_0,a_0) excluded for two infinite paths therefore excludes every lift

    l=l_0+2h,
    a=64^h a_0+15*(64^h-1)/63,  h>=0.

The replacement has the same continuing paths after one row. For a result only about initial phases of one cycle, one must additionally justify that its cycle hypothesis survives the replacement; equal successors alone do not show that the new predecessor lies on that cycle. The evidence checks the identity and 11949 representative strict lifts; the proof above supplies all parameters.
