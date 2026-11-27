---
name: theory/models_computation/source_elimination/L5512_word_constant_compiler/evidence
desc: "Exact native words, rank inequalities, original labels and complete positive control cycles."
tags: []
sources: []
created: 2026-10-27T22:50:25Z
updated: 2026-10-27T23:04:53Z
---

# theory/models_computation/source_elimination/L5512_word_constant_compiler/evidence

[[theory/models_computation/source_elimination/L5512_word_constant_compiler/_index|..]]

[[theory/models_computation/source_elimination/L5512_word_constant_compiler/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/theory/models_computation/source_elimination/L5512_word_constant_compiler/evidence/main.py

The entry point uses the shared retained helper `wiki/research/models_computation/recursive_source_guards/evidence/util/coverage.py` and its `assets/coverage_inputs.json` input beside the research evidence driver. It reads no scratch files or cached success. All arithmetic is exact and all failures remain active under optimized Python. The finite checks supplement the owning proof; they do not prove coverage of all original sources or award independent verification.

The compiler check reconstructs all possible odd counts, retaining one
word per count. It independently enumerates every formal word through
length7 to test the recurrence, and checks native/integral parity cylinders
for every word of lengths1,...,7. For the actual compressed originals
j=0 and j=18 of L5511, it checks each clock through46 and22 respectively.
The j0 grammars are all empty in that finite range; the j18 terminal has
both the nine-odd and ten-odd words. A finite state-count guard fails
instead of returning absence if exceeded. None of these retained checks
reaches it. No finite exclusion is claimed at later clocks or for other
companion cores. The helper's constants and words supply all inputs; no
asset or sampled exponent palette is consulted.

Dependencies are Python's standard library and the repository `tools` package.
Arithmetic uses integers and exact rational numbers. Runtime is normally
under a minute, with no Lean or external service. All four complete native
control cycles are checked in every mode.
