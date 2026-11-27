---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/terminal_arithmetic
title: Exact terminal arithmetic evidence
desc: Recompute native terminal witnesses, the full three-odd finite reduction and fixed-original calibrations with their precise scopes.
tags: []
sources: []
created: 2026-10-28T08:40:00Z
updated: 2026-10-28T08:57:21Z
---

# Exact terminal arithmetic evidence

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/terminal_arithmetic/main.py|main.py]]: ...

***

The mathematical owner is the
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/terminal_arithmetic|changing-carry terminal argument]].
Run from the repository root:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/terminal_arithmetic/main.py

The default checks eight components sequentially, normally in under a
minute. It needs only the repository Python environment and standard
library. Every equality, congruence and logarithm enclosure uses exact
integer or rational arithmetic. Every failed obligation, including an
exhausted trace cap, returns nonzero, also under Python optimization.
An optional --only selects one named component and reduces coverage.

The two assets retain exact mathematical witnesses:

- original_terminal_witnesses.json specifies the two actual original
  terminals, complete native words, first all-smaller-donor meetings and
  unchanged prices. The checker reconstructs every smaller donor's entire
  orbit to its first 1 and includes the cycle before comparing.
- three_odd_reduction.json specifies all 48 modular roots, the two
  unimodular rational fractions and all 36 final native cases used in
  L10366. The checker recomputes every entry. Its finite completeness
  depends on the written Yu/Matveev reduction; it proves no imported
  theorem by itself.

The other components preserve finite calibrations and the explicitly
proved affine identities. The unchanged large-source replay reads
the retained original and reset witnesses under
wiki/research/models_computation/recursive_source_guards/evidence/assets/.
Its formal-profile window through 256 does not extend the separate
all-offset/two-clock qualification through 161.

The checker writes only ignored output logs and regenerated tables.
Those outputs are disposable and are never accepted instead of replay.
