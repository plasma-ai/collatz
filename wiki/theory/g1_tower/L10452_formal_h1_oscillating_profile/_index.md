---
name: theory/g1_tower/L10452_formal_h1_oscillating_profile
title: A formal tending-pd word without any fixed binary profile
desc: Alternating long low and high even-block stages preserve full positional H1 while the literal coefficient slopes have two limits.
id: L10452
statement: |
  There is a formal shortcut parity word whose depth at every sufficiently
  late present-dominated time tends to infinity, whose multiplier product
  3^O/2^(O+E) tends to infinity at all times, and whose literal exit series
  F(z)=sum_even 2^E z^O converges at z=2/3 in R, but for which no beta
  satisfies both v_2(c_k)=beta k+o(k) and log_2(c_k)=beta k+o(k) on
  the nonzero support. Explicitly, use odd runs d_i=i+4 followed by even
  blocks r_i=1 or floor((i+5)/2). Take r_i=1 for i<2, and on
  [a_j,a_(j+1)), a_j=2^(2^j), take the low choice for even j and
  the high choice for odd j. Both coefficient slopes have subsequential
  limits 0 and 1/2. Formal depth is the number of consecutive odd letters
  ahead, and pd means that 3 depth(t)-2t dominates all later such scores.
  No ordinary integer realizer is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T23:00:00Z
updated: 2026-10-28T23:07:10Z
---

# A formal tending-pd word without any fixed binary profile

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10452_formal_h1_oscillating_profile/_proof|_proof]]: Anchor scores control every future maximum; explicit cumulative even counts have two distinct normalized limits.

***

**Standing.** Author-recorded, tier 0. The [_proof.md](_proof.md) verifies
all pd positions, not just the chosen run anchors. This refutes a
word-only supplier of a fixed profile; it does not refute such a supplier
with an additional ordinary-integer hypothesis, or a cofinal adaptive price.

The [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/graded_head_lifts|source-price sketch]]
uses this example to keep its arbitrary-H1 coverage obligation separate
from its kernel price on a fixed profile.

**How to verify.** Read the proof for all indices. From the repository root,
run `uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/selector/main.py`.
The [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/selector/_index|finite evidence]]
uses closed sums at seven stage ends and tests the pd inequalities at
1,003 indices for both block choices; it does not enumerate an infinite word.

## Roadmap

The counterexample is complete at author standing. It leaves open a
sufficient cofinal price on words supplied by one positive integer.
