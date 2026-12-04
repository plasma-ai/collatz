---
name: theory/models_computation/L9612_geometric_gap_contraction/_proof
title: "Proof of L9612"
desc: "geometric gap interpolation lowers the complete rational maximum."
tags: []
sources: []
created: 2026-10-29T04:57:34Z
updated: 2026-10-29T04:57:34Z
---

# Proof of L9612

***

At any odd cut, write the cumulative gap positions of each source rotation as s_j^(l), with s_0^(l)=0. Its numerator is

    S_l=sum_(j=0)^(k-1) m^(k-1-j)*2^s_j^(l).

The target cumulative positions are the corresponding weighted averages. Holder's inequality for this finite positive sum gives S_b<=product_l S_l^lambda_l. All words have the same divisor D, and positivity of the source implies d/D>0. Multiplying by that positive common factor proves the odd-label inequality.

Equality requires proportional summand vectors. Their j=0 terms are identical, so proportionality requires every cumulative position to agree. This is exactly equality of the weighted gap rotations. If two rotations differ, the inequality is strict at every cyclic cut. Hence the target odd maximum H' is strictly below the source odd maximum H.

Every other phase halves an odd-step output. Thus the complete maximum of a positive rational gap word is

    max(H,(m*H+d)/2).

This is strictly increasing in H. It proves the asserted complete maximum decrease, even when d<0 and D<0. A sign-based claim of unit-specific discrimination would be incorrect.

For binary gaps, any integral mean coordinate is either1 or2. An average attains an endpoint of [1,2] only when all its positive-weight entries agree there. Agreement at every coordinate forces all participating rotations to coincide. Thus no new integer gap vector lies in this convex hull.

The native 5x+1 gap word(1,1,5), through13, averages to(1,3,3), through17, lowering maxima208 to108. Averaging the latter to(2,3,2) lowers the rational maximum to244/3 but gives numerator77 over divisor3. For 3x-1 the rational word(1,1,1,1,3) averages to(1,1,1,2,2), lowering maxima844/115 to682/115. These controls isolate the absent arithmetic conclusion.
