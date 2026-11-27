---
name: theory/models_computation/L7733_bounded_exit_propagation_obstruction
title: "Bounded exit propagation fails but repeated blocks compress"
desc: "Every fixed exit-propagation depth misses a genuine expanding renewal; one fixed-centre valuation pays arbitrarily many repeats of that renewal."
tags: []
sources: []
id: "L7733"
statement: "For the g,h subsystem and ranks R_k of L7732, every fixed k>=1 omits a literal g edge. More precisely, for every j>=1 there is one positive integer top A following j maximal phases (g^3 h), each expanding with lengths (3,1), and reaching a raw exit only at the last endpoint. For j=k+1 its first g edge increases R_k. Writing H=g^3 h=(531441*A+1029665)/524288, the same family has v2(7153*H^i(A)+1029665)=19*(j-i)+1 for 0<=i<=j, so an exact finite valuation budget compresses arbitrarily many such repetitions."
status: "proved"
tier: 0
depends_on: ["L7732"]
created: "2026-10-28T04:00:00Z"
updated: 2026-10-28T04:13:44Z
---

# Bounded exit propagation fails but repeated blocks compress

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7733_bounded_exit_propagation_obstruction/_proof|_proof]]: Author-recorded proof with its exact domain, integer guards and limitations.

***

The [author proof](_proof.md) establishes the exact frontmatter statement
at tier 0. No independent review or formal verification is claimed.

[[theory/models_computation/L7732_guarded_checkpoint_comparison/_index|L7732 defines the checkpoint ranks and proves payment for phases with at most two return moves]].

**Evidence.** [[research/models_computation/automatic_order_compatibility/centre_renewal/evidence/_index|The shared exact replay]]
checks the finite witnesses, native guards and control cases. Its finite
tests do not independently certify the general argument.

## Roadmap

The stated result has no remaining proof obligation at author standing.
[[research/models_computation/automatic_order_compatibility/centre_renewal/_index|The construction toward an all-edge comparison]]
retains the missing renewal and coverage steps; the Collatz target remains open.
