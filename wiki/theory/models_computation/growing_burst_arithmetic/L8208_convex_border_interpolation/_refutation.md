---
name: theory/models_computation/growing_burst_arithmetic/L8208_convex_border_interpolation/_refutation
title: "Convex interpolation of native border ratios"
desc: "The refutation at the stated finite or conditional scope."
tags: []
sources: []
created: "2026-10-28T20:43:07Z"
updated: 2026-10-28T20:53:04Z
---

# Convex interpolation of native border ratios

***

Take the original source n_0=27, j=3,l=11. The exact values are

    r_l(j+1)=1983/37, r_l(j+2)=9733/187,
    r_(l+1)(j)=9551/4.

The last value lies outside the stated interval. All denominator minors are nonzero. [[theory/models_computation/growing_burst_arithmetic/L8207_mixed_native_borders/_index|The mixed border identity]] explains the failure: its interpolation weights are

    zeta=-12920017/8560, 1-zeta=12928577/8560.

They sum to one but are not nonnegative. Their total absolute value is 12924297/4280. The cofactor row of order twelve can be padded with zeros to fit the N=16,L=12 native window. Its actual positive normalized bill is 699040711/40960, which is different from its signed ratio.

The finite replay reconstructs the complete orbit and all determinants. It also checks the native identities at original 837799 and on the positive 3x-1 cycles from 5 and 17 and the 5x+1 cycles from 1 and 13, at their actual affine constants. The refutation concerns the proposed maximum principle; it is not a refutation of a source-dependent bounded price on cofinal scales.
