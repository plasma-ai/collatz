---
name: research/spine_potential/paid_excursion/offset_admission/endpoint_mass
title: "Full endpoint mass and bounded-offset coverage"
desc: "A conditional consumer for every bounded offset class, exact finite counterexamples and the unpaid original-source upper bound."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# Full endpoint mass and bounded-offset coverage

***

The target remains L529. The inherited coefficient-survivor, finite-limit and nonrationality inputs
retain their stated hypotheses and standing.
This is a replacement for the offset part of the
[[research/spine_potential/paid_excursion/offset_admission/_index|whole-target sketch]],
not an upper estimate or an exclusion of all unbounded offsets.

## Complete source state

Fix one ordinary positive source m and actual shortcut time n. Write
p_n=3^o_n, lambda_n=p_n/2^n and

    p_n(m+1)+c_n=2^n(x_n+1),
    P_n=c_n/p_n,
    L_n=P_n,
    U_n=min_(0<=k<=n)(P_k+B/lambda_k).

The finite initial offset cylinder is (L_n,U_n), and
beta_n=lambda_n(U_n-L_n). For a native odd step, (p,c) changes to (3p,3c);
for an even step it changes to (p,c+2^n). The exact normalized width is

    beta_(n+1)=min(3 beta_n/2,B)       at an odd step,
    beta_(n+1)=(beta_n-1)/2          at an allowed even step.

An even child exists exactly when beta_n>1. A coincidence means that only
one parity child is possible, so for B>=3/2 it is an odd transition with
beta_n<=1. The full endpoints then do not move. Therefore

    H_n=1/(m+1+L_n)-1/(m+1+U_n)

has zero loss on every coincidence. Although H_n-H_(n+1) is nonnegative
and telescopes, it cannot pay a positive charge per coincidence. Both initial
endpoints and the original source are necessary in this test; a later source
or a look-ahead modulus does not replace them.

[[theory/spine_potential/paid_excursion/L12976_endpoint_mass_bounded_consumer/_index|L12976 proves the renormalized identity and bounded-class consumer]]:

    Z_n=2^n H_n=p_n beta_n/[(x_n+1)(x_n+1+beta_n)].

The local-loss failure therefore leaves a nonlocal question: can Z_n itself
be bounded for the unchanged original?

## Conditional coverage and the remaining upper estimate

Suppose an actual infinite offset sequence has 0<t_n<=M. For a larger
window B,

    beta_n=t_n+min_(k<=n)(B-t_k) lambda_n/lambda_k.

The exact expansion in
[[theory/spine_potential/paid_excursion/L12965_bounded_offset_expansion/_index|L12965 supplies the uniform lower ratio]]
C_M=(3/4)/(M+3/4). Choosing B>7M/3+1 gives beta_n>1 at every time.
Thus all transitions are free in this larger window, even though the same
word has bounded offsets. A coincidence count cannot cover every bounded
class by itself.

Nevertheless the complete mass satisfies

    Z_n>(4/3)^n/(m+1+B)^2.

A uniform finite C_(m,B) with Z_n<=C_(m,B), on every admitted wholly live
prefix of this original, would contradict this growth and exclude every
bounded-offset survivor, including the forced class and the other bounded
classes. That upper estimate is open.

The first specified price (B+1)^2 is
[[theory/spine_potential/paid_excursion/L12977_quadratic_endpoint_mass_bound/_index|refuted by a wholly live positive source]]:
m=27, B=5, n=24 gives Z_n=8098461/6913>36. Its replacement
[[theory/spine_potential/paid_excursion/L12984_exponential_endpoint_mass_supplier/_index|Z_n<=2^(4B) is an open quantitative supplier]].
The exact finite tests cover 464 specified source/window pairs and every
positive source below 2^20 for B in {3,4,5,6,8,10}, with no failure.
The forced-window test through 22 source bits has maximum Z=1/3 among
its inspected exhaustion continuations. These are finite statements only.

The dependence on B matters. At a finite horizon put
M_n=max_(k<=n)t_k and B_n=ceil(7M_n/3+2). The exponential price would imply

    n log_2(4/3)<4B_n+2 log_2(m+1+B_n).

For fixed m this excludes M_n=o(n), but it leaves linear and faster envelopes.
No implication from arbitrary unbounded offsets to a sublinear envelope is
proved. The expanding formal bursts of L12969 are not ordinary positive
counterexamples, but do rule out assuming such a slow-envelope property
from the offset word alone. Full original-source energy remains the route
that would cover all remaining unbounded survivors.

## Ledger and canonical-tail repairs

[[theory/spine_potential/paid_excursion/L12982_two_unit_coincidence_ledger/_index|The finite two-unit ledger is refuted]]
by m=16174671664230374377: b=64, 18 free transitions before b, 21
coincidences after b and 88 admitted transitions. This source has a
coefficient dip at time 2. The counterexample does not refute a ledger
restricted to wholly live prefixes, a constant greater than two, a
source-dependent constant or an eventual survivor-only estimate. A
fair-coin heuristic is not a proof of unbounded deficits.

The canonical reset chain starts at t=1/4, repeatedly takes odd branches
while t<=1, and then an even branch. Its first six odd-run lengths are
4,5,14,6,4,11. Every iterate at time n has odd numerator and exact denominator
2^(n+2). For an eventually periodic itinerary, bounded-offset expansion makes the
period multiplier greater than one. A bounded forward offset must therefore
be the period map's fixed point, whose reduced denominator divides the odd
integer 3^k-2^ell. This contradicts the exact power of two denominator. Thus the parity word is aperiodic. This does not establish
irrationality of its inverse-Collatz 2-adic source: rational source and
eventual periodicity are not known to be equivalent in this setting.

Finite canonical tails with the partial k=4 branch are admitted by the
same lifting mechanism as
[[theory/spine_potential/paid_excursion/L12972_late_finite_offset_tails/_index|L12972's original-paid finite tails]].
For a finite canonical list k_1,...,k_J, choose terminal offset half of the
canonical terminal offset and pull it backwards through the exact inverse
branches. Each pulled-back value is strictly below its canonical value,
so the partial k=4 branch retains both real endpoints. Prepend a long run
L=8 and the periodic prefix from L12972. The odd lifting parameter for the
first six choices J=1,...,6 is respectively

    33, 865, 36283233, 6881387361, 522277462881, 1980192963273569.

With r=178s, the source is (32*64^r-211)/179, of bit length 6r-2, and
the canonical tail starts at 6r+9. The evidence checks the complete modular
valuation constraints and all pulled-back endpoints in compressed exact
form; it does not allocate or replay these enormous integers letter by letter.
The sources change when J changes. This supplies no fixed infinite original.
The full finite mass test also passes: H_n<=H_0<B/(m+1)^2, and the retained
horizon and bit-length formulas give n-2b+5<0 for windows at most five.
These finite realizers do not refute a source-dependent upper estimate.

## Controls and failure point

For native positive three the reciprocal pole -(m+1) lies outside the
positive offset cylinder. For fixed negative cycles -5 and -17, the fixed
negative rational shadow -211/179, and the corresponding actual signed-three
positive cycles, the natural pole lies inside the tested cylinders. Integrating
across it is invalid. These domains are kept distinct from changing finite
positive integer realizers. Native five uses W=3x+1 and p=5^o; its lower
growth factor is 4/5, so the positive-three contradiction does not transport.

The exact residue identity, zero local charge and inflated-window consumer
are proved at author standing. The upper original-dependent mass bound is
unknown. The quadratic price is false; the exponential replacement is open.
The prospective proof must bound p_n against the unchanged source and both
current endpoint distances. Integrality, nonzero polynomial values, word
counts and exhaustion 2^n>m alone have not supplied that bound. Nonempty
nested open cylinders also do not guarantee a strict infinite admissible point:
their intersection may consist only of an excluded boundary.

[[research/spine_potential/paid_excursion/offset_admission/evidence/_index|The exact endpoint evidence]]
reconstructs the named witnesses, variable-tail family, canonical lifts and
native controls. The separate
[[research/spine_potential/paid_excursion/overlapping_relations/compactness/source_payment/widening_payment|complete energy attempt]]
retains whole-target coverage and its unpaid source-quotient estimate.
