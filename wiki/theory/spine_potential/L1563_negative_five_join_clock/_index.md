---
name: theory/spine_potential/L1563_negative_five_join_clock
desc: Exact proper-height classification through two extra odd steps, with a guarded three-extra-odd repair on negative-five shadow endpoints.
tags: []
sources: []
id: L1563
statement: |
  Let T be shortcut 3x+1, and put J(a)=2^d q^9 where a+1=2^d q
  and q is positive odd. Fix r>=1 and positive odd s, and set
  n=8^r s-5, y=9^r s-5 and Q=(n+1)/4. The source n follows
  (110)^r to y. If m>0 and T^u(m)=y with v odd steps in those u
  literal steps, then v<=2r implies J(m)>=J(n), with equality only
  when m=n. If moreover 3 does not divide Q, every donor with
  J(m)<J(n) and v<=2r+2 has v=2r+2 and belongs to the following
  complete list: when 9 divides s, m=(8n-5)/9 or m=(16n-1)/9;
  when 9 does not divide s, there is no such donor. Both listed
  donors are positive integers, have smaller J and admit literal
  joins with exactly 2r+2 odd steps.
  For r>=2 and Q congruent to 22 modulo 27, the positive integer
  m=(32n-3)/27 has smaller J and joins y with exactly 2r+3 odd
  steps. For r>=3 and Q congruent to 5 modulo 27, the same holds
  for m=(256n+293)/27; these original sources are coprime to 3.
  No original forward state through time 3r has smaller J.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T01:58:00Z
updated: 2026-10-28T02:33:10Z
---

# theory/spine_potential/L1563_negative_five_join_clock

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L1563_negative_five_join_clock/_proof|_proof]]: Negative integer shadow clocks, two finite stem certificates, and exact inverse preludes classify the bounded odd-excess donors.

[[theory/spine_potential/L1563_negative_five_join_clock/evidence/_index|evidence/]]: Complete exact replay of the 17 and 63 negative-stem certificates, inverse-head boundary examples and hypothesis controls.

***

The [proof](_proof.md) converts the suffix after the extra odd steps to
an actual negative integer orbit ending at \(-5\). A real clock bound
and the complete original \(J\) price reduce the one-extra and two-extra
cases to 17 and 63 explicit negative stems. The
[[theory/spine_potential/L1563_negative_five_join_clock/evidence/_index|exact finite certificates]]
decide those stems and replay the boundary families.

The two admitted inverse heads already occur in the
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/proper_height_joins/_index|proper-height construction]];
this classification adds no source coverage. Outside their divisibility
cell, a cheaper donor to this particular endpoint needs at least three
extra odd steps. The stated three-extra families attain this bound.
It does not exclude joining at another endpoint.

[[theory/spine_potential/L1554_all_length_capped_optimal_family/_index|L1554 proves a multiplicative-clock obstruction on the same pure-period family]].
Here the ordering is the full source height \(J\), and the classification
also allows two extra odd steps. The proof is self-contained.

## Verification

Author-recorded, tier 0. The finite classification is part of the proof,
not an extrapolation from an orbit sample. No independent examination or
formalization is claimed.

## Roadmap

[[theory/spine_potential/L1556_proper_height_join_consumer/_index|L1556 turns universal lower-height common futures into the conjecture]].
The present theorem decides only the stated endpoint and odd-step range.
Universal source coverage, arbitrary excess and later endpoints remain open.
