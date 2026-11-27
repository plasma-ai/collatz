---
name: theory/models_computation/L7745_canonical_affine_endpoints
title: "Canonical affine endpoints do not pay renewal"
desc: "Finite words have canonical endpoint rectangles, and every positive ternary unit is reachable after source digits are exhausted."
tags: []
sources: []
id: "L7745"
statement: "For g(A)=(aA+c)/64 and h(A)=A/2 with (a,c) equal to (81,65), (81,-65) or (625,203), every finite literal word W has a unique pair 0<r<=D, 0<R<=P such that all its positive integer executions are (r+jD,R+jP), j>=0, where W(A)=(PA+C)/D. Both upper inequalities are strict if W contains g. In the positive ternary system, every positive B coprime to three is such a canonical endpoint for an incoming word with P>B, and P can be arbitrarily large. Consequently the endpoint quotient floor(A_t/81^G), even with the L7732 checkpoint rank on ties, fails strict descent on the exact same-source witness in the proof."
status: proved
tier: 0
depends_on: ["L7732"]
created: "2026-10-28T09:30:00Z"
updated: 2026-10-28T09:43:14Z
---

# Canonical affine endpoints do not pay renewal

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7745_canonical_affine_endpoints/_proof|_proof]]: Exact forward and inverse guards give the rectangle and the canonical-prefix counterexample.

***

The [author proof](_proof.md) establishes the statement at tier 0.
No independent review or formal verification is claimed.

**Dependency roles.**

- [[theory/models_computation/L7732_guarded_checkpoint_comparison/_index|L7732]] supplies the checkpoint rank and native phase lift.

**Evidence.** [[research/models_computation/automatic_order_compatibility/hull_compatibility/evidence/_index|The exact guarded replay]] checks the retained witnesses and the stated finite reductions.
Successful finite checks do not prove all-parameter extensions.

## Roadmap

The stated result has no remaining proof obligation at author standing.
[[research/models_computation/automatic_order_compatibility/hull_compatibility/_index|The comparison construction]] retains the separate open
problems of source-selected renewal, full native coverage and a finite
synchronous presentation. No solution of Collatz is asserted.
