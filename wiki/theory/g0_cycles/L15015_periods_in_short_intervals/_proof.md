---
name: theory/g0_cycles/L15015_periods_in_short_intervals/_proof
desc: |
  Place the pairs with small cycle gaps in a parallelogram.
  A triangulation gives a square root bound except on a line.
  The arithmetic of its primitive direction controls that case.
tags: []
sources: []
created: 2026-12-24T11:34:59Z
updated: 2026-12-24T11:34:59Z
---

# theory/g0_cycles/L15015_periods_in_short_intervals/_proof

***

For [[theory/g0_cycles/L15015_periods_in_short_intervals/_index|L15015]]
Write $\theta=\log_2 3$. By
[[theory/g0_cycles/L3_cycle_product_identity/_index|L3 (ii)]]
the gaps $\ell-\theta k$ are positive.
[[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628 (1a)]]
bounds their sum. Passing to one representative per pair can
only decrease that sum.

## The area estimate

Given $0<\epsilon<1/4$, discard a finite set of pairs so that
the sum on the rest is at most $\epsilon$. Suppose $s\ge8$
remaining pairs have $k\in I$ where $I$ has length $H$. At
least $s/2$ of them lie in the closed parallelogram

$$
      k\in\overline I,\qquad 0\le\ell-\theta k\le 2\epsilon/s .
$$

Its area is $2\epsilon H/s$ by a shear. For $m$ noncollinear
lattice points it must have area at least $(m-2)/2$.
Indeed triangulate the convex hull, then insert any unused
points on the sides or in the interior, splitting edges or
triangles. Starting with $v-2$ triangles for $v$ extreme points,
each insertion adds at least one triangle. Every triangle has
area at least $1/2$ by the determinant formula. Therefore
$s\ll\sqrt{\epsilon H}$ unless the selected points are collinear.

For ratios, among the remaining pairs with $k\le H$ choose
one for each distinct $\ell/k$. Take $s$ to be the size of
this selection. If $s\ge8$, put $I=[0,H]$ and adjoin the
origin to the small-gap points. They are noncollinear because
at least two ratios occur. Thus $s\ll1+\sqrt{\epsilon H}$.
Restoring the discarded pairs adds only a constant depending
on $\epsilon$. Divide by $\sqrt H$, send $H$ to infinity
and then send $\epsilon$ to zero.

## The collinear case for pairs

The selected points have distinct first coordinates because
their gaps lie in an interval of length less than one.
Write $(d,p)$ for a primitive integer direction along their
line with $d>0$. The extreme points are at least $s/2-1$
primitive steps apart. Hence

$$
 d\ll H/s,\qquad |p-\theta d|\le
   \frac{2\epsilon}{s(s/2-1)}\ll\epsilon/s^2.
$$

In particular $1\le p\le2d$. By the assumed estimate,

$$
 (s/H)^w\ll p^{-w}\ll |d-p/\theta|\ll\epsilon/s^2 .
$$

It follows that $s\ll\epsilon^{1/(w+2)}H^{w/(w+2)}$. Since
$w/(w+2)\ge1/2$, both the area and collinear bounds give the
claimed little-oh estimate after the two limits. All bounds
are uniform in the location of $I$. For the period coordinate
the remaining condition $\ell\in I$ puts $k$ in an interval of
length at most $(H+\epsilon)/\theta$, giving the same conclusion.

At $w=133/10$ one may instead use
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
directly in the displayed inequality, since
$|p-\theta d|>1/(360 d^{133/10})$. This yields $133/153$.
The paper's estimate at $w=103/25$ yields $103/153$.
