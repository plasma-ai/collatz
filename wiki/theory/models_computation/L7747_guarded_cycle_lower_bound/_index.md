---
name: theory/models_computation/L7747_guarded_cycle_lower_bound
title: "A finite lower bound for a selected subsystem cycle"
desc: "Exact native replay and integer powers bound a hypothetical g/h cycle without excluding unbounded cycles."
tags: []
sources: []
id: "L7747"
statement: "Any positive integer cycle of g(A)=(81A+65)/64 on A=15 mod64 and h(A)=A/2 on even A has all its tops at least 2^21, at least 1739 g moves, and at least 11025 native steps when g is expanded as 001111. These are necessary lower bounds only and do not exclude a cycle."
status: proved
tier: 0
depends_on: []
created: "2026-10-28T09:30:00Z"
updated: 2026-10-28T09:43:14Z
---

# A finite lower bound for a selected subsystem cycle

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7747_guarded_cycle_lower_bound/_proof|_proof]]: A finite source exclusion and a necessary exact integer inequality bound a hypothetical cycle.

***

The [author proof](_proof.md) establishes the statement at tier 0.
No independent review or formal verification is claimed.

**Evidence.** [[research/models_computation/automatic_order_compatibility/hull_compatibility/evidence/_index|The exact guarded replay]] checks the retained witnesses and the stated finite reductions.
Successful finite checks do not prove all-parameter extensions.

## Roadmap

The stated result has no remaining proof obligation at author standing.
[[research/models_computation/automatic_order_compatibility/hull_compatibility/_index|The comparison construction]] retains the separate open
problems of source-selected renewal, full native coverage and a finite
synchronous presentation. No solution of Collatz is asserted.
