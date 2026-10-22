---
name: theory/g1_tower/L827_positive_anchor_backtrace_bound/evidence
desc: |
  Literal finite-word checks of the positive-anchor inverse bound,
  branch realization, empty-word boundary, and controls for the
  coefficient, ternary-depth and carrier-sign hypotheses.
tags: []
sources: []
created: 2026-10-20T15:15:00Z
updated: 2026-10-20T15:35:15Z
---

# theory/g1_tower/L827_positive_anchor_backtrace_bound/evidence

[[theory/g1_tower/L827_positive_anchor_backtrace_bound/_index|..]]

[[theory/g1_tower/L827_positive_anchor_backtrace_bound/evidence/main.py|main.py]]: ...

***

The entry point `main.py` enumerates every Boolean word of length
zero through ten, using ordinary integer arithmetic. For each word
with one-count `a`, it tests the positive anchors and coefficients
`(alpha,beta)=(2,1),(4,1),(3,2),(5,5)` and seeds
`n=k*3^a`, `k=1,2,5`. Every integral inverse is checked by direct
forward iteration, including the complete parity word and both
endpoints. It also tests the empty word and the named hypothesis
controls in the proof.

Default and `--quick` run the same finite check, expected to finish
within a few seconds. There are no external inputs or output files.
The universal bound is proved in the
[[theory/g1_tower/L827_positive_anchor_backtrace_bound/_proof|written argument]];
this enumeration is a finite author diagnostic, not its replacement.
