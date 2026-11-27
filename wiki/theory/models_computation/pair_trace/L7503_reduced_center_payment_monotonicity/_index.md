---
name: theory/models_computation/pair_trace/L7503_reduced_center_payment_monotonicity
desc: "The proposed monotone reduced rational-center payment fails on two consecutive coefficient-surviving prefixes of 27."
tags: []
sources: []
id: L7503
statement: |
  For every positive integer m>1 under the +1 shortcut map, write
  2^v*T^v(m)=P_v*m+B_v with P_v=3^(number of odd steps before v).
  For every u>=1 such that P_v>2^v for all 1<=v<=u+1, put
  g_v=gcd(P_v-2^v,B_v) and R_v=(T^v(m)-m)/g_v for v=u,u+1.
  The proposed assertion is R_(u+1)<=R_u.
status: refuted
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T10:18:27Z
---

# theory/models_computation/pair_trace/L7503_reduced_center_payment_monotonicity

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7503_reduced_center_payment_monotonicity/_refutation|_refutation]]: The orbit 27,41,62,31,47 gives reduced payments 4 and 20 at times three and four.

***

The exact witness m=27,u=3 gives R_3=4 and R_4=20, with both full
prefixes coefficient-surviving. This refutes the monotone budget used by
one proposed rational-center correction, not every possible accumulation
estimate for those centers.

## Verification

Author-recorded refutation, tier 0. Read [the exact counterexample](_refutation.md).
The [[research/spine_potential/adjacent_pair_trace/arithmetic_correction/source_discrepancy/evidence/_index|source-discrepancy evidence]]
also replays it, along with the larger finite center-payment examples.

## Roadmap

The stated monotonicity is refuted. A different size estimate would be
needed to repair the
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/source_discrepancy/arithmetic_repairs|rational-center argument]].
