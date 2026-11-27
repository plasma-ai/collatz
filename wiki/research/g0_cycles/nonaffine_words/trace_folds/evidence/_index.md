---
name: research/g0_cycles/nonaffine_words/trace_folds/evidence
desc: "Exact replay of half-chain controls, all fixed-count offset repairs, kernel exchanges, and primitive common-prefix and quarter-sum folds."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T04:43:47Z
---

# research/g0_cycles/nonaffine_words/trace_folds/evidence

[[research/g0_cycles/nonaffine_words/trace_folds/_index|..]]

[[research/g0_cycles/nonaffine_words/trace_folds/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/trace_folds/evidence/main.py
```

Full and quick modes run the same exact deterministic checks, normally in
less than a second. The only dependencies are Python's standard library
and the shared Checker and evidence_parser. All required words and finite
cell bounds are inline in main.py; no cached result or private path is read.
The witnesses were found by finite word searches and are checked directly;
replaying their discovery searches is unnecessary.

The checks cover the complete source and target phases, exact exponent
rows, the half-boundary identities, the period-16 plus-factor witness,
all fixed-count offset repairs on four controls, all-anchor kernel
exchanges in the two small cells, seven prefix specializations of
[[theory/g0_cycles/L2816_common_prefix_trace_fold/_index|the common-prefix fold]],
its guarded inverse, the quarter-sum rank comparison, and the repeated
five-cycle calibration. No finite word census is used as evidence for
unrestricted ordinary exclusion. The written proof supplies the
arbitrary-prefix identity and the source-language spacing obstruction.

This is author evidence, not independent verification. It establishes no
ordinary-source coverage, no strict keystone classification, and no
solution of L526. Failure produces nonzero exit even under optimization.
