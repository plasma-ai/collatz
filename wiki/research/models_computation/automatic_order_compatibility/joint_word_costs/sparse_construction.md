---
name: research/models_computation/automatic_order_compatibility/joint_word_costs/sparse_construction
title: "Sparse reset construction beyond finite word readouts"
desc: "Missing boundary paths escape the bounded-zero premise; exact reset cores leave the unrestricted cost-four instance open."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T21:49:15Z
---

# Sparse reset construction beyond finite word readouts

***

The open construction seeks a total natural tuple on canonical ternary
units, with a source/quotient cover satisfying
[[theory/models_computation/L7712_minplus_source_quotient_certificate/_index|the whole-source certificate]].
The finite sequential and finite-boundary positive-product obstructions
do not cover every sparse min-plus series.

## Missing final paths are a substantive boundary

Take two states, a permanent zero reference and an active counter. In
target-row/source-column notation use

```text
M_0=M_1=((0,0),(0,infinity)),
M_2=((0,infinity),(infinity,1)),
seed_1=(0,0), seed_2=(0,1), final=(infinity,0).
```

Every state has an outgoing edge on every digit and M_0^2 is all zero.
Every word has free-path cost zero. Nevertheless the total canonical
ternary output is v3(n+1): the active counter counts trailing twos.
It equals k on n=3^k-1. Thus a positive product and total output do not
imply the bounded-zero conclusion needed by
[[theory/models_computation/L7718_positive_product_tuple_obstruction/_index|L7718]].
The counter itself fails weak payment at 5->8, with values 1->2.
It supplies a scope counterexample, not a rank.

## Four-state reset/counter tuple

Each of two coordinates has a permanent zero reference with infinite
final price, two active counters, and an isolated fallback. At cost cap W,
active starts, final prices, transitions and reference resets are absent
or lie in {0,...,W}; at least one active final price is finite. Disabling
all active initial and reset paths still permits a fallback-only output.
The fallback costs (2W+1) times canonical length,
so output is always finite. Reading each digit may start an active path
from the reference; source and target are evaluated on their own actual
canonical words. This keeps unbounded relative costs and missing paths.

The template contains min(number of trits 1, number of trits 2): use two
diagonal counting paths, no reference resets, and zero final prices.
The fallback never wins. This function has no finite additive sequential
representation in either direction. Two unequal prefixes 1^a,1^b
eventually share a state. Their zero outputs force equal accumulated
weights. Appending 2^k with k>=max(a,b) would then give equal outputs,
contrary to a versus b. In reverse reading the same words remain canonical,
and exchanging the digits gives the same contradiction. This function
also fails weak payment at 10->5, with values 0->1. Nonsequential scope
alone does not make a candidate pay.

The necessary small packet has 43 unit sources: every unit from 2 through
64, and 80. Exact integer and unsigned bit-vector encodings retain the
same costs. Bit width exceeds twice every possible finite path cost;
infinite path sums saturate. There is no modular relaxation.

At W=2 the bit-vector instance is UNSAT, with a retained 36-source core.
The same integer encoding's bounded search was inconclusive. At W=4 both
encodings are unknown after bounded searches; no candidate or infeasibility
conclusion is held. The exact instances and both encodings are retained
in the evidence utility reset_synthesis.py. Unknown is a live finite
construction question, not an obstruction to arbitrary costs or dimensions.

## Two tested repairs of the fixed sparse model

Keep the old three active states and all their exact costs. Add a
permanent zero reference that can reset an active state at each digit,
and retain an isolated cost-five fallback. Final holes stay absent.
For reset prices absent or 0,1,2, this five-state-per-coordinate system
cannot pay the full literal packet. Its exact ten-source core is

```text
5,7,10,11,13,17,20,22,26,80.
```

A second repair uses two zero reference states to track actual prefix
parity q'=(3q+d) mod 2. Resets depend on that same prefix and digit.
With six states per coordinate and reset prices absent or 0,...,4, its
packet is also infeasible. An exact fourteen-source core is

```text
4,5,7,8,10,11,13,14,17,20,22,26,34,80.
```

Both verdicts are author-level solver evidence with exact replayable
constraints, not independently checked proof objects. They exclude these
fixed matrices with these reset additions and bounds. Changing active
costs, graphs, guards or whole-source covers is outside that conclusion.

## Next construction and its decision test

The cost-four unrestricted template permits changed active dynamics and
remains undecided. Its next finite test is the same 43-source instance,
using shared-prefix elimination or minimizing-path policy choices to
expose the exact constraints. A SAT candidate must then pay all 191
literal sources and the equal-clock, unequal-clock and precision-trap
families before any all-input certificate is attempted. A finite fit
still leaves source/quotient cone invariance and uniform boundary payment
open. An UNSAT result would exclude only the stated finite template.

This continuation is motivated by the explicit missing-final-path
counter and the nonsequential function above. The tested fixed-graph
repairs fail before the all-input problem; they cannot justify giving
up arbitrary sparse covers. The absence of a construction, not the
failure of a generic probability law, is the remaining whole-target gap.
