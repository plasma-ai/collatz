---
name: theory/models_computation/L5824_negative_reserve_minima/evidence
desc: "Exact local potential checks and complete inverse-query comparisons for both negative-cycle phases."
tags: []
sources: []
created: 2026-10-27T12:45:00Z
updated: 2026-10-27T13:12:19Z
---

# theory/models_computation/L5824_negative_reserve_minima/evidence

[[theory/models_computation/L5824_negative_reserve_minima/_index|..]]

[[theory/models_computation/L5824_negative_reserve_minima/evidence/main.py|main.py]]: ...

***

The entry point checks the local potential inequalities for 2<=v<100000,
then compares both formulas against complete inverse queries for K=0,...,12
and units 1,...,80 (2074 admissible inputs). It retains the literal P,U,V
guards and verifies every inverse edge against S. Exact integer and rational
arithmetic is used. Runtime is seconds; no external theorem or data is needed.

The general inequalities and all-parameter minima follow from the
[[theory/models_computation/L5824_negative_reserve_minima/_proof|written proof]],
not from a finite cutoff. The reusable helpers in util/core.py contain no
discovery output and are also used by the neighboring capture evidence.
