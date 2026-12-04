---
name: research/models_computation/native_offset_descent/closed_decoders/class_minima/evidence
title: "Executable evidence"
desc: "Exact integer and rational checks; the prose states the infinite reductions and remaining limitations."
tags: []
sources: []
created: 2026-10-29T14:00:00Z
updated: 2026-10-29T14:11:15Z
---

# Executable evidence

[[research/models_computation/native_offset_descent/closed_decoders/class_minima/_index|..]]

[[research/models_computation/native_offset_descent/closed_decoders/class_minima/evidence/main.py|main.py]]: ...

***

The assets retain the ten literal greatest-phase words at type (19,33)
up to numerator 33923727025, found by the bounded composition search.
The checker independently reconstructs that search and every phase,
compares its pruning with complete compositions on nine smaller types,
and checks the stated phase counterexample and 241 grouped arithmetic
pairs. It uses exact standard-library arithmetic and the repository
Checker, writes nothing, and normally takes below one second and 1 GiB.
The expected verdict is ALL CHECKS PASS. No ordinary cycle or universal
coverage is inferred from these finite domains.

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/native_offset_descent/closed_decoders/class_minima/evidence/main.py
```

The same checks remain active with `python -O`; every failure raises and
returns a nonzero exit. Cached output is not a certificate.
