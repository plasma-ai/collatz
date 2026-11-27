---
name: theory/models_computation/annular_gluing/L5731_two_anchor_exclusions/evidence
title: "Complete source exclusions for two fixed critical anchors \u2014 evidence"
desc: "Exact deterministic evidence for the stated claim; author standing only."
tags: []
sources: []
created: 2026-10-27T16:00:00Z
updated: 2026-10-27T16:03:29Z
---

# Complete source exclusions for two fixed critical anchors — evidence

[[theory/models_computation/annular_gluing/L5731_two_anchor_exclusions/_index|..]]

[[theory/models_computation/annular_gluing/L5731_two_anchor_exclusions/evidence/main.py|main.py]]: ...

***

The L5731 group is the complete computation, not a sample. It first regenerates the small gain-obstruction trees, then both exact partitions, every interval guard, every split count and every singleton rank check. A 30000000-cell safety limit is above the declared complete visits; exhausting it fails the evidence. No success log is read. Expected runtime: roughly ten minutes on one CPU, below 1 GiB. The two large integers and the constants in the proof are the full input. The inherited L5014 finite-core census is used at its held standing and is not rerun by this entry point.

The implementation is the corresponding group of
[[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/evidence/_index|the source-height evidence suite]]. It uses only retained inputs, exact integer or Fraction arithmetic, and explicit checks that remain active under Python optimization. Cached success output is not an input. General deductions are in the claim's argument; finite replay does not establish uniform P16.
