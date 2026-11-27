---
name: theory/models_computation/L11247_commuting_filter_inverse_bound/evidence
title: "Exact complete filtered-inverse evidence"
desc: "Whole integer families, complete original prices and exact rational minimax witnesses."
tags: []
sources: []
created: 2026-10-30T01:06:39Z
updated: 2026-10-30T01:06:39Z
---

# Exact complete filtered-inverse evidence

[[theory/models_computation/L11247_commuting_filter_inverse_bound/_index|..]]

[[theory/models_computation/L11247_commuting_filter_inverse_bound/evidence/main.py|main.py]]: ...

***

The entry point recomputes fifteen periodic/control families, four boundary defect families, sixteen rational mean-energy cases through J=48 and three exact minimax witnesses. The assets retain source words, filters, selected columns and claimed exact values, all recomputed by the checker. Large inverse matrices are reconstructed, not retained as success output. The optional util/minimax_filter.py discovers proposals using NumPy/SciPy after util/rational_filter.py writes output/rational_filter.json; no numerical optimizer is used by main.py.

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L11247_commuting_filter_inverse_bound/evidence/main.py
```

Expected runtime is a few minutes, single-threaded under 4 GiB. Arithmetic is exact integers/rationals with python-flint and tools.Checker. Every mathematical failure raises or returns a nonzero exit, including under python -O. These are author checks with finite scope; they do not prove a native cofinal coefficient bound or provide independent verification. The infinite statements rest on the separate argument.
