---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/numerical_carry/anchors
title: "Power-anchor charges and finite denominator clearing"
desc: "A complete finite positive-anchor bank misses the required charge; rational anchors clear their denominators into ordinary integers whose remaining orbit charges are unpaid."
tags: []
sources: []
created: "2026-10-29T22:45:00Z"
updated: 2026-10-29T22:47:47Z
---

# Power-anchor charges and finite denominator clearing

***

This is a scoped attempt to synchronize an actual source with already
paid power anchors. It gives exact finite failures and a rational-anchor
correction, not a statement about all donors or all rational orbits.

## Positive power bank and the phase condition

For a positive integer k, let S_k=3^k-1. If its actual orbit reaches 1
in tau_k shortcut steps containing omega_k odd letters, define

    J(k)=2k+2*omega_k-tau_k.

The phase test arising from the retained lifted power comparisons
asks for equality of this charge with the reference at k=527.
The complete finite reference calculation gives

    tau_527=3880, omega_527=1921, J(527)=1016.

Every S_k with1<=k<=527 is actually resolved, without an assumed
general termination theorem. No k<=526 has charge 1016; the range
has 41 distinct charges. The `anchors` evidence group recomputes
every native trajectory, fails on an unresolved cycle or cap, and
checks the reference counts. This disposes of that whole stated
positive-anchor phase bank, not arbitrary originally smaller heads.

For completeness, with Delta=N-527, the corresponding heads
q_k=2^(Delta+k)-1 are affordable for 1<=k<=526:
q_k+1<=2^(N-1)<n+1. Their native O^(Delta+k) endpoints are
S_(Delta+k). Price is therefore available; the required phase is
what the displayed finite test does not supply.

Here is the precise phase reduction. Following the resolved base word
of S_k from its lifted input S_(Delta+k), while that word remains
native, gives

    1+3^(k+omega_k)*(3^Delta-1)/2^tau_k.

The initial difference has binary valuation 3942. Each shortcut letter
lowers that valuation by1, so base and lift have the same native letters
through that guard. Appending a cycle OE at base 1 changes
(tau,omega) by(2,1). For two such centered lifted endpoints to coincide,
unique factorization forces equality of both their exponents of 2 and3.
Eliminating the two cycle-extension counts gives J(k)=J(527).
That equality would still need admissible nonnegative extension counts
and a sufficiently long native lift guard. Since every tested k already
fails the necessary charge equality, no larger guard is inferred or used.

## Rational anchors do not end only at zero or one

Put x_h=3^(-h)-1, h>=1, using native parity on a reduced numerator
whose denominator is odd. A reduced state a/3^d with d>=1 has
3 not dividing a. An E step removes a factor2 from its nonzero
numerator without changing d. An O step is

    (3a+3^d)/(2*3^d)=(a+3^(d-1))/(2*3^(d-1)).

For d>=2 the new numerator is a ternary unit, so exactly one
denominator factor3 disappears. For d=1 it becomes an integer.
Only finitely many E steps precede the next O. Zero cannot occur
before the denominator clears. Therefore the first ordinary integer
appears after exactly h O steps and finitely many total steps.
Both branches preserve x>-1, so this first integer Z_h is nonnegative.
This proves no termination claim for a positive Z_h after clearing.

The first integers for h=1,...,6 are0,1,1,1,1,4, at respective
clocks2,5,5,11,11,13. Thus h=6 is the smallest counterexample to
the proposed restriction Z_h in{0,1}. Its literal path is

    -728/729 -> -364/729 -> -182/729 -> -91/729
      ->76/243 ->38/243 ->19/243 ->50/81 ->25/81
      ->26/27 ->13/27 ->11/9 ->7/3 ->4 ->2 ->1.

The native word is EEEOEEOEOEOOOEE. Its total counts are tau=15,
omega=6, giving J_h=-2h+2omega-tau=-15.

## What denominator clearing leaves open

Let t_h be the clearing clock. If Z_h subsequently reaches 1 with
ordinary counts tau_Z,omega_Z, then

    J_h=(2omega_Z-tau_Z)-t_h.

Thus charge 1016 requires an ordinary first integer with charge
1016+t_h. Finite denominator clearing supplies neither that equality
nor an exclusion of it. The h=1 anchor ending at0 has no charge to1.

There is an exact adjacent-anchor merger for every k>=1:

    x_(2k+1) --E O--> x_(2k)/4 <--E E-- x_(2k).

Indeed v2(3^(2k+1)-1)=1 and v2(3^(2k)-1)>=3, making both words
native. Direct substitution gives the common value, still nonintegral.
Their first integer and clearing clock agree; the odd-index anchor
has one extra O. When their common continuation reaches 1, their
total clocks and charges therefore agree.

The exact finite test h=1,...,256 resolves h=1 to0 and all other 255
anchors to1. None has charge 1016. The largest charge is-5 at h=2,3;
the least is-518 at h=252,253, whose first integer is880, the largest
in the tested range. These observations are finite. No all-h charge
sign, all-h termination or universal phase exclusion is inferred.

The remaining link is a phase construction for an originally affordable
actual donor, with all clocks charged. Replacing that link by an
unresolved ordinary orbit after rational denominator clearing does
not advance the induction. The native numerical-carry selector remains
the separate open construction.
