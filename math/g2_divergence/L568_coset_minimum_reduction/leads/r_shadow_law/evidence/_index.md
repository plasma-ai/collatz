---
name: g2_divergence/L568_coset_minimum_reduction/leads/r_shadow_law/evidence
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
updated: 2026-07-31T17:21:34Z
---

# g2_divergence/L568_coset_minimum_reduction/leads/r_shadow_law/evidence

[[g2_divergence/L568_coset_minimum_reduction/leads/r_shadow_law/_index|..]]

[[g2_divergence/L568_coset_minimum_reduction/leads/r_shadow_law/evidence/main.py|main.py]]: Entry point: runs the exact r-shadow driver and its separate
verifier from util/ into a temporary directory (no outputs are
committed) and exits 0 only if the recorded figures reproduce -- the
shadow identity in all 1705 x 36 service cells, the rotation orbit
and its fiber-rigid zero-section, the exact witness minima
(q,t,bits,r) = (13,22,21,0), (13,27,29,0), (1,67,53,2), (13,22,22,0),
and the coherence identity over all service cells and all 7153
residue representatives with its unit multiplier.  util/ carries the
driver (driver.py) and the independent 11-check verifier (verify.py).

***

The shadow-law battery: one exact driver and one independent
verifier, run together by main.py into a temporary directory and
exiting 0 only when the shadow identity, the rotation orbit with its
fiber-rigid zero-section, the exact witness minima, and the
coherence identity all reproduce. No outputs are committed; the
figures regenerate on demand.
