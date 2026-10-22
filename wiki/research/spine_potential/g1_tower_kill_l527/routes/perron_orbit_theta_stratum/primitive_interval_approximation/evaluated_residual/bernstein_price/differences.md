---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bernstein_price/differences
title: Bernstein contact as a finite-difference annihilator
desc: |
  The binary contact cone becomes a positive-coefficient polynomial
  in the forward difference operator. Its exact dual requires an
  absolutely monotone linear combination of overlapping blocks.
tags: []
sources: []
created: 2026-10-21T04:51:25Z
updated: 2026-10-21T04:51:25Z
---

# Bernstein contact as a finite-difference annihilator

***

This author-recorded reformulation by Plasma AI exposes the binary
structure in the [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bernstein_selection|contact
cone]]. It does not prove its feasibility or price. Let M>L+1,
r=M-L-1, c_0=1, c_(n+1)=2^b_n c_n, and

```text
a_n=c_n/2^n,   a_(n+1)/a_n in {1/2,1},
Delta a_n=a_(n+1)-a_n.
```

## Exact change of coordinates

Reverse the Bernstein column index by j=L-t. The contact
matrix satisfies

```text
A_(L+s,L-t)=2^(s+t) Delta^t a_s,
1<=s<=r,   0<=t<=L.                                 (1)
```

This follows by expanding the t-th forward difference. Thus,
with gamma_t=2^t beta_(L-t), the cone problem is exactly

```text
gamma>=0, gamma!=0,
sum_(t=0)^L gamma_t Delta^t a_s=0,  1<=s<=r.          (2)
```

Equivalently, a polynomial with nonnegative coefficients in the
operator Delta must annihilate these r consecutive blocks.
The positive diagonal change preserves feasibility and strict
separation. Integerization still has to account for the powers
of two; clearing this change alone costs at most 2^L.

A second exact form uses w=z/(1-2z), z=w/(1+2w). Put

```text
B(w)=(1+2w)^L Q(w/(1+2w))=sum_j beta_j w^j,
A(w)=(1+2w)^L P(w/(1+2w)).
```

Then deg A,deg B<=L, and order-M contact is equivalent to
B(w) H_M(w/(1+2w))-A(w) being divisible by w^M. If
H_M(w/(1+2w))=sum g_n w^n, then

```text
g_0=1,
g_n=sum_(i=1)^n binom(n-1,i-1)(-2)^(n-i)c_i,
1<=n<M.                                             (3)
```

The substitution is a formal unit times an order-one parameter,
so it preserves contact. These are coordinate identities, not
an additional approximation or an improved integer-height bound.

## The complete dual test

The cone in (2) is empty precisely when there are real v_s such
that all L+1 numbers

```text
g_t=sum_(s=1)^r v_s Delta^t a_s,   0<=t<=L,           (4)
```

are strictly positive. To see completeness, normalize
sum gamma_t=1. Existence is the membership of zero in the
convex hull of the finitely many columns. If zero is outside,
its closest point in that compact convex hull supplies a strict
separating linear functional. The converse follows by taking
the scalar product with gamma.

For a separator define f_i=sum_s v_s a_(s+i), 0<=i<=L.
Newton's finite-difference identity gives

```text
f_i=sum_(t=0)^i binom(i,t) g_t,
Delta^j f_i=sum_(t=0)^i binom(i,t) g_(j+t)>0
              whenever i+j<=L.                     (5)
```

In particular f_i is positive and strictly increasing. This
strong restriction is useful for testing a proposed separating
family; it has not been shown impossible for every binary word.

## Repeated blocks recover the periodic exit

Suppose 0<=i<j<=L and the r-1 bits at positions
i+1,...,i+r-1 equal those at j+1,...,j+r-1. The vectors
(a_(i+s))_(s=1)^r and (a_(j+s))_(s=1)^r are proportional
by a positive factor at most one. Any f in (5) would then
satisfy f_j<=f_i, a contradiction. More explicitly, put

```text
p=j-i,   2^h=c_(j+1)/c_(i+1),   0<=h<=p,
Q=z^(L-j)(1-2^h z^p),   P=(QH_M)_(<=L).             (6)
```

For n=L+s, its contact coefficient is
c_(j+s)-2^h c_(i+s)=0. The binomial in (6) belongs to the
degree-p Bernstein cone: its coordinates are
binom(p,t)2^t for t<p and 2^p-2^h for t=p.
Multiplication by z and degree elevation preserve nonnegativity.
This gives an integer row of logarithmic height O(M).

This recovers a restricted repeated-block construction; an
arbitrary binary word need not contain such a block. Absence
of a repeat is only a necessary condition for the strict dual,
not a separator and not a counterexample to cone feasibility.
The reformulation directs the remaining attack toward the
positive finite-difference annihilator and the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bernstein_price/_index|small-span
price]], without substituting a count of finite successes for
their uniform construction.
