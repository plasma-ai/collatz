---
name: theory/models_computation/source_elimination/L5511_terminal_companion_switch/evidence
desc: "Exact native words, rank inequalities, original labels and complete positive control cycles."
tags: []
sources: []
created: 2026-10-27T22:50:25Z
updated: 2026-10-27T23:04:53Z
---

# theory/models_computation/source_elimination/L5511_terminal_companion_switch/evidence

[[theory/models_computation/source_elimination/L5511_terminal_companion_switch/_index|..]]

[[theory/models_computation/source_elimination/L5511_terminal_companion_switch/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/theory/models_computation/source_elimination/L5511_terminal_companion_switch/evidence/main.py

The entry point uses the shared retained helper `wiki/research/models_computation/recursive_source_guards/evidence/util/coverage.py` and its `assets/coverage_inputs.json` input beside the research evidence driver. It reads no scratch files or cached success. All arithmetic is exact and all failures remain active under optimized Python. The finite checks supplement the owning proof; they do not prove coverage of all original sources or award independent verification.

The terminal check uses modular exponentiation for the exact N
progression, the K integrality/ternary guard and both terminal binary
guards. It checks the negative-ten cycle's affine map, the original-rank
bounds and the final22-letter merger. Every odd source checkpoint,
including the endpoint only on the stronger guard, is checked using exact
rational coefficient inequalities at M=400. The proof extends them to all
M>=400; it does not numerically traverse the enormous original. The
constants and words in the helper are all required inputs; this mode
reads no asset.

Dependencies are Python's standard library and the repository `tools` package.
Arithmetic uses integers and exact rational numbers. Runtime is normally
under a minute, with no Lean or external service. All four complete native
control cycles are checked in every mode.
