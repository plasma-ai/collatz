---
name: theory/g2_divergence/L417_carry_four_gap_reduction/_refutation
desc: |
  Refutation of L417 as written: the proposition's registry
  predicate is false in the live tree; L566 is the qualified successor.
tags: []
sources: []
created: 2026-07-27T12:52:50Z
updated: 2026-07-27T12:52:50Z
---

# theory/g2_divergence/L417_carry_four_gap_reduction/_refutation

## False predicate

The proposition explicitly asserts:

> The statement says that the registry-row inputs are “not refiled in this corpus,” including source ids L395/L397/L398/L399/L400/L404.

That is a predicate about this repository's registry, so one live counter-row
is enough to refute it. The current tree supplies:

- Source registry id L395 now has live claim [[theory/g2_divergence/L540_carry_window_trilemma/_index|L540]], at tier 0.
- Source registry id L397 now has live claim [[theory/g2_divergence/L541_saturation_ledger_and_dfa/_index|L541]], at tier 0.
- Source registry id L398 now has live claim [[theory/g2_divergence/L542_bounded_depth_occupancy_split/_index|L542]], at tier 0.
- Source registry id L399 now has live claim [[theory/g2_divergence/L543_depth_mantissa_factorization/_index|L543]], at tier 0.
- Source registry id L400 now has live claim [[theory/g2_divergence/L544_deep_funnel_single_inequality/_index|L544]], at tier 0.
- Source registry id L404 now has live claim [[theory/g2_divergence/L545_kernel_exact_aggregate_and_pricing/_index|L545]], at tier 0.

Every listed row carries its source-registry id as provenance and stands at
tier 0. Therefore the quoted registry predicate is false.

## Scope of the refutation

This refutes L417 **only as written**. It does not refute the mathematical
core assembled around the source rows, and it transfers no source-registry
grade. The corrected proposition is
[[theory/g2_divergence/L566_carry_four_gap_reduction/_index|L566]], which qualifies the live
and source-only rows separately and consumes every live input at its own tier.
