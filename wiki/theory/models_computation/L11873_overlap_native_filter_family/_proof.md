---
name: theory/models_computation/L11873_overlap_native_filter_family/_proof
desc: "A full-rank family of shifted constant-output filters removes simultaneous affine roots and pays an explicit native source floor. Argument."
tags: []
sources: []
created: 2026-10-29T16:59:40Z
updated: 2026-10-29T16:59:40Z
---

# theory/models_computation/L11873_overlap_native_filter_family/_proof

***

Let r=9/8 and let e_0,...,e_(N-1) be binary digits on ONE positive integer
path 8g_(i+1)=9g_i+e_i, with N=m+n and m,n>=1. For an integer polynomial
c=sum_(j=0)^d c_j x^j, d<n, define

    u_i=(1/9)sum_(j=0)^i c_j(8/9)^(i-j), 0<=i<=d,
    U_c=sum_(i<d)|u_i|+9|u_d|,
    F(c,m)=(8^m-2U_c)/(|c(r)|/8)-1, when c(r)!=0.

Suppose each of c_1,...,c_t has constant filtered digit output at
starts0,...,m. Form the N-column matrix S whose rows are the coefficient
vectors of x^j c_l for0<=j<=m and1<=l<=t, padded through degree N-1.

## Conditional price and the overlap

Put A_i=c(E)g_i. Constant output s gives8A_(i+1)=9A_i+s for i=0,...,m.
The integral differences D_i=A_(i+1)-A_i therefore satisfy
D_m=(9/8)^m D_0, hence8^m divides D_0. If D_0=0, all D_i=0 for0<=i<=m.

Extend the retained digit word by zeros and put

t_i=(1/9)sum_(j>=0)e_(i+j)(8/9)^j. Then0<=t_i<1 and
9t_i-8t_(i+1)=e_i, so g_i+t_i=r^i(g_0+t_0) on every retained state.
The coefficient of e_(i+k) in c(E)t_i is u_k through k=d, and is
(8/9)^(k-d)u_d afterwards. Thus |c(E)t_i|<=U_c. Consequently

    |D_0| < (|c(r)|/8)*(g_0+1)+2U_c

when c(r)!=0. A nonzero D_0 gives g_0>F(c,m). This is the signed-filter
price of L11858, with its possible affine root explicitly retained.

Write f_i=g_(i+1)-g_i>0. If every filter has D_0=0, all the available
shifted relations say S*(f_0,...,f_(N-1))^T=0. Full rational rank of S
forces f=0, a contradiction. Thus when rank S=N and all c_l(r)!=0,

    g_0>min_l F(c_l,m).

Every used shift is paid by the common window; the last required state is
g_N. Formal words or 2-adic paths do not supply this positive ordinary
integer vector and its archimedean bound. A nonsingular N-row minor modulo
a prime certifies the rational full-rank premise exactly.

## Uniform height form

The convolution weights give U_c<=sum_j|c_j|: a unit coefficient at j has
total absolute weight
(1/9)sum_(i=j)^(d-1)(8/9)^(i-j)+(8/9)^(d-j)=1.
If every coefficient of every filter has absolute value at most H, then
U_c<=nH and |c(r)|/8<=H(r^n-1). The nonzero D_0 forced above satisfies

    8^m<=|D_0|<H(r^n-1)(g_0+1)+2nH.

This also holds if c(r)=0: its left side is bounded by2U_c and the added
term H(r^n-1)(g_0+1) is positive. Therefore no nonzero-evaluation hypothesis
is needed for the uniform conclusion

    g_0 > (8^m-2nH)/(H(r^n-1))-1.

For digits0,...,K replace t_i<1 by t_i<K. A nonzero-evaluation filter then
has conditional price (8^m-2K U_c)/(|c(r)|/8)-K. The larger alphabet must
pay this different error budget.

## Coprime pair corollary

For two filters of degrees at most m+1 on2m+2 digits, rational coprimality
also discharges simultaneous roots. Bezout gives ac+bd=1 with both
multiplier degrees at most m. Apply it to f_0, using only retained vanishing
relations, to contradict f_0>0. More generally this works whenever such
multipliers have degrees at most m, with all required states retained.
Coprimality without that overlap is insufficient, as L11875 demonstrates.

A later occurrence at u still pays its original-source bill:
if g_u=r^u(g_0+a_u),0<=a_u<1, a local floor B pulls back to
r^(-u)B-a_u. The theorem supplies no recurrence or all-integer coverage.


## Verification record

Author-recorded argument only. The retained executable evidence checks the stated finite fixtures; no independent or formal verification is claimed.
