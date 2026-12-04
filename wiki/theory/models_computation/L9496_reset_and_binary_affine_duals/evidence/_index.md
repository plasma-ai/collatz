---
name: theory/models_computation/L9496_reset_and_binary_affine_duals/evidence
title: "Executable evidence"
desc: "Complete integer replays of three duals and two failed finite fits."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-12-04T04:00:12Z
---

# Executable evidence

[[theory/models_computation/L9496_reset_and_binary_affine_duals/_index|..]]

[[theory/models_computation/L9496_reset_and_binary_affine_duals/evidence/main.py|main.py]]: ...

***

Run:

    uv run --no-sync python wiki/theory/models_computation/L9496_reset_and_binary_affine_duals/evidence/main.py

Default and quick modes have the same full coverage. The dependencies are Python standard-library exact arithmetic and tools.Checker/evidence_parser. Expected runtime is a few seconds. Coverage is all 128 symbolic reset columns, 31752 pair-guard columns, 8192 binary coordinate columns, length and constant columns, positive required margins, both finite readouts and their failures, and native cycles. Exact weights and readout coefficients are retained inputs; stored success labels and floating data are not used.

`assets/README.md` describes the files in `assets/`.
