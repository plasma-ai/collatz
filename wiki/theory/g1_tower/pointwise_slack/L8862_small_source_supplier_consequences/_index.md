---
name: theory/g1_tower/pointwise_slack/L8862_small_source_supplier_consequences
desc: |
  The small-source supplier implies growing-path exclusion directly and a stronger uniform floor-cycle mean bound.
tags: []
sources: []
id: L8862
statement: |
  Fix h>=2, A,B0>=0, lambda0>=1 and
  0<=epsilon<49/1000-log2(3)/100 for which the finite-path inequality
  in L8859 holds. Then no infinite path at this h has all of L3797's
  fixed ordinary source, floor, real-envelope and K_i tending to
  infinity properties. Furthermore every floor cycle at this h, through
  any positive bank prime to six, has mean dyadic clock kbar satisfying
  (39/1000-epsilon)kbar<=A(1+log2((1+1/log2(3))*kbar)).
  Thus its mean clock is bounded uniformly in the bank. Both conclusions
  are conditional on the stated inequality; L8859 is not asserted true.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T12:48:46Z
updated: 2026-10-28T13:12:21Z
---

# theory/g1_tower/pointwise_slack/L8862_small_source_supplier_consequences

[[theory/g1_tower/pointwise_slack/_index|..]]

[[theory/g1_tower/pointwise_slack/L8862_small_source_supplier_consequences/_proof|_proof]]: The small-source supplier implies growing-path exclusion directly and a stronger uniform floor-cycle mean bound.

***

**Standing.** Author-recorded proof, tier 0. No independent review or formal verification is claimed.

**Hypothesis role.** The exact inequality formulated by
[[theory/g1_tower/pointwise_slack/L8859_finite_small_source_supplier/_index|L8859]]
is assumed only as the antecedent of this implication. The proof rederives
both consumers and does not use an assertion that the open supplier holds.

**How to verify.** Read the [complete argument](_proof.md) and the
[[theory/g1_tower/pointwise_slack/evidence/_index|shared exact evidence and its finite coverage]].
The [[research/spine_potential/pointwise_slack/spans|small-source analysis]] explains the role of this
statement and the remaining arithmetic gap.

## Roadmap

The stated argument has no open step at author standing. The generalized
infinite-path exclusion remains open.
