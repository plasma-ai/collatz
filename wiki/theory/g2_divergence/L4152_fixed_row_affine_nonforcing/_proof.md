---
name: theory/g2_divergence/L4152_fixed_row_affine_nonforcing/_proof
title: "Proof of fixed-row affine configurations are not formally forced"
desc: "An independent finite-alphabet tape almost surely avoids late constant-column configurations with fixed row count, linear start range and sufficiently small exponential weights."
tags: []
sources: []
created: 2026-10-26T07:04:33Z
updated: 2026-10-26T07:04:33Z
---

# Proof of fixed-row affine configurations are not formally forced

***

Use the conventions of [[theory/g2_divergence/L4152_fixed_row_affine_nonforcing/_index|the exact statement]].

Fix m, the starts and coefficients. Combine equal starts and discard
zero combined coefficients. Let s_* be the largest remaining start.
Expose all deposits up to s_*. Column zero fixes kappa.
At each subsequent column r, the deposit at s_*+r is new, whereas
every other deposit in that column has already been exposed. Its
coefficient is nonzero, so at most one value makes the column equal
to kappa. Each conditional probability is at most p. Thus the
probability for this configuration is at most p^(m-1), including
every possible overlap.

There are at most

```text
(floor(Cm)+1)^K (2 floor(2^(epsilon m))+1)^K
```

choices. The resulting upper bound is summable under the hypothesis.
The first Borel--Cantelli lemma proves the conclusion; it needs no
independence between configurations or scales.

For the binary macro specialization, 23 and 32 have the distinct
deposits 172,136 and common multiplier 243/128>1. Each depth block
has multiplier at least 9/8. All depths are two or three, and every
run start is pd: at a later run start the time gap is at least three,
so even the possible depth increase from two to three satisfies
`3d_future-2s<=3d_start`; within odd runs the left side decreases.
Thus arbitrary infinite macro tapes are formal H2 expanding tapes.
Equip their letters with fair independent choices and apply the
preceding theorem with p=1/2.

The measure-zero set of tapes coded by ordinary integers is not
controlled by this argument. Nor does the theorem cover growing K,
unrestricted weights followed by large primitive division, or
relations with nonconstant columns whose carries cancel. Those
omissions are real mathematical boundaries, not a no-go theorem
for structural supply.
