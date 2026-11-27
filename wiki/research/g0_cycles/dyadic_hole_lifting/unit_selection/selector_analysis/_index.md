---
name: research/g0_cycles/dyadic_hole_lifting/unit_selection/selector_analysis
desc: "Exact-zero classes, conditional rounding and the remaining interblock norm selection problem."
tags: []
sources: []
created: 2026-10-27T07:40:00Z
updated: 2026-10-27T08:08:53Z
---

# research/g0_cycles/dyadic_hole_lifting/unit_selection/selector_analysis

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/_index|..]]

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/selector_analysis/evidence/_index|evidence/]]: Exact replay of L2302 through L2306, literal controls and retained comparison inputs.

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/selector_analysis/phase_pencils|phase_pencils]]: Exact common-phase pencil dynamics and the open interblock norm-packing input.

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/selector_analysis/real_and_norm_windows|real_and_norm_windows]]: Real-small pigeonhole output, exact zeros, norm windows and coefficient-dependent limits.

***

The target is that every positive shortcut-Collatz cycle is trivial. The
literal dyadic return graph gives an equivalent full-cycle formulation;
its uniform acyclicity is still open. The
[[research/g0_cycles/dyadic_hole_lifting/unit_selection/_index|unit-selection sketch]]
seeks an actual nonzero integer-coefficient value of two-prime norm below
one on a hypothetical nontrivial integer cycle. Such a value would be
impossible. The open task is to produce it from the complete literal orbit,
without assuming the orbit has a proper rational denominator.

## Argument and standing

1. **Held:** oddpart conjugacy and scale lifting retain every integer vertex,
   literal hole and full return. They reduce the target to uniform elimination
   of all nontrivial literal hole-return cycles, including arbitrary periods
   and exponents. A finite graph census supplies no uniform induction.
2. **Held:** for $z\ne0$, $N(z)=|z||z|_2|z|_3$ is at least one on an integer
   value. Primitive annular vectors satisfy both coefficient sum and weighted
   sum zero. Exact zeros are excluded from norm certificates.
3. **Open:** the original bounded pair-plus-triangle supplier, with a
   same-height pair, one canonical triangle sharing a label, and nonzero
   integer multipliers of magnitude at most three. The original annulus and
   actual coefficient gcd remain part of the assertion. Held examples W1
   through W4, P and C have explicit successes.
4. **Open, distinct:** the full original-family supplier: either a strict
   member among all ordinary pairs and original canonical triangles, or two
   nonzero members with distinct norms less than two apart. Its actual unit
   difference gives a strict value. Arbitrary-unit two-member existence,
   iterated two-register arithmetic and ideal minimum are different assertions.
5. **False:** real-small nonvanishing on every proper rational source
   ([[theory/g0_cycles/L2302_real_small_selector/_index|L2302]]), all-phase
   adjacent-edge pencils without an ordinary-pair alternative
   ([[theory/g0_cycles/L2305_phase_pencil_supplier/_index|L2305]]), and
   single canonical triangles over every common phase, even with ordinary
   pairs ([[theory/g0_cycles/L2306_moving_annulus_triangle_supplier/_index|L2306]]).
6. **Held, conditional:** exact-zero classes have the formula in
   [[theory/g0_cycles/L2303_zero_class_kernel/_index|L2303]]. Proper rational
   sources with $11$ and an exponent two or three have the unbounded-coefficient
   five-label construction of
   [[theory/g0_cycles/L2304_five_label_rounding/_index|L2304]]. It returns
   zero when $d=1$, so it is not the missing integer exclusion.
7. **Open repair:** retain all ordinary pairs in the full common-phase pencil
   supplier. C is repaired by a strict pair; the pair-filtered source F has an
   actual four-label common-phase gap certificate. Same-one-run pencil values
   cannot supply the missing estimate when their adjacent pair is nonstrict.
   The remaining interaction is between different temporal blocks.

The unrestricted rational zero-sum supplier would imply both the integer
target and absence of proper rational immune cycles. A statement that assumes
$d>1$, or merely produces an ideal minimum $1/d$, does not address the
integer case. No selector here has been shown strictly weaker than the target.

## The remaining input

For $y=x+1$, exponent-one blocks obey $y_{s+t}=(3/2)^t y_s$. A pencil
anchored at $i$ and using another block has the exact form

$$
T_k=r(3/2)^t y_s-(1+r/2)y_i,
$$

where the single common boundary fixes the dyadic weight $r$. What is missing
is a bound on the distinct normalized values of these coupled block forms
that uses positivity, full cyclic closure and the literal $3x+1$ forcing.
Nonstrict ordinary pairs do not currently provide such a bound. The adjacent
gcd identity gives an ideal, not a strict selected value on $d=1$.

The next attack is to use the exact boundary forcing between blocks to
control these distinct classes while retaining all ordinary-pair and original
canonical alternatives. Its first tests are already meaningful: W1 through
W4, P, C, the pair-filtered source F, the non-formal-zero family and all four
integer controls. This is a concrete open continuation, not a claim that
positivity alone proves selection.

## Reading the retained work

- [[research/g0_cycles/dyadic_hole_lifting/unit_selection/selector_analysis/real_and_norm_windows|Real and norm windows]]
  separates real-small pigeonhole output, exact zeros and congruence-conditioned
  norm windows, including coefficient bounds and their failures.
- [[research/g0_cycles/dyadic_hole_lifting/unit_selection/selector_analysis/phase_pencils|Phase pencils]]
  gives exact phase and temporal recurrences, distinct supplier scopes and
  the same-run spacing obstruction.
- [[theory/g0_cycles/L2303_zero_class_kernel/_proof|The rule-quotient proof]]
  records non-formal exact zeros and the correct signed comparison.
- [[research/g0_cycles/dyadic_hole_lifting/unit_selection/selector_analysis/evidence/_index|Executable evidence]]
  reconstructs all retained words and finite witnesses without disposable
  search output. Every result has author-recorded standing only.
