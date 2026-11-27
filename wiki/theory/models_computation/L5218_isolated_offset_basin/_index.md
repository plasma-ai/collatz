---
name: theory/models_computation/L5218_isolated_offset_basin
title: "L5218: an offset cycle with an isolated bounded basin"
desc: "The 3x+2617 cycle through 10339 has no external bounded ancestors and only the scaled terminal cycle below its maximum."
tags: []
sources: []
id: L5218
statement: "For T_s(n)=n/2 on even positive integers and (3n+s)/2 on odd positive integers, take s=2617. The orbit C through 10339 is a primitive positive integer cycle of period 15, odd count 9, maximum 33122 and minimum 10339>3s. The only positive integer cycle with maximum strictly below 33122 is {2617,5234}. Among integers 1<=n<=33122, the set whose forward orbit stays at most 33122 and eventually enters C is exactly C itself. The normalized unit-cycle initial value is 10339/2617 in lowest terms."
status: proved
tier: 0
depends_on: []
created: 2026-10-27T16:00:49Z
updated: 2026-10-27T16:07:22Z
---

# L5218: an offset cycle with an isolated bounded basin

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5218_isolated_offset_basin/_proof|_proof]]: Literal orbit replay and a complete finite functional-graph census verify every clause of the offset witness.

***

**Standing.** Author-recorded tier 0, with exact finite computational
evidence. The [argument](_proof.md) specifies the full bounded search and
the complete inverse closure. This is a positive-offset counterexample to
a proposed geometric supplier condition, not a unit Collatz countercycle.

[[research/models_computation/finite_binary_carry_surgery/offset_calibration|The offset calibration]]
explains why adjoining the entire basin minimum does not repair an
offset-uniform descent argument. Its normalized unit cycle is rational
with denominator 2617 and has no finite zero-tailed binary expansion.

## Verification

From the repository root run

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/evidence/main.py

The helper `evidence/util/offset_controls.py` under the linked research
owner contains every source label, reconstructs the orbit, checks all
positive integer states below the claimed maximum, and computes the full
bounded inverse basin. It reads no search output or private input.

## Roadmap

No finite verification obligation remains at author standing. A unit-only
supplier using additional arithmetic structure remains open.
