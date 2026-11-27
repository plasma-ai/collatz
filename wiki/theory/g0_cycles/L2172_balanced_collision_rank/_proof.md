---
name: theory/g0_cycles/L2172_balanced_collision_rank/_proof
desc: >-
  Complete author-recorded argument with its hypotheses and limitations.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2172_balanced_collision_rank/_proof

Let y_0,...,y_(K-1) be distinct odd integers, K>=2, let
Delta=max y-min y, and fix 1<=r<K. Let Z_r be the span in Q^K of the
incidence-vector differences of
equal-sum r-subsets, and put d=dim Z_r. Each generator has entries in
{-1,0,1}, coordinate sum zero, and dot product zero with the state vector.
Every fiber of the subset-sum map lies in one translate of Z_r.

A d-dimensional affine subspace meets {0,1}^K in at most 2^d points.
Choose d coordinate functionals whose restrictions to its direction
space are independent; projection onto those coordinates is injective.
There are only 2^d binary coordinate choices.

All r-subset sums have parity r and lie in an interval of length
r Delta. There are at most M_r=floor(r Delta/2)+1 possible sums.
Counting all subsets fiber by fiber proves

    binom(K,r) <= M_r 2^d.

Now suppose the integers form a positive unit-offset cycle. Write
a=min y, E=sum e_i, and delta=E log 2-K log 3. The exact product of
the rows gives

    0 < delta = sum_i log(1+1/(3y_i)) < K/(3a).

The consumed version of
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] is
|log_2(3)-p/q|>1/(360 q^(143/10)), for integer p and q>=1, with its
published-source qualification. Applying it to E/K yields

    a < (120/log 2) K^(143/10) < 174 K^(143/10).

For the last constant, the first three terms of
log 2=2 sum_(j>=0) 1/((2j+1)3^(2j+1)) give 842/1215>20/29.

Every step satisfies y_(i+1)+1<=(3/2)(y_i+1). From the minimum to
any state takes at most K-1 steps, so

    max y+1 <= (a+1)(3/2)^(K-1),
    Delta < 175 K^15 (3/2)^K.

With r=floor(K/2) and K>=2, this implies

    M_r < 45 K^16 (3/2)^K.

Indeed r Delta/2<=K Delta/4, and the added one is absorbed by the
difference between 45 and 175/4. The central binomial coefficient
is at least 2^K/(K+1), since it is the largest of K+1 coefficients
whose sum is 2^K. Therefore

    d > K log_2(4/3)-log_2(45 K^16(K+1)).

At K=512 the exact integer comparison is

    4^512 > 45*512^16*513*3^512.

For an elementary check, (4/3)^3=64/27>2, so (4/3)^512>2^170,
whereas 45*512^16*513<2^6*2^144*2^10=2^160.

The ratio of the polynomial factors at K+1 and K is at most
(1+1/K)^17. For K>=512, bounding binomial coefficients by 17^j gives

    (1+1/K)^17 <= 1/(1-17/K) < 4/3.

The last inequality is 3K<4(K-17), which holds throughout the tail.
Thus the lower bound for d is positive for every K>=512. Since d is
an integer, d>=1 there. This is a uniform implication from integrality,
not an assertion that any such nontrivial cycle exists.
