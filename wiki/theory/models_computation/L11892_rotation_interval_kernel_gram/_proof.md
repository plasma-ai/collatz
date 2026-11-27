---
name: theory/models_computation/L11892_rotation_interval_kernel_gram/_proof
desc: "Rotation codings by a fixed number of intervals admit explicit primitive kernel Gram bounds."
tags: []
sources: []
created: 2026-10-29T22:46:01Z
updated: 2026-10-29T22:46:01Z
---

# theory/models_computation/L11892_rotation_interval_kernel_gram/_proof

***

Suppose e_j codes one rotation by a union of at most t half-open circle
intervals. Rational rotations and boundary phases are allowed. Sort any chosen
column indices by their circle phases. Each row of a minor of e_(i+j) is then
a union of at most t cyclic intervals.

A square binary circular-interval matrix of order s has absolute determinant
at most s. Subtract successive columns while keeping the first. In the other
s-1 columns each row has at most one +1 and one -1. These form the transpose
of an oriented incidence matrix. Its square minors are 0 or +/-1: eliminate a
row or column with at most one entry; if none exists the opposite-entry row
sums force singularity. Expansion along the retained column proves the bound.

Split each row into its t intervals and expand multilinearly: every order-s
binary minor has absolute value <=s t^s. A Q row is a difference of two such
rows, so every order-s Q minor has absolute value <=s(2t)^s. For s=rank Q,
Cauchy--Binet gives

    det(Lambda)^2 <= s^2 (4t^2)^s binom(n,s)
                  <= n^2 (1+4t^2)^n.                      (ARC)

For zero rank the covolume is one. When t=1,n=2m, the sharper s<=m bound
gives det(Lambda)<=m 4^m; 4r^2<8, so the corrected consumer excludes every
eternal source in this class. This proves the one-interval rotation
Gram bound without any bounded partial-quotient assumption.
For t<=3 take n=ceil(21m/20). The exact inequality

    37^21 9^42 < 8^82

says (sqrt(37)r)^(21/20)<8. Thus (ARC) also excludes up to three intervals.

The excluded source classes are already covered by the order-one return mechanism. A t-interval rotation has
at most 2t L factors of length L, from its shifted interval endpoints. Among
P+1 starts, P=2t(m+1), two length-(m+1) factors repeat at i<j<=P. Then
c=x^(j-i)-1 gives a nonzero 8^m-divisible f_j-f_i, while

    0 < f_j-f_i <= f_j <= (g_0+1)r^P/8.

This is impossible for large m if r^(2t)<8, including t<=8 because
9^16<8^17. Hence the simpler return argument already covers the Gram class.
There is no generic integer-tape coverage implication.

The first tests check 9,000 circular-interval matrices of orders through nine,
180 exact rotation Gram cases through m=200 (golden/silver convergents and
near-boundary slopes, both threshold boundary directions), and 180 further
multi-arc Gram cases plus the exact strict-margin power inequality.
