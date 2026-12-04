---
name: theory/models_computation/L9611_short_source_arc_exclusion/_proof
title: "Proof of L9611"
desc: "conditional exclusion of individual short source-divisor payments."
tags: []
sources: []
created: 2026-10-29T04:57:34Z
updated: 2026-10-29T04:57:34Z
---

# Proof of L9611

***

The elementary affine numerator estimate used in L9583 gives, at every rotation,

    M<=Q*(A-2^k)/(2^k*D).

The product identity gives log(Q/A)=sum_odd log(1+1/(3x))<k/(3X), while log(Q/A)>D/Q. Thus X<kQ/(3D). For fixed k this last bound decreases with Q. At the smallest power Q>3^k, its maximum for 1<=k<=17 is 2281701376/15232695, at k=17. Hence an integer minimum in that range is at most149. The retained computation iterates every start1,...,149 to1, excluding a nonterminal source. Thus k>=18.

The required comparison is

    D^2>Q*(9/4)^k.

For k=18,...,4095 the evidence checks 4^k*D^2>Q*9^k at the smallest Q>3^k. The function (Q-A)^2/Q increases for Q>A, so this covers all larger p. For k>=4096 put C_k=540*k^14. The explicit separation hypothesis gives

    D^2/Q=D^2/(A+D)>A/[C_k*(C_k+1)].

The exact base 4^4096>3^4096*C_4096*(C_4096+1) is retained. The ratio (4/3)^k/[C_k*(C_k+1)] increases for k>=128: the denominator's successive ratio is less than (1+1/k)^28, and 4*128^28>3*129^28. This proves the comparison for the whole tail.

If V has o>=1 odd letters, its numerator satisfies

    0<S_V<=2^(h-o)*(3^o-2^o)
         <2^h*(3/2)^o
         <M*(3/2)^k
         <Q*A^2/(4^k*D)<D.

Here 2^h<x_V<=M and o<=k. This excludes D|S_V. Zero-only arcs have numerator zero and do not pay a nonzero relator.

Ordinary unit integrality enters the low-k exclusion; the actual unit source height enters the short-arc bound. The infinite tail explicitly assumes the effective separation inequality. L9583 obtains that inequality through L328's published-source qualification; this proof does not independently verify that imported measure. The control maps and positive native offsets are not covered.

The rational unit source11100 has D=5, phase31/5 and a proper arc11 of numerator5 with 4<31/5. At offset5 these become ordinary integer labels. This shows why rational or native closure cannot replace the unit hypothesis.
