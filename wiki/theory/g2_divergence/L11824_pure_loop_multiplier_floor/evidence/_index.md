---
name: theory/g2_divergence/L11824_pure_loop_multiplier_floor/evidence
title: L11824 exact evidence
desc: Local entry point for L11824, retaining exact finite inputs and fail-fast checks; infinite scope belongs to the mathematical proof.
tags: []
sources: []
created: 2026-10-29T20:45:00Z
updated: 2026-10-29T20:50:18Z
---

# L11824 exact evidence

[[theory/g2_divergence/L11824_pure_loop_multiplier_floor/_index|..]]

[[theory/g2_divergence/L11824_pure_loop_multiplier_floor/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L11824_pure_loop_multiplier_floor/evidence/main.py
```

The local entry point invokes the pure_loops groups of the
[[research/g2_completed_coordinate_selection/evidence/_index|shared
completed-coordinate evidence]]. Default and quick modes have the same
coverage. Checks use exact integer and rational arithmetic and explicit
failures preserved under optimization. The owning proof supplies infinite
scope; the tests assert no ordinary divergent realization.
