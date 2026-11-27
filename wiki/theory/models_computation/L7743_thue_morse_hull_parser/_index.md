---
name: theory/models_computation/L7743_thue_morse_hull_parser
title: "A uniform source clock for the full Thue-Morse hull"
desc: "Uniform square approximants exclude every rational hull realizer and yield a total literal source parser."
tags: []
sources: []
id: "L7743"
statement: "Let t_i be binary digit-sum parity. If q=u/v is reduced, 0<q<1, v is odd, beta=v2(u)>0 and v^5<2^(6 beta), then sum z_i q^i in Q_2 is irrational for every one-sided word z whose finite factors occur in t. For g(A)=(81A+65)/64 on A=15 mod64, h(A)=A/2 on even positive A, H=g^3 h, J=g^4 h, P=HJ and Q=JH, let L be the factor language of the macro word obtained by substituting P,Q into t. L is decidable and its actual longest matching prefix at every positive integer source is finite, with the explicit source-only bound in the proof, independent of the occurrence cursor and initial block phase."
status: proved
tier: 0
depends_on: []
created: "2026-10-28T09:30:00Z"
updated: 2026-10-28T09:43:14Z
---

# A uniform source clock for the full Thue-Morse hull

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7743_thue_morse_hull_parser/_proof|_proof]]: Uniform finite squares, a nonzero valuation-height contradiction and a source-only literal parser bound.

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
