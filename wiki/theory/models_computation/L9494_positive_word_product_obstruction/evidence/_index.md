---
name: theory/models_computation/L9494_positive_word_product_obstruction/evidence
title: "Executable evidence"
desc: "Exact affine identities and bulk counts calibrate the analytic proof."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T14:43:32Z
---

# Executable evidence

[[theory/models_computation/L9494_positive_word_product_obstruction/_index|..]]

[[theory/models_computation/L9494_positive_word_product_obstruction/evidence/main.py|main.py]]: ...

***

Run:

    uv run --no-sync python wiki/theory/models_computation/L9494_positive_word_product_obstruction/evidence/main.py

Default and quick modes have the same full coverage. The dependencies are Python standard-library exact arithmetic and tools.Checker/evidence_parser. Expected runtime is a few seconds. Checks cover literal odd chains, the one-block family and exact joint bulk counts. They do not prove the asymptotic separator estimate or raise its standing.
