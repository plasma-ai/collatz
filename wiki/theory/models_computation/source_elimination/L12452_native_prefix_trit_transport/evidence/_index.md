---
name: theory/models_computation/source_elimination/L12452_native_prefix_trit_transport/evidence
title: "Exact evidence for L12452"
desc: "Reconstructs both exact prefix words, solves their full guards and prices, checks unchanged-fixture rejection and all four controls."
tags: []
sources: []
created: 2026-10-30T02:00:00Z
updated: 2026-12-04T04:00:12Z
---

# Exact evidence for L12452

[[theory/models_computation/source_elimination/L12452_native_prefix_trit_transport/_index|..]]

[[theory/models_computation/source_elimination/L12452_native_prefix_trit_transport/evidence/main.py|main.py]]: ...

***

Reconstructs both exact prefix words, solves their full guards and prices, checks unchanged-fixture rejection and all four controls.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12452_native_prefix_trit_transport/evidence/main.py
```

Arithmetic is exact integer or rational arithmetic. Required inputs resolve
relative to these files. Default execution runs the complete stated check;
expected runtime under ten seconds. Failed obligations raise even under Python -O.
The code writes no files. The infinite reductions are in the proof page,
not inferred from finite success. No independent review is claimed.

`assets/README.md` describes the files in `assets/`.
