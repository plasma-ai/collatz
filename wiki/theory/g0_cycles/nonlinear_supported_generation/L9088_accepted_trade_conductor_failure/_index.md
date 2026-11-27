---
name: theory/g0_cycles/nonlinear_supported_generation/L9088_accepted_trade_conductor_failure
desc: "A literal supported class-escaping prime-balanced trade on M17 has no integral ordering."
tags: []
sources: []
id: L9088
statement: |
  In the ordinary 3x-1 cycle through 17, replace neighbor rows 164 and 272 by
  104 and 5576 and retain the other five source rows. The replacement is
  supported on the original primes and eligible, with nonnegative integer row
  multiplicities and prime balance; each new quadratic class escapes the
  original span. It has the
  original length seven and exponent sum eleven, but none of the 21 orders of
  its exponent multiset (1,1,1,1,1,3,3) has an integral cyclic normalization.
  Thus these acceptance and balance properties alone do not imply ordinary
  cyclic integrality uniformly in the native sign.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T02:33:56Z
updated: 2026-10-28T02:33:56Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9088_accepted_trade_conductor_failure

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9088_accepted_trade_conductor_failure/_proof|_proof]]: Proof and precise limitations of L9088.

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
