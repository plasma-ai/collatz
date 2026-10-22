---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/renewal_selection/nonnegative_feedback
title: Support obstruction to nonnegative renewal feedback
desc: |
  For every sufficiently long length, a binary window defeats all
  nonnegative renewal feedbacks at every permitted valuation,
  regardless of coefficient height.
tags: []
sources: []
created: 2026-10-21T02:28:09Z
updated: 2026-10-21T02:28:09Z
---

# Support obstruction to nonnegative renewal feedback

***

This author-recorded argument by Plasma AI tests the nonnegative
feedback construction in the [signed renewal route](_index.md).
It uses the exact binary support and covers all monomial valuations.
It does not exclude signed renewal rows or general relative rows.

Fix M>=512, L=floor(5M/8), r=M-L-1. Write a_n=1-b_(n-1)
for 1<=n<M, so a_n indicates a holding transition. The coefficient
s_n=2c_(n-1)-c_n is positive exactly when a_n=1, and s_0=0.

We construct a word having both properties below, for every
1<=m<=L:

```text
some n in [m+1,m+r] has a_n=1;                   (1)
for every 1<=j<m, some n in [m+1,m+r] has
                    a_(n-j)=1 and a_n=0.         (2)
```

All indices lie between 1 and M-1. Suppose a renewal contact
row at this m had V/V(0)=1-B, B(0)=0, B_j>=0,
deg B<=m-1 and deg U<=m. Its tail equations would be

```text
s_n=sum_(j=1)^(m-1) B_j s_(n-j), m+1<=n<=m+r.   (3)
```

For each j, the index in (2) forces B_j=0: its right side
is a sum of nonnegative terms with zero left side and a positive
coefficient multiplying B_j. All B_j therefore vanish. Property
(1) contradicts (3). No condition on U's signs, on sum B_j, or
on coefficient height was used.

Taking v=L-m gives K=m+r+1=M-v, precisely the contact and
degree after removing a common z^v. The case m=0 cannot supply
the required factor 1-2z. Hence (1)-(2) exclude this entire
nonnegative renewal class at every allowed valuation.

## Existence at every sufficiently large length

Choose the M-1 indicators a_n independently with probabilities
one half. For fixed m,j the r pairs (n-j,n) form a disjoint
union of paths: every vertex has at most one incoming and one
outgoing edge, and all edges increase the index. Taking alternating
edges in each path gives a matching of at least ceil(r/2) edges.
Their endpoint bits are independent. On each edge the forbidden
pattern (1,0) has probability 1/4. Thus failure of (2) has
probability at most (3/4)^ceil(r/2) for that m,j.

There are L(L-1)/2 pairs m,j. Failure of (1) for a fixed
m has probability 2^(-r). The union bound therefore gives

```text
Pr[some failure]
 <= [L(L-1)/2](3/4)^ceil(r/2)+L 2^(-r)
 <= (M^2/2)(3/4)^(M/6)+M 2^(-M/3),              (4)
```

where r>=M/3 for M>=24. This last bound is below one for
every M>=512. An entirely rational check is as follows: write
512+6t<=M<=517+6t. Bound (4) by

```text
[(517+6t)^2/2](3/4)^(85+t)
 +(517+6t)2^(-170-2t).
```

At t=0 the sum is below one. Each term decreases: its ratio
at the next t is at most (523/517)^2(3/4)<1 or
(523/517)/4<1, respectively. These are exact rational
inequalities. Thus a word satisfying (1)-(2) exists for every
M>=512. The proof is a finite probability argument, not an
inference from sampled success.

For each shifted logarithmic window, choose the lexicographically
first such word. This is a finite, fully specified choice; no
efficient discovery algorithm is asserted. The windows are disjoint
for all sufficiently late n, so assigning these words there and
filling the other bits arbitrarily defines one infinite choice
word excluding nonnegative renewal feedback at every late window.
This also excludes that class on every cofinal evaluation band.

## Failure and replacement

The attempted nonnegative renewal compression fails because its
shifted positive masses cannot cancel at zero positions. The
arbitrary placement of the geometric masses is essential; replacing
their positions by a count would erase (2). Unlimited coefficient
height cannot repair the sign restriction.

Signed feedback allows precisely these missing cancellations. The
retained M=1928 word in the owning route satisfies every condition
(1)-(2) and has an explicit affordable primitive signed renewal row.
This is a finite comparison, not a universal signed supplier. The
replacement must control the integer height as well: L755 shows
that even a strong real cone margin can coexist with an unaffordable
canonical signed row.
