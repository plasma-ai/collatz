---
name: theory/g1_tower/L824_normalized_cluster_seed_irrationality/evidence
desc: |
  Exact controls for near-critical gap rounding, symbolic carry
  normalization, two-run distances and the suffix-score formulas.
  The finite sample verifies conventions, not irrationality.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T17:44:40Z
---

# theory/g1_tower/L824_normalized_cluster_seed_irrationality/evidence

[[theory/g1_tower/L824_normalized_cluster_seed_irrationality/_index|..]]

[[theory/g1_tower/L824_normalized_cluster_seed_irrationality/evidence/main.py|main.py]]: ...

[[theory/g1_tower/L824_normalized_cluster_seed_irrationality/evidence/verify/_index|verify/]]: Whole-conclusion L824 review, complete independent grade, exact subjects and rerunnable keepers, with L823 accepted before the consuming deduction.

***

From the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L824_normalized_cluster_seed_irrationality/evidence/main.py
```

The program uses exact integers, fractions and the shared Checker.
It checks 128 blocks for four fully specified choice sequences,
including the exact integer interpretation of the floor involving
log_2(3). A finite compatible cylinder seed checks the normalized
tail identity, its fixed denominator and exact local error at
selected prefixes. Sign and boundary mutations must be detected.

The complete default sample runs in a few seconds; `--quick` has
the same domain. Failure exits nonzero, including under `python -O`.
No cached result or floating-point estimate is used.

The infinite source theorem, irrationality for every choice
sequence, DIV* and TENDING are proved in the
[[theory/g1_tower/L824_normalized_cluster_seed_irrationality/_proof|argument]].
No finite compatible seed is itself evidence for those conclusions.
