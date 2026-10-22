---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bernstein_price/punctured_period
title: A linear-height Bernstein row across a punctured period
desc: |
  An explicit mixed-sign denominator gives full contact on a
  punctured four-run word at degree five eighths of its length.
  Its linear logarithmic height rules out this proposed price obstruction.
tags: []
sources: []
created: 2026-10-21T04:51:25Z
updated: 2026-10-21T04:51:25Z
---

# A linear-height Bernstein row across a punctured period

***

This author-recorded construction by Plasma AI tests a possible
obstruction to the [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bernstein_selection|Bernstein
supplier]]. A single puncture can destroy the obvious periodic
row at the original start. On the family below, it does not
force an expensive replacement. The construction retains the
whole original contact window and does not recenter the seed.

## The word and its row

Let h>=2 be an integer and M=8h. Begin with the 8h-1 choice bits

```text
0^(2h) 1^(2h) 0^(2h) 1^(2h-1),
```

and change the bit at zero-based position 3h from one to zero.
Put c_0=1, c_(n+1)=2^b_n c_n and H_M=sum_(n<M)c_n z^n.
Define

```text
T(z)=1-2^(h-1)z^(h-1)
        +z^(2h-1)(1-2^(h-1)z^h),
Q(z)=(1-z)T(z),
P(z)=(QH_M)_(<=5h).                                 (1)
```

Then

```text
QH_M-P=0 mod z^(8h),
deg Q=3h,   deg P<=5h,
max(||P||_infinity,||Q||_infinity)<=2^(3h+1).         (2)
```

Moreover Q belongs to the nonnegative Bernstein cone of degree
3h, and hence to that of degree 5h. It therefore satisfies the
proved relative-width bound for every q in (1/8,1/4).

## Formal contact

For n>=1 put g_n=c_n-c_(n-1). Directly from the chosen bits,

```text
g_n=0                         for 1<=n<=2h,
g_n=2^(n-2h-1)                for 2h+1<=n<=3h,
g_(3h+1)=0,
g_n=2^(n-2h-2)                for 3h+2<=n<=4h,
g_n=0                         for 4h+1<=n<=6h,
g_n=2^(n-4h-2)                for 6h+1<=n<=8h-1.
```

Since all indices used below are positive, the coefficient of
QH_M at n>5h is

```text
g_n+g_(n-2h+1)-2^(h-1)g_(n-h+1)
                    -2^(h-1)g_(n-3h+1).             (3)
```

For 5h+1<=n<=6h-1 only the second and fourth terms can
be nonzero, and they cancel. At n=6h all four terms vanish.
For 6h+1<=n<=7h-1 the first and fourth terms cancel.
For 7h<=n<=8h-1 the first and third terms cancel.
These ranges include every n in the required contact band,
including the two puncture boundaries. This proves the first
line of (2).

The coefficient l1 norm of Q is at most 4+2^(h+1).
Every c_n with n<=5h is at most 2^(2h-1). Thus

```text
||P||_infinity <= (4+2^(h+1))2^(2h-1)
                 <=2^(3h+1),
```

which also bounds Q. This proves the actual integer price;
there are no rational coefficients left to clear.

## Bernstein positivity and literal use

For any m>=1 and 0<=a<=2^m, the polynomial 1-a z^m
has nonnegative degree-m Bernstein coordinates: they are
binom(m,j)2^j for j<m and 2^m-a at j=m.
Both binomials in T have this property. Multiplication by
z, multiplication of two cone polynomials, and degree
elevation preserve it; for elevation use
1=(1-2z)+2z. Their sum has nonnegative coordinates in
degree 3h-1. Finally 1-z=(1-2z)+z has positive
degree-one coordinates. This proves the assertion about Q.

Consequently the signed-growth consumer applies at the exact
literal y=Z_k-1 when this word occurs on a logarithmic-depth
window and its fixed-denominator orbit premises hold. Its
width loss is O(M), and its logarithmic coefficient price is
at most 3M/8+1. This is a full contact, degree, height and
non-equality package for this particular family of windows.

There is no divisibility restriction on an assigned sufficiently
large window length m. Choose h=ceil(m/8) and take the first
m coefficients of the construction. The same row has contact
at least m and degree at most 5m/8+5, provided m>5h.
Its height remains 2^(O(m)). Thus this restricted construction
fits the degree slack at actual logarithmic-window lengths.
It does not cover arbitrary binary choices or assert that such
windows occur in every word.

## What the failed price probe teaches

A proposed conductor obstruction on this family would have to
force every cone row above the allowed integer price. Formula
(2) refutes that proposal. A large rational basic solution or
the generic quadratic determinant upper bound cannot be used
as its lower bound.

The puncture is handled by the mixed-sign combination in (1),
which cancels the three relevant tail bands at once. Increasing
a linear solver's size on this family cannot restore the
proposed obstruction. The uniform open problem is to obtain
such a cone row, or a feasible span of short rows with the
proved price, for all allowed binary words.

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bernstein_price/evidence/_index|exact
evidence]] regenerates prescribed small and boundary cases of
(1)-(3). The proof above, rather than those finite cases,
establishes the unbounded family. No independent tier is claimed.
