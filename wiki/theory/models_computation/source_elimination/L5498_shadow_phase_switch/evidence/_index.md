---
name: theory/models_computation/source_elimination/L5498_shadow_phase_switch/evidence
desc: "Exact native phase words, bounded exit relations, positive merger calibrations, actual original congruences and complete control cycles."
tags: []
sources: []
created: 2026-10-27T12:50:00Z
updated: 2026-10-27T12:54:58Z
---

# theory/models_computation/source_elimination/L5498_shadow_phase_switch/evidence

[[theory/models_computation/source_elimination/L5498_shadow_phase_switch/_index|..]]

[[theory/models_computation/source_elimination/L5498_shadow_phase_switch/evidence/main.py|main.py]]: ...

***

From the repository root run `uv run --no-sync python wiki/theory/models_computation/source_elimination/L5498_shadow_phase_switch/evidence/main.py`.
Runtime is a few seconds, with memory below1 GiB. The checker uses
exact integers and rational arithmetic and fails on any broken obligation.

The input `assets/phase_switch.json` contains four finite phase words
and three actual-original congruences. The checker recomputes those
inputs, checks q=3 through30 with all three exit parities and four
shadow lengths per q, and checks30 two-parameter mergers with their
original exponent lifts. Generic positive Y calibrations test literal
words; only the exponent congruences are claimed as original-family
lifts. The proof supplies the all-parameter recurrence and early-rank
bound. No finite test asserts global coverage or independent review.
