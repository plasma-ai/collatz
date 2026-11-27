---
name: theory/models_computation/L9257_first_discrepancy_kernel_repair/_proof
title: "Proof of first-discrepancy kernel repair"
desc: "Triangular Toeplitz elimination with exact denominators and explicit norms."
tags: []
sources: []
created: 2026-10-28T19:35:00Z
updated: 2026-10-28T19:35:00Z
---

# Proof of first-discrepancy kernel repair

Let epsilon be a binary tape through d+m-1 and m>=2. Set
M[j,i]=epsilon_(i+j)-epsilon_i for 1<=j<m and 0<=i<=d.
E_i denotes coordinate i's unit vector and c_i denotes column i of M.

## First defect of a period

Let a be an arbitrary binary period of length m, and suppose a
finite tape agrees with a_(i mod m) for i<t, with its first difference at
t>=2m-1. Subsequent digits are arbitrary. Choose any d>=t-1 for which the
tape through d+m-1 is available. For the conditional width consumer take
d=max(2m+1,t-1). Write c_i for column i of M_(m,d), r=m-1,
s=eps_t-a_(t mod m) in {1,-1}, and

~~~text
delta_l=eps_(t+l)-a_((t+l) mod m),       0<=l<m-1,
u_k=E_(t-k)-E_(t-k-m),                 1<=k<=r.
~~~

The indices in u_k are nonnegative. Directly from the first-defect
hypothesis,

~~~text
M u_k = (0,...,0,s,delta_1,...,delta_(r-k))^T.             (5)
~~~

These r columns form the lower triangular Toeplitz matrix T with diagonal
s. Thus T is unimodular, regardless of the binary period's rank or its
cyclotomic factors. Write T^(-1)'s successive subdiagonal coefficients as
z_0=s and

~~~text
z_n=-s sum_(l=1)^n delta_l z_(n-l).
~~~

Since |delta_l|<=1, induction gives |z_n|<=2^(n-1) for n>=1. Each c_i
has coordinates of absolute value at most one. Therefore

~~~text
beta_i=T^(-1)c_i is integral,
||beta_i||_1 <= 2^r-1.
g_i=E_i-sum_(k=1)^r beta_i(k) u_k,
M g_i=0,                 ||g_i||_1<=2^m-1.                (6)
~~~

These vectors generate the **entire integer kernel**: if M gamma=0,
then sum gamma_i g_i=gamma, since the correction is
U T^(-1) M gamma=0. This also proves rational spanning and rank without
a numerical kernel computation.


## General first discrepancy

Let f have degree ell and F=||f||_1. Put s_i=sum f_k eps_(i+k).
Suppose, for some j0>=m-1,

~~~text
s_i=t for 0<=i<j0,  a=s_j0-t !=0,
|s_(j0+l)-t|<=B for 0<=l<=m-2,
A=|a|,   r=m-1,   d>=ell+j0-1.                          (7)
~~~

Let u_k=X^(j0-k) f, 1<=k<=r, viewed as vectors in degree at most d.
Their M-images form a lower triangular Toeplitz matrix T with diagonal
a and successive subdiagonals s_(j0+l)-t. This follows because the
unshifted column s_(j0-k) equals t, and all entries above the diagonal
still read the constant prefix. Hence rank M=r.

The denominator-cleared inverse a^r T^(-1) has row-j absolute sum at most

~~~text
A^(r-j) (A+B)^(j-1),                 1<=j<=r.            (8)
~~~

For example the n-th subdiagonal inverse coefficient, after multiplying
by a^(n+1), is bounded by B(A+B)^(n-1) for n>=1; summing the row is a
telescoping geometric estimate. For every original column c_i form

~~~text
g_i=a^r E_i-sum_(k=1)^r [a^r T^(-1)c_i]_k u_k.
~~~

All coefficients are integers, all g_i lie in the kernel, and they
rationally span it: on any gamma in the kernel their linear combination
is a^r gamma. Equations (8) and |c_i(j)|<=1 give

~~~text
||g_i||_1 <= A^r + F r (A+B)^(r-1).                      (9)
~~~

This is an explicit height bound with all denominators paid. It does not
assume the first discrepancy is a unit. Unlike the first-defect case, it promises
rational spanning, not necessarily generation of the full integer kernel.


**Verification.** Author-recorded proof. The finite construction checks
are retained with the [[research/cofactor_approximation/kernel_selection/width_repair/_index|width argument]].
They test integer membership, rational spanning, and the norm estimates,
including nonunit discrepancies. The universal proof is not inferred
from those finite checks. Neither construction supplies its hypotheses
on every binary word or every actual source.
