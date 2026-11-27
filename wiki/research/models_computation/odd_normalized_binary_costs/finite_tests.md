---
name: research/models_computation/odd_normalized_binary_costs/finite_tests
title: "First tests and exact failure boundaries for odd-part costs"
desc: |
  The initial-run cost pays an eight-edge expanding path but fails
  literal reset edges. Exact fixed-table and small-table contradictions
  calibrate the arbitrary-state obstruction in L9488.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T08:31:56Z
---

# First tests and exact failure boundaries for odd-part costs

Use the exact invariant $W$ and the cost obligation (C) of the
[conditional argument](argument.md). The finite results here have
author-recorded standing; their
[[theory/models_computation/L9487_odd_normalized_cost_census/evidence/_index|executable evidence]]
reconstructs the guards and checks all retained exact certificates.

## A positive control that does not solve the obligation

The two-state readout $h(m)=v_2(m+1)$ counts the initial run of
ones in an odd numeral. On an odd source $m\equiv3\pmod4$,

\[
v_2(A(m)+1)=v_2(m+1)-1.
\]

It therefore pays every expanding odd edge, with an exact all-input
potential on the 93 productive states of its 309-state carry product.
The checker retains and replays that potential. The unrestricted-table
discovery tool also finds an expanding-only normalized two-state machine
and checks its reconstructed concrete product. Neither control imposes
the omitted contracting branches.

The full obligation fails on the literal edge

\[
9\longmapsto14\longmapsto7,\qquad v_2(10)=1<3=v_2(8).
\]

The unit-leading repair pays entry from 9 through its leading Boolean
coordinate, but it still meets the unit obstruction

\[
25\longmapsto38\longmapsto19,\qquad v_2(26)=1<2=v_2(20).
\]

All these vertices are outside $W$. The retained eight-odd-step path is

\[
\begin{split}
51978239&\to77967359\to116951039\to175426559\to263139839\\
&\to394709759\to592064639\to888096959\to1332145439.
\end{split}
\]

Every vertex is odd, coprime to 3, and outside $W$. Its initial-run
costs are $13,12,\ldots,5$. Thus paying this path does not pay the
correlated reset at 25; a sample of long expansions alone misses the
hard obligation.

## Fixed tables and unrestricted bounded tables

The complete product gives exact rational Farkas contradictions for:

| Readout table | Source domain | Product states |
| --- | --- | ---: |
| Initial-one-run, 2 states | all sources | 309 |
| Last two bits, 4 states | all sources | 371 |
| Last six bits, 64 states | all sources | 926 |
| The invariant's 68-state table | all sources | 302 |
| Last six bits, 64 states | unit sources | 3597 |

The source and target cost coefficient vectors are independently compared
with literal word evaluation on 3934 permitted odd sources, or 2624 in
the unit case. These finite calibrations check the implementation; the
complete products and exact duals establish the fixed-table exclusions.

For unrestricted normalized tables, the complete census of
[[theory/models_computation/L9487_odd_normalized_cost_census/_index|L9487]]
excludes all tables with at most five states on all sources and at most
four on unit sources. Every exclusion already follows from 195 literal
edges, or 129 unit edges. An unrestricted table can be much stronger than
a last-few-bits table of the same size, so neither type of result is
silently substituted for the other.

## Scope and changed construction

The finite census by itself excludes only the displayed bounds. The
separate arbitrary-state argument
[[theory/models_computation/L9488_additive_binary_cost_obstruction/_index|L9488]]
excludes the full nonnegative rational additive normalized binary class at
author standing. Larger finite state counts alone cannot repair that premise.
[[theory/models_computation/L9489_parity_window_cost_obstruction/_index|L9489]]
likewise excludes the specific additive parity-window replacement.

Nonadditive comparisons and changed numeration systems are outside those
statements. The [base-six construction](../base_six_costs/_index.md) retains
an exact all-input product and a tested universal-halving refinement; its
full cost construction remains open. Another finite resolved orbit hull
would not by itself supply that payment.
