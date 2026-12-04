---
name: theory/models_computation/annular_gluing/L5741_unbounded_reverse_shell/evidence
title: "Evidence for L5741"
desc: "Exact finite replay with explicit coverage, integer arithmetic and no independent-verification claim."
tags: []
sources: []
created: 2026-10-27T18:00:00Z
updated: 2026-10-27T18:14:49Z
---

# Evidence for L5741

[[theory/models_computation/annular_gluing/L5741_unbounded_reverse_shell/_index|..]]

[[theory/models_computation/annular_gluing/L5741_unbounded_reverse_shell/evidence/main.py|main.py]]: ...

***

The L5736 group includes exact family instances at J=5,11,40,160,400; the general claim follows from its displayed algebra. Expect a few seconds.

From the repository root, run
`uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5741_unbounded_reverse_shell/evidence/main.py`.
The shared [[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/evidence/_index|evidence specification]] identifies
the local implementations, exact public inputs and full command interface.
All required inputs resolve from an ordinary clone. Decisions use integers
or exact fractions; obligations remain active under `python -O` and a failed
obligation gives nonzero exit. Outputs are disposable and never premises.
The general proofs and their hypotheses must be read separately. These
checks do not prove uniform P16 or confer an independent tier.
