---
name: theory/models_computation/pair_trace/L1408_maximum_clock_payment/evidence
desc: "Exact positive window witnesses and a symbolic fixed-gate comparison exclude smaller constants while leaving L1408 open."
tags: []
sources: []
created: 2026-10-24T20:45:00Z
updated: 2026-10-24T22:51:42Z
---

# theory/models_computation/pair_trace/L1408_maximum_clock_payment/evidence

[[theory/models_computation/pair_trace/L1408_maximum_clock_payment/_index|..]]

[[theory/models_computation/pair_trace/L1408_maximum_clock_payment/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python wiki/theory/models_computation/pair_trace/L1408_maximum_clock_payment/evidence/main.py`.

The full deterministic integer and rational check evaluates both exact
windows for the pair 27,28, verifies a shared maximizer of the compensated
score and run-end product in each, checks the new-record identity for both
clocks at beta=0 and the finite terminal time, and retains the E_2
calibration and both cyclic controls. It has no external
inputs or output files and runs in a few seconds. It refutes C=1 for every
fixed beta>=0; it does not refute or establish the open existence of a
larger uniform C in L1408. Successful finite execution awards no tier.

It also checks the old fixed-gate score as an affine polynomial in D,
its product envelope, and the new lag-17 value. Comparing slopes and
values at D=5 certifies the stated gate inequality for all D>=5.
Direct positive traces replay n=156977263 at time 506 and n=844995354
at time 178, with respective beta=0 increments 599/2 and 1551/2.
Only the first is also bounded below for every beta>=0. The symbolic
inequality does not certify unbounded reachable discrepancies at the gate.
