---
name: theory/models_computation/annular_gluing/L5738_three_crossing_exclusions/evidence
title: "Evidence for L5738"
desc: "Exact finite replay with explicit coverage, integer arithmetic and no independent-verification claim."
tags: []
sources: []
created: 2026-10-27T18:00:00Z
updated: 2026-10-27T18:14:49Z
---

# Evidence for L5738

[[theory/models_computation/annular_gluing/L5738_three_crossing_exclusions/_index|..]]

[[theory/models_computation/annular_gluing/L5738_three_crossing_exclusions/evidence/main.py|main.py]]: ...

***

All three complete source partitions, including every child-count identity and singleton rank test. Expect a few minutes.

From the repository root, run
`uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5738_three_crossing_exclusions/evidence/main.py`.
The shared [[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/evidence/_index|evidence specification]] identifies
the local implementations, exact public inputs and full command interface.
All required inputs resolve from an ordinary clone. Decisions use integers
or exact fractions; obligations remain active under `python -O` and a failed
obligation gives nonzero exit. Outputs are disposable and never premises.
The general proofs and their hypotheses must be read separately. These
checks do not prove uniform P16 or confer an independent tier.
