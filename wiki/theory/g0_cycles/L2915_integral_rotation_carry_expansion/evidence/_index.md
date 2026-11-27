---
name: theory/g0_cycles/L2915_integral_rotation_carry_expansion/evidence
desc: "Exact literal paths, homogeneous expansions, division-count and nested-order failures, and the comparison-map controls."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T21:02:16Z
---

# theory/g0_cycles/L2915_integral_rotation_carry_expansion/evidence

[[theory/g0_cycles/L2915_integral_rotation_carry_expansion/_index|..]]

[[theory/g0_cycles/L2915_integral_rotation_carry_expansion/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2915_integral_rotation_carry_expansion/evidence/main.py
```

This deterministic integer/Fraction checker reconstructs 99 deep examples
with q from 2 through 100, the H14 path with even terminal t, every
ordinary W path at H=4,...,15, and both returns of the nonordinary
H18 control. It checks all physical valuations, first-return guards,
normalized rows, exact divisions and endpoints. It also checks the
H19 nested intervals, the shadow-gap cycle, the H7 missing-count-guard
example and the four ordinary comparison-map cycles. It reads no cached
output. Runtime is seconds. The written proof supplies the infinite
construction, converse and distinctness argument. This computation
claims neither an independent tier nor a uniform cycle exclusion.
