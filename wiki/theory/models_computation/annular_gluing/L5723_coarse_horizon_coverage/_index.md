---
name: theory/models_computation/annular_gluing/L5723_coarse_horizon_coverage
title: "Universal coverage by the coarse c=16 horizon guard"
desc: "Refuted universal availability of the record-free horizon guard: 1723519 passes no allowed coarse test, despite an immediate actual P16 rank drop."
tags: []
sources: []
id: L5723
statement: "For every positive odd integer m>1 under the literal 3n+1 shortcut, some 1<=t<=T16(m) satisfies (3^t m+C_t)^10 2^(9 max(0,A_t+H16(n_t)-H16(m))) < m^10 2^(19t), where n_t is the actual orbit, A_t its cumulative valuation, C_t its literal carry, H16(n)=floor(log2(n^16)), and T16(m)=max{j:A_j<=a_0+H16(n_1)}."
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T09:49:39Z
updated: 2026-10-27T09:49:39Z
---

# Universal coverage by the coarse c=16 horizon guard

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L5723_coarse_horizon_coverage/_refutation|_refutation]]: Exact replay over the full shifted horizon distinguishes absence of a coarse certificate from failure of the actual rank predicate.

[[theory/models_computation/annular_gluing/L5723_coarse_horizon_coverage/evidence/_index|evidence/]]: Deterministic exact evidence for L5723, with explicit finite coverage and no private inputs.

***

**Standing.** Author-recorded exact computational refutation, tier 0.
The integer \(m=1723519\) passes no test in the complete allowed range,
although its actual P16 rank drops at time 1. The
[refutation](_refutation.md) states the finite check and its scope.

This does not invalidate the guard's soundness. The sharp
[[theory/models_computation/annular_gluing/L5721_prefix_tail_completion/_index|observed-prefix bound]]
eventually certifies this source using actual later records.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5723_coarse_horizon_coverage/evidence/main.py
```

## Roadmap

Adding more instances of the same sufficient guard cannot supply universal
coverage. The source-height route must retain actual record information
or replace this guard. A separately tested c=32 variant and its stronger
quantitative stopping obligation are recorded in
[[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/coarse|the conditional supplier analysis]].
