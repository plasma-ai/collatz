---
name: theory/g2_divergence/L4934_bounded_count_full_depth_obstruction
title: "Bounded odd-count discrepancy does not transfer formal H2"
desc: "Two explicit infinite formal tapes have count discrepancy at most eleven and growing gains, yet only one has cofinal bounded complete depth; bounded ordered-zero displacement gives a valid stronger transfer."
tags: []
sources: []
id: L4934
statement: |
  There are two infinite binary tapes with homogeneous ternary prefix
  gains tending to infinity and synchronous odd-count discrepancy between
  zero and eleven, such that the input has cofinal complete D at most 22
  and the output has finite D at every time but D(t) tends to infinity.
  Here depth is the remaining length of the current run of ones and
  D(t)=sup_(s>=0)(3d(t+s)-2s). No positive ordinary realizations of these
  tapes are asserted. In contrast, let two infinite tapes each have
  infinitely many zeros, whose ordered positions are q_j,qprime_j.
  If |qprime_j-q_j|<=L for every j and an integer L>=0, then
  D_output(t)<=D_input(t+L)+6L at every t>=0.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T23:00:00Z
updated: 2026-10-28T23:09:12Z
---

# Bounded odd-count discrepancy does not transfer formal H2

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4934_bounded_count_full_depth_obstruction/_proof|_proof]]: Two explicit infinite formal tapes have count discrepancy at most eleven and growing gains, yet only one has cofinal bounded complete depth; bounded ordered-zero displacement gives a valid stronger transfer.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent review or
formal verification is asserted. Its dependency roles are stated in the proof.

## How to verify

Read the proof and run the [[research/g2_original_source_carry/primitive_carry_bank/evidence/_index|retained exact evidence]]
from the repository root:

```sh
uv run --no-sync python -O wiki/research/g2_original_source_carry/primitive_carry_bank/evidence/main.py
```

The finite checks support the written proof and do not supply an ordinary
infinite trajectory or a missing minimum-conditioned estimate.

## Roadmap

A full-D argument must retain the placement of even steps or equivalent
future information. The exact paired-even identity in L4933 is one repair;
its actual original-source supplier is still missing. These formal tapes
do not refute the minimum-conditioned whole-target implication.
