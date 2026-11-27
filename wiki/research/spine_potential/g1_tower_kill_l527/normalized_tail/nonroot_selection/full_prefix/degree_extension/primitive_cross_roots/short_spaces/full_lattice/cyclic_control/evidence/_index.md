---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/short_spaces/full_lattice/cyclic_control/evidence
desc: "Exact finite cyclic trace autocorrelation, one-flip and zero-sum norm checks."
tags: []
sources: []
created: 2026-10-29T05:00:00Z
updated: 2026-10-29T05:11:45Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/short_spaces/full_lattice/cyclic_control/evidence

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/short_spaces/full_lattice/cyclic_control/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/short_spaces/full_lattice/cyclic_control/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/short_spaces/full_lattice/cyclic_control/evidence/main.py
```

Python, python-flint and the retained short-space source constructor are
required. Inputs are k=3,4 and the two displayed integer vectors; arithmetic
is exact. The check normally takes a few seconds. The default and
`--quick` both retain every cyclic shift and both vectors. Every failed
obligation returns nonzero even under `python -O`. The 642 cyclic checks
also require the source constructor's primitive-period and binary-trace
checks to succeed. No generated output or private artifact is required.

The checks concern cyclic operators only. No full truncated-contact
partner, integer saturation, selected-height theorem or L527 proof is
asserted.
