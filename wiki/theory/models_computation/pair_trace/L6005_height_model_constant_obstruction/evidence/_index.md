---
name: theory/models_computation/pair_trace/L6005_height_model_constant_obstruction/evidence
desc: "An exact word-count upper bound refutes every height-model constant at most seventeen halves."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T06:07:30Z
---

# theory/models_computation/pair_trace/L6005_height_model_constant_obstruction/evidence

[[theory/models_computation/pair_trace/L6005_height_model_constant_obstruction/_index|..]]

[[theory/models_computation/pair_trace/L6005_height_model_constant_obstruction/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6005_height_model_constant_obstruction/evidence/main.py`.

The entry point computes the necessary-condition word count for the two starts 27 and 31 through the window from 6 to 55, checks actual survival, and verifies the strict rational inequality against the constant 17/2. It uses Python integers and fractions with the shared tools harness, no external input or output files, and normally takes seconds. Its bound need not equal the full reference mass; being an upper bound is sufficient for the stated refutation.

Successful execution supplies author evidence and awards no independent tier.
