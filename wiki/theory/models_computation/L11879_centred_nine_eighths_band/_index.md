---
name: theory/models_computation/L11879_centred_nine_eighths_band
desc: "Every nonzero real geometric progression of ratio 9/8 leaves the closed centred band of radius 9/145."
tags: []
sources: []
id: L11879
statement: |
  For every nonzero real xi, there exists n>=0 with
  norm(xi*(9/8)^n)>9/145, where norm is distance to the nearest integer.
  The same is true after every starting index, so
  limsup_n norm(xi*(9/8)^n)>=9/145.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T16:59:40Z
updated: 2026-10-29T17:07:27Z
---

# theory/models_computation/L11879_centred_nine_eighths_band

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11879_centred_nine_eighths_band/_proof|_proof]]: Every nonzero real geometric progression of ratio 9/8 leaves the closed centred band of radius 9/145. Argument.

***

**Standing.** Author-recorded proof, tier 0. No independent review, E_9 exclusion or proof of L529 is asserted.

Every nonzero real geometric progression of ratio 9/8 leaves the closed centred band of radius 9/145.

The complete argument is in [_proof.md](_proof.md). The
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/_index|overlap-filter research owner]] explains its role and the
remaining original-integer coverage obligation.

## How to verify

Read the precise statement and argument. The
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/evidence/_index|exact evidence owner]] replays the retained finite
inputs with integer and rational arithmetic. It does not prove a universal
coverage theorem.

## Roadmap

The stated finite result is complete at author standing. The related
all-integer supplier remains open as explained by the research owner.
