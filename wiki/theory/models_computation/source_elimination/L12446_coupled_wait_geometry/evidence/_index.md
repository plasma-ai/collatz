---
name: theory/models_computation/source_elimination/L12446_coupled_wait_geometry/evidence
title: "Exact evidence for L12446"
desc: "Replays 13824000 literal small words, quotient valuations and joint exponent roots; checks the ordinary stopping counterexample and complete controls."
tags: []
sources: []
created: 2026-10-30T02:00:00Z
updated: 2026-10-30T02:24:45Z
---

# Exact evidence for L12446

[[theory/models_computation/source_elimination/L12446_coupled_wait_geometry/_index|..]]

[[theory/models_computation/source_elimination/L12446_coupled_wait_geometry/evidence/main.py|main.py]]: ...

***

Replays 13824000 literal small words, quotient valuations and joint exponent roots; checks the ordinary stopping counterexample and complete controls.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12446_coupled_wait_geometry/evidence/main.py
```

Arithmetic is exact integer or rational arithmetic. Required inputs resolve
relative to these files. Default execution runs the complete stated check;
expected runtime under one minute. Failed obligations raise even under Python -O.
The code writes no files. The infinite reductions are in the proof page,
not inferred from finite success. No independent review is claimed.
