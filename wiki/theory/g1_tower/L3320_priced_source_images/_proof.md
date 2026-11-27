---
name: theory/g1_tower/L3320_priced_source_images/_proof
desc: |
  Finite Abel summation, odd legal lifts, integral box rounding,
  and the same-positive-integer divisor inequality.
tags: []
sources: []
created: 2026-10-28T08:00:00Z
updated: 2026-10-28T08:00:00Z
---

# theory/g1_tower/L3320_priced_source_images/_proof

***

## Source, lifts and price

All notation and hypotheses are those of [L3320](_index.md).
The value Phi_2(2/3) exists because the coefficients are integers and
the argument has positive dyadic order. No real convergence is assumed.
Finite convolution gives

$$
A(\xi)=\sum_{p\le D}c_p\xi^p W_B(D-p),\qquad
W_B(n)=\sum_{i=0}^nB_i\xi^i.
$$

Thus the displayed formulas for u and v are exactly
3^(D+k)B(xi) and 2^k 3^D A(xi). Nonnegative Abel coordinates,
with y_D>0, give u>0 and v>=0. Their sum is the stated positive
integer functional of y.

By the definition of odd saturation, for each y in M there are an
odd integer q>0 and B_0 in Gamma_V with y(B_0)=qy. Set B=B_0/q.
Then all coefficients of B and A are in Z_(2), contact is unchanged,
and the residual remains in 2^V Z_2. The evaluated coordinates are
integers by the definition of M. Clearing the odd denominator multiplies
both evaluated integers by q; cancelling that known common factor returns
the same pair. This operation asserts no bound on the full coefficient norm.

The identical argument applies directly to the odd-saturated evaluated
image E. It can admit positive pairs whose intermediate Abel coordinates
have mixed signs. Source contact is still exact.

## Positive box

More generally, let M be a full-rank sublattice of Z^s and let a_n be
positive integer weights. For a basis h_i set z_(i,n)=a_n h_(i,n)
and S_n=sum_i|z_(i,n)|. Every S_n is positive. The z_i form a real
basis, so express c_n=(S_n+1)/2 in that basis and round its coefficients
to nearest integers. The resulting lattice vector z has

$$
\frac12\le z_n\le S_n+\frac12.
$$

Since z_n is an integer, 1<=z_n<=S_n. Dividing coordinate n by a_n
returns a point of M with every coordinate positive and weighted sum
at most sum_n S_n. This proves the Abel assertion and, with s=2 and
unit weights, the value assertion. The construction is exact rational
linear algebra. A deficient lattice may also have positive points, but
this full-rank sufficient criterion makes no assertion about it.

## One fixed bank

If xi^k Phi_2(xi)=-Y, then for any legal odd lift,

$$
uY+v=-2^k3^D\bigl(B(\xi)\Phi_2(\xi)-A(\xi)\bigr).
$$

It has order at least V+k. For u>0, v>=0 and an ordinary positive
integer Y, it is a nonzero ordinary integer; hence
2^(V+k)<=uY+v<=Y(u+v). This is the only use of ordinary integrality
in the consumer. A sequence with (V+k)-log2(u+v) tending to infinity
contradicts that same fixed Y. Separate finite realizers do not suffice.

A retained nonnegative polynomial prefix f=F+2^e Z^k Phi, deg F<=k,
changes u to 3^k y_D and v to
3^k F(xi)y_D+2^(e+k)sum c_p2^p y_(D-p). These are integral;
the precision is V+e+k and the weight at D changes accordingly.
This extension requires compatibility f_2(xi)=-Y and pays the entire
prefix. The complete-source examples use F=0,e=0 without restarts.

## Verification and controls

This is an author proof, with no independent review. The accompanying
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/evidence/_index|finite evidence]]
checks exact source lifts, contact, positivity, evaluated price and dyadic
precision. No finite check proves a cofinal price estimate.
The construction preserves an admissible cyclic root: positivity then
forces the displayed finite price ceiling instead of a contradiction.
Changing multiplier requires changing every clearing weight; changing
sign requires re-establishing the sign cone. Those changes are not
premises of this theorem.
