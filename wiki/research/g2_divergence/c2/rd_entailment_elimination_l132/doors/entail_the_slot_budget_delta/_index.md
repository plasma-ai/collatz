---
name: research/g2_divergence/c2/rd_entailment_elimination_l132/doors/entail_the_slot_budget_delta
desc: |
  Door on L132: the residual O(d) base delta between the improved
  class ceiling and the true tree's per-depth bound -- is the per-O
  slot-budget slack also entailed/absorbable (a second
  self-improvement), or a genuine enrichment axis? Open.
tags: []
sources: []
status: open
created: 2026-07-23T21:55:00Z
updated: 2026-10-07T20:46:58Z
---

# research/g2_divergence/c2/rd_entailment_elimination_l132/doors/entail_the_slot_budget_delta

[[research/g2_divergence/c2/rd_entailment_elimination_l132/doors/_index|..]]

***

**Target.** After the parity insertion, the R1-internal per-depth
base is d + floor(floor(log2 x)/2) + 1 against the true tree's
floor((d + floor(log2 x))/2) + 4: the log2(x)-coefficients agree and
the residual delta is the d-coefficient (1 vs 1/2). Decide whether that
O(d) term is also forced by the class laws (a second
self-improvement of the ceiling, by better accounting of the per-O
size budget) or is a genuine enrichment axis that separates R1
witnesses from true-tree behavior.

**Why accounting is the prior.** The delta traces to the slot bound's
worst-case size factor: the proof charges each O-step a factor 1/3
(from size(O n) = (2 size(n) - eps)/3 >= size(n)/3), where the true
tree's telescoped budget charges about log2(3)/2 bits per odd step.
But R1's odd size law is already the true tree's EXACT relation, so
the looseness lives in how the budget is summed along the word, not
in what the class permits per step -- the same shape as the parity
case, where the missing factor was in the bound, not the class.

**How to push.** Re-do the slot bound with the telescoped product
along the word (the exact sizes compose: size(w(n)) =
2^{E(w)} (2/3)^d size(n) + correction terms, each -eps/3 times the
product of the later steps' factors, 2 per E-step and 2/3 per
O-step; the slot bound's 2^{E(w)} 3^{-d} size(n) drops the 2^d)
instead of the per-step worst case; if the correction terms are
class-controlled, the base drops toward
(d + floor(log2 x))/2 + O(1) and the delta dies. If some schedule
realizes the worst case asymptotically, the delta is real and
becomes a candidate enrichment -- which would then need the same
entailment check this claim's lemma executed on the parity
candidate.

**Status.** Open: neither the second self-improvement nor a
worst-case-realizing schedule is exhibited.
