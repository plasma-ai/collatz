---
name: theory/models_computation/L9498_paired_block_valuation_resets/evidence
title: "Executable evidence"
desc: "Full-parity controls for the switching family and finite two-block cylinders."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T14:43:32Z
---

# Executable evidence

[[theory/models_computation/L9498_paired_block_valuation_resets/_index|..]]

[[theory/models_computation/L9498_paired_block_valuation_resets/evidence/main.py|main.py]]: ...

***

Run:

    uv run --no-sync python wiki/theory/models_computation/L9498_paired_block_valuation_resets/evidence/main.py

Default and quick modes have the same full coverage. The dependencies are Python standard-library exact arithmetic and tools.Checker/evidence_parser. Expected runtime is a few seconds. The checker replays 8190 finite words through twelve blocks, 36 positive affine-family controls, both switching directions at R=7,9,10,20,40,80 and the two-edge dual. Finite controls calibrate the symbolic proof; they do not exclude an aperiodic infinite source.
