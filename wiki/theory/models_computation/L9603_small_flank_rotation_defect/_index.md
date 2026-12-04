---
name: theory/models_computation/L9603_small_flank_rotation_defect
title: "L9603: the small common-flank rotation-defect bound"
desc: "A primitive 65-letter positive word has normalized minimum above 164, yet every one of its 2080 common-flank rotation defects exceeds its whole divisor."
id: L9603
statement: "For every primitive binary word w containing both letters with D=2^p-3^k>0 and every normalized fixed-word phase at least 3, there exist two distinct rotations for which 0<abs(S_i-S_j)/(2^a3^b)<D, where a is the length of their longest common prefix and b is the number of ones in their longest common suffix disjoint from that prefix."
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T18:40:00Z
updated: 2026-10-28T18:47:16Z
---

# L9603: the small common-flank rotation-defect bound

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9603_small_flank_rotation_defect/_refutation|_refutation]]: A fixed integer certificate exhausts every common-flank rotation pair of a high-minimum positive word.

***

**Standing.** Author-recorded refutation of the displayed word-only
assertion by the exact [counterexample](_refutation.md). It does not
refute a version whose premise includes ordinary unit integrality.
The counterexample's reduced denominator is its full divisor.

The [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/physical_returns/arithmetic_limits|arithmetic repair analysis]]
states the failed small-defect input and the exact remaining unit
forcing problem. Combining all defects instead is governed by the
[[theory/models_computation/L9602_complete_rotation_defect_gcd/_index|complete rotation gcd identity]].

## Verification

From the repository root:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/physical_returns/evidence/main.py

The checker reconstructs all 65 phases, all 2080 unordered rotation
pairs and their exact common flanks. No random search is replayed.

## Roadmap

The stated word-only bound is refuted. A structural consequence of
the full ordinary unit equation, or a different explicit target
construction, would be needed to recover the intended descent.
