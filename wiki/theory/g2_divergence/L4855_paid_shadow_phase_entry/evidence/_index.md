---
name: theory/g2_divergence/L4855_paid_shadow_phase_entry/evidence
title: Whole-prefix phase and exit checks
desc: Two exact word identities, original ternary payment and 64 fixed ordinary paths verify the conditional repair.
tags: []
sources: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T08:59:53Z
---

# Whole-prefix phase and exit checks

[[theory/g2_divergence/L4855_paid_shadow_phase_entry/_index|..]]

[[theory/g2_divergence/L4855_paid_shadow_phase_entry/evidence/main.py|main.py]]: ...

***

Run `main.py` by the command on
[[theory/g2_divergence/L4855_paid_shadow_phase_entry/_index|the claim card]].
Full and quick modes perform the same exact checks, normally within seconds.
Only integer and Fraction arithmetic and the repository Checker are needed.
The entire 92-letter return and all other proof-critical words are in the
program. No discovery search, carry-policy asset or private path is consumed.

The 64 finite paths use B-repeat counts 0,1,17,63, later zero gaps
0,1,19,71 and later common-one runs 0,1,23,47. Each keeps one input
integer and one originally smaller output through the complete entry,
phase copies, return and a finite continuation in L4853's graph. The
checker independently verifies the endpoint formula and literal parities.

Seven checks pass under optimized Python. They also verify the smallest
positive binary guard, the complete twenty-step acquisition and the two
nonzero cousin residuals. The proof carries the conditional infinite
conclusion; neither the path count nor the fixed return supplies actual
coverage on an arbitrary ordinary source.
