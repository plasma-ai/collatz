---
name: theory/models_computation/source_elimination/L12456_independent_cycle_lap_obstruction/_proof
title: "Proof of L12456"
desc: "Two half-rank numerical meetings admit arbitrary independent cycle laps, but their full defects keep only the original nonordinary rational root."
tags: []
sources: []
created: 2026-10-30T05:40:00Z
updated: 2026-10-30T05:40:00Z
---

# Proof of L12456

***

Use T(x)=x/2 or (3x+1)/2 on rationals with odd denominator, with
parity determined by the numerator. Define

    z_a=9-16*3^(a-4)/(3^a-2^(a+1)),  a>=4.

The two prescribed half-rank exits have the following exact behavior at z=425/49:

* delta=-118 gives k=-4,h=10. The source has period 5 and the donor
  enters its cycle at donor time 15, meeting source time 2 at -85/49.
  The phase difference is 13 modulo 5, hence 3. The source coefficient
  at that meeting is alpha=9/4 and the donor coefficient is gamma=81/32768.
* delta=-5902 gives k=-12,h=10. Its donor has preperiod 58 and period 38,
  whereas the source has period 5. Their eventual cycles are disjoint,
  so no numerical meeting exists at any clocks at this rational point.

For the other numerical hit, a=6 gives z=5265/601. At k=-7,h=10 the
meeting is source time 0, donor time 9, value -745/601. The source cycle
has period 7, the phase difference is 2, and alpha=1, gamma=1/13824.

## Arbitrary independent cycle laps Write the
two affine meeting values as

    alpha*(z-z_a)+v,  gamma*(z-z_a)+v.

The affine map of one complete cycle fixing v has multiplier M=81/32
in the first example and 729/128 in the second. After m and n independent
laps the full defect is

    (alpha*M^m-gamma*M^n)*(z-z_a).

It cannot become an affine identity: in the first example the binary
exponent difference is 13, not a multiple of 5; in the second it is 9,
not a multiple of 7. Its only numerical root remains z_a. That root is a
positive rational less than 9 and is not any ordinary packet power 3^A.
So arbitrary independent repeats of these two detected cycle returns do
not repair the ordinary payer. Different parity branches and different
entrances remain outside this proof.


## Scope and controls

The inputs z_a are rational companion points, not positive ordinary
packet powers. They diagnose two specified templates; no rational orbit
is used as an integer donor. The different-cycle comparison uses the
complete eventual cycles: if two deterministic orbits ever meet at any
clocks, they have the same eventual cycle. The four retained cases are
recomputed, including a=6,k=-12 with preperiod 46 and period 81, which
is disjoint from the source cycle of length 7.

The all-lap failure is a prime-exponent obstruction to these full
numerical equations, not a termination argument. Complete cycles through
5 and 17 for 3x-1 and through 13 and 17 for 5x+1 are replayed with their
own affine constants. They remain cycles. No equality of a residue or a
formal coefficient forces their termination.
