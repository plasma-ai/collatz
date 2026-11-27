---
name: theory/models_computation/L7961_wide_strip_gap_survivor
desc: |
  L7961: Two native gap return loops can be balanced forever in a fixed wider pure-height strip.
tags: []
sources: []
id: L7961
statement: |
  For G_A(d)=2*d/3 on3Z and G_B(d)=floor((4*d+1)/3), there
  exists an infinite driver with a positive gap path in [14,81],
  returning to24 infinitely often, whose every pure prefix multiplier
  product(2^e/3), with e=1 at A and e=2 at B, lies in
  [8388608/14348907,2251799813685248/617673396283947].
  Thus bounded pure height does not imply termination of a native
  positive gap path when the critical Sturmian driver is replaced by
  an arbitrary driver in a wider fixed strip.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T18:45:00Z
updated: 2026-10-27T18:57:20Z
---

# theory/models_computation/L7961_wide_strip_gap_survivor

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7961_wide_strip_gap_survivor/_proof|_proof]]: Exact return loops and rational balancing in a wider pure-height strip.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
formal verification is claimed.

This is a counterexample to a proposed widening of the mechanical gap
supplier. It does not construct one fixed-endpoint Collatz inverse path.
Translated native pairs witnessing different finite prefixes may have
different inputs, so it does not refute a record-depth bound or boundedness.

**How to verify.** The [proof](_proof.md) gives two short exact loops and
a greedy balancing rule. Their states, rational strip bounds and 200
balancing blocks are checked by the
[[research/record_depth_duality/evidence/_index|finite evidence]].

## Roadmap

The counterexample is closed. A
[[research/record_depth_duality/band_state|wide-path coverage argument]]
must retain arithmetic compatibility beyond a bounded homogeneous height.
