---
name: research/models_computation/recursive_source_guards/changing_centers/evidence
desc: "Complete finite exponent panels for the open unblocking bound and exact native control cycles."
tags: []
sources: []
created: "2026-10-28T10:00:00Z"
updated: 2026-10-28T11:05:44Z
---

# research/models_computation/recursive_source_guards/changing_centers/evidence

[[research/models_computation/recursive_source_guards/changing_centers/_index|..]]

[[research/models_computation/recursive_source_guards/changing_centers/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/research/models_computation/recursive_source_guards/changing_centers/evidence/main.py

The default checks all 1114111 inputs in the three displayed panels,
using caps 1024, 2048 and 2048 respectively. The input and expected
domain summaries are in `assets/panels.json`. Native letters, first
crossings, maxima, tail counts and the candidate inequality 2^b<=A^32
are recomputed, never inferred from stored success. A bounded prefix
that does not cross would fail the test, not be silently discarded.
The complete native cycles of 3x-1 through 1,5,17 and 5x+1 through
1,13,17 check the shifted E-sum identity and the stated multipliers.

Expected runtime is under two minutes and memory under 1 GiB.
All mathematical checks use exact integers or fractions and remain
active under `python -O`. Failure exits nonzero. These are author
experiments on finite domains, not proof of the candidate universal
bound. Dependencies are the Python standard library and the repository
tools package. No cached output or private artifact is consumed.
