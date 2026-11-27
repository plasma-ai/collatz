---
name: theory/models_computation/burst_compression/L9962_paid_constant_and_edge_ghosts/_proof
title: "Explicit Gaussian families and the paid edge correction"
desc: "Complete author argument with the arithmetic scope and missing quantitative inputs stated."
tags: []
sources: []
created: 2026-10-28T22:00:00Z
updated: 2026-10-28T22:00:00Z
---

# Explicit Gaussian families and the paid edge correction

***

Put q=8/9, M=8n, C_j=sum_(a<j) epsilon_a and
Phi(h)=h(h-1)/2+C_(M+h)-C_M, for a binary word epsilon. Let
T_(i,k)=Y^Phi(i-k), 1<=i<=n, 0<=k<=2n. The local window consists of
indices 6n+1,...,9n-1. Set E=68n^2+46n and V=120n^2+75n+7.
For every integral polynomial kernel row R of degree at most K,
r=9^K R(q) is an actual integral original-kernel vector and
||r||_infinity<=9^K max_k ||R_k||_1. This is direct evaluation of each
coefficient; no gcd or image index is removed. Its full original price is
5||r||_infinity 3^E. A row's own degree may replace the common K.

## Constant windows

Write [n,m]_Y for the Gaussian binomial. Its coefficients are nonnegative,
its degree is m(n-m), and its coefficient sum is binom(n,m). These follow
inductively from [n,m]_Y=[n-1,m]_Y+Y^(n-m)[n-1,m-1]_Y.
For a constant local bit s in {0,1}, Phi(h)=binom(h,2)+sh. The identity

    Phi(i-k)=binom(i,2)+si+binom(k+1,2)-(i+s)k

reduces a kernel equation to evaluation at X=Y^(-(i+s)) after the
column weights Y^binom(k+1,2). For each j=0,...,n use the coefficients of
X^j product_(a=1)^n(1-Y^(a+s)X), then remove those column weights and
multiply by the least common power of Y making the exponents nonnegative.
Explicitly, for k=j+m, the coefficient is

    (-1)^m Y^(e_m-min_(0<=b<=n)e_b) [n,m]_Y,
    e_m=binom(m+1,2)+sm-binom(j+m+1,2).

The three displayed identities prove all n row zeros. Since e_m differs
from a constant by (s-j)m, the final degree is bounded by n^2:
for s-j<=0 it is (j-s)(n-m)+m(n-m)<=n^2; for s=1,j=0 it is
m+m(n-m)<=n^2. Each coordinate has coefficient sum at most 2^n.
The first nonzero columns are j=0,...,n, with nonzero monomial values at q,
so the family evaluates independently. Thus its complete surplus is at least

    (120-70 log2(3))n^2+(74-46 log2(3))n+7-log2(5),

which has positive quadratic and linear coefficients.

## Edge defect


Let n>=2 and let the local word on indices 6n+1,...,9n-1 be
`1 0^(3n-2)`. In the matrix T only entry (i,k)=(1,2n) differs from the
zero-word matrix T^0. If b=2n^2-n-1, that entry changes from Y^(b+1) to Y^b.
Write [a,m]_Y for the Gaussian binomial, with nonnegative coefficients,
degree m(a-m) and coefficient sum binom(a,m).

The constant-window vectors, for 0<=j<=n, are

    Z^(j)_k = (-1)^(k-j) Y^(j(j+n-k)) [n,k-j]_Y,
                    j<=k<=j+n,
              0 otherwise.

They kill T^0. Their degrees are at most n^2 and their coordinate coefficient
sums are at most 2^n. For j<n their last coordinate is zero, so they also kill
T. Set Z=Z^(n). Then

    (T Z)_1 = (-1)^n Y^b(1-Y),   (T Z)_i=0 for i>=2.

Define a second interpolation vector, supported in columns n,...,2n-1:

    U_(n+m)=(-1)^m Y^((n-1)(n-1-m)) [n-1,m]_Y,
                                      0<=m<=n-1.

The Gaussian product identity gives

    (T U)_1=Y^a D,   (T U)_i=0 for 2<=i<=n,
    a=(n-1)(3n-2)/2,
    D=product_(h=1)^(n-1)(1-Y^h).

For example, after the column weight Y^binom(k+1,2), the polynomial for U is
a monomial times X^n product_(i=2)^n(1-Y^i X). Evaluation at X=Y^-i proves
the row zeros and evaluation at X=Y^-1 gives the displayed response.

Put

    D'=D/(1-Y)=product_(h=2)^(n-1)(1-Y^h),
    s=b-a=(n^2+3n-4)/2 >=0,
    W=D' Z-(-1)^n Y^s U.

Both summands have identical row-1 response; all other responses vanish.
Thus T W=0 exactly. Its last coordinate is (-1)^n D', nonzero at 8/9.
Together with Z^(0),...,Z^(n-1), whose first nonzero columns are 0,...,n-1,
this yields n+1 evaluation-independent integral polynomial vectors. This is
triangular independence, not an assumption from function-field independence.

The individual degree bound is

    K <= (3n^2-n-2)/2.

Indeed deg(D'Z)<=n(n-1)/2-1+n^2; deg(U)<= (n-1)^2; and
s+(n-1)^2=(3n^2-n-2)/2. The unchanged vectors have degree <=n^2, also within
that bound for n>=2. The coefficient-sum bound is

    H <= 2^(n-2)2^n+2^(n-1) <=2^(2n-1).

All formulas include n=2, for which D'=1. No gcd or saturation index is
removed in this construction or its price.

Consequently the complete ternary surplus is at least

    (120-71 log2(3)) n^2
      +(73-45 log2(3)) n +8+2 log2(3)-log2(5).

Its quadratic coefficient is 7.467662448797924..., its linear coefficient
1.6766874675479784..., and the constant is positive. Positivity can also be
certified without floating point using 3^41<2^65. Therefore EDGE supplies
GHOST uniformly at these windows. For one fixed infinite word having these
edge windows at unbounded orders, the unchanged full-prefix consumer gives
irrationality of its F_2(z). This is a restricted class consequence, not
arbitrary-word or actual-H2 coverage.



## Source scope and controls

For one fixed infinite word having these windows at unbounded orders, the
full-span consumer from L4470 and L4471 would exclude a fixed rational F_2(z),
with z=128/243. The source identity L4467 keeps one ordinary starting integer;
no equality of real and two-adic sums is used. This conditional application
retains those claims' author standing and is not an actual-H2 reduction.
For multiplier five the homogenization is 25^K and the denominator is 5^E;
already 120-68log2(5)<0. The polynomial construction alone distinguishes
neither signed maps nor their native cycles.

**Standing.** Author-recorded. No independent examination or uniform conclusion beyond the stated claim is asserted.
