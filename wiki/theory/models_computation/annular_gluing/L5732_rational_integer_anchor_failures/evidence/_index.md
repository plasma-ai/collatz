---
name: theory/models_computation/annular_gluing/L5732_rational_integer_anchor_failures/evidence
title: "Rational P16 failures with a fixed integer anchor \u2014 evidence"
desc: "Exact deterministic evidence for the stated claim; author standing only."
tags: []
sources: []
created: 2026-10-27T16:00:00Z
updated: 2026-10-27T16:03:29Z
---

# Rational P16 failures with a fixed integer anchor — evidence

[[theory/models_computation/annular_gluing/L5732_rational_integer_anchor_failures/_index|..]]

[[theory/models_computation/annular_gluing/L5732_rational_integer_anchor_failures/evidence/main.py|main.py]]: ...

***

The L5732 group replays four exact source fractions from `rational_bridge.json` and `rational_buffer.json`; the bounded-run claim concerns the two bridge inputs. The checker recomputes actual rational trajectories, all required maxima, first supports, core inequalities, literal integral suffix lengths, one-run lengths, exact source-cell rejection and neighboring integer ranks. Expected runtime: seconds, below 1 GiB. These are inputs constructed by reverse credit scheduling, with no external theorem or discovery output used as a premise.

The implementation is the corresponding group of
[[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/evidence/_index|the source-height evidence suite]]. It uses only retained inputs, exact integer or Fraction arithmetic, and explicit checks that remain active under Python optimization. Cached success output is not an input. General deductions are in the claim's argument; finite replay does not establish uniform P16.
