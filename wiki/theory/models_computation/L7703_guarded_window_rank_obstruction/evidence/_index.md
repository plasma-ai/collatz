---
name: theory/models_computation/L7703_guarded_window_rank_obstruction/evidence
title: "Evidence for the guarded window obstruction"
desc: "Four exact rational witnesses are checked against freshly reconstructed reachable rewrite instances."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T03:49:07Z
---

# Evidence for the guarded window obstruction

[[theory/models_computation/L7703_guarded_window_rank_obstruction/_index|..]]

[[theory/models_computation/L7703_guarded_window_rank_obstruction/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python wiki/theory/models_computation/L7703_guarded_window_rank_obstruction/evidence/main.py`.
The complete check takes a few seconds and uses Python integer and rational
arithmetic. `--quick` has the same coverage. The required witnesses and
shared checker are held under
[[research/models_computation/automatic_order_compatibility/evidence/_index|the compatibility evidence]].
No optimization, compiler, private path, cached verdict, or approximate
arithmetic is required. The same checker is exercised in the broader
research entry point. The mathematical bridge is the positive-combination
argument in the proof, not the reported number of constraints.
