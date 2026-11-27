---
name: theory/g0_cycles/L1106_near_joint_spacing_counterexample
title: "Original and transformed spacing can coexist at a near cell"
desc: "A positive rational 65-cycle passes original spacing and the primitive source-aware transform tests at a specified anchor."
tags: []
sources: []
id: L1106
statement: "At the coprime near cell (A,K)=(65,41), the exact word in the proof has reduced rational denominator D=22131145802542991. Every original-state two-sided spacing ratio is at least 30149887099957285/D>1. For its stated anchor, the L1090 transform divided by the gcd of its integer coefficient entries is positive and every distinct transformed pair has ratio at least 37253987557717308/D>1, where matched future and past contexts require equality of the complete labels (c_i,b_i) in 2^c_i*x_(i+1)=3*x_i+b_i, and their divisor is 2^(sum future c_i)*3^(number of past transitions)."
status: proved
tier: 0
depends_on: [L1090]
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T20:24:14Z
---

# Original and transformed spacing can coexist at a near cell

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1106_near_joint_spacing_counterexample/_proof|_proof]]: A fixed anchor, primitive integer-coefficient normalization, and the all-anchor limitation.

[[theory/g0_cycles/L1106_near_joint_spacing_counterexample/evidence/_index|evidence/]]: Exact finite spacing and residue witnesses, replayed through the shared entry point.

***

## Statement and standing

Author-recorded finite witness, tier 0. [_proof.md](_proof.md) specifies its
anchor, primitive normalization, and full source-aware matching rule.
[[theory/g0_cycles/L1090_full_tail_head_nonvanishing/_index|L1090 defines the
actual word transform]]; its integrality implication is preserved by the
primitive coefficient normalization used here.

The conclusion concerns one specified anchor. Among all 41 odd anchors,
only two pass every transformed spacing bound. Consequently this witness
does not refute a condition that imposes the bounds at every anchor.
It also does not assert that its transformed coordinates are integers or
form an autonomous 3x+1 orbit.

## Evidence

Run `uv run --no-sync python wiki/theory/g0_cycles/L1106_near_joint_spacing_counterexample/evidence/main.py`
from the repository root. The exact replay checks all 2080 original pairs,
820 transformed pairs at each of 41 anchors, and the retained controls.
Runtime is a few seconds. No infinite exclusion follows from this witness.

## Roadmap

The stated fixed-anchor witness is complete. The all-anchor supplier is
refuted by [[theory/g0_cycles/L1109_all_anchor_near_spacing_counterexample/_index|a
different (27,17) word]], and
[[theory/g0_cycles/L1110_finite_power_near_spacing_counterexample/_index|a
different (65,41) word]] passes the additional powers 1 through K-1 at
every anchor. These rational counterwords leave the original integer-cycle
target open. [[research/g0_cycles/all_anchor_near_spacing/_index|The
all-anchor analysis]] separates the failed spacing supplier from that
remaining arithmetic requirement and from the untested unlimited-power
extension.
