---
name: theory/models_computation/pair_trace/L7785_ordered_endpoint_window
desc: "An open weighted initial-window bound would exclude every violation of the realizer bit bound."
tags: []
sources: []
id: L7785
statement: |
  Let h_n(x)=max{o_n(m):m>=1,T^n(m)=x} for the positive shortcut
  Collatz map, and V_n(R)=sum_{1<=x<=floor R}4^{h_n(x)}.
  For every n>=1 and integer 0<=h<=n with U=3^h/2^n>1, put
  j=ceil(log_2 U) and R_{n,h}=ceil(jU)-1.
  Then V_n(R_{n,h})<4^h.
status: open
depends_on: []
created: 2026-10-28T01:26:30Z
updated: 2026-10-28T01:34:39Z
---

# theory/models_computation/pair_trace/L7785_ordered_endpoint_window

[[theory/models_computation/pair_trace/_index|..]]

***

If the [[theory/models_computation/pair_trace/L7784_realizer_bit_bound/_index|bit bound]]
failed at an endpoint of height $h$, that endpoint would be in this
window and would contribute $4^h$ by itself.
The displayed strict inequality is therefore sufficient for L7784.
No converse is proved.

The [[research/spine_potential/fixed_source_phase_discrepancy/bit_pressure|ordered-window argument]]
retains both integer cuts, parity imbalance, and the minimum at each
collision. Dropping the signed correction is false already at a depth-one
parent and window endpoint one.

## Verification

All 35 windows through depth twelve pass the
[[research/spine_potential/fixed_source_phase_discrepancy/evidence/_index|exact first tests]].
The largest ratio is $13/16$, at $(n,h,j,R)=(2,2,2,4)$.
This finite evidence supplies no all-depth inequality or verification tier.

## Roadmap

Prove the joint phase/collision payment when the odd parent's bit cost
drops by one, using the even parent's unused window and actual ternary
phase, or produce an actual counterexample. The
[[theory/models_computation/pair_trace/L7782_coalesced_period_pressure/_index|complete-period pressure gain]]
controls the bulk contribution but does not bound this initial window.
