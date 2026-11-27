---
name: theory/models_computation/source_elimination/L5508_uniform_packet_merger/evidence
desc: "Exact native words, rank inequalities, original labels and complete positive control cycles."
tags: []
sources: []
created: 2026-10-27T22:50:25Z
updated: 2026-10-27T23:04:53Z
---

# theory/models_computation/source_elimination/L5508_uniform_packet_merger/evidence

[[theory/models_computation/source_elimination/L5508_uniform_packet_merger/_index|..]]

[[theory/models_computation/source_elimination/L5508_uniform_packet_merger/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/theory/models_computation/source_elimination/L5508_uniform_packet_merger/evidence/main.py

The entry point uses the shared retained helper `wiki/research/models_computation/recursive_source_guards/evidence/util/coverage.py` and its `assets/coverage_inputs.json` input beside the research evidence driver. It reads no scratch files or cached success. All arithmetic is exact and all failures remain active under optimized Python. The finite checks supplement the owning proof; they do not prove coverage of all original sources or award independent verification.

The clock check composes both23-letter words, checks their full binary
cylinders, and verifies the exact odd-checkpoint coefficient and intercept
inequalities at ell=12. The proof shows why those inequalities extend to
all ell>=12. It replays original CRT examples for ell=5,...,25,32,64,100,
checks signed boundaries and pulls back the old j3 guard. No sampled
extension is used as an infinite proof. The words and integers in the
helper are the complete required inputs; this mode reads no asset.

Dependencies are Python's standard library and the repository `tools` package.
Arithmetic uses integers and exact rational numbers. Runtime is normally
under a minute, with no Lean or external service. All four complete native
control cycles are checked in every mode.
