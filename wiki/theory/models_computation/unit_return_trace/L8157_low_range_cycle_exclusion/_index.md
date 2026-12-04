---
name: theory/models_computation/unit_return_trace/L8157_low_range_cycle_exclusion
title: "Low cyclic range and narrow ordinary height exclude cycles"
desc: "Low cyclic range and narrow ordinary height exclude cycles."
id: "L8157"
statement: "Every nonterminal positive integer 3x+1 cycle has odd minimum h>=1025. In the notation and full cyclic-range convention of L8155, it has Delta>11/10 and log_2(M/h)>1403/1280. The infinite-length part consumes L328 through L8155 with its recorded published-source qualification. The finite remainder is closed by exact continued-fraction and word-count certificates, without assuming a published lower bound on cycle length."
status: "proved"
depends_on: ["L8155", "L8156", "L8145"]
tier: 0
created: "2026-10-28T05:30:00Z"
updated: 2026-10-28T05:34:54Z
---

# Low cyclic range and narrow ordinary height exclude cycles

[[theory/models_computation/unit_return_trace/_index|..]]

[[theory/models_computation/unit_return_trace/L8157_low_range_cycle_exclusion/_proof|_proof]]: Exact argument, finite certificates, and scope.

***

Every nonterminal positive integer 3x+1 cycle has odd minimum h>=1025. In the notation and full cyclic-range convention of L8155, it has Delta>11/10 and log_2(M/h)>1403/1280. The infinite-length part consumes L328 through L8155 with its recorded published-source qualification. The finite remainder is closed by exact continued-fraction and word-count certificates, without assuming a published lower bound on cycle length.

This excludes two explicitly bounded classes, not all nonterminal cycles. The conclusion spends both the exact original odd-integer height and the full dyadic exponent word.

## Evidence and standing

Author-recorded tier 0. [[theory/models_computation/unit_return_trace/L8157_low_range_cycle_exclusion/_proof|The proof gives the argument and its exact hypotheses]].
[[research/models_computation/unit_return_trace/height_carry/evidence/_index|The shared evidence reconstructs the finite certificates and exact controls]].
No independent review or Lean warrant is asserted. Any use of the effective
irrationality measure retains the published-source qualification stated on L328.

## Roadmap

The stated result is complete at author level.
[[research/models_computation/unit_return_trace/height_carry/_index|The complete cycle-exclusion sketch marks the remaining wide-word and signed-boundary gap]].
