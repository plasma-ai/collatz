---
name: theory/models_computation/source_elimination/L5505_linear_negative_preludes/evidence
desc: "Exact native compiler panels and explicit qualification counterexamples."
tags: []
sources: []
created: 2026-10-27T20:30:00Z
updated: 2026-10-27T20:38:33Z
---

# theory/models_computation/source_elimination/L5505_linear_negative_preludes/evidence

[[theory/models_computation/source_elimination/L5505_linear_negative_preludes/_index|..]]

[[theory/models_computation/source_elimination/L5505_linear_negative_preludes/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/theory/models_computation/source_elimination/L5505_linear_negative_preludes/evidence/main.py

The deterministic driver checks4,356 cases covering every unit target,
every forbidden lift and two admissible lengths for q=2,...,6. Ninety
further cases use q=7,13,53,80,120. Each case recomputes the exact
numerator and runs the native rational path. Integer and denominator-three
fallbacks, the q=2,A=2 failure and its separate fallback, and the height
and precision counterexamples are checked explicitly.

The infinite theorem uses the proof's digit invariant, not these finite
panels. Arithmetic is exact; Checker remains active under optimized
Python. There is no external input. Runtime is a few seconds.
