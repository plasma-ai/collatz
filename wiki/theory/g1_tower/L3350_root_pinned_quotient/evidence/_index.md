---
name: theory/g1_tower/L3350_root_pinned_quotient/evidence
desc: Exact rational root geometry, complete integer kernels, source precision and sparse least-realizer controls.
tags: []
sources: []
created: 2026-10-27T08:10:00Z
updated: 2026-10-27T08:27:20Z
---

# theory/g1_tower/L3350_root_pinned_quotient/evidence

[[theory/g1_tower/L3350_root_pinned_quotient/_index|..]]

[[theory/g1_tower/L3350_root_pinned_quotient/evidence/main.py|main.py]]: ...

***

From the repository root, run `uv run --no-sync python -O wiki/theory/g1_tower/L3350_root_pinned_quotient/evidence/main.py`.
The driver checks five actual-map sources through normal cut 24,
300 deterministic dyadic Hermite lattices, and sparse prefixes through
order 20. The optional `--quick` grid is smaller. Runtime is a few seconds.

The helper `util/core.py` computes complete integer kernels using an
integer unimodular transformation, checks saturation, then computes
the exact rational unique-lift metric. It is shared with L3351 and L3352.
No factorization, floating optimization or cached output is a premise.
The explicit source-index counterexample is reconstructed from seed 97.
All checks survive Python optimization. Finite checks do not establish
an H1 upper estimate or independent verification.
