---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/r_shadow_law/evidence
desc: |
  One exact driver plus a separate verifier for the shadow laws: the
  shadow identity over all 61,380 service cells at (19,12), the
  replica rotation orbit (z = 2, generic fiber covering all 12
  nonzero residues, 312 zero-section checks at r = 0), the four
  exhaustive witness minima (3 of 4 on the zero-section), and the
  unit-multiplier (1303 mod 7153) coherence identity into (27,17).
tags: []
sources: []
created: 2026-07-31T17:30:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/r_shadow_law/evidence

[[research/g2_divergence/coset_minimum_reduction_l568/leads/r_shadow_law/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/leads/r_shadow_law/evidence/main.py|main.py]]: ...

***

The shadow-law battery: one exact driver and one independent
verifier, run together by main.py into a temporary directory and
exiting 0 only when the shadow identity, the rotation orbit with its
fiber-rigid zero-section, the exact witness minima, and the
coherence identity all reproduce. No outputs are committed; the
figures regenerate on demand.
