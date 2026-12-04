---
name: theory/models_computation/unit_return_trace/L8162_local_range_cycle_exclusion
title: "A restricted local-range extension at slowly growing global range"
desc: "A restricted local-range extension at slowly growing global range."
id: "L8162"
statement: "Use the notation of L8155. A primitive nonterminal positive integer 3x+1 cycle with r>=10^2000 and Delta<=15 log_2(r) cannot have every forward length-L0 factor of walk range at most 21/20, where L0=ceil(log_3(87*2^Delta*r^(143/10))). The hypothesis is a local-factor restriction in addition to the global range bound. It is not a structural cover of all words."
status: "proved"
depends_on: ["L8155", "L8156"]
tier: 0
created: "2026-10-28T05:30:00Z"
updated: 2026-10-28T05:34:54Z
---

# A restricted local-range extension at slowly growing global range

[[theory/models_computation/unit_return_trace/_index|..]]

[[theory/models_computation/unit_return_trace/L8162_local_range_cycle_exclusion/_proof|_proof]]: Exact argument, finite certificates, and scope.

***

Use the notation of L8155. A primitive nonterminal positive integer 3x+1 cycle with r>=10^2000 and Delta<=15 log_2(r) cannot have every forward length-L0 factor of walk range at most 21/20, where L0=ceil(log_3(87*2^Delta*r^(143/10))). The hypothesis is a local-factor restriction in addition to the global range bound. It is not a structural cover of all words.

The slowly varying word is an exact proper-denominator first test. The theorem excludes its stated asymptotic integer class but supplies no universal reduction to that class.

## Evidence and standing

Author-recorded tier 0. [[theory/models_computation/unit_return_trace/L8162_local_range_cycle_exclusion/_proof|The proof gives the argument and its exact hypotheses]].
[[research/models_computation/unit_return_trace/height_carry/evidence/_index|The shared evidence reconstructs the finite certificates and exact controls]].
No independent review or Lean warrant is asserted. Any use of the effective
irrationality measure retains the published-source qualification stated on L328.

## Roadmap

The stated result is complete at author level.
[[research/models_computation/unit_return_trace/height_carry/_index|The complete cycle-exclusion sketch marks the remaining wide-word and signed-boundary gap]].
