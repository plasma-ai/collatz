---
name: theory/models_computation/L9728_conditional_flat_pq_exclusion/_proof
title: "Conditional exclusion of the normalized P/Q flat core: proof"
desc: "Conditional on the stated L2921 minimum bound, integer cut packing and a short exact continued-fraction certificate exclude spread at most three."
tags: []
sources: []
created: 2026-10-29T17:51:17Z
updated: 2026-10-29T17:51:17Z
---

# Conditional exclusion of the normalized P/Q flat core: proof

***

The same stopping-prefix argument gives a sharper bridge than phase
complexity for the whole P/Q alphabet. With s=1/9,

    2^8*11^9>20^9,  2^11*43^9>100^9,
    11/20+43/100<1,

so 2^(-8/9)+2^(-11/9)<1. There are at least n/7 distinct cuts, and

    n^9 <= 7^9*2^11*Z.                              (P1)

Suppose all normalized P/Q cuts are in [Z/3,Z]. Their ordinary minimum
satisfies m>=(93312/13)*Z/3+319/13. Set

    C=3*208*7^9/3^7=8393550256/729 < 2^24.

From (P1), the product identity gives the **unconditional** bound

    0 < Delta < C*n^-8.                             (P2)

This is the actual new tool: an unusually accurate positive rational
approximation forced by ordinary cut packing, with a uniform constant.

Now explicitly assume L2921's author-recorded conclusion

    m < (2^18433/3)*n^(17/3).                       (H)

Combining (H), flatness and (P1) yields

    n^(10/3)<C*2^18433<2^18457,
    n<2^5538.                                      (P3)

The new checker computes rational intervals for ln2 and ln3 at 16870
binary bits, using the held binary-split logarithm helper after its exact
small-sum first test. It certifies 3248 common continued-fraction digits
of log2 3 through the first denominator exceeding 2^5538, including the
successor digit of the last admitted convergent. The largest digit is
4878, in particular below 2^32. No cached CF output is read.

For a reduced approximation p/q=E/n, Legendre's criterion and the
complete-quotient formula therefore give, in both the convergent and
non-convergent cases,

    Delta > ln2/((2^32+2)n) > 2/(3(2^32+2)n).

For unreduced E/n the favorable factor gcd(E,n)^2 only strengthens
this bound. The exact comparison

    2*512^7 > 3(2^32+2)C

contradicts (P2) for every n>=512 under (P3). For 1<=n<512, the native
peak congruence gives m>=23609116459327/13. The 511 exact interval tests
exclude the product bound; the nearest upper fraction is 485/306, with
gap >4.8195*10^-6 against an allowed gap <2.6480*10^-13.

**Conclusion.** (H) implies no ordinary P/Q cycle of normalized spread
<=3. The normalized coordinate and the spread bound are part of the hypotheses. The implication and its new finite certificates are author-recorded.
The infinite minimum bound (H) is an explicit provisional premise; this
proof does not independently audit the integral construction or the
large finite certificate behind L2921. The intended use is to remove
only the normalized spread-at-most-three class in a least-complete-maximum
cycle argument. It leaves non-flat P/Q sources and the alphabet complement
open, even if (H) is accepted.

The all-height Rhin 13.3 bound alone does not substitute for (H) here:
it gives Z=O(n^14.3), while (P1) only gives Z>=c*n^9. This is the exact
analytic gap if the stronger held bound is not accepted. The proof in
L9727’s stopping-prefix lemma is independent of that gap.

[[theory/models_computation/L9718_integer_grouped_selector/_index|L9718 supplies the ordinary normalized coordinate and peak cylinder]]; [[theory/models_computation/L9727_ordinary_cut_packing_exclusion/_index|L9727 supplies only the stopping-prefix lemma]]; [[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921 supplies the explicitly assumed minimum bound (H)]].
