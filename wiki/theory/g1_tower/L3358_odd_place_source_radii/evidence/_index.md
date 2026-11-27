---
name: theory/g1_tower/L3358_odd_place_source_radii/evidence
desc: "Exact odd-prime atom valuations at five actual integer controls."
tags: []
sources: []
created: 2026-10-27T13:06:38Z
updated: 2026-10-27T13:15:33Z
---

# theory/g1_tower/L3358_odd_place_source_radii/evidence

[[theory/g1_tower/L3358_odd_place_source_radii/_index|..]]

[[theory/g1_tower/L3358_odd_place_source_radii/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/theory/g1_tower/L3358_odd_place_source_radii/evidence/main.py`.
The default and `--quick` grids coincide and finish in a few seconds. They use exact source arithmetic and explicit Checker calls through the helpers retained with L3356.

The driver checks all 1631 nonzero-atom/prime pairs in the declared source prefixes at seeds 27,54,97 for 3x+1, seed 7 for 5x+1, and seed 17 for 3x-1, with primes 3,5,7,11,13,17,19. It computes r=ord_p(2) and compares the exact valuation with zero when r does not divide e, or with v_p(2^r-1)+v_p(e/r) otherwise.

These finite comparisons test the valuation implementation, not the infinite radius conclusion. The latter follows from positivity, integrality, infinitely many deposits and the recurrence in the owning proof. No source paper or cached result is a premise.
