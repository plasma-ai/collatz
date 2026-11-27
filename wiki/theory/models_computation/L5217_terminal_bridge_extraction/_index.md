---
name: theory/models_computation/L5217_terminal_bridge_extraction
title: "L5217: integer extraction across a terminal bridge"
desc: "A terminal block can enforce a nonproportional full-divisor transfer while its internal peak pays strict maximum descent."
tags: []
sources: []
id: L5217
statement: "Let s be a positive odd integer and u a binary word with l letters, h ones, positive excess 2h-l, and D=2^l-3^h>0. For T_s(n)=n/2 on even n and (3n+s)/2 on odd n, write the affine word map as (A*z+s*N)/Q, with A=3^h and Q=2^l. Rotate u so its unit-offset positive rational fixed point x=N/D is its largest phase, and assume x>1. Let q,r>=1, D divide 4^r-3^r, and gcd(q,D)=1. For w=u^q(10)^r put lambda=A/Q, mu=(3/4)^r and y=1+(1-lambda^q)*(x-1)/(1-mu*lambda^q). If w is a positive integer T_s cycle and (3y+1)/2>x, then u is a positive integer T_s cycle with strictly smaller complete maximum. Emitting u^q preserves the displayed source excess. For each such u there exists r>=1 satisfying the divisor condition, and for that r the peak inequality holds for all sufficiently large q, including infinitely many q coprime to D. The source and base type determinant is r*(2h-l)>0."
status: proved
tier: 0
depends_on: []
created: 2026-10-27T16:00:49Z
updated: 2026-10-27T16:07:22Z
---

# L5217: integer extraction across a terminal bridge

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5217_terminal_bridge_extraction/_proof|_proof]]: Composition isolates a unit transfer coefficient and the actual first bridge peak.

***

**Standing.** Author-recorded tier 0. The [proof](_proof.md) gives an
explicit class of complete source words with both integer transfer and
strict maximum decrease. It makes no assertion that a hypothetical unit
countercycle belongs to that class.

[[research/models_computation/finite_binary_carry_surgery/block_extraction|The extraction analysis]]
provides the exact type-(43,25) example and distinguishes this result from
the equal-type rotation/defect construction. The example has nonzero type
determinant; a full divisor need not force proportional types.

## Verification

The proof is algebraic. From the repository root, the displayed example,
its complete phases and its transfer coefficient are checked by

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/evidence/main.py

## Roadmap

The conditional implication is proved. Forcing a compatible core and bridge
from an arbitrary complete unit source remains open.
