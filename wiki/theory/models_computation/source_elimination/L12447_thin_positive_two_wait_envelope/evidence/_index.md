---
name: theory/models_computation/source_elimination/L12447_thin_positive_two_wait_envelope/evidence
title: "Exact evidence for L12447"
desc: "Exhausts the 1500-wait fixed-trit head, bounds the infinite tail by exact rationals, and verifies the deep positive guard parameters."
tags: []
sources: []
created: 2026-10-30T02:00:00Z
updated: 2026-10-30T02:24:45Z
---

# Exact evidence for L12447

[[theory/models_computation/source_elimination/L12447_thin_positive_two_wait_envelope/_index|..]]

[[theory/models_computation/source_elimination/L12447_thin_positive_two_wait_envelope/evidence/main.py|main.py]]: ...

***

Exhausts the 1500-wait fixed-trit head, bounds the infinite tail by exact rationals, and verifies the deep positive guard parameters.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12447_thin_positive_two_wait_envelope/evidence/main.py
```

Arithmetic is exact integer or rational arithmetic. Required inputs resolve
relative to these files. Default execution runs the complete stated check;
expected runtime under thirty seconds. Failed obligations raise even under Python -O.
The code writes no files. The infinite reductions are in the proof page,
not inferred from finite success. No independent review is claimed.
