---
name: theory/models_computation/burst_compression/L12730_zero_slack_mixed_original_kernel/_proof
title: "Cheap zero-original rows survive both simple normalizations \u2014 argument"
desc: "One fixed zero word has zero-slack rows with nonzero point and symbolic Q but both complete originals zero."
tags: []
sources: []
created: 2026-10-29T22:12:46Z
updated: 2026-10-29T22:12:46Z
---

# Cheap zero-original rows survive both simple normalizations — argument

***

Use the [statement](_index.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/conventions|the common profile conventions]].

The Gaussian product identity makes Lambda_i(W) a common monomial
times product_(r=0)^n(1-Y^(r-i)), so it vanishes for i=0,...,n.
Likewise Lambda_i(V)=0 for i=1,...,n. Thus W and its right shift give
the claimed kernel rows Z,V,R. All supports lie inside the listed
coordinates; in particular W ends before coordinate 2n.

L12721's direct window calculation gives

    mu(Z)=8n+j+3-j(n-j),    mu(V)=-h(n-h),

where mu is max_k(deg R_k-s_k). For n=2m the former is
-m^2+17m+3; for n=2m+1 it is -m^2+16m+12. These are nonpositive
for every n>=35. Multiplication of V by 9Y-8 raises its degree by one,
and 1-h(n-h)<=0. The lower profiles hold coordinatewise: for W the
order allowance is floor((m-j-2)^2/4), and the Gaussian row V has
allowance floor((m-h)^2/4). The right shift and added Y^a preserve
these lower inequalities. Hence Z,R lie in L_0.

The Gaussian coefficient sums are binomial coefficients. They give
H(W)<=2^(n+1), H(V)<=2^n, H(Z)<=5*2^(n+1), and
H(R)<=10*2^n+17*2^n. These heights are affordable by the positive
quadratic leading coefficient of Credit(n,0); affordability is not
original nonvanishing.

The complete shift identity proved in L12721 gives (P,Q)(Z(q))=(0,0).
Since R(q)=Z(q), the same holds for R. Their coordinate j is a nonzero
monomial: V starts at h=j+1. Thus the point vector is nonzero. Also

    G_R=(9Y-8)G_V.

In G_V the term from coordinate h has uniquely smallest Y-order:
successive coordinate contributions raise their lowest exponent by
a-h>0. Therefore G_V and G_R are nonzero polynomials. In particular
neither coordinatewise division by 9Y-8 nor descent of an identically
zero symbolic G applies to R.

At n=40, Z and R both have shifted degree -57, with heights
1345644686100 and 1483491902956. The descended Y^n W has shifted
degree -339 and height 269128937220; it has nonzero originals and zero
tail cancellation excess. R instead has excess 907, above the allowed
850. These exact examples are reconstructed by the evidence from the
formulas, with the full zero prefix. A zero pair has no useful strict
height surplus; no price of (0,0) is reported as a contradiction.

This refutes only the normalization shortcut. It does not refute useful
rows elsewhere in L_0. The corresponding bS-2Y^a zero-image mechanism
also holds for b=5; complete native-five control prices retain every
odd factor. The formal zero word is not evidence of actual-H2 coverage.
