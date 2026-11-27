---
name: theory/g0_cycles/L2565_cyclic_source_literal_returns/_proof
desc: "Three consecutive source phases give closed lower-rank rational returns, including full-count cancellation of 186793."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2565_cyclic_source_literal_returns/_proof

***

Use [[theory/g0_cycles/L2556_native_conductor_projection/_index|L2556's native lattice]] to choose seeds before decoding. For a word w define

    D=2^sum(w)-3^len(w),
    N=sum_j 3^(len(w)-1-j)*2^(sum_(i<j) w_i),
    x_0=N/D,  x_(j+1)=(3*x_j+1)/2^w_j.

For w=(1^12,2,3,7), D=q=2428309=13*186793 and the first three numerators are 14455403,22897259,35560043. Their harmonic center is

    c=11769986857551383056211/1343058347702358726829.

The reduced count pair (5,8) gives Q=gcd(q,256-243)=13 and unit native multiplier h=1. The two odd neighbors are 113/13 and 115/13. Choose the upper one, without an additive correction or a supplied target word. Its actual next value is 179/13. The complete target, rooted at 131/13, has numerators

    131,203,311,473,179,275,419,635,959,1445,1087,1637,1231,1853,1393

over denominator 13, and exponent word

    1,1,1,3,1,1,1,1,1,2,1,2,1,2,5.

Every row is 3*u_i+13=2^e_i*u_(i+1), including the seam. All fifteen numerators are distinct, positive and odd, and are coprime to 13; the return is primitive with conductor 13. The exponent sum is 24. Direct exact comparison gives 1853/13<2188171493/2428309, so the rank falls against the original fifteen-phase source. Choosing the seed on a nominal five-step native grid did not bound its returned period; accepting only a five-step return would miss this valid full-count target.

For the eight-phase source, the source numerators are

    1807,2827,4357,1663,2611,4033,3083,4741

over 233. Cyclic phases (6,7,0) have arithmetic center 9631/699. Its lower adjacent odd numerator point is 3209/233. The target numerators are

    3209,2465,1907,2977,2291,3553,2723,4201

with word 22121212. The eight literal rows, distinct phases and the strict maximum comparison prove the claimed primitive-rank drop. The counts (8,13) are coprime.

All computations are exact and replayed from these formulas. These inputs are rational; their unit forcing does not make them ordinary integers. Scaling them gives nonunit ordinary forcing, which is also outside L526's required source domain. The same source-only operation is tested on 3x-1 through 5 and 17, 5x+1 through 13 and 17, the negative conjugates and offset 59. The [[research/g0_cycles/higher_support_literal_descent/source_completion/controls|control results]] retain failures and reject larger primitive periods rather than declaring a uniform descent theorem.
