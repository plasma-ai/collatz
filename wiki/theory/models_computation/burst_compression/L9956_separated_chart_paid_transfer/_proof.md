---
name: theory/models_computation/burst_compression/L9956_separated_chart_paid_transfer/_proof
title: "Proof: Separated-column transfer with the complete integer price"
desc: "The exact argument, its arithmetic costs and its stated scope."
tags: []
sources: []
created: 2026-10-28T20:00:00Z
updated: 2026-10-28T20:00:00Z
---

# Proof: Separated-column transfer with the complete integer price

***

## Normalization and extreme terms

Use n>=2, M=8n, C_j=sum_(a<j)epsilon_a,
Phi(h)=h(h-1)/2+C_(M+h)-C_M, rows i=1,...,n and columns k=0,...,2n.
Set T_(i,k)=Y^Phi(i-k), e_i=max_k Phi(i-k),
A_(i,k)=8^Phi(i-k)9^(e_i-Phi(i-k)), and q=8/9.
An ordering (-NP/delta,P) always means insertion into coordinates J,Jc.

Write psi(h)=Phi(h)-h(h-1)/2. Its increments are binary. Thus

\[
 \Phi(h+1)-2\Phi(h)+\Phi(h-1)
 =1+\epsilon_{M+h}-\epsilon_{M+h-1}\in\{0,1,2\},
\]

and two consecutive second differences cannot both vanish. A Monge
rectangle with distinct rows and columns separated by at least two
therefore has strictly positive cross difference. Uncrossing a
permutation strictly reduces its exponent sum toward the increasing
matching, and crossing strictly increases it toward the decreasing
matching. For J={0,2,...,2n-2}, these are the unique extreme permutations.
Their terms and signs are exactly those stated. In particular delta
is monic up to sign. The lowest term gives the unique lowest 2-adic
valuation after integer row clearing, and the highest term the unique
lowest 3-adic valuation. This proves both valuation formulas and
nonvanishing of det A_J.

## The sharp degree cap

Each entry of N is an n by n determinant obtained by one column
replacement. For a fixed removed column, the maximum assignment weight
is convex in the replacing column k, using the piecewise linear convex
extension of Phi. It is therefore bounded by the larger endpoint
weight at k=0 or 2n. Repeated endpoint columns may be admitted in this
weight bound; no nonzero determinant is inferred from a repeated column.

Remove j=2h, 0<=h<n, and write w_i=3i-2n for the old decreasing
assignment. Replacing by 2n increases the columns assigned to the
first s=n-h rows by two. Because psi is nondecreasing, the gain is

\[
 \le\sum_{i=1}^s\bigl(4n-6i+3\bigr)=s(4n-3s)\le4n^2/3.
\]

Replacing by 0 decreases the columns assigned to rows n-h,...,n-1
by two. Since psi(u+2)-psi(u)<=2, the gain is

\[
 \le\sum_{i=n-h}^{n-1}(2w_i+3)=h(2n-3h)\le n^2/3.
\]

The degree of a determinant cannot exceed its maximum assignment
weight, whereas deg delta=mm. This proves B<=floor(4n^2/3).
For the zero word, replacing j=2(n-s) by 2n with s nearest 2n/3
attains floor(4n^2/3). The replacement columns are still separated
by two, so the highest term does not cancel. The bound is sharp.

For any polynomial lift, deg(NP/delta)<=D+B. Since delta is monic
up to sign, exact division over Q of the integer numerator gives
integer coefficients. This proves integral lifting even if delta
has a power of Y; no constant-term inverse is needed.

## Mahler height transfer

Each numerator minor has coefficient l1 norm at most n!, since all
entries are monomials. Thus a coordinate of NP has coefficient l1
norm at most r n!(D+1)H. For a nonzero integer polynomial f, define

\[
 \mathcal M(f)=|\operatorname{lc}f|\prod_\alpha\max(1,|\alpha|).
\]

Factorization, or Jensen's integral formula, gives multiplicativity,
M(f)>=1 for nonzero integer f, and M(f)<=||f||_1. Exact division by
delta therefore does not increase Mahler measure. Every nonzero
coordinate of R has measure at most r n!(D+1)H, including free ones.
For deg f<=K, factorization and
|8-9alpha|<=17 max(1,|alpha|) imply

\[
 |9^K f(8/9)|\le17^K\mathcal M(f).
\]

The unused degree contributes 9^(K-deg f)<=17^(K-deg f). With K=D+B
this proves the stated integer norm bound. Polynomial kernel membership
gives the original integer equations. Independent free values guarantee
independence of all r full rows. Function-field independence alone
would not be sufficient.

## The source consumer and its exact scope

For the fixed infinite word, set z=128/243 and let F_2(z) denote the
two-adic value of sum_(j>=0) q^(j(j-1)/2+C_j) z^j. This value lies
in Z_2. It is the original source value consumed below, not a real sum.

Put E=68n^2+46n and V=120n^2+75n+7. L4470 gives original integer
pairs (A_l,B_l) with height at most 5||r_l||3^E and
v2(B_l F_2-A_l)>=V. If the fixed F_2=u/v is rational, choose v odd
and positive since F_2 lies in Z_2. The integer v A_l-u B_l then
has that divisibility. For surplus tending to infinity, its
absolute value is eventually smaller than 2^V after charging
|u|+|v|, so all these integers vanish. The r directions span the
rational local kernel; L4471 says its pair evaluation has rank two,
which cannot lie in the one-dimensional line vA-uB=0. This is the
contradiction. One fixed source and one fixed infinite word are used
at every order; all original prefix costs remain in E,V.

At D<=n^2 and log2 H=o(n^2), the lower quadratic coefficient of
the surplus is

\[
 120-68\log_2 3-\frac73\log_2 17>0.
\]

For an elementary strict check, use 3^200<2^317 and 17^10<2^41,
which give a lower bound 199/75. The exact coefficient is approximately
2.6851366547. More generally subquadratic free height allows any fixed
degree coefficient below (120-68log2(3))/log2(17)-4/3. No such
degree or height supplier is proved here.

For multiplier five the same argument yields
||25^K R(8/25)||<=33^K r n!(D+1)H, but the full original denominator
is 5^E. Its baseline coefficient 120-68log2(5) is already negative.
Native signed cycles are outside the growing-ramp grammar. Real
conditioning alone supplies no ternary/quinary distinction. The
argument does not identify real and two-adic infinite sums and does
not provide arbitrary-no33, actual-H2 or bounded-run coverage.
