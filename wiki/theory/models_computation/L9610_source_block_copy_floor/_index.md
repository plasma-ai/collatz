---
name: theory/models_computation/L9610_source_block_copy_floor
title: "L9610: source block copies cannot lower either extremum"
desc: "source block copies cannot lower either extremum."
tags: []
sources: []
id: L9610
statement: "Let w be the word of one ordinary positive shortcut 3x+1 cycle, of length p, odd count k, minimum X and maximum M, and suppose M<2^p. At each odd cut r let B_r run through the kth following odd step, including that step but excluding the trailing zero run. For any concatenation W of a nonempty finite sequence of such B_r, with nonnegative zero runs between them including across its cyclic seam, if W is the word of an ordinary positive integer cycle, then either it displays the original cycle or its minimum exceeds 2^k and its maximum exceeds 3^k. In every case its minimum is at least X and its maximum is at least M. Mixed rotations and zero-length inserted runs are allowed. The result does not classify other source-dependent constructions."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T04:57:34Z
updated: 2026-10-29T05:03:26Z
---

# L9610: source block copies cannot lower either extremum

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9610_source_block_copy_floor/_proof|_proof]]: source block copies cannot lower either extremum.

***

**Standing.** Author-recorded, tier 0. No independent verification or solution of L526 is asserted.

The [argument](_proof.md) states the complete scope and qualifications.

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/_index|Source cumulative rounding]] places this result in the source-dependent selection argument, whose ordinary unit forcing step remains open.

## Verification

Read the argument and run the [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/evidence/_index|exact local evidence]] from the repository root:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/evidence/main.py

## Roadmap

The stated conditional or bounded result is closed at author standing. Its application does not discharge the full unit-source selector.
