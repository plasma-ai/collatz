---
name: theory/models_computation/L8427_negative_template_local_descent/evidence
desc: "All oriented input guards after the real-pivot length reduction, the exact finite exception list, and first-crossing checks."
tags: []
sources: []
created: 2026-10-28T03:35:00Z
updated: 2026-10-28T03:47:02Z
---

# theory/models_computation/L8427_negative_template_local_descent/evidence

[[theory/models_computation/L8427_negative_template_local_descent/_index|..]]

[[theory/models_computation/L8427_negative_template_local_descent/evidence/main.py|main.py]]: ...

***

[main.py](main.py) reads the phase-prefix and exact-bound routines
from the retained sibling
[L8425 evidence](../../L8425_negative_template_three_run_exclusion/evidence/main.py).
It replaces the periodic-point divisibility check with every
ordinary input residue at all three block-boundary rotations.
All surviving finite paths are checked literally. This dependency
is a public corpus file, not a cached result or private artifact.

Coverage is complete, with no quick mode. Integer checks remain
active under optimized Python. The reduction to the finite range
is proved on the owning page; independent standing is not claimed.
