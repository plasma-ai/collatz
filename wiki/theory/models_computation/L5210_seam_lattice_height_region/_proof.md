---
name: theory/models_computation/L5210_seam_lattice_height_region/_proof
title: "Proof of L5210"
desc: "Every phase bound intersects one exact parity progression; cyclic closure retains its odd conductor, and shared integer arcs pay an exponential size cost."
tags: []
sources: []
created: 2026-10-27T11:10:00Z
updated: 2026-12-09T08:21:53Z
---

# Proof of L5210

***

Initialize (A_0,B_0,Q_0)=(1,0,1). At an even letter replace
(A,B,Q) by (A,B,2Q); at an odd letter replace it by
(mA,mB+sQ,2Q). The stated prefix maps follow by composition.

A literal integer realization necessarily has A_L x+B_L divisible by
2^L. As A_L is odd, this is one residue class rho modulo 2^L.
Conversely the last divisibility implies every prefix divisibility:
for j<L the final numerator is an odd multiple of A_j x+B_j plus
a multiple of 2^j. All formal prefix values are therefore integral.
An even prescribed branch can have an integral successor only from an
even integer; an odd prescribed branch can have an integral successor
only from an odd integer, because m and s are odd. Thus the progression
is sufficient for every prescribed parity, not just the final one. (In the (3, +1) shortcut case, this parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)

The real positivity and cap conditions give the open interval

    max_j(-B_j/A_j) < x < min_j((Q_j C_j-B_j)/A_j).

On the progression every phase is integral. Replace its strict bounds
by 1<=x_j<=C_j-1 and rearrange using A_j>0. Intersecting the resulting
integer intervals gives exactly l<=x<=u. Its first possible progression
point is f=l+((rho-l) mod 2^L), and the number of points is
max(0,1+floor((u-f)/2^L)). Rounding the real interval as though all
rational phases were integral would be unjustified; the progression is
the premise for this stronger rounding.

For the full word, B_L=sB_1 by the recurrence, and the unique cyclic
point is x=sB_1/D. Elementary cancellation gives integrality exactly
when d=|D|/gcd(|D|,B_1) divides s. If x is integral, the cyclic
relation A_L x+B_L=2^L x gives the parity progression, and hence all
literal integer phases. This does not impose positivity or the caps.

Finally, two integer inputs with the same L letters occupy the same
residue class, so 2^L divides n-x. If 0<x<n, the positive multiple
n-x is at least 2^L and is smaller than n. Thus a retained common arc
of an integer descent below M has 2^L<M. This conclusion concerns
common arcs; a newly inserted word can have a different residue and a
unique bounded input even when its modulus exceeds M.
