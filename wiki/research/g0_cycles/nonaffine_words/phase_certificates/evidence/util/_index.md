---
name: research/g0_cycles/nonaffine_words/phase_certificates/evidence/util
desc: "Integer arithmetic and complete candidate reductions used by the phase-certificate replay."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# research/g0_cycles/nonaffine_words/phase_certificates/evidence/util

***

`arithmetic.py` implements exact phase rows, unit clearing, centered residues
and variable-clock transport. `scans.py` implements the complete binary-pair
reduction and verifies every candidate emitted by `trinomial.cpp` with
unbounded Python integers. The entry point validates the C++ integer range
before invoking it. These helpers are evidence for the declared finite
statements, not source-selection theorems.
