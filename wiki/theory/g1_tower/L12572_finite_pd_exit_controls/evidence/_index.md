---
name: theory/g1_tower/L12572_finite_pd_exit_controls/evidence
title: Executable evidence
desc: "Exhaustive replay of the 24-bit present-dominated exit census."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T22:42:40Z
---

# Executable evidence

[[theory/g1_tower/L12572_finite_pd_exit_controls/_index|..]]

[[theory/g1_tower/L12572_finite_pd_exit_controls/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g1_tower/L12572_finite_pd_exit_controls/evidence/main.py`.
A C++17 compiler available as `c++` is required. Default and --quick both
check every ordinary start 1<=x<2^24 and every deduplicated event specified
in the proof. Compilation and the full census should take under one minute
with under 1 GiB of memory. The C++ calculation uses exact uint64 states,
uint128 odd steps, explicit overflow guards and a fail-closed path limit.
The depth recurrence is bounded by three times the maximum 64-bit depth.
Python arbitrary-precision integers rank the retained logarithmic candidates
and reconstruct the winning orbits. `assets/census.json` contains the exact
full expected output; `assets/summary.json` contains its human-readable
extrema. The source is `util/census.cpp`; binaries are disposable under
`output/`. Checks survive Python -O. The finite domain supplies no
asymptotic exit estimate or independence statement.
