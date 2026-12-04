---
name: theory/models_computation/annular_gluing/L5737_first_crossing_anchor/evidence
title: "Evidence for L5737"
desc: "Exact finite replay with explicit coverage, integer arithmetic and no independent-verification claim."
tags: []
sources: []
created: 2026-10-27T18:00:00Z
updated: 2026-10-27T18:14:49Z
---

# Evidence for L5737

[[theory/models_computation/annular_gluing/L5737_first_crossing_anchor/_index|..]]

[[theory/models_computation/annular_gluing/L5737_first_crossing_anchor/evidence/main.py|main.py]]: ...

***

Ten named integer first crossings, four common-profile window replays, both retained rational failures at their actual integer crossings, and four native cycles. Expect a few seconds.

From the repository root, run
`uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5737_first_crossing_anchor/evidence/main.py`.
The shared [[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/evidence/_index|evidence specification]] identifies
the local implementations, exact public inputs and full command interface.
All required inputs resolve from an ordinary clone. Decisions use integers
or exact fractions; obligations remain active under `python -O` and a failed
obligation gives nonzero exit. Outputs are disposable and never premises.
The general proofs and their hypotheses must be read separately. These
checks do not prove uniform P16 or confer an independent tier.
