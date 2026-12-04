---
name: research/models_computation/constructive_cycle_residuals
desc: "A constructive residual sketch with literal coefficient bounds; the unresolved condition is exact noncollision on positive integer cycles."
tags: []
sources: []
created: 2026-10-26T21:06:12Z
updated: 2026-10-29T16:07:52Z
---

# research/models_computation/constructive_cycle_residuals

[[research/models_computation/_index|..]]

[[research/models_computation/constructive_cycle_residuals/carries|carries]]: Synchronized base-three carries encode the exact collision gap; specified short-range monotone potentials fail.

[[research/models_computation/constructive_cycle_residuals/evidence/_index|evidence/]]: Re-runnable exact tests of literal residual coefficients, a finite word cell, native controls, fixed large witnesses, and reset obstructions.

[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/_index|nonlocal_energy/]]: Complete-source energy residuals, exact zero fibres, source-dependent selection tests, and the unresolved ordinary-cycle case.

[[research/models_computation/constructive_cycle_residuals/periodic_comparisons/_index|periodic_comparisons/]]: Exact periodic comparisons, complete witnesses and source-prefix fibres retain the ordinary-source forcing gap.

[[research/models_computation/constructive_cycle_residuals/selection_failures|selection_failures]]: Exact guard and escape obstructions, their repairs, and the scope left open by conditional residual completeness.

[[research/models_computation/constructive_cycle_residuals/whole_word_reachability|whole_word_reachability]]: Synchronized carry reachability with the original conductor, exact height, tested suppliers, and the unresolved prescribed-class nonvanishing step.

***

The target is exclusion of every nonterminal positive integer Collatz
cycle. The proposed mechanism selects a small residual from the full
rotation and block-quotient list of one cyclic word. Its elementary
constructor is now explicit, but its nonzero condition is equivalent to
the target. No cycle-exclusion proof or separating arithmetic hypothesis
is claimed.

The
[[research/models_computation/odd_coset_residuals/_index|odd-coset analysis]]
supplies the motivation and the failed concentration import.
[[theory/models_computation/L5461_one_block_concentration_failure/_index|L5461 rules out a uniform inverse-polynomial concentration premise]],
even after block quotients are included. That does not preclude a
constructive certificate on a dilute list: its one-block family is among
the calibrations below.

## Whole-target sketch

1. **Held.** Encode a hypothetical nonterminal positive integer cycle by
   a primitive exponent word \(w\ne(2)\), with positive full
   conductor \(D=2^A-3^K\). All rotations \(x_i=\rho_i/D\)
   and maximal-block quotients \(q_s=(x_s+1)/2^{k_s}\) are positive
   odd integers. Keeping this one cycle's coordinates is the integrality
   input; a collection of rational-word calibrations is not a replacement.
2. **Held.** A nonzero even-sum integer coefficient vector of real
   magnitude below two contradicts that integrality.
   [[theory/models_computation/L5460_unit_shift_odd_residual/_index|L5460 also converts it to an odd residual below one with explicit cost]].
3. **Held, but incomplete as a supplier.** Put
   \(W=\max_i x_i-\min_i x_i\) and let \(L_*\) be the least
   nonnegative integer with \(2\cdot3^{L_*}>W\). Either a
   preceding factor of length \(L_*\) repeats at distinct positions,
   or all such factors are distinct. For a primitive word, repetition
   gives a nonzero difference divisible by \(2\cdot3^{L_*}\)
   in full-numerator arithmetic, smaller than that threshold in real
   size. It is an exclusion certificate. This exact covering is a
   repeat/unique-factor split; it proves no concentration premise.
4. **Held conditionally, with a quantitative construction.**
   [[theory/models_computation/L5530_literal_rounding_residual/_index|L5530 rounds any coordinate modulo a power of three and compiles the divided residual into at most four literal coordinates]].
   Its mass is explicitly bounded, and at the maximum rotation \(X\)
   it is at most \(3(3X/2)^{\log_3 6}+11\). Exact zero is
   rejected. The same constructor works on either branch of step 3.
5. **[GAP 1: equivalent to the target.]** Prove the rounded residual
   nonzero on every nonterminal positive primitive word. A collision
   at even one coordinate is equivalent to every rotation being an
   integer. Thus this gap cannot be assumed as a weaker selection lemma.
   The [carry analysis](carries.md) attacks it; its tested local
   monotone-potential repairs are refuted.
6. **Held conditional on step 5.** The output of step 4 contradicts
   step 1 by step 2. Without step 5 the argument stops.

The coefficient construction removes an unbounded search and a division
interface gap. It does not remove the arithmetic integer-cycle case.
The [selection failures](selection_failures.md) record the exact limits
of the attempted repairs. No specific tested repair of GAP 1 is retained
as a live supplier.

## Exact calibrations and controls

The [evidence](evidence/_index.md) reconstructs the full words and checks
literal integer vectors. The basic examples are

\[
w=(1,2,2):\quad (x_0,x_1,x_2)=(23,37,29)/5,
\qquad x_2-x_0=6/5,
\]

with odd conversion \(-x_2-2x_0+2x_1=-1/5\), and

\[
w=(1,1,3):\quad (x_0,x_1,x_2)=(19,31,49)/5,
\qquad q_0=3/5,\quad q_0-1=-2/5.
\]

The same algorithm passes both interleaved three-block words
\((1,2,1,2,1,3)\) and \((1,1,2,1,1,4,1,1,3)\), all 41
increment-one members of the L5461 family with lengths 2 through 100,
and the 2883 positive-conductor words on \(\{1,2,3\}\) of length
at most seven. In the latter finite cell only the seven terminal
repetitions collide. These finite checks do not alter L1060's qualified
L328 premise for its uniform one-block result.

A retained primitive word of length 190537 and weight 301994 has the
explicit residual

\[
z=-401606x_0+1408713q_{14}-1458202x_2+2187303x_1,
\qquad 0<z<2,
\]

of coefficient mass 5455824. Here \(q_{14}=(x_{14}+1)/64\),
\(t=14\), and the odd representative is 4109099. Its odd conversion

\[
1-z=401606x_0-1408713q_{14}+1458204x_2-2187306x_1
\]

has mass 5455829 and lies strictly between zero and one. The full
numerators prove the inequalities; decimal displays are unnecessary.
The evidence also retains a four-coordinate mass-980 witness on the
306-letter counterexample to the refuted statement L1057. Its word is
an input; the refuted claim is not a premise. Neither example is an
integer cycle.

For \(3x-1\), use the complete native cycles through 5 and 17, with
words \((1,2)\) and \((1,1,1,2,1,1,4)\). For \(5x+1\),
use the cycles through 13 and 17, with words \((1,1,5)\) and
\((1,3,3)\). Every rotation and native block quotient collides in
the rounding test. Their nonzero even-sum gaps are at least two. The
literal unit and rounding do not distinguish these controls; a future
supplier needs an additional \(3x+1\) noncollision argument.

## Relation to other residual interfaces

[[theory/models_computation/L5532_seeded_ternary_reset/_index|L5532 supplies a finite ternary reset from a nonintegral correction]],
with a numerator-dependent bound. It is another conditional construction,
not an arithmetic escape proof for integral seeds. L1118's qualified
fixed-modulus auxiliary completeness theorem is a comparison for this
construction/strictness distinction, not a premise of the elementary
construction here.

The
[[research/models_computation/constructive_cycle_residuals/whole_word_reachability|whole-word carry reachability argument retains the original conductor, synchronized time, and exact height]].
It supplies a sharp counterexample to overshoot at the physical height and
proves a one-extra-digit alternative that still permits integer collision.
Its exact local, height-rank, and shifted-valuation obstructions state the
tested scope; prescribed initial-class nonvanishing remains open.

The
[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/_index|complete-source energy argument]]
constructs literal even-sum residuals from strict overlap of weighted
fixed-point intervals and unequal fixed points. It supplies uniform mixed-block
and finite-graph families, with exact coefficient costs. Its selection tests
also show why unrestricted odd weights recover the gcd criterion, why a common
geometric scale can fail at every height, and why a fixed finite graph cannot
cover all thin words. A universal selector on the ordinary integral fibre
remains open.

The [[research/models_computation/constructive_cycle_residuals/periodic_comparisons/_index|periodic comparison construction provides an exact inverse catalogue and literal witnesses]].
Its source-prefix fibres and recentering counterexamples retain the
ordinary-source forcing gap and do not justify a general nonlocal barrier.
