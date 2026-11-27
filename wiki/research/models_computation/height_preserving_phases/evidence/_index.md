---
name: research/models_computation/height_preserving_phases/evidence
desc: "Original-law tree averaging diagnostics with exact modular arithmetic, exact omitted mass and finite coefficient identities."
tags: []
sources: []
created: 2026-10-24T21:00:00Z
updated: 2026-10-24T21:03:34Z
---

# research/models_computation/height_preserving_phases/evidence

[[research/models_computation/height_preserving_phases/_index|..]]

[[research/models_computation/height_preserving_phases/evidence/main.py|main.py]]: ...

***

Run `main.py`; both modes run the complete declared finite scope.
At length four it enumerates all 35,960 words of total height at most
32, with their exact geometric weights, at all 54 primitive frequencies
modulo 81. The omitted probability is exactly $5489/2^{32}$.
It compares pair-only and full tree averages, checks the interference
identity, and compares recursion with literal tree permutations.
Twenty additional cases compare the positive partition with the squared
tree modulus. Fixed-pair resonance is checked through conductor 20.

The modular arithmetic, word counts, integer identities and omitted
probabilities are exact. Complex evaluations and their tolerance checks
are floating diagnostics, not interval certificates or infinite Fourier
bounds. The entry point also retains the exact one-defect binomial
identity; its numerical phase comparisons have the same limited scope.
The bounded-coefficient replacement and composition counts are in
[[theory/models_computation/L1002_conditional_height_phase_observation/evidence/_index|L1002's
evidence]]. Output is disposable under `output/`.
