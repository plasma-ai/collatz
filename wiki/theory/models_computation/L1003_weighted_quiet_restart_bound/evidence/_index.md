---
name: theory/models_computation/L1003_weighted_quiet_restart_bound/evidence
title: "Evidence for L1003"
desc: "Exact exit and Green identities, independently computed finite capacities and common-frequency two-restart diagnostics."
tags: []
sources: []
created: 2026-10-24T22:55:26Z
updated: 2026-10-24T22:59:14Z
---

# Evidence for L1003

[[theory/models_computation/L1003_weighted_quiet_restart_bound/_index|..]]

[[theory/models_computation/L1003_weighted_quiet_restart_bound/evidence/main.py|main.py]]: ...

***

From the repository root, run:

    uv run --no-sync python wiki/theory/models_computation/L1003_weighted_quiet_restart_bound/evidence/main.py

Both modes run the full fixtures, using Python integers and Fraction.
The 3,900 exit, overshoot, Green and path-recursion checks use tops 1-28,
overshoots through 12, and five discount choices through Green degree 24.
Eight small capacities are compared with a separate column-height recurrence;
negation gives 24 independent comparisons. Four input states
(40,40,-55105), (32,30,1), (64,72,1), (96,108,1), written (N,s,R), are
then composed twice in each of the next-quiet and allow-shallow modes,
with height cutoff 2N above each old top. The successor core is retained.
Escaped weighted mass is an explicit upper error. Pre-exit losses are
relaxed to one, so these diagnostics are not the exact Fourier energy.

No samples, fitted rates or floating-point decisions are used. The
optional approximate fields only display exact rational values. Results
are written under ignored `output/`; all necessary inputs are in the
implementation. The run takes a few seconds in a normal environment.
A finite computation does not prove the uniform analytic estimate or a
global composition bound. Failed checks have nonzero exit under Python -O.
