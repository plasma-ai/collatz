---
name: theory/models_computation/L11896_paired_column_kernel_repair/_proof
desc: "One internal bit change supplies a complete native kernel family of height at most eight."
tags: []
sources: []
created: 2026-10-30T01:53:42Z
updated: 2026-10-30T01:53:42Z
---

# theory/models_computation/L11896_paired_column_kernel_repair/_proof

***

For m>=4 let p be any binary period of length m ending10. Form p^3 and change its final10 to01.
Additionally flip the bit at m+a, where0<=a<=m-4. Let s=1-2p_a in{-1,1}. Write the new
difference matrix as Q=[A,B], and put R=B-A. The periodic part cancels in R.
Without the final two changes, R is R_0, the difference matrix of an
antiperiodic unit pulse. It is an invertible signed incidence matrix with
absolute determinant two. Its inverse V has the explicit entries

    V_(i,j)= s/2  if i+j<a or i+j>=a+m,
            -s/2 otherwise,  0<=i,j<m.                (PC1)

Directly multiplying by the pulse difference proves (PC1); equivalently,
solve the signed differences v_(t+m)=-v_t and sum one full period.
Row differences in V isolate m-1 distinct unit entries, leaving one entry of absolute value1/2; hence |det V|=1/2 and |det R_0|=2.

The final correction is R=R_0+U E_2 U^T, where E_2 has rows(0,-1) and(-1,2), J_2 is the all-one2-by-2 matrix, and U selects the last two coordinates. Since a<=m-4,

    U^T V U = (s/2) J_2.

The matrix J_2 E_2 has trace zero and square zero. The determinant identity
and elementary rank-two inverse formula give

    |det R|=2,
    R^(-1)=V-VU[E_2-(s/2)E_2 J_2 E_2]U^T V.          (PC2)

No uncontrolled cofactor denominator remains.

There is a constant height bound, not merely a bound linear in m. Each row
of V is a signed step vector with entries +/-1/2. Since A is a binary
difference matrix, telescoping shows every entry of X=VA has absolute value
at most one. Put W=U^T X, with rows W_1,W_2. Formula (PC1) gives

    W_1-W_2=-s A_(a+1,*), so ||W_1-W_2||_infinity<=1.

For i!=a+1, the two entries in row i of VU agree; the correction in
(PC2) applied to A is +/- (W_2-W_1)/2. Hence the resulting row has entries
of absolute value at most3/2. At i=a+1, that pair is(-s/2,s/2).
The correction is W_2 when s=1, and W_1-2W_2 when s=-1. Its magnitude is
at most one or two, respectively. Thus

    ||R^(-1)A||_(entrywise infinity)<=3.              (PC3)

Let D=det R and form the 2m-by-m integer matrix whose two blocks are

    top    = D I + adj(R) A,
    bottom = -adj(R) A.                              (PC4)

Q times this matrix is zero. The sum of its two blocks is D I, so its m
columns are independent. Because R is invertible, Q has rank m and these
columns are a COMPLETE rational-spanning integer kernel family. Equations
(PC2)--(PC3) give height at most2+2*3=8.

This family need not be a saturated integer basis; completeness is precisely
the rational-spanning hypothesis L11880 consumes. Each constructed binary
word is replayed at one positive original and all its native guards.

The evidence checks870 pulse inverse identities and40 specified binary periods through length96. It replays the full native word at its unchanged original. These finite checks support the formulas; the displayed argument proves the all-period height bound.
