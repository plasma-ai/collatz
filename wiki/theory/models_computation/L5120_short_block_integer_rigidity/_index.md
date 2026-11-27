---
name: theory/models_computation/L5120_short_block_integer_rigidity
title: "L5120: short parity blocks preserving positive integers are projections"
desc: "Exact exhaustion on starts through 27 classifies every positive-integer-preserving Boolean parity rule of width at most four."
tags: []
sources: []
id: L5120
statement: "Let T be the shortcut Collatz map on the 2-adic integers, Q its parity itinerary and Phi the inverse itinerary map. For 1<=k<=4 and a Boolean rule f on k bits, set H_f=Phi composed with the sliding rule f_infinity composed with Q. Then H_f maps every positive integer to a positive integer if and only if f is a coordinate projection. Consequently every such H_f is an iterate T^j, 0<=j<k, and preserves the least period of each cycle."
status: proved
tier: 0
depends_on: []
created: 2026-10-26T08:11:11Z
updated: 2026-10-26T08:11:11Z
---

# L5120: short parity blocks preserving positive integers are projections

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5120_short_block_integer_rigidity/_proof|_proof]]: An exact parity decoder and exhaustive truth tables leave only coordinate projections on starts through 27.

[[theory/models_computation/L5120_short_block_integer_rigidity/evidence/_index|evidence/]]: Claim-local entry point for the complete Boolean-rule exhaustion and shared exact control checks.

***

For a bit sequence b, the sliding rule has output
f_infinity(b)_i=f(b_i,...,b_(i+k-1)). In this convention bit zero is the
first input. A coordinate projection f(b)=b_j gives H_f=T^j.
The [proof](_proof.md) exhausts every other rule using actual integer
starts at most 27 and exact reconstruction of their complete itineraries.
It assumes no convergence statement for other starts.

**Standing.** Proved at author-recorded tier 0 by a finite computation and
its stated mathematical reduction. No independent review or formal proof
is asserted. The result does not classify larger block widths or rules
required to preserve integers only on cycles.

## Verification

From the repository root:

    uv run --no-sync python wiki/theory/models_computation/L5120_short_block_integer_rigidity/evidence/main.py

This runs the retained shared checker, including the exhaustive
classification and its exact reconstruction checks, in a few seconds.
All inputs are embedded, and the failure checks remain active under -O.

## Roadmap

The short-rule classification is closed at author standing. In the
[[research/models_computation/integer_geometry_transfers/folding|cycle-shortening sketch]],
an integer-preserving supplier outside this class would still owe strict
period descent and recovery of original labels above the terminal cycle.
