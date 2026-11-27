---
name: theory/models_computation/L7728_permutation_diagonal_obstruction
title: "Permutation diagonal actions cannot compare every edge"
desc: "Two constant low words exclude every finite permutation diagonal action, without assuming commutativity or well-foundedness."
tags: []
sources: []
id: "L7728"
statement: "No complete finite deterministic synchronous recognizer on canonical least-significant-first positive binary words with right padding can recognize an irreflexive transitive relation containing every halted shortcut 3x+1 edge if both diagonal letters (0,0) and (1,1) act as permutations of its state set."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-28T04:00:00Z"
updated: 2026-10-28T04:13:44Z
---

# Permutation diagonal actions cannot compare every edge

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7728_permutation_diagonal_obstruction/_proof|_proof]]: Author-recorded proof with its exact domain, integer guards and limitations.

***

The [author proof](_proof.md) establishes the exact frontmatter statement
at tier 0. No independent review or formal verification is claimed.



**Evidence.** [[research/models_computation/automatic_order_compatibility/centre_renewal/evidence/_index|The shared exact replay]]
checks the finite witnesses, native guards and control cases. Its finite
tests do not independently certify the general argument.

## Roadmap

The stated result has no remaining proof obligation at author standing.
[[research/models_computation/automatic_order_compatibility/centre_renewal/_index|The construction toward an all-edge comparison]]
retains the missing renewal and coverage steps; the Collatz target remains open.
