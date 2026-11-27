---
name: theory/g0_cycles/L2484_finite_lap_denominator_equivalence/_proof
desc: >-
  Argument for L2484, with its hypotheses and limitations explicit.
tags: []
sources: []
created: 2026-10-27T12:01:00Z
updated: 2026-10-27T12:01:00Z
---

# theory/g0_cycles/L2484_finite_lap_denominator_equivalence/_proof

***

Write D=2^E-3^K and N_i=D*y_i. Positivity and the unit rows give
D>0 and gcd(D,6)=1. Each N_i is an integer and
2^e_i N_(i+1)=3N_i+D. Consequently gcd(D,N_i) is independent of i.
Let g denote it and write y_i=a_i/q, q=D/g. If h divides every a_i,
then the unit rows show h divides q. Since gcd(a_0,q)=1, h=1.
Thus Bezout supplies an integer vector c with sum c_i y_i=1/q.

Suppose q>1. Realize the positive and negative copies in c at distinct
actual occurrences. Add a cancelling positive-negative pair if necessary
so that a positive copy exists. An occurrence j+lK has affine slope
(3^j/2^S_j)*rho^l, where rho=3^K/2^E lies in (0,1), and its value
is always the same y_j. Place a positive copy first and every other copy
sufficiently many laps later. There are finitely many copies, so their
signed total slope A can be made positive. Moving the entire placement
M more laps multiplies A by rho^M without changing x=1/q. For M large
enough, 0<A*y_0<x, so B=x-A*y_0>0. Clearing the common dyadic
denominator yields a strict affine-cone certificate with integer
coordinates from those actual occurrences.

Conversely, if q=1, every signed occurrence value is an integer. No such
value lies in (0,1), regardless of its affine signs or number of laps.

This uses one rational closed source, and uses ordinary integrality only
in the converse. Negative forcing reverses the relevant contraction;
positive integer clearings have scale q, so the value 1/q becomes 1.
