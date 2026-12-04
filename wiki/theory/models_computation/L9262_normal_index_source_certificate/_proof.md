---
name: theory/models_computation/L9262_normal_index_source_certificate/_proof
title: "Proof of the normal-index source certificates"
desc: "Eventual Hankel singularity forces periodic digits; primitive maximal minors then give a nonzero q-power-divisible certificate at every normal index."
tags: []
sources: []
created: 2026-10-28T22:15:00Z
updated: 2026-10-28T22:15:00Z
---

# Proof of the normal-index source certificates

Put R=p-q and rho=p/q. The source equation gives

~~~text
q w_(i+1)-p w_i=q(eps_(i+1)-eps_i).                       (1)
~~~

Also q(b_(i+1)+eps_i)=p w_i, so every w_i is divisible by q. Positivity
gives w_0>0. The finite result about a normal index only needs ordinary
endpoints through index 2r-1. Infinitude is used to obtain unbounded
normal indices and one fixed original in the limiting argument.

## First-discrepancy determinant identity

For any rational sequence w with D_r!=0, solve the nonsingular system
for a unique monic f=X^r+sum_(i<r)f_i X^i satisfying
a_j=sum_i f_i w_(i+j)=0 for 0<=j<r. Suppose its first nonzero discrepancy
occurs at t>=r. In the Hankel matrix H_(t+1), for j=t,t-1,...,r, replace
column j by itself plus sum_(i<r)f_i column_(j-r+i).

Descending order ensures every column on the right is still its original
column. The first r columns are unchanged. In row i and column j>=r the
new entry is a_(i+j-r). The upper right block is zero, since i<r makes
i+j-r<t. The lower right block has size ell=t-r+1. Its entries before
the anti-diagonal vanish, and its anti-diagonal equals a_t. Hence

~~~text
D_(t+1)=(-1)^(ell(ell-1)/2) D_r a_t^ell !=0.              (2)
~~~

Suppose now that only finitely many D_r are nonzero. Since D_1=w_0>0,
there is a largest such r. Formula (2) shows that the associated f cannot
ever have a nonzero discrepancy. Therefore f(S)w=0 identically. Commute
f(S) with (1) to obtain f(S)(S-1)eps=0. Its leading coefficient is
nonzero, so this is a fixed forward recurrence for the finite alphabet
tape. A state of its fixed length determines its successor, and the
finite state set implies eventual periodicity.

Let the periodic tail start at J and have period P. Set

~~~text
D=p^P-q^P>0,
B=sum_(i=0)^(P-1) p^(P-1-i)q^i eps_(J+i)>=0.
~~~

Iterating the source equation over one period gives

~~~text
D b_(J+kP)+R B = rho^(kP) [D b_J+R B].                   (3)
~~~

The left side is an ordinary integer for every k. Coprimality forces
q^(kP) to divide the fixed positive integer D b_J+R B for every k,
an impossibility. Thus normal indices are unbounded.

This also proves the two-relation criterion. Let W_m have rows
(w_j,...,w_(j+m)), 0<=j<m. Two independent degree-at-most-m polynomials
with m zero shifts give rank W_m<=m-1, hence D_m=0. Such pairs at every
sufficiently large m would contradict unbounded normal indices. No
condition on the pairwise common factors is needed.

## Primitive minors and nonzero evaluation

At a normal r, perform descending row operations R_j<-R_j-rho R_(j-1)
on H_r for j=r-1,...,1. By (1), these rows become the first differences
of eps. Taking successive partial sums of these rows makes them the
rows of M^-_r. Every operation has determinant one, so

~~~text
D_r=det [ w_0 ... w_(r-1) ].                              (4)
        [       M^-_r     ]
~~~

Since (4) is nonzero, M^-_r has rank r-1. Its signed maximal minors c_i
form a nonzero kernel vector. Divide by their full positive gcd g_r to
obtain the primitive vector f_r. A primitive vector on a one-dimensional
rational line spans all its integer points: Bezout applied to its
coefficients shows that a rational scalar giving integral coordinates
must be an integer. Expansion of (4) along the first row gives

~~~text
N_r=f_r.w=D_r/g_r !=0.                                   (5)
~~~

This uses the gcd of all maximal minors. A chosen nonzero minor by itself
does not authorize cancelling any additional integer.

Set F_j=sum_i f_(r,i)w_(i+j) and B_j=sum_i f_(r,i)eps_(i+j).
Kernel membership says B_j=B_0 for 0<=j<r. Equation (1) implies
F_j=rho^j N_r. Since w_i is divisible by q, F_(r-1) is in qZ. Therefore
p^(r-1)N_r=q^(r-1)F_(r-1) is divisible by q^r. Coprimality proves

~~~text
q^r divides N_r,                  |N_r|>=q^r.             (6)
~~~

## The real bound at the unchanged original

Define

~~~text
tau_i=(R/p) sum_(k>=0) (q/p)^k eps_(i+k),
kappa=b_0+tau_0.
~~~

The series converges absolutely, with 0<=tau_i<=A. Iterating the source
equation gives b_i=kappa rho^i-tau_i. Since
tau_i=(R/p)eps_i+(q/p)tau_(i+1),

~~~text
w_i=kappa rho^i+(q/p)(eps_i-tau_(i+1)),
b_0<=kappa<=b_0+A.                                       (7)
~~~

Evaluate f_r at the last constant-column shift r-1, and use
F_(r-1)=rho^(r-1)N_r. Equations (6)-(7) give

~~~text
|N_r-kappa G_r|<=A H_r rho^(-r),
q^r<=(b_0+A)|G_r|+A H_r rho^(-r).                         (8)
~~~

If A H_r<p^r, (8) forces G_r!=0. When G_r!=0 it yields the explicit bound

~~~text
b_0 >= [q^r-A H_r rho^(-r)]/|G_r|-A.                     (9)
~~~

Dividing (8) by q^r proves the evaluation-based exclusion in the
statement. For the norm-based sufficient condition, use
|G_r|<=H_r rho^(r-1). Then H_r<=C^r and C<q/rho give
|G_r|/q^r<=rho^(-1)(C rho/q)^r ->0 and H_r/p^r ->0.
Every r in this argument starts at zero of the same source. A shifted
window would replace kappa by kappa rho^J and must pay that factor.

For completeness, a sufficient supplier for the two-relation criterion
is two independent vectors in ker M_(m,m) of norm at most C^m at every
sufficiently large m, where 1<C<q/rho. A kernel vector has source value
divisible by q^m by the same argument as (6). Its absolute value is at
most H(kappa rho^m+A), which is less than q^m for all sufficiently large
m under the norm hypothesis. Both source values then vanish, and (1)
propagates their m zero shifts. The supplier itself remains unproved.

## Bounds, controls and verification record

For binary eps, an elementary maximal-minor bound is

~~~text
H_r<=r^(r/2+1)/(2^(r-1)g_r).                              (10)
~~~

For any maximal minor, adjoin a first column of ones to the r binary
rows before taking their differences. Subtracting the first row from
the others identifies the original minor. Replacing each binary column
C by 2C-1 gives an r by r sign matrix and multiplies its determinant by
2^(r-1). Hadamard bounds the determinant by r^(r/2); sum the r cofactor
bounds and divide by g_r. Without a further estimate, (10) does not give
a fixed exponential bound as r tends to infinity.

For the ternary ordinary chain from b_0=1, r=3 gives
f_r=-2-4X-3X^2, g_r=1 and D_r=N_r=-27. Thus the source divisibility in
(6) need not appear in the minor gcd. The retained finite binary witness
at r=128 also has g_r=1 and primitive norm greater than 4^128. Its exact
matrix, primitive vector and ordinary source are checked in the owning
research evidence. This refutes that all-prefix binary bound, not the
larger conditional threshold q^2/p or its subsequence version.

Native 3x-1 blocks 110, 101 and 11110111000 repeat on the cycles starting
at 5, 7 and 17. The 5x+1 block 1110000 repeats on the cycle starting at
13. Their respective block maps are (9x-5)/8, (9x-7)/8,
(2187x-2363)/2048 and (125x+39)/128. Centering each at its fixed point
gives zero w, so every D_r is zero. They do not satisfy the positive
centered-source premise; the last block also has p<q. The identities
allow their cycles. The positive ternary sources with p=4,q=3,A=2 are
infinite ordinary chains and obey (6)-(9); no unproved supplier is
assigned to them.

The proof and finite checks are author-recorded. The source equation,
not density or independent finite representatives, supplies ordinary
integrality in (3) and (6). None of the finite tests establishes either
uniform supplier, binary-block exclusion or Collatz convergence.
