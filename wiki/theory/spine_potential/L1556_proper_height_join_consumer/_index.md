---
name: theory/spine_potential/L1556_proper_height_join_consumer
desc: Common futures of strictly smaller proper integer height give a full-conjecture descent criterion without a reciprocal estimate.
tags: []
sources: []
id: L1556
statement: |
  For the shortcut 3x+1 map T on positive integers, define
  J(n)=2^d q^9 by n+1=2^d q with q positive odd.
  The Collatz conjecture is equivalent to: for every n>1 there are
  m>=1 and s,t>=0 with J(m)<J(n) and T^s(m)=T^t(n).
  The strict sublevel J(m)<B consists exactly of positive integers
  m=2^a b-1 with b positive odd and 2^a b^9<B; it is finite and has
  O(B^(1/9)+log B) members. If a counterexample exists, a J-minimum
  counterexample n is odd, satisfies 3 not dividing n+1, and along its
  orbit obeys 3*v2(T^t(n)+1)-2t<=3*v2(n+1) for every t>=0.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T10:20:00Z
updated: 2026-10-27T10:37:35Z
---

# theory/spine_potential/L1556_proper_height_join_consumer

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L1556_proper_height_join_consumer/_proof|_proof]]: Integer sublevels, induction, and literal predecessor identities prove the proper-height consumer and its minimum-source restrictions.

***

Put \(T(n)=n/2\) for even \(n\), and \(T(n)=(3n+1)/2\) for odd \(n\).
Write \(n+1=2^d q\) with \(q\) positive odd, and put \(J(n)=2^d q^9\).
The [proof](_proof.md) establishes the equivalence and the restrictions on
a least counterexample. The height is always evaluated at the original
source.

## Verification

Author-recorded, tier 0. The equivalence is an elementary well-foundedness
argument and uses no reciprocal estimate. The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/proper_height_joins/evidence/_index|finite sublevel and control checks]]
test its arithmetic interfaces; they do not establish the universal supplier.
There is no independent whole-statement review or formalization.

## Roadmap

The consumer is complete. The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/proper_height_joins/_index|guarded word construction]]
still needs a lower-\(J\) common future for every original source.
This supplier is equivalent to the conjecture, not a certified weaker keystone.
