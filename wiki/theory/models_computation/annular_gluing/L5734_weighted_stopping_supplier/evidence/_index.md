---
name: theory/models_computation/annular_gluing/L5734_weighted_stopping_supplier/evidence
title: "Universal stopping of a linearly weighted orbit height \u2014 evidence"
desc: "Exact deterministic evidence for the stated claim; author standing only."
tags: []
sources: []
created: 2026-10-27T16:00:00Z
updated: 2026-10-27T16:03:29Z
---

# Universal stopping of a linearly weighted orbit height — evidence

[[theory/models_computation/annular_gluing/L5734_weighted_stopping_supplier/_index|..]]

[[theory/models_computation/annular_gluing/L5734_weighted_stopping_supplier/evidence/main.py|main.py]]: ...

***

The shared L5729 replay computes each first ordinary dip, proves the displayed strict exponential comparison, checks positive weighted drift and computes the actual P16 first drop. The infinite-time nondrop then follows from positivity, as proved above. Expected runtime: seconds to a minute; exact integer arithmetic.

The implementation is the corresponding group of
[[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/evidence/_index|the source-height evidence suite]]. It uses only retained inputs, exact integer or Fraction arithmetic, and explicit checks that remain active under Python optimization. Cached success output is not an input. General deductions are in the claim's argument; finite replay does not establish uniform P16.
