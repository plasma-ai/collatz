---
name: theory/models_computation/unit_return_trace/L8155_cyclic_height_ceiling
title: "A uniform cyclic-range height ceiling"
desc: "A uniform cyclic-range height ceiling."
id: "L8155"
statement: "Let a primitive positive odd integer 3x+1 cycle have r>=2 phases, minimum h, maximum M, outgoing exponents a_i>=1, A=sum a_i, s=log_2(3), and W_(j+1)-W_j=s-a_j, extended by W_(j+r)=W_j-(A-rs). Let Delta be the largest walk range on all cyclic windows of length at most r, endpoints included. Then log_2(M/h)<=Delta and M<174*2^Delta*r^(143/10). If L0=ceil(log_3(87*2^Delta*r^(143/10))), all r forward factors of length L0 are different. Counting those factors by the full cyclic range requires L0<=r; a separately proved local range bound does not require that restriction."
status: "proved"
depends_on: ["L328", "L8145"]
tier: 0
created: "2026-10-28T05:30:00Z"
updated: 2026-10-28T05:34:54Z
---

# A uniform cyclic-range height ceiling

[[theory/models_computation/unit_return_trace/_index|..]]

[[theory/models_computation/unit_return_trace/L8155_cyclic_height_ceiling/_proof|_proof]]: Exact argument, finite certificates, and scope.

***

Let a primitive positive odd integer 3x+1 cycle have r>=2 phases, minimum h, maximum M, outgoing exponents a_i>=1, A=sum a_i, s=log_2(3), and W_(j+1)-W_j=s-a_j, extended by W_(j+r)=W_j-(A-rs). Let Delta be the largest walk range on all cyclic windows of length at most r, endpoints included. Then log_2(M/h)<=Delta and M<174*2^Delta*r^(143/10). If L0=ceil(log_3(87*2^Delta*r^(143/10))), all r forward factors of length L0 are different. Counting those factors by the full cyclic range requires L0<=r; a separately proved local range bound does not require that restriction.

The bound is uniform in the full cyclic range. The argument is specific to positive production three with dyadic thresholds; it is not a trace identity.

## Evidence and standing

Author-recorded tier 0. [[theory/models_computation/unit_return_trace/L8155_cyclic_height_ceiling/_proof|The proof gives the argument and its exact hypotheses]].
[[research/models_computation/unit_return_trace/height_carry/evidence/_index|The shared evidence reconstructs the finite certificates and exact controls]].
No independent review or Lean warrant is asserted. Any use of the effective
irrationality measure retains the published-source qualification stated on L328.

## Roadmap

The stated result is complete at author level.
[[research/models_computation/unit_return_trace/height_carry/_index|The complete cycle-exclusion sketch marks the remaining wide-word and signed-boundary gap]].
