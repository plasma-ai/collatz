---
name: theory/wall/wallb/d2_d3/L200_beyond_horizon/_proof
desc: |
  Proof of L200: word pinning stops exactly at the class's bit
  budget (two-lifts argument from the L199 bijection), the c = 2
  window exceeds every start's budget, the committed three-member
  exhibit, the scoped guaranteed-population consequence, and the
  excess-step budget inheritance clause.
tags: []
sources: []
created: 2026-07-24T03:30:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/wall/wallb/d2_d3/L200_beyond_horizon/_proof

[[theory/wall/wallb/d2_d3/L200_beyond_horizon/_index|..]]

***

Map convention: T(n) = (3n+1)/2 for odd n, n/2 for even n; q = 3.

## Pinning stops at the budget

By the window bijection
([[theory/wall/wallb/d2_d3/L199_depth_budget_law/_index|L199]], at
(k, d) = (B, 0)), the residue class of x mod 2^B determines exactly
the first B parity letters of the orbit — all members of one class
share them. It determines no more: the class's two lifts mod
2^(B+1) are distinct classes at the finer modulus, so by the
bijection at (B+1, 0) their length-(B+1) words are distinct; they
agree on the first B letters (same class mod 2^B), hence they differ
at position B exactly. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.) So a class mod 2^B pins letters 0..B-1 and
provably cannot pin letter B: the parity word budget of a residue
class is exactly its bit budget.

## The c = 2 window exceeds every budget

For x in [2^(n-1), 2^n) the schedule gives
k0 = floor(2 log2 x) >= 2n - 2, while the largest budget any class
containing x can spend on its word is bounded by the start's scale:
a class mod 2^B needs B <= n - 1 to hold guaranteed members at every
scale (L199's budget), and even a single fixed start of n bits
determines only finitely many letters per modulus level. Since
2n - 2 > n - 1 for every n >= 2, the scheduled window is longer than
any pinnable prefix: no residue class mod 2^B, for any B < k0, pins
the parity word of its own window. Members of one class continue the
word beyond position B according to their lift, not their class —
the two-lifts argument above exhibits the split at the first
unpinned letter.

## The committed exhibit

Take B = 30, r = 2^30 + 12345, and the three members x_i = r + i 2^30
for i in {1, 3, 5} — one residue class mod 2^30, windows
k0 = floor(2 log2 x_i) in [62, 65], all far beyond B. Their window
words agree at positions 0..29 (the pinned letters) and also at
position 30, which is forced rather than coincidental: x_i =
12345 + (1 + i) 2^30 with 1 + i even, so the three members lie in
one class mod 2^31, while mod 2^32 the member i = 3 splits from
i = 1 and i = 5; they first diverge at position 31 (0-indexed).
The recorded pinned count 30 is the guaranteed budget B, not the
measured shared prefix; the theory needs only divergence at some
position >= 30, and the measured 31 is the committed value. (An
earlier prose form said "diverge at step 30"; the artifact's own
field read 31, and 31 is correct — a record defect, repaired, with
no bearing on the argument.)

## Scoped vacuity for guaranteed-population classes

At dyadic scale s, a residue class modulo 2^B has population
guaranteed in the scale interval when B <= s. The c = 2 schedule has
k0 > s >= B, so such a class cannot pin its scheduled parity word,
let alone the endpoint reads needed to force a response. Therefore a
recession-reduction family (P7 of L167's proof) whose one class per
scale must both have guaranteed population and force a
kill-direction response cannot be built against this schedule.
Equivalently, the bar's response computation
through guaranteed-population residue classes is vacuous at c = 2.

The qualifier is essential. L199 retains classes with B > s as
sporadic inventory, with at most one member at the scale. The budget
argument does not exclude those classes, and it does not exclude a
symbolic response along a sporadic family. Accordingly this row makes
neither assertion. The verdict is vacuous only for the stated
verification instrument, not a kill of the schedule or of other
possible verification access.

## Inheritance

The argument used only that k(x) - log2 x tends to positive infinity:
once the window outruns the start's scale, every fixed class's pinned
budget is eventually exhausted on the excess steps. Thus any future
registration of intermediate growth, such as
k(x) = floor(log2 x) + h(x) with h unbounded but sub-linear in log2 x,
must locate itself against this budget law. Nothing in this transfer
asserts that a sporadic-family response is vacuous or nonexistent.
The registration duty is recorded as this claim's door
([[research/wall/wallb/d2_d3/beyond_horizon_l200/doors/intermediate_growth/_index|intermediate_growth]]).
