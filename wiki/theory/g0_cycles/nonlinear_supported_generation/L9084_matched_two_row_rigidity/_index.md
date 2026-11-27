---
name: theory/g0_cycles/nonlinear_supported_generation/L9084_matched_two_row_rigidity
desc: "Exact boundary scales and integrality for matched two-row replacements; rigidity of conservative pair tilings."
tags: []
sources: []
id: L9084
statement: |
  Let m be an odd prime, c in {-1,1}, and x,y,z be positive odd m-free
  integers satisfying mx+c=2^a y and my+c=2^b z, with a,b>=1. Put B=a+b,
  G=gcd(x,z), U=x/G, V=z/G and lambda=c(2^B V-m^2 U)=(m+2^a)/G. For 1<=e<B, an
  internally matched ordinary replacement of exponents e,B-e conserving the
  oriented ratio product exists exactly when lambda divides m+2^e. Its
  boundaries are hx,hz, where h=(m+2^e)/(m+2^a); its support is an additional
  condition. Literal joining of conservative replacements in the original
  block order requires their boundary scales to agree. For two-row blocks a
  nonidentity common scale requires equal original first exponents.
  Consequently conservative pair tilings over repetitions of a nontrivial
  positive 3x+1 cycle with an odd number of states in its primitive
  accelerated period are rigid.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T02:33:56Z
updated: 2026-10-28T02:33:56Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9084_matched_two_row_rigidity

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9084_matched_two_row_rigidity/_proof|_proof]]: Proof and precise limitations of L9084.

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
