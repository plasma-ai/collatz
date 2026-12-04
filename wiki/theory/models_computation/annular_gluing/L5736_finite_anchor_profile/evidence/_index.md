---
name: theory/models_computation/annular_gluing/L5736_finite_anchor_profile/evidence
title: "Evidence for L5736"
desc: "Exact finite replay with explicit coverage, integer arithmetic and no independent-verification claim."
tags: []
sources: []
created: 2026-10-27T18:00:00Z
updated: 2026-10-27T18:14:49Z
---

# Evidence for L5736

[[theory/models_computation/annular_gluing/L5736_finite_anchor_profile/_index|..]]

[[theory/models_computation/annular_gluing/L5736_finite_anchor_profile/evidence/main.py|main.py]]: ...

***

All finite profile queries for four anchors, a 3000-bit source, a complete calibration partition and five members of the reverse-shell family. Expect a few seconds.

From the repository root, run
`uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5736_finite_anchor_profile/evidence/main.py`.
The shared [[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/evidence/_index|evidence specification]] identifies
the local implementations, exact public inputs and full command interface.
All required inputs resolve from an ordinary clone. Decisions use integers
or exact fractions; obligations remain active under `python -O` and a failed
obligation gives nonzero exit. Outputs are disposable and never premises.
The general proofs and their hypotheses must be read separately. These
checks do not prove uniform P16 or confer an independent tier.
