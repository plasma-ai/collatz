---
name: theory/g2_divergence/L4871_original_word_edit_constraints/evidence
title: "L4871 — exact evidence and its scope"
desc: "Deterministic finite domains, exact controls and limits of the mathematical checks."
tags: []
sources: []
created: 2026-10-27T19:15:00Z
updated: 2026-10-27T19:17:30Z
---

# L4871 — exact evidence and its scope

[[theory/g2_divergence/L4871_original_word_edit_constraints/_index|..]]

[[theory/g2_divergence/L4871_original_word_edit_constraints/evidence/main.py|main.py]]: ...

***

The entry point reconstructs the complete first-one histories of all
integers 1,...,27 and verifies sigma(27)=12 and max sigma(m)=0 for m<27.
The proof explains why this finite certificate excludes every equal-clock,
equal-weight common future of 27 with a smaller positive original.
The complete 23547 and 256 words are replayed to endpoint one, and the
sixteen ordered displacements and exact original price are checked.
The 13-to-118/9 unit-shift control is retained with its actual input word.

A second exact rational check follows 512 steps of the formal slowly
growing affine control. It checks the height bounds, no successive unit
gaps, exact accumulated-cost identity and the explicit first parity
failure at the even integer four. Its final A exceeds 100. This is
not an ordinary parity orbit and is not a counterexample to L528 or
to an estimate restricted to ordinary divergent sources.

The driver uses Python integers and fractions, explicit failure conditions
and tools.Checker. It writes no output, needs no external inputs and
normally runs in a few seconds. Full and quick domains coincide. The
scope of the infinite statements is supplied by the proof, not by
extrapolating a finite census.
