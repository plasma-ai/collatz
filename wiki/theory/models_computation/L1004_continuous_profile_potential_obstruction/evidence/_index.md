---
name: theory/models_computation/L1004_continuous_profile_potential_obstruction/evidence
title: "Evidence for L1004"
desc: "Exact forced words and high-mass coherent corridors test the profile obstruction without numerical trigonometry."
tags: []
sources: []
created: 2026-10-24T22:55:26Z
updated: 2026-10-24T22:59:14Z
---

# Evidence for L1004

[[theory/models_computation/L1004_continuous_profile_potential_obstruction/_index|..]]

[[theory/models_computation/L1004_continuous_profile_potential_obstruction/evidence/main.py|main.py]]: ...

***

From the repository root, run:

    uv run --no-sync python wiki/theory/models_computation/L1004_continuous_profile_potential_obstruction/evidence/main.py

Both modes run the full fixtures. Arithmetic is exact integer or rational.
The operator uses the rational lower phase bound max(3/4,1-3x^2), valid
for both stated factors. The fixtures check primitive unit-to-bulk and
shallow-to-deep words, fixed grouping lengths 1-6, exact successor
composition and negation. One-step truncated sums are explicitly lower
bounds, since all omitted terms are nonnegative.

For the coherent event in the proof, a coefficient recurrence sums EVERY
original-law path in its stated corridor at N=256,512,1024,2048,4096.
The exact probability is greater than 99/100 in each of these five cases.
Three smaller cases, N=64,96,128, agree with an independent rational
column-height recurrence. Each computed probability also exceeds the
proved maximal-variance lower bound. The phase product retains its exact
rational lower bound. These tests include 2,358 explicit obligations;
their mathematical roles, not their count, support the proof's indexing.

No numerical trigonometry, sampling or empirical limiting rate is used.
Outputs under ignored `output/` are disposable; exact inputs are in the
code. The full run takes a few seconds. Finite results do not establish
uniform continuity of any proposed potential or prove the all-scale
obstruction; that argument is on the proof page. Failed checks exit
nonzero under Python -O.
