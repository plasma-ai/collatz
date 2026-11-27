---
name: theory/models_computation/L7731_height_charge_envelope_obstruction
title: "Full-interval height charges cannot rank every unit edge"
desc: "Linear real charges and arbitrary integer height charges fail when every compact negative centre is admitted to a scalar valuation envelope."
tags: []
sources: []
id: "L7731"
statement: "Let b_k(n)=max_{0<=p<=3^k} v2(3^k*n+p), for positive integers n and k>=0. For every real alpha, sup_k(b_k(n)-alpha*k) is either infinite or fails strict decrease on a halted shortcut 3x+1 edge wholly within the positive integers not divisible by three. For every integer sequence H with H(0)=0, if F_H(2)=sup_k(b_k(2)-H(k)) is finite, F_H is finite everywhere and likewise fails strict decrease on such a unit edge. Both conclusions also hold when p is restricted to be nondivisible by three for k>0."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-28T04:00:00Z"
updated: 2026-10-28T04:13:44Z
---

# Full-interval height charges cannot rank every unit edge

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7731_height_charge_envelope_obstruction/_proof|_proof]]: Author-recorded proof with its exact domain, integer guards and limitations.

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
