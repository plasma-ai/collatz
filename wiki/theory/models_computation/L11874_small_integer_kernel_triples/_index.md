---
name: theory/models_computation/L11874_small_integer_kernel_triples
desc: "Every bounded-entry m by (2m+2) matrix has three independent integer kernel vectors of height at most 4m+3."
tags: []
sources: []
id: L11874
statement: |
  For every integer m>=1 and every m by n matrix Q with entries in {-1,0,1},
  where n=2m+2, ker_Z Q contains three linearly independent vectors whose
  coefficients have absolute value at most 4m+3.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T16:59:40Z
updated: 2026-10-29T17:07:27Z
---

# theory/models_computation/L11874_small_integer_kernel_triples

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11874_small_integer_kernel_triples/_proof|_proof]]: Every bounded-entry m by (2m+2) matrix has three independent integer kernel vectors of height at most 4m+3. Argument.

***

**Standing.** Author-recorded proof, tier 0. No independent review, E_9 exclusion or proof of L529 is asserted.

Every bounded-entry m by (2m+2) matrix has three independent integer kernel vectors of height at most 4m+3.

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
