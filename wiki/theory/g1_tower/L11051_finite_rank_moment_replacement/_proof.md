---
name: theory/g1_tower/L11051_finite_rank_moment_replacement/_proof
desc: "Complete author proof at the exact stated scope."
tags: []
sources: []
created: 2026-10-28T23:02:30Z
updated: 2026-10-28T23:02:30Z
---

# theory/g1_tower/L11051_finite_rank_moment_replacement/_proof

[[theory/g1_tower/L11051_finite_rank_moment_replacement/_index|Claim and standing]].

Put Q=(3^8/2^10)^4>1000. The statement concerns a new rational
sequence, defined from its recurrence, not the Gaussian sequence at later
indices. For the initial system the matrix has entries Q^binom(i+j,2),
0<=i,j<r. On normalizing each diagonal entry to one its (i,j) entry
is Q^(-(i-j)^2/2). Its off-diagonal row sum is below
2 sum_(j>=1)6^(-j^2/2)<60/67<1, so it is positive definite.
It is therefore nonsingular and determines unique rational coefficients.



For 1<=r<N, start with

    w_k=Q^binom(k,2), 0<=k<2r.

Solve the nonsingular r by r moment system for rational c_0,...,c_(r-1)
such that w_(k+r)=sum_j c_j w_(k+j) for 0<=k<r, and use this recurrence
to define every later w_k. The nonsingularity was proved above without an external positivity criterion.
Every Hankel matrix of w has rank at most r. Consequently

    det(w_(a+i+j) H_(a+i+j)(X))

has original degree at most r: any term choosing more than r columns
from its X coefficient vanishes. This is a global rank statement for
the new rational sequence, not an identification with the original
Gaussian moments beyond index2r-1.


In detail, columns numbered j>=r are the same recurrence combinations
of their previous r columns at every row index, so the column rank is at
most r. Expanding the affine matrix determinant by columns, a term
containing more than r columns of the X coefficient has dependent
selected columns and vanishes. This proves degree at most r, including
the zero-polynomial case. The full recurrence denominators must still
be paid on clearing a resulting rational determinant.
