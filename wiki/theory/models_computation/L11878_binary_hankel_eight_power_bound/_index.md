---
name: theory/models_computation/L11878_binary_hankel_eight_power_bound
desc: "A binary Hankel matrix can have determinant exceeding 8 to its order, even on a word with one positive native realizer."
tags: []
sources: []
id: L11878
statement: |
  Every N by N binary Hankel matrix H=(e_(i+j))_(0<=i,j<N) satisfies
  abs(det H)<=8^N.
status: refuted
tier: 0
depends_on: []
created: 2026-10-29T16:59:40Z
updated: 2026-10-29T17:07:27Z
---

# theory/models_computation/L11878_binary_hankel_eight_power_bound

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11878_binary_hankel_eight_power_bound/_refutation|_refutation]]: A binary Hankel matrix can have determinant exceeding 8 to its order, even on a word with one positive native realizer. Argument.

***

**Standing.** Author-recorded counterexample, tier 0. No independent review, E_9 exclusion or proof of L529 is asserted.

A binary Hankel matrix can have determinant exceeding 8 to its order, even on a word with one positive native realizer.

The complete argument is in [_refutation.md](_refutation.md). The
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
