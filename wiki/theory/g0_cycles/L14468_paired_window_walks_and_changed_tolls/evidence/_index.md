---
name: theory/g0_cycles/L14468_paired_window_walks_and_changed_tolls/evidence
desc: |
  Exact counts at depths seven and eight, complete graphs
  for four altered translations and literal walk witnesses.
tags: []
sources: []
created: 2026-12-23T04:50:24Z
updated: 2026-12-23T04:56:43Z
---

# theory/g0_cycles/L14468_paired_window_walks_and_changed_tolls/evidence

[[theory/g0_cycles/L14468_paired_window_walks_and_changed_tolls/_index|..]]

[[theory/g0_cycles/L14468_paired_window_walks_and_changed_tolls/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L14468_paired_window_walks_and_changed_tolls/evidence/main.py
~~~

Both modes take several seconds. The optional flag `--quick`
runs the same integer computations with the standard library
and repository checker.

The program reads every nonzero vertex and every possible
successor for the four altered graphs. At native depths
seven and eight it enumerates starts for three edges by the
modular interval search of the [proof](../_proof.md) and
checks every extension through one edge beyond the depth.
For the listed words it computes the least input, checks
each middle state against both congruences and checks
distinct contexts. It gives no upper bound at depths
twelve or thirteen. The all-depth statements use the
arguments in Sections 1 and 2.
