---
name: theory/g0_cycles/L1146_rotation_collision_geometry/evidence
desc: "Exact executable checks for L1146, with finite coverage and limitations."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T18:50:08Z
---

# theory/g0_cycles/L1146_rotation_collision_geometry/evidence

[[theory/g0_cycles/L1146_rotation_collision_geometry/_index|..]]

[[theory/g0_cycles/L1146_rotation_collision_geometry/evidence/main.py|main.py]]: ...

***

The entry point `main.py` checks the clauses and domain described on
the owning claim. It uses the repository Python environment and exact integer
or rational arithmetic; no network access or Lean build is required.

The checker verifies the arc rule on all primitive positive-conductor words through N=10, class propagation in the complete (16,10,3) family, and its exact signed order-class totals 1920,-48,-1920,48. It also checks the required literal controls. Runtime is normally seconds.

From the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1146_rotation_collision_geometry/evidence/main.py
```

Default execution performs the full stated check. Any `--quick` reduction is
reported by the entry point. Disposable output is not a premise.
