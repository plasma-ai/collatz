---
name: theory/models_computation/L7732_guarded_checkpoint_comparison
title: "A guarded checkpoint comparison for literal return phases"
desc: "A natural-pair rank pays all top halvings and numerically decreasing or exiting return phases, with a finite-control lift and exact exit-basin repairs."
tags: []
sources: []
id: "L7732"
statement: "For positive integer tops A representing n=4A, let g(A)=(81A+65)/64 when A=15 modulo 64 and h(A)=A/2 when A is even. The checkpoint rank R defined in the proof takes values in N^2; strict lexicographic decrease is an irreflexive transitive well-founded relation containing every h edge and every g edge in a maximal g-then-h phase whose terminal top is a raw exit or smaller than its source. Every phase of at most two g moves is included. The stated finite-control lift pays all six native edges of an included g block. For every k>=1, replacing R on the set reaching a raw exit within k maximal g phases by its exact remaining macro clock preserves these payments."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-28T04:00:00Z"
updated: 2026-10-28T04:13:44Z
---

# A guarded checkpoint comparison for literal return phases

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7732_guarded_checkpoint_comparison/_proof|_proof]]: Author-recorded proof with its exact domain, integer guards and limitations.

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
