---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/evidence
desc: |
  Exact controls for signed repeated-word lifts, maximal repetition with
  unbounded lift, single-step mechanical-word transport, and the digit
  period/separation tests used by the global CARRY sketch.
tags: []
sources: []
created: 2026-10-20T19:53:00Z
updated: 2026-10-20T20:03:35Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/evidence

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/_index|..]]

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/evidence/main.py|main.py]]: ...

***

From the repository root run `uv run --no-sync python` with this folder's
`main.py`. Default and `--quick` have identical coverage. All binary
words of lengths 1 through 6 are tested at every seed from 1 through
96 for up to three copies. The unbounded-lift family uses repetition
lengths 1 through 8 and four values of its free parameter. Mechanical
cells have `1<=K<=A<=16`; every eligible unimodular pair in that grid
is checked. Exact modular order certificates and the two row-zero
collision controls are recomputed. The driver needs only stdlib and
`tools`, writes no files, and makes no inference about an infinite
divergent orbit.
