---
name: theory/models_computation/L9671_elevated_local_residual_cylinders/_proof
desc: "Literal local residual cylinders can occur at arbitrary heights above the first admissible itinerary integer."
tags: []
sources: []
created: 2026-10-29T03:49:28Z
updated: 2026-10-29T03:49:28Z
---

# theory/models_computation/L9671_elevated_local_residual_cylinders/_proof

***

Substitution of b=(3a+1)/2 gives

    (1+3r)a-2r b = a-r.

The coefficient sum is 1+r, which is even for odd r, and the mass
is the stated sum of absolute values. The positive band 0<a-r<2
is precisely (r,r+2).

An odd integer has exact exponent one if and only if 3a+1 is 2 modulo
4, which is equivalent to a=3 modulo 4. For r=4m+1 the interval
(4m+1,4m+3) misses this entire arithmetic progression. Its height is
unbounded as m increases. For example (9,11) lies above the admissible
integers 3 and 7; it is not below the first positive itinerary integer.

The full cyclic source of (1,1,1,1,1,5) has

    D=295, x=(133,229,373,589,913,1399)/59.

It satisfies the exact recurrence and closure, all rotations exceed one,
and 4A<7K. At indices 3 and 4 the displayed r=9 vector has value
58/59, coefficient sum 10, mass 46, height 28 and support two.
This source is rational, not an ordinary positive integer cycle.

More generally, every literal even-sum fixed-window expression is an even
integer at an admissible odd integer with that itinerary. Its strict band
must avoid the full itinerary lattice. This valid local exclusion does
not force the band to lie below the first positive itinerary integer.
Nor does it force a globally selected formula to contain D explicitly.
Selecting a band entered by a hypothetical ordinary source remains the
unproved global supplier, not a consequence of this local construction.
