---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/signed_selection/contracting_windows
desc: |
  An exact convex-hull reformulation of the weaker signed cone,
  its relative margin after monomial cancellation, and the open
  binary geometry and integer-height obligations.
tags: []
sources: []
created: 2026-10-20T22:22:04Z
updated: 2026-10-20T22:22:04Z
---

# research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/signed_selection/contracting_windows

***

This author-recorded reduction by Plasma AI gives a concrete
geometric formulation of the remaining
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/signed_selection/_index|signed
selection attack]]. It is not a proof of its universal feasibility.

## 1. A cone with a uniform relative margin

Let M>=32, L=floor(5M/8), and suppose a contact pair
has a common leading factor z^v. Write K=M-v and let
its resulting denominator Q have degree ell<=L-v.
Orient it so that Q(0)>0. Assume the final row obeys

```text
sum_(j>=1)|Q_j|7^(-j)<=Q(0).                      (1)
```

For 1/8<q<=251/2000,

```text
Q(q)>=(1-7q)Q(0)>=243 Q(0)/2000,
N(Q)<=[1+(7/2)^ell]Q(0)<=2(7/2)^ell Q(0).
```

The inequalities ell/K<=L/M<=5/8 and K>=M-L>=8
give

```text
N(Q)(2q)^K / [(1-2q)Q(q)]
 <= [4000000/(243*749)] theta^K,
theta=(251/1000)(7/2)^(5/8).
```

Here theta<1 and, exactly,

```text
theta^8=(251/1000)^8(7/2)^5 < (243*749)/4000000.   (2)
```

Thus (1) implies strict relative escape, uniformly over all
permitted v and the stated band. This proves the analytic
implication without any formal-common-function hypothesis.

The original monomial row has the same full relative ratio,
because its evaluation, weighted norm and contact change
together. If other polynomial factors are removed, condition
(1) must be verified on the resulting row. No general
inheritance of coefficient dominance under division is used.

The actual evaluation points enter this band cofinally by
the irrational-rotation argument in
[[theory/g1_tower/L750_primitive_pole_certificate/_index|L750]].
A uniform supplier of final integral rows satisfying (1)
within the given height budget would therefore carry the
relative-width link. Feasibility on an unrelated cofinal
set would not suffice to establish the required intersection.

## 2. One geometric problem covers every monomial valuation

Put r=M-L-1 and R=1/7. Define

```text
d_i=R^i c_i,
u_i=(d_i,d_(i+1),...,d_(i+r-1)),   1<=i<=L+1.
```

The last index used is M-1, so this construction consumes
exactly the supplied finite coefficient window. Define the
absolute convex hull of u_1,...,u_m to be

```text
aconv(u_1,...,u_m)
 ={sum_(i=1)^m alpha_i u_i : sum_i |alpha_i|<=1}.
```

For any 1<=m<=L, the following are equivalent:

1. There is a real polynomial Q with Q(0)=1,
   deg Q<=m, contact equations
   (QH_M)_n=0 for n=m+1,...,m+r, and
   sum_(j>=1)|Q_j|R^j<=1.
2. u_(m+1) belongs to aconv(u_1,...,u_m).

Indeed, multiply the h-th contact equation by
R^(m+1+h). The complete vector equation becomes

```text
u_(m+1)+sum_(j=1)^m Q_j R^j u_(m+1-j)=0.
```

Set alpha_i=-Q_(m+1-i)R^(m+1-i). This proves both
directions, including the exact norm bound. The numerator
is the truncation of QH_M to degree m.

Taking v=L-m recovers original contact M and degrees
at most L by multiplication by z^v. Its retained contact
is m+r+1=M-v. Hence feasibility after some allowed
monomial cancellation is equivalent to at least one
inclusion

```text
u_i in aconv(u_1,...,u_(i-1)),   2<=i<=L+1.         (3)
```

The case m=0 cannot supply a nonzero row: the coefficients
are positive and there are tail equations.

## 3. The exact binary geometry and its limits

Each coordinate of u_(i+1) is either 1/7 or 2/7
times the corresponding coordinate of u_i. Furthermore,
the vectors overlap: the last r-1 coordinates of u_i
are the first r-1 coordinates of u_(i+1). This is a
single shifted sequence, not a collection of independent
coordinate choices.

For one fixed coordinate scale, the direction of u_i is
determined by its next r-1 binary transitions:

```text
u_i/d_i=(1,R*2^(b_i),R^2*2^(b_i+b_(i+1)),...).
```

A repeated transition block gives proportional vectors,
and the later one is strictly smaller. It then satisfies
(3). Arbitrary words need not repeat a block this long;
the de Bruijn construction in the owning attack proves
that this simple sufficient condition is not universal.
Signed convex combinations are the added freedom.

Replacing the two exact coordinate ratios by the whole
interval [1/7,2/7] destroys the proposed conclusion.
The [continuous control](continuous_control.md) has a
primitive pole inside 1/7 and forces every admissible
contact pair to share its rational function. A denominator
satisfying (1) has no zero in |z|<1/7, by the triangle
inequality, so no such row exists there, at any valuation.
Ordinary contraction and positivity therefore cannot prove
(3); the discrete transitions must do additional work.

At radius 1/2 even the binary version fails, by
[[theory/g1_tower/L752_three_run_relative_rows/_index|L752]].
At radius 1/7 that exact counterfamily satisfies (3).
These facts separate the live geometric question from its
two failed relaxations; they do not settle it.

Even in the exact binary overlapping problem, the first
dependent vector need not satisfy (3), and one additional
degree need not repair it. The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/binary_feedback/overlap_controls|retained
rank-twelve control]] has exact separating duals at both
indices. Both next-bit continuations satisfy (3) at the
following index with small integral primitive rows. A fixed
first-dependence rule is therefore unavailable; the full
range of allowed valuations remains material.

## 4. Arithmetic price remains separate

All data in (3) are rational. Feasibility has a rational
solution, by finite-dimensional rational linear algebra
and linear inequalities. This observation gives no useful
bound on its denominators. Multiplying by a common
denominator must yield an integral P,Q within
D^(M/4)exp(O(M)), with a constant independent of the word.
General determinant bounds do not provide that price.

The remaining attack therefore has two exact obligations:
prove (3) for every sufficiently late binary window, or
find a genuine binary counterexample; and, if feasible,
construct a suitable rational representation with the
required integral height. Any general common-factor
division used along the way must also preserve a verified
final relative margin. No one of these obligations has
been silently supplied by a finite linear-program output.
