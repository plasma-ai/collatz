---
name: theory/g1_tower/L3723_bordered_return_minors/_proof
desc: Descending column elimination leaves a two-by-two entry block and an antitriangular residual block whose first return defect cancels the entry valuation.
tags: []
sources: []
created: 2026-10-27T17:58:00Z
updated: 2026-10-27T18:05:42Z
---

# theory/g1_tower/L3723_bordered_return_minors/_proof

Set r=a/2. Since x_0=2x_1 and y_1=2^d z, the exact orbit gives

    y_0=2^(d+1)z-c,
    y_j=a^(j-1)2^(d-j+1)z,       1<=j<=d+1.            (1)

The states x_1 through x_d are odd, and x_(d+1) is even. At an
odd transition y_(j+1)=r y_j; at an even transition
y_(j+1)=(y_j+c)/2. Thus the first nonzero residual after (1) is

    e=y_(d+2)-r y_(d+1)=[c-(a-1)a^d z]/2.              (2)

Directly from the first three entries,

    Delta_2=y_0 y_2-y_1^2
      =2^(d-1)z[2^(d+1)(a-1)z-ac].                    (3)

Both z and the bracket in (3) are odd, so v2(Delta_2)=d-1.

In each k-by-k Hankel matrix, replace column j by column j minus
r times column j-1, for j=k-1,k-2,...,2 in descending order. These
operations preserve its determinant; using descending order keeps
each subtracted column unmodified. The transformed entries in these
columns are y_(i+j)-r y_(i+j-1).

For 3<=k<=d, the transformed column j=2 is identically zero by
(1), so Delta_k=0. At k=d+1, the first two rows of every transformed
column j>=2 are zero. The first two columns in the top-left block
still have determinant Delta_2. The remaining (d-1)-square block,
indexed by i,j from 2 through d, has zero entries when i+j<d+2,
and all entries on the antidiagonal i+j=d+2 equal e. The entries
below that antidiagonal are the actual later orbit values; they do
not affect this antitriangular determinant. Consequently

    Delta_(d+1)=Delta_2 (-1)^((d-1)(d-2)/2)e^(d-1).

Substituting (2) and (3) cancels the factors 2^(d-1), proving

    Delta_(d+1)=(-1)^((d-1)(d-2)/2)
      z[2^(d+1)(a-1)z-ac][c-(a-1)a^d z]^(d-1).

All factors are odd and nonzero. Thus this determinant is odd.
For d=2 the same two-block calculation has a one-by-one residual
block, and the zero interval is empty, as claimed.

For the ternary positive map, the family x_0=2^(d+1)-2, z=1,
realizes arbitrarily large entry valuation d-1. This gives an actual
integer counterexample to a global constant valuation bound. It
also shows why an entry valuation cannot be kept without charging
the following defect. The proof uses only odd a and c in {-1,1};
it supplies no ternary-specific gain in the complete analytic norm.
