---
name: theory/models_computation/source_elimination/L12451_unbounded_half_rank_completion_clocks/evidence
title: "Exact evidence for L12451"
desc: "Checks ordinary all-O packet instances, the exact numerical separation margins, 6186 complete unequal-clock boxes and all four controls."
tags: []
sources: []
created: 2026-10-30T02:00:00Z
updated: 2026-10-30T02:24:45Z
---

# Exact evidence for L12451

[[theory/models_computation/source_elimination/L12451_unbounded_half_rank_completion_clocks/_index|..]]

[[theory/models_computation/source_elimination/L12451_unbounded_half_rank_completion_clocks/evidence/main.py|main.py]]: ...

***

Checks ordinary all-O packet instances, the exact numerical separation margins, 6186 complete unequal-clock boxes and all four controls.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12451_unbounded_half_rank_completion_clocks/evidence/main.py
```

Arithmetic is exact integer or rational arithmetic. Required inputs resolve
relative to these files. Default execution runs the complete stated check;
expected runtime under ten seconds. Failed obligations raise even under Python -O.
The code writes no files. The infinite reductions are in the proof page,
not inferred from finite success. No independent review is claimed.
