---
name: theory/models_computation/L5119_unit_logarithmic_rebate_counterexample
title: "A coefficient-one logarithmic rebate counterexample"
desc: "An explicit compressed positive-integer prefix violates the height-plus-logarithm bound with zero additive constant."
tags: []
sources: []
id: L5119
statement: "Let h=290550032257586239315216043383374646962231500624260485006587577075 and N=(680*2^h-13)/9. For the positive shortcut map T, the integer N follows the literal prefix OOE O^h E OOE O^220, where O is an odd shortcut step and E a halving. Every state in this prefix is at least N, its number of odd steps is H=h+224, and H>log2 N+log2(H+1)."
status: proved
tier: 0
depends_on: []
created: 2026-10-26T13:13:18Z
updated: 2026-10-26T13:28:19Z
---

# A coefficient-one logarithmic rebate counterexample

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5119_unit_logarithmic_rebate_counterexample/_proof|_proof]]: Source integrality, literal odd runs, no descent, and an integer comparison proving the failed rebate.

***

The [proof](_proof.md) verifies the huge positive integer by compressed
odd-run identities and a finite modular certificate. No orbit or giant
binary string is substituted by a 2-adic limit. This counterexample is
author-recorded, tier 0, without independent verification.

Only the zero-additive-constant assertion is refuted. No conclusion
about H<=log2 N+log2(H+1)+K for every fixed K is asserted here.
The [[research/models_computation/exact_invariants_and_burst_ranks/rational_shadows/height_rebates|height analysis]]
isolates that further quantitative gap and its limited role in a
possible global budget.

## Verification

From the repository root:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/rational_shadows/evidence/main.py

The fixed input is `evidence/assets/height_witness.json` under that
research owner. The checker verifies exact valuation, integrality,
the strict integer inequality, and small literal-prefix calibrations.

## Roadmap

The specified counterexample is proved at author standing. A uniform
bound with an arbitrary additive constant remains undecided here.
