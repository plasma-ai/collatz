---
name: research/g0_cycles/nonaffine_words/phase_certificates/limits
desc: "Exact clock costs, sign correction, prime-side scope and the failure of a small affine seed to close below its source."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# research/g0_cycles/nonaffine_words/phase_certificates/limits

***

## Actual defect oscillation

For a word v define osc(v) as the range of its endpoint-inclusive
prefix sums of a-log2(3). Inserting blocks v_j into a base word
increases its oscillation by at most sum_j osc(v_j). At each prefix,
each inserted block contributes either zero, one of its prefix sums,
or its total. The range of a sum is at most the sum of the ranges.
Deleting u costs at most osc(u): the remaining walk is the old walk
with either zero or the total of u subtracted, and |total(u)|<=osc(u).
Thus replacing u by v costs at most osc(u)+osc(v).

This bound retains actual clocks. A single inserted run of u letters
of exponent two changes the walk by u(2-log2(3))>2u/5, since 3^5<2^8.
There is no absolute discrepancy cost per defect when defect lengths
are unrestricted. Coefficient norm bounds such as L11676 do not
remove this transverse-height obligation. Wrapper words also contribute
through their actual oscillation.

The [[theory/g0_cycles/L11687_two_sided_integer_anchor_bound/_index|anchor bound]] still needs a sufficiently long and sufficiently cheap matched
stretch. A finite search of selected self-anchors does not establish
that every anchor up to a chosen period fails. No universal
Christoffel-loop defect theorem or arbitrary-source coverage follows
from the prescribed word's passing test. The qualified logarithmic
input of L11674 remains at its filed scope and is unnecessary for the
new finite exclusions.

## A small odd affine seed need not be a descent target

The primitive native 3x+1967 word (1,2,4,4) has the literal cycle
(197,1279,1451,395). The coefficient-sum-one combination

    395+2*1279-2*1451=51 <197

is positive and odd, but its literal trajectory is

    51,265,1381,3055,2783,2579,1213,2803,1297,
    2929,5377,9049,14557,22819,8803,3547,197.

It then follows the source cycle. The smaller seed gives a transient
merger, not a closing target of smaller primitive period or maximum.
This refutes the broad native small-seed inference. An ordinary-only
construction with its own return equation and original-rank proof
remains open. Fixed anchors and changed forcing do not meet that
acceptance condition either.

## An order-only prime-side dismissal is false in its unrestricted form

For w=(2,5), (K,A)=(2,7), D=119 and C=7. At the factor p=7 take
tau=3, of order 6 and Euler totient 2. Then tau^K=2 and tau^A=3
modulo seven, and p=7>K^2=4. The transformed exponents are 7 and 4.
For a primitive sixth root z,

    z^7+z^4=z(1+z^3)=0.

Thus the elementary order lower bound does not by itself rule out
such lifting thresholds. This example meets neither the large-source
floor assumptions nor a stronger bound paying all conjugate coefficient
heights. It also does not address the other factor 17 of D. A useful
prime-side supplier for the complete ordinary divisor remains open.

## Height and barrier scope

The positive 3x+1 height bound uses positivity and Lambda>0. Its naive
absolute-value extension fails at the negative fixed point -1. The
correct 3x-1 bound and the unchanged local integer anchor inequality
are stated in L11687. All sign and multiplier controls are retained.

A native word that defeats one finite certificate class is not a
method-wide obstruction. The small-weight counterexample itself has
coefficient-four and five-term certificates. The elementary cell count
and the centered forcing boundary identify exact missing implications;
neither supplies a proof that a stronger source-dependent theorem
cannot exist.
