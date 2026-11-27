---
name: theory/models_computation/weak_proper_interpretations/L5303_real_min_plus_properness_obstruction/evidence
desc: "Exact finite min-plus product bounds and potential transformations."
tags: []
sources: []
created: 2026-10-26T16:48:23Z
updated: 2026-10-26T16:48:23Z
---

# theory/models_computation/weak_proper_interpretations/L5303_real_min_plus_properness_obstruction/evidence

[[theory/models_computation/weak_proper_interpretations/L5303_real_min_plus_properness_obstruction/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5303_real_min_plus_properness_obstruction/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5303_real_min_plus_properness_obstruction/evidence/main.py
```

The default and `--quick` use 50 deterministic seeded three-state positive
integer matrix pairs. They check 19600 maximum/minimum finite-entry product
inequalities on binary words of lengths one through three, and 6300 exact
value equalities after signed vertex-potential transformations on words of
lengths one through six. Arithmetic is integer arithmetic and the only
nonstandard dependency is the shared `tools` harness. Runtime is a few
seconds. The test covers full-support finite examples, not the sparse or
asymptotic parts of the theorem. Outputs under `output/` are disposable.
