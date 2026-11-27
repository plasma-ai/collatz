---
name: theory/models_computation/burst_compression/L12740_profiled_zero_original_contraction/_proof
title: "Common original zeros contract within the evaluated profile \u2014 argument"
desc: "Exact argument, qualifications and finite evidence for the stated proposition."
tags: []
sources: []
created: 2026-10-30T01:34:00Z
updated: 2026-10-30T01:34:00Z
---

# Common original zeros contract within the evaluated profile — argument

***

Use the [statement](_index.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/profile_sections/conventions|the complete profile conventions]].

The unweighted common-root identity is L9966. What needs proof here
is closure after restoring these profiles and its net weighted price.
Put U=q^M X, a=2^(24n+7), c=b^(16n+5), and tau=a/c=q^M z.
If both originals vanish, divide

    sum r_k U^k=(cU-a)sum v_k U^k.

Backward division shows v_k belongs to Z[1/b]. Since o_j falls by at
most n per coordinate, the recurrence

    v_k=sum_(j>=k+1) r_j a^(j-k-1)/c^(j-k)

gives v2(v_k)>=3o_(k+1): each additional term gains 24n+7 in two-adic
valuation, while the profile loses at most 3n. Multiplication by 2^(3n)
therefore restores the entire lower profile. Forward division by a,
a b-adic unit, gives v_b(v_k)>=-2s_k. Indeed s_j-s_k<=2n(k-j) for
j<=k, while each forward step gains 16n+5 in native valuation. No
other prime denominators occur. These are exactly the conditions for
r'_k=2^(3n)v_k to have integral coordinates Z'_k in the parameterization
of L12738, with the same upper and lower profiles.

In X the common divisor is 2^(3M)(b^5X-128). Dividing P by it and
multiplying both quotients by 2^(3n) preserves the formal error order
M+n+1 because the divisor has nonzero constant term. The new numerator
has degree at most M-1; it is precisely the truncation of Q'F through M.
Thus all n evaluated equations remain, and the equation at M also holds.
The row is nonzero and its U degree falls.

For the real bound use o_j-o_k>=-n(j-k) in the same backward sum:

    F(r')<=2^(3n)q^(-n)F(r)/(c(1-tau q^(-n)))
         =F(r)/(b^(14n+5)-2^(21n+7)).

The denominator is greater than one for n>=2 and either native base.
The exact tests reconstruct the full zero-original lattices at the
right-edge ternary order four and TM quinary order six, then divide each
retained basis direction with every integer profile checked. The n=35
L12730 mixed zero-original row is rebuilt from its formula and also
escapes after one division. The polynomial L_t need not contain these
new representatives; closure is asserted only in the evaluated supplier.
