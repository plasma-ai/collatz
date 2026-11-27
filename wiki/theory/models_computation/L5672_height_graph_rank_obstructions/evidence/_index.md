---
name: theory/models_computation/L5672_height_graph_rank_obstructions/evidence
desc: "Exact reproducible checks for L5672."
tags: []
sources: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T08:49:43Z
---

# theory/models_computation/L5672_height_graph_rank_obstructions/evidence

[[theory/models_computation/L5672_height_graph_rank_obstructions/_index|..]]

[[theory/models_computation/L5672_height_graph_rank_obstructions/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L5672_height_graph_rank_obstructions/evidence/main.py
```

The entry point uses standard-library integers and `tools.Checker`. It checks
the displayed return witnesses, constructs literal integer excursions for
`N=1,2,4,16,64,256,1024`, and checks the native control port cycles.
Expected runtime is below one second, also under optimized Python. These
finite constructions test the formulas; the all-horizon statement and the
continuous-rank theorem are established by the adjacent written arguments.
No external theorem or numerical rotation approximation is an input.
