---
name: theory/models_computation/weak_proper_interpretations/L8303_projection_cube_zero_obstruction/evidence
desc: "Exact author evidence with retained inputs; finite checks do not independently certify the written proof."
tags: []
sources: []
created: 2026-10-28T03:02:10Z
updated: 2026-10-28T03:02:10Z
---

# theory/models_computation/weak_proper_interpretations/L8303_projection_cube_zero_obstruction/evidence

[[theory/models_computation/weak_proper_interpretations/L8303_projection_cube_zero_obstruction/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8303_projection_cube_zero_obstruction/evidence/main.py|main.py]]: ...

***

This evidence is author-recorded. Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L8303_projection_cube_zero_obstruction/evidence/main.py
```

The entry point uses exact integer or rational arithmetic and the shared Checker.
Its detailed coverage and limitations are stated below. It reads only retained
inputs and writes no success artifacts. A failed obligation exits nonzero,
including under Python optimization.

`assets/covariance_weights.json` retains the three lists for N^3=0,
with supports 81,114,107 in 3<=n<=512. `assets/square_zero_weights.json`
retains the separate two-list N^2=0 derivation, with supports 173,151 in
3<=n<=1024. Candidate weights came from finite linear-program searches
followed by exact rational reconstruction. Search statuses and residuals
are not inputs. The replay rebuilds all formal words, checks positivity,
each length balance and every upper-triangular Gram entry with one integer
common denominator. No solver is used and no alternating-word truncation
is allowed.

Only the proof's literal readout-kernel relations are imposed. Their
descendants remain present. The driver also checks actual all-ones segments,
the odd binomial formula, arithmetic control length balances, and two
size-four counterexamples to reusing the first cube-zero list. Runtime is
a few seconds or less with standard-library integer arithmetic. The formal
evaluation into arbitrary real state spaces and the infinite all-ones
consumer are written mathematical bridges, not independently verified by
replay. See also [the separate PSD derivation](../square_zero_argument.md).
