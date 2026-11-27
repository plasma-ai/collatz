---
name: theory/g2_divergence/L11083_periodic_border_basis_obstruction/_proof
title: "A periodic border defect obstructs a uniform complete-basis cutoff \u2014 argument"
desc: "The complete author argument and its exact limits."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# A periodic border defect obstructs a uniform complete-basis cutoff — argument

***

## Border defect and exact image

Differencing a periodic word gives a cheap full-period relation. A
border perturbation tests whether the full intrinsic kernel still admits
a small complete basis.

Take a binary period word w of length P, K=P-1 and h=2K. Form its
periodic digits through h+K and flip ONLY the last digit. Let F be the
K by K bank of the first K first-difference columns before the flip,
and suppose F is nonsingular. The P phase columns sum to zero, so
their integer image is exactly F*Z^K. All unperturbed columns belong
to that image. The flipped last column changes by plus or minus the
last coordinate unit vector. Hence the last-coordinate image on the
FULL intrinsic contact kernel is exactly delta_P*Z, where

```text
delta_P = lcm of denominators of F^(-1)*e_K.
```

Every complete basis therefore contains a row with norm at least
delta_P. This is a basis-independent index, not an LLL upper bound.

border_projection.py checks six unchanged LCG period words
P=17,31,61,127,251,503, their exact inverse denominators, and the
one-entry defect. At P=503, log delta_P is approximately 1087.23 and the exact
integer comparison delta_P*9^1004>8^1506 defeats the pointwise
all-window cutoff max||z||_1<=8^K/(9/8)^h at h=1004,K=502.
This finite counterexample does not refute an asymptotic or
infinitely-often bound, the GE cutoff, a weighted evaluation bound,
or a selected same-source theorem.

The strongest support repair survives this very obstruction. The first
P unperturbed first-difference columns still sum to zero and form a
proper positive face with primitive projected generator having P ones.
Its polynomial is X^(h-P)*(1-X^P), and its full original-source price is

```text
xi*r*(r^P-1)/b^K + c/a^K.
```

The one-dimensional projected span is already saturated; its generator
has gcd one. This explicitly first-tests selecting and saturating the
positive face span instead of demanding a small basis of the entire
contact kernel. A growing finite period family is not a single infinite
ordinary source, so this does not supply the missing renewal theorem.

The period is specified without a stored search output: start at seed 1,
iterate seed=(1664525*seed+1013904223) modulo 2^32, and take seed>>31
after each update for P digits. In the last-coordinate argument, a chosen
last coordinate t can be completed to a kernel vector exactly when
t*e_K belongs to F*Z^K, since the first K columns remain unchanged.
That membership is equivalent to every coordinate of t*F^(-1)*e_K
being integral, proving the exact image and its minimum positive generator.
The first P columns sum to zero and have rank P-1, so their kernel is
precisely the primitive one-dimensional span of the all-ones vector.

**Verification record.** Complete author argument, not independently reviewed. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/selected_source_price/evidence/_index|finite executable checks]] reconstruct the stated fixtures and full contents. They do not certify the source-selection estimate.
