---
name: theory/models_computation/recursive_capture/L5854_guarded_run_interchange/evidence
desc: "Executable author checks for L5854."
tags: []
sources: []
created: 2026-10-28T04:44:00Z
updated: 2026-10-28T05:02:06Z
---

# theory/models_computation/recursive_capture/L5854_guarded_run_interchange/evidence

[[theory/models_computation/recursive_capture/L5854_guarded_run_interchange/_index|..]]

[[theory/models_computation/recursive_capture/L5854_guarded_run_interchange/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/recursive_capture/L5854_guarded_run_interchange/evidence/main.py
```

This delegates to the families section of the
[[research/basin_section_rigidity/stateful_descent/recursive_capture/variable_runs/evidence/_index|shared variable-run evidence owner]].
It uses exact integers and rational arithmetic and propagates every failure,
including under Python optimization. The written proof provides the reduction
from the finite computations to the stated unbounded claim.
