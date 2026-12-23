---
name: theory/models_computation/pair_trace/L1408_maximum_clock_payment/evidence
desc: "Exact positive window witnesses, the first visit from 233 to one and affine score comparisons for both terminal phases."
tags: []
sources: []
created: 2026-10-24T20:45:00Z
updated: 2026-12-22T21:08:49Z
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
inputs or output files and runs in a few seconds. The pair 27,28
refutes C=1 for every fixed beta>=0.

It also checks the first visit from 233 to one at step 54 and the
29 odd departures in the six successive blocks of nine steps. For each
of (233,1,D) and (233,2,D), it subtracts D^2 and compares affine
scores by their slopes and values at D=5. This certifies the old
quadratic envelope for every D>=5. The checks include the grouped
lag table for phase one, both old product bounds and the values at
lag 17 before changing the penalty from 17 to 16.
Direct positive traces replay n=156977263 at time 506 and n=844995354
at time 178, with respective beta=0 increments 599/2 and 1551/2.
Only the first is also bounded below here for every beta>=0.
The [refutation](../_refutation.md) supplies unbounded reachability
at (233,1,D) by a separate first-visit and coalescence argument.
