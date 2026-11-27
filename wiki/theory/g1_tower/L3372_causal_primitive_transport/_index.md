---
name: theory/g1_tower/L3372_causal_primitive_transport
desc: "Primitive unit-value rounding at causal precision and summable inverse-quality transport with the full source price."
tags: []
sources: []
id: L3372
statement: |
  For nested full-source mixed windows with independent rows 1,S,h,
  integer bank Y, full absolute price Pi>=max|Y+S_j| and independently
  certified agreeing precision M=2^E, E>=1, fix a root lift of (1,-Y)
  of coefficient one-norm C. There is an odd-slope primitive image
  (u,M-Yu) with cost D<=M/K+C, where K is the full value width.
  Its effective precision is E after complete rational clearing.
  The best primitive ratio r satisfies 0<=K/Pi-r<=C*Pi/M.
  For the complete unit-value minimum D_n at strictly increasing E_n,
  q_n=D_n/2^E_n satisfies q_(n+1)<=q_n+C/2^E_(n+1) and
  q_m<=q_n+C/2^E_n. Hence r_m>=1/[Pi_m*(q_n+C/2^E_n)].
  On an actual positive-three tending-H1 orbit, causal E=t+d and
  the full-source price bound of L3359 make C*Pi/2^E tend to zero.
  This supplies cofinal primitive precision, not a positive paid margin.
status: proved
tier: 0
depends_on: ["L3359", "L3360", "L3369", "L3370", "L3371"]
created: 2026-10-27T23:30:00Z
updated: 2026-10-27T23:34:58Z
---

# theory/g1_tower/L3372_causal_primitive_transport

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3372_causal_primitive_transport/_proof|_proof]]: Primitive unit-value rounding at causal precision and summable inverse-quality transport with the full source price.

[[theory/g1_tower/L3372_causal_primitive_transport/evidence/_index|evidence/]]: Exact author evidence for L3372, with full-prefix arithmetic and explicit limitations.

***

Author-recorded, tier 0. The [argument](_proof.md) and
[executable author checks](evidence/_index.md) have not been
independently reviewed. No proof of L527 is asserted.

## Roadmap

The primitive pin and cumulative loss estimate are proved at the stated scope. The missing implication is an actual-H1 cumulative size gain after the entire price and rounding allowance have been paid.

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/block_values/causal_selection/_index|The causal-selection sketch states the role of this result and the remaining actual-H1 arithmetic estimate]].
