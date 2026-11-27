---
name: theory/g2_divergence/L13002_polynomial_h2_clock_control/_proof
title: "Proof of the polynomial formal clock control"
desc: "A two-sided feedback envelope gives polynomial prefix growth, bounded run depth and summable real carry."
tags: []
sources: []
created: 2026-10-30T09:59:31Z
updated: 2026-10-30T09:59:31Z
---

# Proof of the polynomial formal clock control

Put a=9/8, b=3/4. The growth ratios of F obey

    1<F_(m+1)/F_m<=(17/16)^(5/4)<a.

The last comparison is the exact integer inequality(17/16)^5<a^4.
The base p0=1 satisfies bF0<p0<=aF0. If p_m<=F_(m+1), then
p_(m+1)=a p_m<=aF_(m+1), while the previous lower bound and
aF_m>F_(m+1) give p_(m+1)>bF_(m+1). Otherwise
p_(m+1)=b p_m>bF_(m+1), and the previous upper bound gives
p_(m+1)<=abF_m<aF_(m+1). This proves the envelope for every m.
The decision is exact after fourth powers; no floating comparison is used.

Every chosen block has length2 or3, so its boundary clock is comparable
to m and its homogeneous factor is a^3 p_m. Within a block there are
only fixed bounded positive partial multipliers. Consequently
P_t=Theta(t^(5/4)). Infinitely many A blocks occur, since otherwise
p_m would eventually decrease geometrically, contrary to the envelope.
All odd runs have length at most2. At every A start the formal run depth
is2, so3d_(t+j)<=6<=3d_t+2j for every j>=0. These give the full-pd
subsequence.

The initial A^3 has all nonempty homogeneous prefixes above1. After it,
a^3 p_m>a^3 b F_m>=a^3 b=2187/2048>1. Inside a block its homogeneous
prefix is at least the smaller of its two endpoint factors. Thus all
nonempty homogeneous prefixes exceed1. Positive affine additions imply
that every trajectory with positive real start remains above that start.

The normalized real carry increases by1/(3P_t) at an odd step. The
polynomial envelope bounds its tail by a constant times
sum_{u>=t}u^(-5/4)=O(t^(-1/4)), so it converges. Multiplying the
convergent positive normalization by P_t gives X_t=Theta(t^(5/4));
dividing the tail by that normalization gives the stated relative error.

The word need not have the parity dictated by any positive ordinary
integer. Its formal H2 envelope and real affine trajectory alone cannot
establish an ordinary integer counterexample. This precise distinction
is what makes it a control for a proposed formal growth inference.
