---
name: theory/g0_cycles/L898_common_grid_shift_not_enough/evidence
desc: |
  Literal half-word witnesses cover every common width-four or
  width-sixteen grid phase at (30,18), certifying the lower bounds
  without enumerating all coarse pairs.
tags: []
sources: []
created: 2026-10-20T23:39:44Z
updated: 2026-10-20T23:39:44Z
---

# theory/g0_cycles/L898_common_grid_shift_not_enough/evidence

[[theory/g0_cycles/L898_common_grid_shift_not_enough/_index|..]]

[[theory/g0_cycles/L898_common_grid_shift_not_enough/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python` followed by this folder's `main.py`
path. The default and `--quick` coverage is identical. The checker
uses Python integer and rational arithmetic and the shared `Checker`,
reads `assets/pairs.json` relative to itself, and writes no files.
Runtime is under one second.

The witness is four actual half-word pairs. The program verifies
their lengths, weights, defining carry sums and affine compositions,
their full-conductor centered addresses, and the hypergeometric
normalization. It then tests all four or sixteen distinct common
grid phases. Additional word pairs only increase the functional, so
no census or replay of the discovery search is needed for the
claimed lower bounds.

This checks the finite witness in the
[[theory/g0_cycles/L898_common_grid_shift_not_enough/_proof|proof]];
it does not refute a polynomial or eventual phase estimate.
