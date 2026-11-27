---
name: theory/g2_divergence/L11088_delayed_diagonal_projection/_proof
title: "Paid delay and integral diagonal projection \u2014 argument"
desc: "Complete argument, controls and exact limitations."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Paid delay and integral diagonal projection — argument

***

Write y_j=xi*r^j-f_j, with 0<=f_j<=c. The positive and negative
coefficient masses of a d-th difference are each2^(d-1), so

```text
Delta^d y_m >= xi*r^m*(r-1)^d-c*2^(d-1).
```

Since (r-1)/2<1, the stated order-n inequality implies all the
lower-order inequalities. The bound retains the actual source xi;
using xi>=1 is a sufficient uniform delay, not a source replacement.

Let A=sum_(j=0)^(n-1)alpha_j X^j. Expanding
X^j=X^j[X+(1-X)]^(n-1-j) expresses A in the basis
X^(n-d)(1-X)^(d-1), with coefficients c_d as stated.
Both forward and inverse transforms are integral, so the matrix is
unimodular. Multiplication by 1-X also preserves coefficient gcd by
integral prefix summation. Thus every primitive divisor is retained.
This is the diagonal form of
[[theory/g2_divergence/L11079_primitive_positive_face_projection/_index|L11079's complete projection]].

The full triangular positive expansion at width h is

```text
X^(h+1-m-d)(1-X)^d
 =sum_(j=0)^(m-1) binom(m-1,j)*X^(h-d-j)*(1-X)^(d+j).
```

It follows by expanding [X+(1-X)]^(m-1). It converts a positive
triangular contact certificate to a nonnegative diagonal one, but says
nothing about whether those columns are source-eligible before a delay.

For a diagonal term, [[theory/g2_divergence/L11084_finite_source_flatness/_index|L11084 supplies the full consumer]]. Its real part is
xi*r^m*(r-1)^d/b^K and its tail cost is c*2^(d-1)/a^K.
Sum nonnegative coefficients of total mass H to get the asserted
price. A full primitive divisor can only improve this bound, provided
the coefficient vector and polynomial are divided together.

For n=2K the least integer m satisfies
r^m=O([2/(r-1)]^(2K)) with parameters fixed. If r<2 the maximum
over orders is r-1, so the two factors are 4/[b(r-1)^2]
=4b/(a-b)^2 and 4/a. They are (512/13225,4/243),
(32,4/9) and (8192/19321,4/2187) in the three sparse languages.
For r>2 the maximum contributes (r-1)^(2K); complete-five's
value factor is 2, not8/9. The corresponding complete-three
value factor is 8. Thus these sufficient bounds do not incorrectly
pay the complete-map controls. Signed constant-three-minus source1
has all differences zero and fails eligibility.

The remaining nonnegative contact kernel need not exist even if every
source column is positive:
[[theory/g2_divergence/L11086_all_order_face_obstruction/_index|L11086 supplies the finite ordinary counterexample]].
The unchanged GE and T1 tests keep their actual guards, full saturated
intrinsic bases and every nonzero unpaid direction. Formal tests on
Thue-Morse, seed-one LCG and square increments validate finite exact
certificates only. A selected ordinary-source upper bound is open.


**Verification record.** Author-recorded complete argument, not independently reviewed. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/selected_source_price/evidence/_index|Finite executable evidence]] checks the displayed witnesses and algebra; it does not prove an unspecified infinite source estimate.
