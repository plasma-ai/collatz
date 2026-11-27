---
name: research/g0_cycles/higher_support_literal_descent/source_traces/evidence
desc: "Exact replay of corrected source traces, native conductor projections, literal returns and original-rank controls."
tags: []
sources: []
created: 2026-10-28T01:13:25Z
updated: 2026-10-28T01:13:25Z
---

# research/g0_cycles/higher_support_literal_descent/source_traces/evidence

[[research/g0_cycles/higher_support_literal_descent/source_traces/_index|..]]

[[research/g0_cycles/higher_support_literal_descent/source_traces/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_traces/evidence/main.py`.
The complete run takes seconds, uses exact Python integers and fractions,
and writes no output files. It imports the installed repository tools package.
There is no reduced check or external data dependency.

`assets/sources.json` holds all 22 trace sources and the additional
eight-phase projection source. The two four-phase calibration sources were
found by a finite progression search among block numerators; the replay uses
their retained words and does not repeat discovery. Every other source is a
declared calibration, native control or explicit repaired example on the
[[research/g0_cycles/higher_support_literal_descent/source_traces/_index|mathematical account]].

`assets/traces.json` and `assets/projections.json` retain the exact candidate
coverage and witnesses, including failures, decoded words, phase values,
conductor admission and original primitive ranks. They are comparison inputs:
the entry point recomputes the constructions from the source words, verifies
their equations and compares the complete resulting records. Cached success
is not used. The helpers raise explicit exceptions on a failed obligation;
these checks and the shared Checker remain active under Python optimization.

The trace test tries all balanced rootings and proper divisor folds of each
source, and correction vectors with entries in {-1,0,1}. The projection test
uses all common-divisor count reductions, arithmetic and harmonic phase
centers, translations in {-1,0,1}, and both bounding odd native lattice points.
For negative controls, rank uses absolute maximum. Repeated presentations are
compared at their original primitive periods. All target fine edges and the
seam are checked; a seed or a macro identity is not counted as a return.

This is author-recorded finite evidence. It neither proves ordinary decoder
nonemptiness nor supplies a uniform rank bound. The universal conditional
claims have written proofs; no independent tier is asserted.
