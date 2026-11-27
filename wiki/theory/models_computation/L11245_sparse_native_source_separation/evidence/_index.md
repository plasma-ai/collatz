---
name: theory/models_computation/L11245_sparse_native_source_separation/evidence
title: "Exact sparse enumeration and omitted-tail enclosure"
desc: "All bounded-degree sparse minima through support twelve are recomputed with integer pruning, then enclosed uniformly over unbounded exponent positions."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T23:25:28Z
---

# Exact sparse enumeration and omitted-tail enclosure

[[theory/models_computation/L11245_sparse_native_source_separation/_index|..]]

[[theory/models_computation/L11245_sparse_native_source_separation/evidence/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L11245_sparse_native_source_separation/evidence/main.py
```

The checker uses integers, rational fractions and the shared Checker.
It runs in under ten seconds on one thread and has no quick mode.
Every obligation remains active under `python -O`.

The exact search permits at most s terms for each s=2,...,12,
leading coefficient one, other coefficients in {-1,1}, and distinct
exponents from 1 through 90. Every comparison uses the common
denominator 243^90. A suffix's largest possible correction is an
exact pruning bound. Both coefficient signs are explored; reaching
the explicit node limit fails rather than reporting an uncertified
minimum. The retained assets contain exact minima and minimizing
words, all recomputed by the entry point.

The proof's omitted-tail estimate beta^91/(1-beta) extends each
finite minimum to arbitrary exponent positions. Exact comparisons
give the lower bound 118/10^12 and the native D+K>=32 threshold
for support at most twelve. No asymptotic rate in support, acquisition
of native sparse rows or independent tier follows from the finite data.
