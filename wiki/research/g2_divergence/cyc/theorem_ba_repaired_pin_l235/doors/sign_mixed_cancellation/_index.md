---
name: research/g2_divergence/cyc/theorem_ba_repaired_pin_l235/doors/sign_mixed_cancellation
desc: |
  Extend the per-block best-approximation chaining past the
  all-upper hypothesis to sign-mixed block words. Walled by the
  cancellation escape (prose judgment): two blocks with
  Lambda_1 ~ -Lambda_2 can jointly carry the approximation depth
  while each block's k_b stays far below any deep convergent, so no
  per-block lower bound on k_b can follow from the sum alone.
tags: []
sources: []
status: walled
created: 2026-07-23T22:30:00Z
updated: 2026-10-07T21:07:34Z
---

# research/g2_divergence/cyc/theorem_ba_repaired_pin_l235/doors/sign_mixed_cancellation

[[research/g2_divergence/cyc/theorem_ba_repaired_pin_l235/doors/_index|..]]

***

**The approach.** L235 closes the all-upper corner of word space; the
obvious extension is to run the same chain on sign-mixed words --
bound each |Lambda_b| below via best approximation, bound the sum
above via C4, conclude a per-block k_b floor.

**Why this cannot work (the cancellation escape).** The chain's step 2
(Lambda_b <= Lambda) uses positivity of every term: with all blocks
upper, each block form is at most the total. With mixed signs that
step is simply false -- a pair of blocks with Lambda_1 ~ -Lambda_2 of
LARGE common magnitude contributes almost nothing to the total Lambda
while each block individually sits at small k_b, nowhere near a deep
convergent. The tiny total Lambda < m/X then says nothing about any
individual block: the approximation depth is carried jointly by the
canceling pair, not by any single k_b. No per-block conclusion can be
extracted from the sum bound alone, which is the only analytic input
available on the sign side. This is a prose walling (no theorem is
cited): the specific approach "per-block chaining from the C4 sum
bound" is dead; a genuinely different mechanism for sign-mixed words
(joint constraints on canceling pairs, second-moment inputs) would be
a different door on a different claim.

**Sharpness exhibit.** The 3n-1 twin's 17-cycle has blocks
(k, l) = (4, 1), (3, 3) with signs (-, +): sign-mixed words are
REALIZED by an actual cycle in the mirrored system
([[theory/g2_divergence/cyc/L235_theorem_ba_repaired_pin/_index|L235]]'s
`evidence/main.py` walks it exactly). The all-upper fence is not a
technicality.
