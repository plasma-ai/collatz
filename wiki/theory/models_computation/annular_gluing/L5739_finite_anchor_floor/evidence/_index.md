---
name: theory/models_computation/annular_gluing/L5739_finite_anchor_floor/evidence
title: "Evidence for L5739"
desc: "Exact finite replay with explicit coverage, integer arithmetic and no independent-verification claim."
tags: []
sources: []
created: 2026-10-27T18:00:00Z
updated: 2026-10-27T18:14:49Z
---

# Evidence for L5739

[[theory/models_computation/annular_gluing/L5739_finite_anchor_floor/_index|..]]

[[theory/models_computation/annular_gluing/L5739_finite_anchor_floor/evidence/main.py|main.py]]: ...

***

The default checks every eligible anchor below 2^29 and all thirteen complete source partitions. Expect tens of minutes, below 2 GiB. --quick checks only 10000 anchors in [4194304,4254304); it does not establish the full floor. --part/--parts divide the complete interval; every part is required. No cached output is read.

From the repository root, run
`uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5739_finite_anchor_floor/evidence/main.py`.
The shared [[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/evidence/_index|evidence specification]] identifies
the local implementations, exact public inputs and full command interface.
All required inputs resolve from an ordinary clone. Decisions use integers
or exact fractions; obligations remain active under `python -O` and a failed
obligation gives nonzero exit. Outputs are disposable and never premises.
The general proofs and their hypotheses must be read separately. These
checks do not prove uniform P16 or confer an independent tier.
