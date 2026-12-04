---
name: theory/models_computation/unit_return_trace/L8161_negative_exit_obstructions
title: "Three exact obstructions to the proposed height-boundary repairs"
desc: "Three exact obstructions to the proposed height-boundary repairs."
id: "L8161"
statement: "In the setting of L8160, an upper-height range containing the negative recurrent radix core and [0,ceil(max x)] cannot both preserve that core as a relative boundary under literal addition and radices, and preserve a nonzero zero anchor: boundary closure forces zero into it. The unsigned incoming flux from that core is D0 whenever min x>=1, independently of original-input integrality. On the terminal x=1 example, the vertex identity cannot extend to a chain map between the raw radix complex and its x-centered conjugate in either direction. Returning by inverse translation is a chain isomorphism but undoes the input and gives the identity phase trace D0. These are obstructions to the specified repairs, not to every relative or signed-boundary construction."
status: "proved"
depends_on: ["L8160", "L8148"]
tier: 0
created: "2026-10-28T05:30:00Z"
updated: 2026-10-28T05:34:54Z
---

# Three exact obstructions to the proposed height-boundary repairs

[[theory/models_computation/unit_return_trace/_index|..]]

[[theory/models_computation/unit_return_trace/L8161_negative_exit_obstructions/_proof|_proof]]: Exact argument, finite certificates, and scope.

***

In the setting of L8160, an upper-height range containing the negative recurrent radix core and [0,ceil(max x)] cannot both preserve that core as a relative boundary under literal addition and radices, and preserve a nonzero zero anchor: boundary closure forces zero into it. The unsigned incoming flux from that core is D0 whenever min x>=1, independently of original-input integrality. On the terminal x=1 example, the vertex identity cannot extend to a chain map between the raw radix complex and its x-centered conjugate in either direction. Returning by inverse translation is a chain isomorphism but undoes the input and gives the identity phase trace D0. These are obstructions to the specified repairs, not to every relative or signed-boundary construction.

All three repairs have explicit control failures. The missing object is a signed, phase-correlated height-boundary estimate that retains original input and full dyadic thresholds.

## Evidence and standing

Author-recorded tier 0. [[theory/models_computation/unit_return_trace/L8161_negative_exit_obstructions/_proof|The proof gives the argument and its exact hypotheses]].
[[research/models_computation/unit_return_trace/height_carry/evidence/_index|The shared evidence reconstructs the finite certificates and exact controls]].
No independent review or Lean warrant is asserted. Any use of the effective
irrationality measure retains the published-source qualification stated on L328.

## Roadmap

The stated result is complete at author level.
[[research/models_computation/unit_return_trace/height_carry/_index|The complete cycle-exclusion sketch marks the remaining wide-word and signed-boundary gap]].
