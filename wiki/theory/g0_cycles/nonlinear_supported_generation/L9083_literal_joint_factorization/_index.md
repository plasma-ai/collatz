---
name: theory/g0_cycles/nonlinear_supported_generation/L9083_literal_joint_factorization
desc: "Literal joint ratio factorizations escape quadratic classes on fixed positive ordinary path support."
tags: []
sources: []
id: L9083
statement: |
  For coprime positive integers p>q, put delta=p-q and rho(t)=(t+1)/t for
  positive integers t. The unordered solutions of rho(a)rho(b)=p/q are exactly
  a=(d+q)/delta, b=(pq/d+q)/delta, where d is a positive divisor of pq and d
  is congruent to -q modulo delta. The positive ordinary 3x+1 path 595,893,335
  supplies supported factors rho(2499),rho(1875) of rho(1785)rho(2679); their
  rows form the ordinary path 833,625,469, both quadratic classes escape the
  source span, and the rational valuation rank rises from two to three. A
  second exact factorization from the path 7,11,17,13,5,1,1 has product
  2000/1989, which is not one integer-neighbor ratio. Neither path is claimed
  cyclic.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T02:33:56Z
updated: 2026-10-28T02:33:56Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9083_literal_joint_factorization

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9083_literal_joint_factorization/_proof|_proof]]: Proof and precise limitations of L9083.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives the
stated scope; no independent review or solution of L526 is asserted.

The [[research/g0_cycles/nonlinear_supported_generation/_index|research sketch]]
explains how this result enters supported target construction and where
ordinary cyclic descent remains open.

## How to verify

Read the proof and run, from the repository root:

    uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/evidence/main.py

The [[research/g0_cycles/nonlinear_supported_generation/evidence/_index|shared evidence]]
replays exact finite witnesses and certificates. It does not replace the
universal arguments in the proof.

## Roadmap

The stated proposition is closed at author standing. Its role toward L526
still requires the source-conditioned ordinary target selector described
in the research sketch.
