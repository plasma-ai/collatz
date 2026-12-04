---
name: theory/models_computation/L9615_midpoint_paid_factor_selector
title: "L9615: paid-factor midpoint selection in the unit-size range"
desc: "paid-factor midpoint selection in the unit-size range."
tags: []
sources: []
id: L9615
statement: "For every primitive positive ordinary shortcut 3x+d cycle with positive odd d coprime to3, all odd gaps a_i odd, p=sum a_i, k=len(a), D=2^p-3^k>0 and g=gcd(D,S_source)>1, assume d=D/g, so the offset is the primitive conductor. Suppose its normalized minimum is at least3, its normalized maximum is below2^p and p<2k. Then some nonzero cyclic shift r has midpoint gaps b_i=(a_i+a_(i+r))/2 whose numerator is divisible by g, and hence gives an ordinary cycle at that same offset."
status: refuted
tier: 0
depends_on: [L9612]
created: 2026-10-29T04:57:34Z
updated: 2026-10-29T05:03:26Z
---

# L9615: paid-factor midpoint selection in the unit-size range

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9615_midpoint_paid_factor_selector/_refutation|_refutation]]: paid-factor midpoint selection in the unit-size range.

***

**Standing.** Author-recorded, tier 0. No independent verification or solution of L526 is asserted.

The [counterexample](_refutation.md) states the complete scope and qualifications.

**Dependency roles.** [[theory/models_computation/L9612_geometric_gap_contraction/_index|L9612 verifies that rational height decrease survives while arithmetic transmission fails]].

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/_index|Source cumulative rounding]] places this result in the source-dependent selection argument, whose ordinary unit forcing step remains open.

## Verification

Read the argument and run the [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/evidence/_index|exact local evidence]] from the repository root:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/evidence/main.py

## Roadmap

The stated refutation is closed at author standing. Its application does not discharge the full unit-source selector.
