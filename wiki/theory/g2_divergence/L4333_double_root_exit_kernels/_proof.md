---
name: theory/g2_divergence/L4333_double_root_exit_kernels/_proof
title: Double-root exit kernels and their first changed branch — proof
desc: |
  Exact argument, hypotheses, integrality and control scope.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Double-root exit kernels and their first changed branch — proof

***


Use the primitive exit forms supplied by
[[theory/g2_divergence/L4324_moving_exit_square_content/_index|L4324]].
At an exit T, n=az+b=2^u*q, u=T+k and k>=1. Exit valuations strictly
increase with time: the next exit follows the k zero steps and at least
one one-step, so T_next>u. Thus u_0<u_1<u_2.
All a_i are odd. For i<j,

    W_ij=a_i*n_j-a_j*n_i, v2(W_ij)=u_i.           (1)

In particular the minors are nonzero.

## Double root and the original affine polynomial

The displayed vector p is the cross product of the three-column rows
(n_i^2) and (a_i*n_i), up to a common sign. Expansion gives

    sum w_i*n_i^2=0, sum w_i*a_i*n_i=0,
    sum w_i*a_i^2=W_01*W_02*W_12/h=A.             (2)

Consequently the quadratic sum has value and derivative zero at z,
with leading coefficient A, so it equals A*(X-z)^2. Replacing X^2 by
z*X in each square gives exactly the affine row S_i, hence
F_0=(-Az,Az^2). This is
a genuine affine polynomial because A and z are nonzero. Its zero
evaluation is not a nonzero certificate; its formal quadratic factor
has not been confused with numerical content.

Equation (1) gives

    v2(h)=2u_0+u_1,
    (v2(w_0),v2(w_1),v2(w_2))
        =(u_1+u_2-2u_0,u_2-u_1,0).

The product W_01*W_02*W_12 has valuation 2u_0+u_1, hence A is odd.

## Complete transport to the first changed branch

Let y_i=z_(T_i). The original prefix coefficients of square i are

    c_i=-n_i-b_i*y_i at T_i+1,
    n_i+b_i-c_i at T_i.                          (3)

For a zero step the prefix leading coefficient stays a and its constant
coefficient increases by 2^t. Induction through j zero steps gives

    S_i^(j)=(a_i^2*z+2a_i*b_i,
              b_i^2-(2^j-1)*b_i*n_i), j<k_i.     (4)

From (2), sum w_i*b_i*n_i=sum w_i*(n_i-a_i*z)*n_i=0. Thus (4)
sums to F_0 for every j<k. At j=k the first row of each prefix pair
has still used only zero steps; for i in I its second row uses an even
step where the hypothetical all-zero continuation would use an odd
step. Subtracting those two prefix recurrences, with (3) unchanged,
gives exactly

    F_k-F_0=sum_(i in I) w_i*c_i*(2a_i,2b_i+2^u_i),
    F_k(z)=sum_(i in I) w_i*c_i*2^u_i*(2q_i+1).   (5)

This retains both original-source coordinates. Its full numerical
content is their gcd; its displayed original-prefix price is
sum_i (|n_i+b_i-c_i|+|c_i|)*|w_i|. The prefix pairs are disjoint.

Let d=v2(z). L4324's primitive exit recurrence gives v2(b_i)=d and
u_i>d. Since y_i is odd, (3) has v2(c_i)=d. The first coordinate
of F_0 has valuation d; each correction in (5) has valuation at least
d+1. The second coordinate of F_0 has valuation 2d and its corrections
have valuation at least 2d+1. The full content of F_k therefore has
dyadic valuation exactly d, regardless of odd content or cancellations
between evaluated summands.

If I={i}, (5) is a single nonzero summand. Its valuation is
v2(w_i)+d+u_i. Subtracting the full content valuation d gives the
primitive precision in the statement. Since all earlier evaluations
vanish, this proves the first-failure assertion. For multiple minimizers
the summands must be analyzed together; a branch change alone does
not prove nonzero.

## Controls and the omitted occurrence premise

At z=2 the actual cycle is 2,3. The exits (1,3,5) give
w=(192,-28,1), A=189 and F_0=(-378,756). All three exits have the
same future states. Here 2^T_i=n_i/2, y_i=3, c_i=-4n_i+3a_i*z and the other
coefficient in (3) is 6n_i-4a_i*z. At any shift j the common future
states factor out of the sum of the terms 2^T_i*c_i and the terms
2^T_i*(6n_i-4a_i*z). Both are linear combinations of the two zero
moments in (2). Thus every shifted evaluation is zero. The initial polynomial
is still genuine. The signed shifted cycle 4,6,9,4 supplies another
all-zero control and retains the period form Z-4.

For 5x+1 use z=3x+1, z=1 modulo three. The even branch is 5z/2.
The double-root identity and common zero run still hold, but the branch
correction in (5) becomes c_i*(4a_i,4b_i+3*2^u_i). The evidence checks
this changed correction and the shifted lattice on actual sources.

The double-root construction repairs one specific rank obstruction:
under A=0, zero shifts zero and one cannot leave a genuine polynomial
when every following zero run has length at least two. Dropping A=0
changes that formal constraint. Neither singleton-minimizer occurrence
nor useful full primitive height on arbitrary DIV+H2 is proved here.
