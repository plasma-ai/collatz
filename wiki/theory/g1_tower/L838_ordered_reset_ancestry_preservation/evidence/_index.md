---
name: theory/g1_tower/L838_ordered_reset_ancestry_preservation/evidence
desc: |
  Complete binary grids for 512 core-depth pairs, exact originwise
  rational flow, and forty repetitions of the integer unit-core reset.
tags: []
sources: []
created: 2026-10-20T18:53:41Z
updated: 2026-10-20T18:53:41Z
---

# theory/g1_tower/L838_ordered_reset_ancestry_preservation/evidence

[[theory/g1_tower/L838_ordered_reset_ancestry_preservation/_index|..]]

[[theory/g1_tower/L838_ordered_reset_ancestry_preservation/evidence/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L838_ordered_reset_ancestry_preservation/evidence/main.py
```

The driver uses exact integers and `Fraction`, the standard library,
and the shared `tools` evidence harness. Default and `--quick` have
the same scope. Runtime is a few seconds; no output files are written.

`util/grid.py` represents every digit and carry of a row by full
integer bit fields, including the final upper flush. It retains
the input, addend, output, width, and incoming-carry bit field.
Initial origin IDs are the initial core's bit positions;
each later carrier one bit receives its own new ID. Every
live-wire label set is an exact integer bit mask. No width
cutoff or scalar envelope replaces the graph.

The checked domain consists of all odd `m` with `1<=m<128`
and all `1<=d<=8`, exactly 512 pairs. For each, the actual
next gap and depth are calculated, the complete grid is
replayed, its rows are checked cell by cell, and the result
is compared with literal shortcut steps. The label
preservation and unit-bit inclusions are checked, together
with a separate exact rational implementation of one color.
A changed output bit is required to fail the row validator.

Forty unit-core resets check the two contrasting inventories:
all old labels remain while fresh carrier labels accumulate,
and the mass of the original color is exactly `(3/4)^k`.
The rational-model control checks that its first numerator
ten is not divisible by the prescribed denominator eight.

These are finite author checks. The
[[theory/g1_tower/L838_ordered_reset_ancestry_preservation/_proof|universal preservation argument follows the full grid without an enumeration bound]].
