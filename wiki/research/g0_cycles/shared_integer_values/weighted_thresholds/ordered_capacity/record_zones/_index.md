---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/record_zones
desc: Exact rows distinguish flat integrality from steep excursions; global rank-cut tests and literal-path gluing expose the remaining unit-specific gap.
tags: []
sources: []
created: 2026-10-28T06:45:00Z
updated: 2026-10-28T09:45:22Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/record_zones

[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/_index|..]]

[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/record_zones/evidence/_index|evidence/]]: Exact reconstruction of row zones, adaptive-depth failures, scalar counterexamples, rank identities, and literal forward/inverse gluing with separate arithmetic checks.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/record_zones/gluing|gluing]]: First-collision geometry alone misses cylinder capacity; inverse exponent completion and a fixed-period seam shift give exact multiplier-five controls.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/record_zones/rank_cuts|rank_cuts]]: Exact global rank cuts give a positive connected-cycle identity, but their monotone odd-gap bounds also admit explicit noninteger unit cycles.

***

The target is to exclude one nontrivial connected positive integer matching
$2^{e_i}y_{i+1}=3y_i+1$. At a chosen homogeneous record phase put
$\rho=3^K/2^E$, $H=K/[3(1-\rho)]$ and $B=\lceil\log_2H\rceil+2$.
The same actual integer at each pair of incidences must occupy its joint
outgoing and incoming residue cylinder, its transported interval, and its
place in the global rank order. The uniform exclusion is open.

## Whole argument and its gaps

1. Every hypothetical nontrivial ordinary cycle supplies distinct odd values
   greater than one, a record phase, and $1<y_0<H$. Literal prefixes
   transport this source bound to all phase intervals.
2. [[theory/g0_cycles/L2623_ordered_transport_capacity/_index|L2623 gives the exact ordered feasibility test]]
   at any positive depths. The source's integer values are a feasible list.
   [[theory/g0_cycles/L2625_height_budget_ordered_exclusion/_index|L2625 asks for rejection at some record rotation]]
   at depths $B-1,B-1$ on a larger rational domain. It would suffice for
   the target; equivalence is not established.
3. [[theory/g0_cycles/L2626_exact_row_zones/_index|L2626 forces every row whose modulus exceeds its strict defect bound]].
   The closing row and every row with $u_i\le4H^{\log_2 3}$ are forced.
   A word with all rows forced is called flat at this record rotation;
   any other is steep. The rotation is part of the data.
4. **Flat gap F.** Feasibility on a flat word is exactly integrality of its
   rational cycle. This does not exclude that integrality.
   [[theory/g0_cycles/L2627_forced_window_injectivity/_index|L2627 excludes the stated low-complexity subfamily]]:
   under its explicit height hypotheses, forced integer phases have distinct
   two-sided windows, so sufficiently long mechanical words are impossible.
   Arbitrary high-complexity flat words remain untreated.
5. **Steep gap S.** A feasible list starts with one ordinary integer below
   $H$. [[theory/g0_cycles/L10315_shifted_gain_record_bounds/_index|L10315 expresses its first unforced row using the gain after the outgoing window]]:
   the same source follows a literal prefix with gain above
   $6H^{2\log_2 3-1}$. The corresponding uniform ordinary source bound
   is open. For the target alone it suffices that every putative integer
   cycle has some flat record. This does not by itself exclude every
   noninteger rational word with a feasible assignment.
6. F together with that uniform excursion bound implies L2625 and hence the
   target. F together with absence of steep integer cycles also proves the
   target directly. No converse from L2625 to an ordinary excursion bound is
   established. No strictly weaker keystone status is asserted for these gaps.
7. The flat scalar supplier has an exact joint-zero counterexample in
   [[theory/g0_cycles/L2628_least_residue_scalar_nonvanishing/_index|L2628]].
   The valid [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/record_zones/rank_cuts|global rank-cut identity]]
   has no universal integer-lattice slack: specified noninteger sources pass
   every lower bound obtained from monotone rank weights and odd gap size.
8. **Gluing gap Q.** [[theory/g0_cycles/L2629_literal_path_gluing/_index|L2629 constructs a feasible seam under explicit quantitative hypotheses]].
   It joins two literal paths at the same ordinary source and rounds only
   $2B-3$ high seam vertices. Its full-height multiplier-five examples have
   a unique record phase, so they test the complete record-phase quantifier.
   Supplying analogous height, collision and spacing hypotheses at multiplier
   three remains open. The construction does not give a uniform converse to
   the excursion implication.

The parallel native graph reduction L2621 remains equivalent to the whole
ordinary cycle target at its stated scope; no uniform native potential is
supplied here. L2610 and L2611 remain open. A proof that rejects only words
already assumed noninteger omits the integer case and cannot settle the
target without an additional argument.

## What the finite tests establish

Among eleven retained hard words and 75 retained additional bridge words,
seven are flat and 79 steep. The seven flat rejections follow from their
noninteger fixed points. On every steep example the literal forward pattern
forced from the record has no positive odd representative below $H$.
The joint record-zone modulus is greater than $2^{164}H$ on all 79; the
minimum ratio is less than $2^{165}$. Thus these full-depth rejections need
no rank argument. They are finite certificates, not an exhaustive domain.

Order is independently useful below that depth. There are pure rank failures
with every cylinder inhabited: `patch306` at equal depths 5, 6 and 7;
`bridge1277` at depth 10; `pack0` at depth 3; and `pack5` at depth 5.
The words have their exact homes in the parent evidence assets.

Two natural adaptive rules do not give universal noninteger rejection.
Among the ten core words used for the depth sweep, the largest equal depth
with no size-forced row admits ordered assignments on `coarse37` at 1,
`bridge1277` at 5, and `pack2`, `pack3` at 3. The largest equal depth with
every cylinder inhabited admits assignments on `coarse37` at 1, `pack1` at
2, `pack2`, `pack3` at 3, `pack4` at 4, and `two306` at 4. The first depth
with any forced row also admits `bridge1277` at 6. These counterexamples
refute those rules, not arbitrary word-adaptive depth constructions.

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/record_zones/evidence/_index|evidence entry point]]
reconstructs the finite claims, the scalar examples, both gluing witnesses,
and all ten literal controls. No floating scan is a premise of the sketch.

## Scope and the next mathematical input

Flat equivalence shows exactly what the height-depth relaxation fails to
supply there: a unit-specific reason that an actual rational fixed point is
not an integer. It does not prohibit a stronger nonlinear functional on the
whole source. The failed scalar moments and monotone rank-gap bounds cover
only their explicitly constructed families, not all weighted thresholds.

The fixed-coefficient gluing construction preserves literal anchors while
moving a high seam. Its multiplier-three input must first pass the actual
source-gain threshold, then meet collision and capacity conditions.
The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/_index|ordinary-source analysis excludes ten anchors, including 31, at every height and seam]],
using their complete trajectories. It also proves restricted ascent bounds
and identifies the remaining original-source cost of repeated resets.
These exclusions leave the conditional gluing construction open for other
sources and leave the flat integer-cycle gap open.

The negative-sign controls violate contraction. Multiplier five changes the
row coefficient and the incoming prime-power modulus. Offsets five and 59
change the literal forcing and height; unit normalization loses their
integer lattice. The trivial source lies outside the nontrivial domain.
Every positive-forcing literal integer control remains ordered feasible.
