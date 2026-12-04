---
name: research/spine_potential/g1_tower_kill_l527/nonlinear_values/coefficient_bodies/evidence
title: Evidence for full coefficient bodies
desc: |
  Portable exact rational reconstruction of complete bodies, integer-root barriers, coefficient corrections and the retained finite counterexamples.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-12-04T04:00:12Z
---

# Evidence for full coefficient bodies

[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/coefficient_bodies/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/coefficient_bodies/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/nonlinear_values/coefficient_bodies/evidence/main.py
```

The default run reconstructs all finite domains described in the [test account](../finite_tests.md). Expected runtime is a few minutes with single-threaded `python-flint`. `--quick` omits complete large blocks, the 32 cell endpoints, the correction products and their support boxes, and reports those omissions. Integer and rational obligations remain active under `python -O`. The entry point uses the repository `Checker` and fails on any failed obligation.

The exact inputs are the explicitly defined parity generators, finite seeds, windows and cell codes in the source. Each required intermediate is rebuilt in dependency order; no cached JSON success is an input to a fresh check. Result polygons, rational and cleared integer lifts, fiber corrections, support bounds and displayed logs are written only to ignored `output/`. These outputs are disposable because the checker reconstructs them from the retained inputs.

The helpers reuse the retained `signed_values/evidence/util` and `evaluation_fibers/evidence/util` integer kernels by paths relative to this owner. No private path, external download or source theorem is required. `util/constrained_gauge.py` and `util/gauge_polygon.py` implement independent fiber and body descriptions; the small counterexample also has an exposed two-variable derivation. Exact facet and lattice checks include every positive integer root through convex progression minimization.

The finite evidence supports L3490 and L3494's counterexamples and the finite constructions accompanying L3491–L3493 and L3495. General rational-body, area, correction and H1-divergence proofs are on their claim pages. The finite tests do not prove cofinal H1 gain or settle L527; passing repository gates does not supply independent mathematical verification.

`util/README.md` describes the files in `util/`.
