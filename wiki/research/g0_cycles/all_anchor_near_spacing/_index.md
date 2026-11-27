---
name: research/g0_cycles/all_anchor_near_spacing
title: "All-anchor near-cell spacing"
desc: "Exact counterwords to the uniform near-cell spacing supplier, with primitive coefficient normalization and complete source labels."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T19:28:52Z
---

# All-anchor near-cell spacing

[[research/g0_cycles/_index|..]]

[[research/g0_cycles/all_anchor_near_spacing/analysis|analysis]]: The integer interface, exact finite counterexamples, primitive anchor gauges and the remaining arithmetic gap.

[[research/g0_cycles/all_anchor_near_spacing/evidence/_index|evidence/]]: Exact replay of two all-anchor counterwords, finite power tests, primitive gauges, controls and the complete near-cell census through length 27.

***

The uniform all-anchor spacing supplier is false.
[[theory/g0_cycles/L1109_all_anchor_near_spacing_counterexample/_index|A
primitive positive rational word in the canonically near cell (27,17)]]
passes every original two-sided spacing test and every primitive
source-aware transformed test at all 17 odd anchors.
[[theory/g0_cycles/L1110_finite_power_near_spacing_counterexample/_index|A
second word at (65,41)]] also passes the finite power family, powers 1
through 40, at all 41 anchors. These are author-recorded exact
counterexamples, tier 0. They do not refute the integer-cycle conjecture.

The supplier was a possible continuation of
[[research/g0_cycles/integer_cycle_divisibility/spacing_limits|the
fixed-anchor spacing analysis]]. Its original counterword passes only
two of 41 anchors. The words here address the complete anchor family,
while retaining the same literal unit source, full conductor, primitive
integer-coefficient normalization, and complete source labels.

[The argument](analysis.md) states the supplier, proves its integer
consumer, describes the exact witnesses, and separates the failed
spacing implication from the remaining integer problem.
[[theory/g0_cycles/L1108_primitive_anchor_gauge/_index|The primitive
anchor gauge identity]] describes the dependence between the anchor
systems without implying an arithmetic impossibility theorem.
[The evidence contract](evidence/_index.md) gives the replay
command and the finite census scope. The smallest survivor and its
uniqueness up to rotation concern only cells with A<=27; they do not
provide an asymptotic census theorem.

The precise target of the attempted argument was:

1. An actual integer cycle makes every primitive transform integral.
2. Integer original and transformed differences satisfy their two-sided
   spacing lower bounds.
3. Every primitive near word with K>=2 violates one bound at some anchor.
4. Hence the near integer-cycle branch is empty.

Links 1 and 2 hold. Link 3 is false on the displayed words, so this
argument does not establish link 4. The near integer-cycle branch remains
open, and the far branch is a separate question. A replacement supplier
must add information that these actual positive, unit-source rational
cycles fail; replacing integer membership with the stated real lower
bounds is insufficient.
