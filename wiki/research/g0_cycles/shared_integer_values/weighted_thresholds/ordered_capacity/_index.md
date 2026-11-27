---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity
desc: Ordered transported residue capacities separate independent window shadows; their height-dependent strict sign remains open.
tags: []
sources: []
created: 2026-10-28T04:46:39Z
updated: 2026-10-28T09:45:22Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity

[[research/g0_cycles/shared_integer_values/weighted_thresholds/_index|..]]

[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/evidence/_index|evidence/]]: Exact reconstruction of anchored packing separation, ordered rank inversions, fixed-depth shadows, growing-depth tests and literal controls.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/_index|gain_bounds/]]: Exact shifted gains, record dependence, and literal ordinary-source bounds isolate the remaining arithmetic cost of repeated ascents.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/record_zones/_index|record_zones/]]: Exact rows distinguish flat integrality from steep excursions; global rank-cut tests and literal-path gluing expose the remaining unit-specific gap.

***

The target is to exclude one connected positive integer matching
$2^{e_i}y_{i+1}=3y_i+1$, with distinct odd values greater than one.
Every proposed exclusion must retain the literal unit and the same
integer at its two incidences. The construction here places one
integer in each transported residue cylinder, then couples the
choices by the actual rank order. Its strict sign is an open input.

The end-to-end sketch is:

1. A hypothetical ordinary cycle has a homogeneous record phase and
   the strict bound $y_0<H=K/[3(1-3^K/2^E)]$.
2. Every literal prefix transports this interval; every two-sided
   exponent window supplies a dyadic and ternary CRT class on the
   same integer. The actual cycle supplies a feasible ordered list.
3. [[theory/g0_cycles/L2623_ordered_transport_capacity/_index|L2623
   proves that the rank-greedy list exactly decides these constraints]].
   A failed upper endpoint is a nonlinear cut certificate. Separate
   nonempty cylinders are insufficient, as the two exact inversions show.
4. **Open strictness.** Take $B=\lceil\log_2 H\rceil+2$ and intersect
   all windows of total depth at most $B$ at each phase. This is its
   cylinder with $f=h=B-1$. The sufficient supplier
   [[theory/g0_cycles/L2625_height_budget_ordered_exclusion/_index|L2625]]
   asserts failure of the ordered list at some record rotation.
5. [[theory/g0_cycles/L2626_exact_row_zones/_index|L2626 classifies the exact rows forced by the height budget]].
   When every row is forced, feasibility is exactly integrality of the
   rational cycle. Otherwise a feasible assignment supplies an ordinary
   prefix with gain greater than $4H^{\log_2 3}$. Neither case is excluded
   universally. [[theory/g0_cycles/L10315_shifted_gain_record_bounds/_index|L10315 sharpens the criterion to the exact shifted gain]],
   requiring a later gain above $6H^{2\log_2 3-1}$ on one ordinary
   source. The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/_index|gain-bound sketch]]
   states the separate open inputs, restricted ascent bounds, reset
   counterexamples and their precise implication directions.
6. A strictness proof in step 4 contradicts the actual ordered integer cycle and
   proves the target. The supplier has a larger rational domain and
   is not known equivalent to the target or strictly weaker than it.

The mechanism uses all transported intervals and the global order,
rather than a finite-window additive potential or independent edge
moments. Its feasibility is still a relaxation of literal shared-row
closure. The exact overlap lemma in L2623 identifies that remaining
condition: row defects are multiples of their cylinder moduli, and a
strict size bound forces a row to vanish.

## What the tests decide

[[theory/g0_cycles/L2622_anchored_capacity_separation/_index|L2622
separates anchored counts from pairwise spacing]]: six positive rational
unit cycles satisfy all pair $(2,3)$-core inequalities but fail anchored
integer capacities. Pairwise packing therefore does not classify this
frame's integrality inputs.

The retained `patch306` and `bridge1277` words have separately inhabited
cylinders at depths $(5,5)$ and $(10,10)$, respectively. Ordering them
is impossible. This strengthens independent window tests without
contradicting their recorded scope.

[[theory/g0_cycles/L2624_fixed_depth_ordered_shadows/_index|L2624
obstructs every source-independent depth]] with an infinite two-run
family. Its explicit $15601$-letter example passes ordered depth
$(5,5)$ and the tested original rank floors, yet its selected integers
fail $11121$ literal rows. The current and successor interval areas
are strict, so it does not refute L2610.

The eleven retained hard words and 75 distinct additional bridge words
all fail already the balanced test $f=\lfloor B/2\rfloor$, $h=B-f$.
The eleven also have their full joint-budget rejection checked directly.
Balanced rejection implies joint-budget rejection by nesting. These
bounded tests supply no probability, exhaustion or universal conclusion.
Their exact input words, not floating selection scores, are retained
with the [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/evidence/_index|reproducible evidence]].

## The remaining large-gain case

The direct repair that would force every row by modulus size meets an
exact obstruction. In L2624's family $H$ is linear in $K$, but the
largest homogeneous prefix gain is exponential. Logarithmic-depth
binary moduli have only polynomial size in $H$. The displayed sufficient
row bounds therefore cannot all hold on the rational domain.

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/record_zones/rank_cuts|exact rank-cut tests]]
leave the large-gain question open. Their monotone gap bounds admit
specified noninteger sources; the two least-residue scalar moments can
vanish together even on a flat word. These failures cover those particular
families, not arbitrary source-conditioned nonlinear cuts.

[[theory/g0_cycles/L2629_literal_path_gluing/_index|L2629 gives a competing conditional construction]]
of a rational word whose ordered assignment survives the full height budget.
It preserves two literal paths from the same integer and changes only a
short high seam. Two exact multiplier-five examples satisfy its hypotheses
at a unique record phase. Multiplier-three height, collision and spacing
inputs are still missing. Independent fillings and fixed-depth shadows do
not test this assertion. If a multiplier-three counterword is constructed,
any restriction of the supplier must state its additional necessary
ordinary-source condition explicitly.

Selecting a depth after assuming a noninteger denominator is not this
supplier. If $y_0=N/q<H$ in lowest terms and $q>1$, any dyadic modulus
larger than $qH$ detects it: a candidate integer $p\in[1,H)$ would give
a nonzero $N-qp$ of absolute value below $qH$, divisible by that larger
modulus. No bound polynomial in $H$ for the required denominator-sized
modulus is established. Full common-anchor equality returns L2588's
exact closure condition; it does not construct a strict inequality.

## Native-graph comparison and ancillary failures

[[theory/g0_cycles/L2621_native_dual_equivalence/_index|L2621
identifies the restricted native graph supplier with the whole cycle
question]]. Below $4d$ all graph carries are nonnegative; nonnative
cycles have sharp positive cost, whereas native cycles are the exact
obstruction to a $U<2$ potential. The explicit multiplier in that
proof does not construct a uniform potential without native absence.
The full sharp supplier L2618 remains open, including its larger-maxima
mixed-carry cases.

For a segment of length $n$ and sum $s$ the exact identity is

$$
s-n\log_2 3=\log_2(y_{\rm start}/y_{\rm end})
 +\sum\log_2(1+1/(3y_j)).
$$

With minimum $a$ and logarithmic spread $w$, the discrepancy is at
most $w+n/(3a\ln2)$. A fixed-width entropy estimate cannot discard
the growing unit term. A finite floating strip calculation also does
not supply a uniform prefactor or an all-phase infinite-tail bound.
No spread-$2.16$ exclusion is established by such a calculation.

Prime factors of $D=2^E-3^K$ provide a further exact collapse rather
than independent numerator information. For $p^r\mid D$ the unrolled
numerators obey $N_i\equiv3^i2^{-S_i}N_0\pmod {p^r}$, so their
valuations at such a prime are all the same. An independent
nonvanishing criterion for $N_0$ is missing.

Context complexity alone also requires an arithmetic input. The binary
width-eleven graph with edges of weights six or seven, plus the rotation
orbit of `00011111111`, has an Euler circuit producing a word with
$K=803,E=1273$ and 803 distinct cyclic length-eleven factors. Its unit
cycle is simple and positive. Thus repeated long contexts cannot be
assumed for an arbitrary positive rational word. The retained binary
word of L2184 has $K=306,E=485$, satisfies all pair core inequalities,
and has minimum strictly between $3152$ and $3153$, below $K^2$.
Pair packing alone does not force that quadratic minimum bound.

A different finite test follows each odd integer from 3 through 199999
to its first strict homogeneous contraction, $2^{S_n}>3^n$. Every
tested endpoint is below its start. Extending this to all odd starts
would be a stopping-time input, not a consequence of the threshold
identities; neither finiteness nor descent is proved here outside the
tested range. These ancillary tests are retained to delimit the
failed suppliers, not offered as additional universal premises.

The sign and multiplier controls retain their literal rows in every
test. Negative forcing violates the contracting positive-height
hypothesis; multiplier five changes both incoming residues and
the rise rule; offsets five and 59 change the unit arithmetic.
Their unit normalizations lose integer occupancy. The trivial source
is outside the nontrivial domain. No successful control is excluded.
