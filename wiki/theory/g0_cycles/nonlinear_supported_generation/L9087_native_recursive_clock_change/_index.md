---
name: theory/g0_cycles/nonlinear_supported_generation/L9087_native_recursive_clock_change
desc: "Four supported literal factorizations generate the native M5 cycle from M17 with two independent character changes."
tags: []
sources: []
id: L9087
statement: |
  On the prime support S={2,3,5,7,11,13,17,37,41,61} of the ordinary 3x-1
  cycle through 17, the four product identities (164,272)=(104,5576),
  (110,164,182)=(50,1274,47396), (50,50,104)=(20,4550,6068),
  (20,20,1274)=(14,50,104), where a tuple denotes the product of
  rho(t)=(t+1)/t, have literal supported eligible factors and successively
  available left sides. The generated rows t=14,20 form the ordinary 3x-1
  cycle 5,7. In prime order S the characters theta=(0,0,2,1,2,3,4,4,4,4) and
  chi=(7,11,3,13,11,6,2,10,11,15) annihilate the fourteen rows listed in the
  proof, but take independent joint charges (3,-20) and (-1,7) on
  rho(1274),rho(20). The source and target mean exponents are 11/7 and 3/2. No
  analogous positive cyclic-source supplier is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T02:33:56Z
updated: 2026-10-28T02:33:56Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9087_native_recursive_clock_change

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9087_native_recursive_clock_change/_proof|_proof]]: Proof and precise limitations of L9087.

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
