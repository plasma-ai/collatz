---
name: theory/models_computation/source_elimination/L12449_native_half_rank_exits/evidence
title: "Exact evidence for L12449"
desc: "Replays the full half-rank entrance, positive-center transport, six retunings and the entire 38619-offset height-reduced certificate, with complete controls."
tags: []
sources: []
created: 2026-10-30T02:00:00Z
updated: 2026-10-30T02:24:45Z
---

# Exact evidence for L12449

[[theory/models_computation/source_elimination/L12449_native_half_rank_exits/_index|..]]

[[theory/models_computation/source_elimination/L12449_native_half_rank_exits/evidence/main.py|main.py]]: ...

***

Replays the full half-rank entrance, positive-center transport, six retunings and the entire 38619-offset height-reduced certificate, with complete controls.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12449_native_half_rank_exits/evidence/main.py
```

Arithmetic is exact integer or rational arithmetic. Required inputs resolve
relative to these files. Default execution runs the complete stated check;
expected runtime under ten seconds. Failed obligations raise even under Python -O.
The code writes no files. The infinite reductions are in the proof page,
not inferred from finite success. No independent review is claimed.
