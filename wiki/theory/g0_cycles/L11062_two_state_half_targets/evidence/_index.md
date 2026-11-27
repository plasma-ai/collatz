---
name: theory/g0_cycles/L11062_two_state_half_targets/evidence
desc: "Exact positive target words, affine state equations, source lattice checks and rational closed controls for the two-state half-target construction."
tags: []
sources: []
created: 2026-10-29T03:57:39Z
updated: 2026-10-29T03:58:30Z
---

# theory/g0_cycles/L11062_two_state_half_targets/evidence

[[theory/g0_cycles/L11062_two_state_half_targets/_index|..]]

[[theory/g0_cycles/L11062_two_state_half_targets/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python -O wiki/theory/g0_cycles/L11062_two_state_half_targets/evidence/main.py

The standard-library checker uses exact integers and fractions and takes
a few seconds. It reads the two systems in `assets/targets.json`, checks
every target length, clock, numerator and affine transition, and checks
the source constants against L11060's retained template. Complete ordinary
local blocks test that the boundary lattice gives odd integer targets and
all internal exact valuations. Several rational closed orders test the
periodic state selection, closure and positivity. They remain rational
controls; no finite source census substitutes for the proof's universal
composition argument. Failure is nonzero even under `python -O`.

The forcing-251 source supplies the shared alternating words. Its
nonordinary S is retained explicitly. The proof gives the all-order
periodic-state argument and the ordinary leastness consumer. These are
author checks, not independent review.
