---
name: theory/g0_cycles/L2492_primitive_neutral_norm_nonvanishing
desc: >-
  L2492: primitivity does not guarantee a nonzero neutral torsion norm.
tags: []
sources: []
id: L2492
statement: >-
  For every primitive positive-label word with D>0 and all
  literal-unit values greater than one, the element P in the torsion
  order T of L2485 has nonzero determinant of multiplication.
status: refuted
tier: 0
depends_on: [L2485]
created: 2026-10-27T12:01:00Z
updated: 2026-10-27T12:01:00Z
---

# theory/g0_cycles/L2492_primitive_neutral_norm_nonvanishing

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2492_primitive_neutral_norm_nonvanishing/_refutation|_refutation]]: Argument for L2492, with its hypotheses and limitations explicit.

***

The [refutation](_refutation.md) exhibits a vanishing cyclotomic
component in a primitive thirty-six-state word. **Standing:**
author-recorded refutation, tier 0.

**Dependency role.** [[theory/g0_cycles/L2485_cyclic_torsion_quotient/_index|L2485]] defines the order and normalized P.
A source can have a zero component without being a repeated word.

## Roadmap

The claim is refuted. Selecting and bounding a surviving sector would
require a new argument. [[theory/g0_cycles/L2487_cyclic_added_norm_consumer/_index|L2487]] gives an alternative nonvanishing
construction without needing that selection.

**Evidence.** Exact witnesses and finite countertests are checked by
`uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/cyclic_norms/evidence/main.py`
from the repository root. The [[research/g0_cycles/shared_integer_values/cyclic_norms/evidence/_index|evidence contract]]
states the finite scope; the computation does not prove a uniform exclusion.
