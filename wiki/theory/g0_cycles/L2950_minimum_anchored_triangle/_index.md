---
name: theory/g0_cycles/L2950_minimum_anchored_triangle
desc: >-
  A nonzero triangle near an ordinary cycle minimum has bounded height and cannot have subunit two-prime norm.
tags: []
sources: []
id: L2950
statement: >-
  For a nontrivial primitive positive ordinary odd 3x+1 cycle, place its minimum m at phase zero, let r be the initial run of exponents equal to one, and put alpha=log_2(3). If r>=2, the lag-one triangle with rows (r-2,r-1,r) equals (2-2^a_r)(x_(r-1)-x_(r-2))x_(r+1)/2. If r=1, the first three exponents are (1,2,1) and the triangle on rows (0,1,2) equals (x_2-m)x_2. In both cases the triangle is nonzero, its absolute value is at most 2(m+1)^(2alpha), and its product norm abs(Theta)_infinity abs(Theta)_2 abs(Theta)_3 is at least m.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T13:24:38Z
updated: 2026-10-27T13:24:38Z
---

# theory/g0_cycles/L2950_minimum_anchored_triangle

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2950_minimum_anchored_triangle/_proof|_proof]]: A minimum forces a short nonzero triangle, whose factorization prevents a strict norm certificate.

***

**Standing.** Author-recorded, tier 0. The argument has no independent
verification or formalization. It does not prove or refute L526.

The [[theory/g0_cycles/L2950_minimum_anchored_triangle/_proof|proof]] states the definitions,
identities, hypotheses and limitations. The
[[research/g0_cycles/cyclic_lag_minors/_index|cyclic-lag-minor argument]]
explains which part of the whole-target sketch this result supplies.

## How to verify

Read the proof and run the shared
[[research/g0_cycles/cyclic_lag_minors/evidence/_index|exact evidence]], which
reconstructs the literal inputs and tests the named controls:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/evidence/main.py
```

The finite checks support the explicit witnesses and test the identities.
The stated general conclusions use the written arguments, not an extrapolation
from a finite census.

## Roadmap

A uniform rule selecting a nonzero certificate with a sufficiently small height
on every hypothetical nontrivial ordinary positive closed source remains open.
