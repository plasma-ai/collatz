---
name: theory/models_computation/L9554_flat_word_cover_cost
desc: "Explicit native inverse blocks force exponentially many fixed-word cylinders for the full escaping forest."
tags: []
sources: []
id: L9554
statement: |
  For every integer j>=1, let Y_j be the least dyadic integer at least 24*9^j.
  The complete positive 3x+1 escaping forest below Y_j realizes all 2^j
  inverse words of length 3j formed from U=OEO and V=OOE, where
  E(v)=2v and O(v)=(2v-1)/3 with its native guard v=2 mod3.
  Inverse words are applied from left to right.
  These words have distinct guarded root classes modulo 9^j and distinct
  affine maps. Hence a flat cover that assigns one original-root cylinder
  to one fixed inverse word at this depth needs at least 2^j cylinders,
  which is greater than (Y_j/48)^(log_9 2). This is not a bound on all
  symbolic representations or on depth-pruned images.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T11:10:00Z
updated: 2026-10-28T11:27:10Z
---

# theory/models_computation/L9554_flat_word_cover_cost

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9554_flat_word_cover_cost/_proof|_proof]]: Explicit native inverse blocks force exponentially many fixed-word cylinders for the full escaping forest.

***

Author-recorded theorem, tier 0. The [[theory/models_computation/L9554_flat_word_cover_cost/_proof|proof]] gives the complete argument. The [[research/record_depth_duality/escaping_images/evidence/_index|shared executable evidence]] checks its finite interfaces and witnesses; it is not independent review or an asymptotic proof.



## Roadmap


The lower bound is complete for the stated flat full-forest model.
The [[research/record_depth_duality/escaping_images/dyadic_comparison|aggregate signed comparison]] avoids listing
every word but has its own open arithmetic bound.
