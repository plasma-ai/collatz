---
name: research/models_computation/constructive_cycle_residuals/evidence/util
desc: "Exact full-conductor coordinate selection and finite guarded-quad rejection on specified geometric pools."
tags: []
sources: []
---

# Geometric rejection helper

***

`geometric.py` streams full-conductor coordinates, verifies the ordering
of the walk-neighbor pool by exact power comparisons, and tests guarded
two-pair combinations on an explicit finite modulus range. Fixed-point
floors only prune candidates; a two-unit allowance covers their error,
and all remaining residuals are checked with full integers. Its greedy
routine has the fixed pool and 32-step limit described in the research
analysis. The parent entry point checks the finite rejections; no
uniform selector claim is made.
