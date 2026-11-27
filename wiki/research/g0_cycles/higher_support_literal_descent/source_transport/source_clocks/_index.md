---
name: research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks
desc: "Closed source clocks and full-determinant height selection with source-value rank certificates; the ordinary unit supplier remains open."
created: 2026-10-28T18:42:29Z
updated: 2026-10-28T21:01:12Z
---

# research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks

[[research/g0_cycles/higher_support_literal_descent/source_transport/_index|..]]

[[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/admission|admission]]: Full-determinant arithmetic, repeated-factor overlap, actual-arc admission, and affine reach without a return selector.

[[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/alternatives|alternatives]]: Exact failures of closed convex transport and common scalar rounding, with their successful controls and clock repair.

[[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/controls|controls]]: Ordinary and rational controls for closed clocks, dyadic intermediate repair, and composition against the original conductor and rank.

[[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/evidence/_index|evidence/]]: Exact source-clock certificates, native controls, full-determinant counterexamples, and bounded repairs.

[[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/_index|height_selection/]]: Full-determinant source-height selection with minimum and signed rank certificates; ordinary unit-source nonemptiness remains open.

***

The target is [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|the whole positive cycle statement]].
All mathematics here is author-recorded, with exact finite replay and no
independent promotion. The construction obtains a changed literal return
from actual source data; it does not yet force an ordinary return on a
hypothetical positive unit source.

## Whole-proof sketch and the missing input

1. If L526 fails, choose a globally least nontrivial positive ordinary
   source by (primitive odd period K, odd-phase maximum M). Every odd
   phase exceeds one, and multiplying its literal rows gives
   3^K<2^A<4^K. Its complete odd determinant D=2^A-3^K divides C(w).
2. The [[research/g0_cycles/higher_support_literal_descent/source_transport/source_value_lifts/_index|actual-value band construction]]
   gives rational intermediate returns with smaller maximum, positive
   exponents, and a finite path to a nonordinary mechanical endpoint.
   No intermediate ordinary admission is presumed.
3. [[theory/g0_cycles/L10592_closed_source_clock/_index|The exact clock consumer]]
   uses the source exponents as a clock and the current state's odd part
   to determine forcing. A positive closed clock gives all target rows,
   the seam, and a conductor dividing the selected odd modulus Q.
   For an ordinary original source choose Q=1, including after a rational
   band intermediate. The target primitive period divides the current
   clock length, which does not exceed the original K.
4. **[GAP 1: full-determinant supplier.]** Use actual values and Lx=1
   to force a nonrotation closed clock with Q=1, a nontrivial target,
   and rank below the original (K,M). The
   [[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/_index|height-selection construction]]
   joins weighted residues of complete positive exponent profiles modulo
   the full determinant. Rotation minima supply automatic rational rank
   descent; signed source-value majorants allow certified excursions beyond
   that class. Both constructions have exact failed controls and tested
   repairs. Neither forces a useful ordinary branch from a unit source.
   The bounded root windows and height radii are finite tests, not
   universal bounds. Dyadic intermediates may be cleared by a common
   power of two. Rational intermediate conductors do not constrain Q.
5. Any such target contradicts leastness. Same-count coprime totals
   force primitive period K, so their rank drop must be by maximum.
   Noncoprime totals also permit smaller period. The source is never
   repeated to weaken the rank comparison. The finite implementation
   imposes the stronger guard max(target)<M even when period drops.

The strongest tested construction is a band-centered full-D height join
with a signed source-value rank certificate before target decoding. Final
admission and rank are measured against the original source. It replaces
a transient search by a closed circuit and repairs the native radius-one
and positive-cover failures at counts(17,27).
[[theory/g0_cycles/L10593_four_phase_closed_return/_index|The original four-phase witness]]
has primitive period fifteen, cancels 186793, and lowers the maximum to
1853/13. Its conductor remains thirteen. The
[[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/controls|ordinary control repairs]]
include 5x+1 through 13 to the cycle through 17, and offset-281 to smaller
ordinary returns. Terminal controls retain their obstruction.

[[theory/g0_cycles/L10598_four_phase_minimum_return/_index|A source-selected
minimum gives another four-original-phase certificate]], now for a closed
primitive five-cycle. It also retains conductor13. The
[[theory/g0_cycles/L10596_native_height_obstruction/_index|complete native
counterexample]] excludes all shifted rotation minima on its specific
forcing-five source; the signed repair lies outside that class. No unit
cycle exclusion is inferred from these native or rational examples.

## Exact branch form of the supplier

For a fixed complete height profile h, put s_i=sum_(j<i)e_j and

    C_h = sum_i m^(K-1-i)2^(s_i+h_i).

The affine return of this branch is

    r_K = (m^K r_0+bQ C_h)/2^A,
    r_0 = bQ C_h/(2^A-m^K)  at a fixed point.

After clearing only powers of two, the odd determinant must divide the
numerator at every prime power. In addition, the proposed fixed point
must follow the very valuation profile h used to derive the branch.
An integral fixed point of an inconsistent branch is not a return.
Positivity, nonrotation and original rank remain separate requirements.

For explicitly chosen integer heights with v=e+Delta h>=1, the
[[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/_index|fixed-height proof]]
shows that full-D admission already gives odd Q-scaled target phases and
the exact proposed valuations: C(v)=2^(-h_0)C_h. This removes branch
inconsistency for that construction while leaving usefulness open.

The ordinary source gives one admitted branch, namely its own cycle.
Neither full-determinant arithmetic nor a sign change of the return
residual forces a second useful branch. For word122, multiplier3,
b=Q=1, adjacent trial roots give

    6 -> 6,10,8 -> 8,       residual +2;
    7 -> 7,11,17/2 -> 13/2, residual -1/2.

Their branch fixed points are 94/5 and 19/5, inadmissible for Q=1.
On the ordinary 5x+1 source115, roots20 and21 have residuals3/4
and-3/16, but the corresponding branch fixed points52 and13 decode
the original source cycle. Thus a discrete intermediate-value argument
fails even at a full-determinant ordinary control. The successful
height profile (0,0,2) instead gives C_h=51,D=3,r_0=17.

On the retained word the successful Q=13 profile has C_h=24469883
=131*186793 and D=13*186793. This cancels precisely the required
factor for Q=13; it does not establish Q=1 admission.

## What the source geometry supplies

For two positive cycles x,y at the same counts, with b>0, and compatible
heights h, define R_i=2^h_i y_i/x_i and rho=2^A/m^K>1. Dividing their
incident rows gives

    R_(i+1)/R_i = (1+b/(m y_i))/(1+b/(m x_i)).

The full product of either family of factors is rho. Each proper arc
product is strictly between1 andrho, so max R_i/min R_i<rho.
For a one-phase return the ratio is1<rho directly. This gives a relative
profile bound, not an absolute height or a universal width-two/four
window: scaling every r_i by a power of two preserves the target.
For b<0 with all rows positive the corresponding bound uses rho^(-1).

The tested next input is to select a complete, valuation-consistent branch
using the original integer source and cumulative band relations, forcing
the full determinant while retaining a proved original-rank comparison.
The exact branch method passes both successful controls and the retained
primitive example, but its nonemptiness on a positive ordinary unit source
is open. No external input or change of frame has been shown necessary.

## Scope of the obstruction and relation to known problems

The unrestricted lower-rank supplier on a globally least hypothetical
nontrivial ordinary source is equivalent to L526: it implies a contradiction
by leastness, and L526 makes its premise empty. This is not a claim of a
strictly weaker keystone. The same-count universal maximum-descent assertion
in a fixed coprime finite slice is equivalent to that slice's emptiness.
That equivalence is not a theorem forbidding source-conditioned selection,
induction, or use of global leastness. No implication from the coprime part
alone to every noncoprime case is proved.

The full positive Collatz conjecture implies L526 and hence the unrestricted
supplier. The reverse implication to convergence is not claimed: divergent
orbits are untouched. Published context is Jeffrey C. Lagarias, *The set of
rational cycles for the 3x+1 problem*, Acta Arithmetica 56(1) (1990), 33–53,
DOI10.4064/aa-56-1-33-53, introduction and Theorem2.1. The rational-cycle
formula used here is re-derived from the rows; no unproved external result
is imported. No further recognized open-problem implication is known here.
The all-integer Finite Cycles Conjecture is not identified with L526.

The [[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/admission|arithmetic qualifications]]
retain repeated-factor ramification, actual-arc admission and the limits of
unrestricted affine reach. The
[[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/alternatives|tested alternatives]]
record exact failures of narrower mechanisms and their repairs. These
failures do not refute the intended positive ordinary unit supplier.
