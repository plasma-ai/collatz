---
name: g0_cycles/L6_cycle_algebra_package/evidence
desc: |
  Machine evidence for L6: composition and fixed-point identities,
  exhaustive realization for short words, integrality fixtures,
  pinch and cousin flip, the certified floor dead-test sweep, and
  the C<->T bridge on all four known cycles. Run: python main.py
  [--quick].
tags: []
sources: []
created: 2026-07-23T17:03:15Z
updated: 2026-07-23T17:03:15Z
---

# g0_cycles/L6_cycle_algebra_package/evidence

[[g0_cycles/L6_cycle_algebra_package/_index|..]]

[[g0_cycles/L6_cycle_algebra_package/evidence/main.py|main.py]]: Deterministic
exact-arithmetic verifier (exit 0 = green; ~5 s quick, ~40 s full):
the composition formula and fixed point on seeded random words
cross-checked against the shared tools, exhaustive realization for
every word of length <= 10 (quick <= 8) in both signs, the
integrality fixtures through 1, -1, -5, -17 and their mirrors, the
product-form pinch and cousin flip, the certified dead-test sweep
killing every column k <= 10^5 (quick 10^4) at V = 2^68 and 2^71,
the C<->T bridge on all four known cycles, and two mutation checks.

***

Run `python main.py` (or `python main.py --quick`); exit 0 = green.
