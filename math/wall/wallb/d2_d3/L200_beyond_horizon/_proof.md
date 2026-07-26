---
name: wall/wallb/d2_d3/L200_beyond_horizon/_proof
desc: |
  Proof of L200: word pinning stops exactly at the class's bit
  budget (two-lifts argument from the L199 bijection), the c = 2
  window exceeds every start's budget, the committed three-member
  exhibit, the two-directional vacuity consequence, and the
  excess-growth inheritance clause.
tags: []
sources: []
created: 2026-07-24T03:30:00Z
updated: 2026-07-24T21:55:27Z
---

# wall/wallb/d2_d3/L200_beyond_horizon/_proof

[[wall/wallb/d2_d3/L200_beyond_horizon/_index|..]]

Map convention: T(n) = (3n+1)/2 for odd n, n/2 for even n; q = 3.

## Pinning stops at the budget

By the window bijection
([[wall/wallb/d2_d3/L199_depth_budget_law/_index|L199]], at
(k, d) = (B, 0)), the residue class of x mod 2^B determines exactly
the first B parity letters of the orbit — all members of one class
share them. It determines no more: the class's two lifts mod
2^(B+1) are distinct classes at the finer modulus, so by the
bijection at (B+1, 0) their length-(B+1) words are distinct; they
agree on the first B letters (same class mod 2^B), hence they differ
at position B exactly. So a class mod 2^B pins letters 0..B-1 and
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
words agree at positions 0..29 (the pinned letters) and, by
coincidence of these particular lifts, also at position 30; they
first diverge at position 31 (0-indexed). The recorded pinned count
30 is the guaranteed budget B, not the measured shared prefix; the
theory needs only divergence at some position >= 30, and the
measured 31 is the committed value. (An earlier prose form said
"diverge at step 30"; the artifact's own field read 31, and 31 is
correct — a record defect, repaired, with no bearing on
the argument.)

## Vacuity, in both directions

The bar's machinery at this door — and equally L167's kill machinery
— works through residue-class families: a class per scale whose
members share a forced window response, symbolic in the family
parameters. Beyond the horizon that instrument has nothing to grip:

- **Against the schedule:** an L7-style recession family must force
  its window's increment data by class; at c = 2 the class cannot
  even force the window's parity word, let alone its reads. No such
  family exists to be built.
- **For the schedule:** a candidate certificate's response
  computation — the symbolic-in-(t, w) window data on which
  delta-validity is asserted and audited — requires the family's
  class to pin the window. It cannot: the candidate's own
  delta-validity claims are beyond residue-class verification.

So at c = 2 the bar's response computation is vacuous. This is not a
kill: nothing is refuted, and the row asserts no non-existence. It
is a parking verdict — vacuous-not-live — and the door's honest live
schedule was the horizon c = 1, whose fate is the L301/L247 story.

## Inheritance

The argument used only k0(x) - log2 x -> +infinity, not c = 2 specifically: once
the window outruns the start's bit length by an unbounded margin, the excess
steps are unpinnable by any class. Any future registration of intermediate
growth (k(x) = floor(log2 x) + h(x), h unbounded but sub-linear in log2 x) must
locate itself against the budget law of L199 — its excess h(x) buys orbit
territory no class can certify — and any schedule with k(x) - log2
x -> +infinity inherits this row's verdict on the excess steps. The registration
duty is recorded as this claim's door
([[wall/wallb/d2_d3/L200_beyond_horizon/doors/intermediate_growth/_index|intermediate_growth]]).
