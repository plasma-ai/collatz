---
name: theory/models_computation/L5206_full_copy_height_obstruction
title: "L5206: concatenating complete rotated cycle words cannot lower the maximum"
desc: "Every complete source block would have to enter below its own fixed point and then increase, contradicting cyclic closure."
tags: []
sources: []
id: L5206
statement: "Let w be the displayed word of a positive shortcut 3x+1 rational cycle with maximum M. The fixed candidate of any nonempty finite concatenation of complete cyclic rotations of w has maximum at least M."
status: proved
tier: 0
depends_on: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T08:45:19Z
---

# L5206: concatenating complete rotated cycle words cannot lower the maximum

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5206_full_copy_height_obstruction/_proof|_proof]]: Strict descent would make every full block increase its entry value, which is impossible around a closed concatenation.

***

The claim allows different rotations and any number of complete copies.
It does not cover proper subarcs, changed block interiors, or inserted
terminal contractions. Its [proof](_proof.md) works before any integer
restriction and is therefore a precise obstruction to one surgery class.

**Standing.** Proved at author-recorded tier 0; no independent review.

## Verification

Read the affine entry comparison. The common evidence entry point
checks every pair and triple of rotations of four stated source words:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/evidence/main.py

## Roadmap

[[research/models_computation/finite_binary_carry_surgery/selection_limits|The selection analysis]]
uses this obstruction to reject pure full-copy concatenation. The
[[theory/models_computation/L5203_safe_terminal_placements/_index|safe terminal insertions]]
change the block structure and lie outside its hypothesis.
