---
name: research/spine_potential/entry_sequence_realizer_l93/doors/refute_stage_one_exactness
desc: |
  Walled door: refute stage 1 by hunting a word with zero or two
  realizing classes, an off-by-one in the realizer's exact
  entry/exit depths, or an illicit integer conclusion from the
  2-adic limit. Cannot work -- the affine-bijection step, the
  ultrametric divergence formula, and the explicit 2-adic fence
  close each hunt.
tags: []
sources: []
status: walled
created: 2026-07-23T12:30:00Z
updated: 2026-10-07T21:11:51Z
---

# research/spine_potential/entry_sequence_realizer_l93/doors/refute_stage_one_exactness

[[research/spine_potential/entry_sequence_realizer_l93/doors/_index|..]]

***

Walled by the claim's own proof -- the brick is a theorem.

**The approach.** Three independent hunts against stage 1. (1) Class
count: enumerate finite valuation words -- short words exhaustively,
plus longer and lopsided words, plus cousin maps (3, -1) and (5, 1) --
and hunt one whose exact realizers form zero classes or two classes mod
2^{e(u)+1}, breaking (V1) in either direction. (2) Off-by-one: re-implement
the realizer independently from the statement's recipe and compare
measured entry and exit depths against the exact formulas
(m_i sigma + v_1 interior entries, v_1 exits), probing especially the
schedule boundary where a prescribed depth is divisible by sigma and the
final entry's exactness clause is conditional. (3) 2-adic misuse: find an
integer conclusion drawn from the limit object n_infty of an infinite
schedule, the classical fallacy this construction is most exposed to.

**Why it cannot work.** (1) fails because each one-letter refinement in
(V1)'s induction is a unit-multiplier affine bijection between finite
class sets -- exactly one nonempty subclass survives, at every step, for
every map with a, b odd; enumeration (the V1 leg of `evidence/main.py`,
including the cousin maps) confirms one class per word with no
exception. (2) fails because the entry and exit depths are instances of
the exact divergence formula (V3), an ultrametric identity with no error
term; the demo constructions reproduce the formulas exactly, and at the
sigma-divisible edge the conditional phrasing already covers the one
case where exactness could silently fail -- the proof's (ENTRY) clause
claims the final entry exact only when the post-schedule letter differs
from v_1, the statement field certifies only the bound m_N sigma + 1
there, and that >= floor holds regardless (the edge-case leg pins this).
(3) fails because the claim page fences the boundary in so many words:
n_infty is NOT claimed to be a positive integer, and nonexistence is
claimed to prove nothing -- there is no integer conclusion to attack.
The mutation leg of `evidence/main.py` that breaks the connector
confirms the realizer checker can fail, so its silence is meaningful;
the leg against the false divergence formula e + max(A, B) cannot fail
once the exact formula is asserted, a decoration the claim's
`refutation_review_3/` record notes as its Finding 7.

**What would reopen it.** Nothing at this statement: a counterexample to (V1) or
(V3) would contradict one-block 2-adic algebra. The live questions adjacent to
stage 1 are held by the
[[research/spine_potential/entry_sequence_realizer_l93/doors/mixed_word_stage_two/_index|mixed_word_stage_two]]
and
[[research/spine_potential/entry_sequence_realizer_l93/doors/family_entry_recurrence/_index|family_entry_recurrence]]
doors.
