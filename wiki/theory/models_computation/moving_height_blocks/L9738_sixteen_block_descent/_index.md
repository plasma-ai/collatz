---
name: theory/models_computation/moving_height_blocks/L9738_sixteen_block_descent
desc: |
  L9738: open sixteen-boundary descent against one unchanged original source; it implies Collatz by strong induction.
tags: []
sources: []
id: L9738
statement: |
  For every positive odd integer x>1, the actual moving-height accelerated
  3x+1 block map B has B^j(x)<x for some 1<=j<=16. At a block start y,
  the block stops when its accumulated valuation first exceeds
  floor(log2 y), or at 1; B(1)=1. The comparison threshold is the original
  x throughout. Descent at the sixteenth endpoint alone is not assumed.
status: open
depends_on: []
created: 2026-10-28T04:10:00Z
updated: 2026-10-28T09:56:53Z
---

# theory/models_computation/moving_height_blocks/L9738_sixteen_block_descent

[[theory/models_computation/moving_height_blocks/_index|..]]

***

**Standing.** Open. There is neither an all-height certificate nor a
counterexample. Necessity of this statement for Collatz is unknown.
The claim is not recorded as a strictly weaker intermediate target.

**Conditional implication.** Every block is finite: each odd edge adds at
least one valuation bit, so at most floor(log2 y)+1 edges occur, unless
1 is reached earlier. Assuming the statement, strong induction on a
positive odd x proves it reaches 1: its smaller boundary endpoint is an
actual positive odd integer on the same orbit and terminates by induction.
The base 1 is absorbing. Even integers reduce to their odd part by halving.
This implication proves no uniform sixteen-boundary estimate itself.

The
[[theory/models_computation/moving_height_blocks/L9736_fifteen_block_descent/_index|fifteen-boundary analogue is refuted]],
with first descent at sixteen. The
[[theory/models_computation/moving_height_blocks/L9733_source_carry_bounds/_index|original-source carry reserve]]
and
[[theory/models_computation/moving_height_blocks/L9734_native_valuation_insertion/_index|full native word families]]
provide transfers on unbounded parameter classes, while the
[[theory/models_computation/moving_height_blocks/L9735_prefix_interval_counterplay/_index|prefix-interval obstruction]]
explains why coarse carry accounting cannot force the missing exit.
These are context for a proposed proof, not premises proving this open row.

The
[[theory/models_computation/moving_height_blocks/L9743_minimum_source_bellman/_index|minimum-source Bellman operator]]
gives an exact formulation in terms of actual unpaid originals. Complete
source guards certify
[[theory/models_computation/moving_height_blocks/L9746_common_head_descent/_index|the unbounded class entering two specified heads within four blocks]].
This class does not cover every unpaid prefix. A uniform profile bound or
equivalent all-endpoint certificate is still missing.

The [[theory/models_computation/moving_height_blocks/L9753_first_power_crossing_pays/_index|power-crossing theorem]]
proves that at source height h>=64, the first contracting cumulative
power ratio at a boundary through sixteen pays descent. D16 on that
range is therefore exactly the existence of such a native boundary.
That existence and the remaining small heights are open. The
[[theory/models_computation/moving_height_blocks/L9751_floor_minimum_source_operator/_index|R=1 ordinary-descent consumer]]
is a different sufficient route to Collatz; it does not prove this row.

## Roadmap

The [[research/moving_height_block_potential/_index|editable proof sketch]]
marks the native-language exit inequality as its exact gap. A fixed budget
of total valuation bits is not substituted for the sixteen changing
boundaries, and no density statement is substituted for one integer orbit.
