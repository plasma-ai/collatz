---
name: research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection
desc: "Full-determinant source-height selection with minimum and signed rank certificates; ordinary unit-source nonemptiness remains open."
created: 2026-10-28T21:01:12Z
updated: 2026-10-28T23:19:19Z
---

# research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection

[[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/_index|..]]

[[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/controls|controls]]: Exact finite domains, retained and native witnesses, positive and negative controls, and limitations on ordinary unit coverage.

[[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/_index|discrete_corrections/]]: Exact discrete source-clock corrections, complete native obstructions and rank pruning; ordinary unit-source admission remains the missing existence step.

[[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/envelopes|envelopes]]: Source rotation packets, the strict minimum rank consumer, the four-phase return, and the complete native minimum-class obstruction.

[[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/evidence/_index|evidence/]]: Portable exact constructors, complete finite native obstructions, counterexamples, and separate literal and source-bound replays.

[[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/rank_bounds|rank_bounds]]: Exact source-value bounds beyond minima, a complete positive-cover failure, and a signed dyadic repair coupled to full-D selection.

[[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/scope|scope]]: Exact certificate-class distinctions, conditional domain limits, factor overlap, and the failed rounding shortcut.

***

The target is [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526,
the whole positive cycle statement]]. The proposed argument starts with one
globally least hypothetical nontrivial ordinary source, ordered by its
original primitive odd period and then its odd-phase maximum. All results
here are author-recorded; exact finite replay does not confer independent
standing.

The construction selects integer height profiles from actual source data,
joins their residues modulo the whole determinant, and certifies their rank
from source values before decoding a target. It produces literal closed
returns on the retained rational input and on nonleast ordinary controls.
It does not prove the needed nonemptiness on a positive ordinary unit source.

## The complete sketch

1. **Held conditionally.** If L526 fails, well-ordering gives a globally least
   nontrivial ordinary source in (K,M). Its positive odd phases satisfy
   2^e_i x_(i+1)=3x_i+1, including the seam. Multiplication gives
   3^K<2^A<4^K; its complete determinant D=2^A-3^K divides its carry.
2. **Held consumer.** Use the original exponent clock and integer heights h.
   Require v_i=e_i+h_(i+1)-h_i>=1, retain the whole condition D|C_h, and
   decode all odd phases and the seam as below. This is the fixed-height
   form of [[theory/g0_cycles/L10592_closed_source_clock/_index|L10592's
   exact clock consumer]], with rank still separate.
3. **Held rank mechanisms.**
   [[theory/g0_cycles/L10595_rotation_minimum_return/_index|L10595]] gives
   a source-selected region of height profiles with automatic strict maximum
   descent when changed. [[theory/g0_cycles/L10597_signed_source_majorant/_index|L10597]]
   gives signed source-value bounds permitting excursions outside that region.
   Both consume actual source rows. Neither supplies ordinary admission.
4. **[GAP: useful full-D height.]** From Lx=1 over one positive ordinary
   integer source, force a nonrotation power-of-two forcing profile satisfying
   full-D admission and a strict original-rank certificate. The source gives
   its admitted rotation profiles, but no argument here forces another
   useful admitted profile. A finite successful construction is not this
   universal existence statement.
5. **Held conditionally.** A same-count target's primitive period divides K.
   If it is ordinary and nontrivial with smaller primitive period or equal
   period and smaller maximum, it contradicts original leastness. The
   implementation uses the stronger maximum<M bound at every period.
   A unit target of presented slope A/K<2 cannot be the odd fixed point1.
   Never repeat the original source to change the comparison; a shorter
   target may be repeated only for its clock certificate.

The unrestricted supplier on a globally least hypothetical ordinary source
is equivalent to L526 by leastness and vacuity. No strictly weaker keystone
claim is made. The full positive Collatz conjecture implies it, but no
converse to convergence is proved, since divergent orbits are untouched.
The all-integer Finite Cycles Conjecture is a different assertion. No further
recognized open-problem implication is supplied here.

## Exact height admission and literal closure

Allow the controls m*x+b, with odd m>=3 and b, and let Q be the desired odd
denominator bound. For the original word e put

    s_i=sum_(j<i)e_j,   A=sum e_i,   D=2^A-m^K,
    C_h=sum_i m^(K-1-i)2^(s_i+h_i).

A common height shift clears powers of two without changing v or the
target. Assume h>=0 and v>=1. Its rational cycle has

    C(v)=2^(-h_0)C_h,   y_0=b C_h/(D 2^h_0).

Since D is odd and the target formula has odd numerator and denominator,

    D | b Q C_h

is equivalent to Qy_0 being an integer. The literal rows propagate this
to every phase; all Qy_i are odd. Therefore r_i=Q*2^h_i*y_i has exactly
v2(r_i)=h_i and obeys

    2^e_i r_(i+1)=m r_i+bQ2^h_i

also at the seam. There is no frozen-branch valuation inconsistency after
the positive-word and full-D tests. For an ordinary unit original source,
Q=1 and L(r-x)=2^h-1 over the ordinary integers. This is the integrality
interface; prime support, separate factor tests and integer seeds cannot
replace it.

## A source-only residue construction

From actual source values take an actual-value band word c, or the source
if its band path supplies no different center. If c has smaller primitive
period, present c at the original counts (K,A). Integrate

    c=e+Delta H,   min H=0.

For a finite tested radius W use h_i=H_i+W+delta_i, with delta_0=0 and
delta_i in[-W,W] otherwise. Enumerate internally positive profiles on two
consecutive halves, then join their weighted residues modulo

    abs(D)/gcd(abs(D),abs(bQ)).

This modulus is exactly the full determinant condition, including repeated
prime factors. Check both joining exponent inequalities. Exclude original
rotations, and apply a signed source-value bound before reconstructing the
odd target numerators. Literal numerator iteration then checks every
valuation, edge and seam, as well as primitive period and original rank.
The constructor is given a source and bounds, not a desired target word.

The precise radius-one claim is false on
[[theory/g0_cycles/L10596_native_height_obstruction/_index|the native
(17,27) control through347]]. Radius two repairs that input and admits a
signed source-value certificate. No universal fixed-radius bound is claimed.
Rational intermediate bands neither restrict final Q to their own conductor
nor replace the original maximum in the rank test. An ordinary original
source always requires Q=1, even after a nonordinary intermediate band.

## What changed mathematically and what remains

The [[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/scope|certificate-class and domain counterexamples]] prevent a
polynomial reach calculation or rational terminal census from being used as
an all-support impossibility theorem. The
[[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/envelopes|minimum construction]] gives a literal higher-support
return and a rank proof, while the complete native membership failure
prevents that restricted class from being called a supplier. The
[[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/rank_bounds|signed-bound repair]] passes that same failed input
and is coupled to the full-D join. The
[[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/controls|control matrix]] retains the precise finite coverage.

The next mathematical input is an adaptive argument that a positive ordinary
unit source's full-D admitted power-of-two profiles meet this strict rank
region away from rotations, or an ordinary contradiction from their absence.
Neither coefficient representability nor existence of a lower rational
target proves it. The combined constructor has a successful first test, so
this is a live continuation. No different frame or unavailable external
theorem has been shown necessary.
