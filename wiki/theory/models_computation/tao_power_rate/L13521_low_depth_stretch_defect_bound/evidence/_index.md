---
name: theory/models_computation/tao_power_rate/L13521_low_depth_stretch_defect_bound/evidence
desc: |
  Exact checks of the reduction to L13511: the table of the three
  blocks, the change of variable and the chain it gives on 23,999
  stretches of orbits, and the runs of blocks without defects. The
  bound itself cannot be tested.
tags: []
sources: []
created: 2026-12-01T02:36:42Z
updated: 2026-12-01T02:36:42Z
---

# theory/models_computation/tao_power_rate/L13521_low_depth_stretch_defect_bound/evidence

[[theory/models_computation/tao_power_rate/L13521_low_depth_stretch_defect_bound/_index|..]]

[[theory/models_computation/tao_power_rate/L13521_low_depth_stretch_defect_bound/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/models_computation/tao_power_rate/L13521_low_depth_stretch_defect_bound/evidence/main.py

Exit status 0 means every check passed. All arithmetic is exact, in
integers. With `--quick` fewer stretches are followed.

**What the checks can and cannot show.** The bound of the claim has a
constant that comes from a finiteness theorem and is not effective. No
finite computation tests it, and none is offered. The run checks the
three steps by which the [card](../_index.md) reduces the claim to
clause (a) of L13511: the table of blocks, on every start below 40,000;
the change of variable, the integers it adds at a defect, the chain
`8 z_r = 9 z_(r-1) + 9 delta_r` and the count of steps, on the
stretches from every start below 20,000 and from 4,000 starts of the
form `8^s c - 5`, each followed for at most 400 blocks; and the fact
that a run of s blocks `110` needs `8^s` to divide `x_0 + 5`.
