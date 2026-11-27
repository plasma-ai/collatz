---
name: theory/models_computation/burst_compression/L12107_unimodular_profile_boundary_charts/_proof
title: "Unimodular charts at both profile boundaries — argument"
desc: "Exact author argument with the original-pair scope and controls."
tags: []
sources: []
created: 2026-10-29T08:30:00Z
updated: 2026-10-29T08:30:00Z
---

# Unimodular charts at both profile boundaries — argument

***

Use the [statement](_index.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/conventions|the fixed-word profile conventions]].

## Bottom chart

Set f_i(k)=o_k+Phi(i-k). The binary increment law gives the exact identity

    f_i(k+1)-f_i(k)=floor(k/2)+1-i-epsilon_(M+i-k-1).

It is nonpositive up to k=2i and nonnegative afterwards. Every row minimum
therefore occurs at k=2i; its entire tight set is a contiguous interval
contained in [2i-2,2i+2]. Let m_i=f_i(2i), b_(i,k)=f_i(k)-m_i, and
Theta_(i,k)=1_(b_(i,k)=0).

Choose even columns 2,4,...,2n. Their bottom matrix A0 is tridiagonal,
with diagonal one. Its two adjacent off-diagonal entries can never both
be one: the upper one at (i,i+1) requires epsilon_(M-i-1)=1, whereas the
lower one at (i+1,i) requires the same bit to be zero. The tridiagonal
continuant recurrence consequently gives det A0=1.

Thus the bottom lattice Lambda_bot=ker_Z Theta is free of rank n+1.
Take each free coordinate (0 and the odd columns) in turn equal to one,
others zero, and set the even coordinates to -A0^-1 times that free
column. A0^-1 has entries 0,+1,-1: its off-diagonal directed graph is an
acyclic orientation of a path, with at most one path between any two
vertices. Each free column of Theta has at most two ones. This constructs
an integral basis of Lambda_bot with coordinate magnitude <=2 and a free
identity block, hence also a basis modulo two.

This closes the local bottom-rank/small-bottom-basis input. It does **not**
prove J(L_1)=Lambda_bot: [[theory/models_computation/burst_compression/L12106_sharp_edge_profile_cutoffs/_index|the sharp edge counterexamples]] show that statement
is false. Even when the bottom quotient is this simple, the top boundary
can obstruct its lift at the requested cutoff.

## Integral formal bottom lifts

Write R_k=Y^o_k U_k and divide equation i by Y^m_i. Let A(Y) be the even
column block of the resulting monomial matrix, and C(Y) its free block.
A(0)=A0 is unimodular. For each unit free coordinate, the formal solution

    U_free=e_f,  U_even=-A(Y)^-1 C(Y)e_f

has integer coefficients, by recursion with A0^-1. More precisely, if
L>=0, its coefficients through order L have l1 height at most

    4*16^(L+n).                                      (FH)

Here is an elementary uniform bound, to avoid substituting empirical
coefficient growth for a proof. For even-column indices i,j put
b_ij=b_(i,2j). One has b_ij>=(i-j)^2-|i-j|. Choose beta_1=0 and

    beta_(i+1)-beta_i=(b_(i+1,i)-b_(i,i+1))/2.

Each increment is in [-1,1]. At radius rho=1/16, conjugate A by
D=diag(rho^beta_i). The absolute exponent of entry (i,j) is
b_ij+beta_j-beta_i. For |i-j|=1 it is at least 1/2, because
b_(i,i+1)+b_(i+1,i)=2+epsilon_(M-i)-epsilon_(M-i-2)>=1.
For j=i+2, writing a=M-i, the balanced exponent is
`4+(epsilon_a+epsilon_(a-1)+epsilon_(a-2)-epsilon_(a-3))/2-epsilon_(a-4)>=5/2`.
For j=i-2 it is
`4-(epsilon_(a-1)+epsilon_a+epsilon_(a+1))/2+epsilon_(a+2)/2+epsilon_(a+3)>=5/2`.
For |i-j|>=3 the
crude bound |i-j|(|i-j|-2) suffices. Hence the off-diagonal row norm is
at most

    2*rho^(1/2)+2*rho^(5/2)+2*sum_(r>=3)rho^r < 0.51.

The weighted inverse norm is therefore less than three (Neumann series).
Undoing D costs at most 16^(n-1). Every entry of C on this circle has
magnitude at most one. Coefficient estimates for the resulting power
series give |[Y^e]U_k|<=3*16^(n-1+e); summing e<=L proves (FH).
The same estimate follows from the absolutely convergent weighted power
series norm, so no new source theorem is being assumed.

Exact first tests check every bottom matrix and these exponent inequalities
on all order-2,3,4 windows (32+256+2048 cases). Formal recursions through
L=n^2 on zero, TM, random and center words at n=4,6,8,10 satisfy every
coefficient equation through L and the bound (FH).

## Top chart and its formal lifts

Write g_i(k)=s_k+Phi(i-k). Direct subtraction, separately for even and
odd k, gives

    g_i(k+1)-g_i(k)=n-i-floor(k/2)-epsilon_(M+i-k-1).

For j=n-i, this is nonnegative for k<2j and nonpositive for k>=2j.
Thus 2j is always a maximizing column. The set of maxima is an interval
contained in [2j-2,2j+2]. Reverse the equation order, j=0,...,n-1, put

    b^top_(j,k)=g_(n-j)(2j)-g_(n-j)(k),

and take even pivot columns 0,2,...,2n-2. The constant top matrix is
tridiagonal with unit diagonal. If a=M+n-3j-1, its neighboring exponents
are

    b^top_(j,2j+2)=epsilon_a+epsilon_(a-1),
    b^top_(j+1,2j)=2-epsilon_(a-1)-epsilon_(a-2).

They cannot both vanish. As in the bottom chart, the directed path has
no cycles, so the determinant is one and the inverse has entries 0,+1,-1.
Each free column has at most two unit entries. Free identity coordinates
therefore give a full integral top-jet basis with entries of absolute
value at most two.

The formal estimate is also available at infinity. For even columns set
beta_0=0 and

    beta_(j+1)-beta_j
      =(b^top_(j+1,2j)-b^top_(j,2j+2))/2.

Balanced distance-one exponents are at least 1/2. At distance two to the
right the exponent is

    4+(epsilon_a+epsilon_(a-2)+epsilon_(a-3)-epsilon_(a-5))/2
       -epsilon_(a-4) >= 5/2;

to the left it is

    4-(epsilon_(a+1)+epsilon_(a+3)+epsilon_(a+4))/2
       +epsilon_(a+5)+epsilon_(a+6)/2 >= 5/2.

For distance r>=3, the same crude r(r-2) lower bound holds. Applying
the bottom-chart estimate above at radius 1/16 in X=Y^(-1) gives integral formal top lifts
whose coefficients through order L have l1 height <=4*16^(L+n).
These are expansions of R_k=Y^(s_k+t)U_k(X), not automatically ordinary
polynomials meeting the lower window. No convergence argument is being
substituted for exact finite closure.



## Exact scope

The local charts and formal inverses do not construct a polynomial row meeting both boundaries. [[theory/models_computation/burst_compression/L12106_sharp_edge_profile_cutoffs/_index|The edge cutoff]] and [[theory/models_computation/burst_compression/L12110_universal_slack_one_pair_rank/_index|the whole-body rank-one witness]] refute joint surjectivity at slack one. A paid integral joint section at a larger cutoff is open. Every one of the eleven bottom formal basis rows for the fixed Thue-Morse word at n=10 has a nonzero residual starting at order 101 when truncated at order 100. The evidence reconstructs that counterexample.
