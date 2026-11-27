---
name: theory/g1_tower/L12067_coarse_growth_common_positivity/_proof
desc: "Author proof: Superexponential coefficient growth, increasing ratio and asymptotically equal logarithms do not force a common positive Hankel extension from index zero."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L12067_coarse_growth_common_positivity/_proof

***

At each t only finitely many ramps contribute. Both f and g are
nondecreasing, and 0<=f-g<=1. Their unit ramps occur on [T,2T]
and [4T,8T] for T=16^k. They are constant, with integer values,
between these intervals. Both are log_16(t)+O(1) as t tends to infinity.
Hence U_j is of order j log j and V_j-U_j=O(j).

The continuous function j(g(j)+6-f(j)) has derivative at least 3
on every smooth interval: on an f-ramp the negative derivative term
is j/T<=2 and 6+g-f>=5, while elsewhere its derivative is at least 5.
Rounding j(g(j)+6) and jf(j) separately changes their difference by
less than one in absolute value. Its increase between consecutive
integer arguments is therefore positive. Thus V_j-U_j is nondecreasing;
so is U_j. The identities

    log b_j=U_j log(3/2)+(V_j-U_j)log 3,
    b_j/a_j=3^(V_j-U_j)

give both monotonicity claims and all the asserted growth limits.

An interval [j,2j] cannot meet interiors of both sorts of ramp, since
successive different ramps are separated by a factor of two. At least
one of f and g is therefore constant with an integer value on that
interval. For that function there is no rounding discrepancy, giving
at least one of U_(2j)=2U_j or V_(2j)=2V_j. Both doubling defects
are nonnegative by monotonicity of f and g and the floor inequality.

If U_(2j)=2U_j, then a_(2j)=a_j^2 and the first 2-by-2 determinant
is zero. Otherwise V_(2j)=2V_j and

    b_(2j)/b_j^2=2^[-(U_(2j)-2U_j)]<=1.

The second determinant is nonpositive. Thus the two matrices are never
both strictly positive definite.

The ratio b_j/a_j is unbounded, so the bounded-ratio toll-one
hypothesis used for simultaneous coefficient selection is not met.
The integer numerator 3^V_j is not shown to obey an actual joint-clock
toll recurrence. This control refutes only the proposed replacement of
that arithmetic structure by the listed coarse growth conditions.
