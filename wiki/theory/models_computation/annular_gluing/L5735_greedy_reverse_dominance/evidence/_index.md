---
name: theory/models_computation/annular_gluing/L5735_greedy_reverse_dominance/evidence
title: "Greedy dominance in a strict reverse-ballot tree \u2014 evidence"
desc: "Exact deterministic evidence for the stated claim; author standing only."
tags: []
sources: []
created: 2026-10-27T16:00:00Z
updated: 2026-10-27T16:03:29Z
---

# Greedy dominance in a strict reverse-ballot tree — evidence

[[theory/models_computation/annular_gluing/L5735_greedy_reverse_dominance/_index|..]]

[[theory/models_computation/annular_gluing/L5735_greedy_reverse_dominance/evidence/main.py|main.py]]: ...

***

The shared L5729 replay checks both explicit words letter by letter, literal divisibility, positivity, oddness, all strict ballot inequalities, each greedy minimum and the alternative depth-eighteen extension. Expected runtime: seconds to a minute including the shared calibration group.

The implementation is the corresponding group of
[[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/evidence/_index|the source-height evidence suite]]. It uses only retained inputs, exact integer or Fraction arithmetic, and explicit checks that remain active under Python optimization. Cached success output is not an input. General deductions are in the claim's argument; finite replay does not establish uniform P16.
