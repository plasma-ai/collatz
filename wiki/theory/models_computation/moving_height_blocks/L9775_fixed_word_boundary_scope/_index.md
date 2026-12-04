---
name: theory/models_computation/moving_height_blocks/L9775_fixed_word_boundary_scope
desc: |
  L9775: A fixed native prefix shared at one height lies before the first boundary, without excluding variable-word later selectors.
tags: []
sources: []
id: L9775
statement: |
  A fixed exact odd valuation word of total A that is native for two distinct sources of the same binary height h has A<=h-2 and ends strictly inside their first blocks. An incoming word of length t meeting that prefix at original depth m respects a boundary budget T_j+q exactly when t<=m+q; the condition is independent of j. This lemma does not cover variable-word guards. In particular, the five sources 34719,42735,50919,63231,65055 have no smaller native incoming source at their first boundaries within depth T_1+6, but each has a one-edge smaller non-spine source at its second actual boundary.
status: proved
tier: 0
depends_on: [L9757]
created: 2026-10-28T21:00:00Z
updated: 2026-10-28T21:13:20Z
---

# theory/models_computation/moving_height_blocks/L9775_fixed_word_boundary_scope

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9775_fixed_word_boundary_scope/_proof|_proof]]: A fixed native prefix shared at one height lies before the first boundary, without excluding variable-word later selectors.

***

**Standing.** Author-recorded, tier 0. No independent verification is claimed.

## Roadmap

Use the exact native source congruence and [[theory/models_computation/moving_height_blocks/L9757_bounded_depth_inverse_envelope/_index|L9757 common-tail transport]]. The five finite first-boundary exclusions are rebuilt by the complete integer inverse query; their later payments are literal native edges. No all-height entry theorem follows.

The [proof](_proof.md) supplies the argument, including its quantifiers
and limitations. The [[theory/models_computation/moving_height_blocks/evidence/_index|shared evidence]]
with `--credit-only` checks the exact finite obligations and parameter
examples. Finite panels do not replace the unbounded arguments.
