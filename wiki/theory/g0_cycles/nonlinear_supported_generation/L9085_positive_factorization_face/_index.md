---
name: theory/g0_cycles/nonlinear_supported_generation/L9085_positive_factorization_face
desc: "Arbitrary-arity literal ratio generation is exactly a minimal face of the prime-valuation cone."
tags: []
sources: []
id: L9085
statement: |
  Fix a finite prime set S, a finite set P of positive integers t with t and
  t+1 both S-smooth, and a nonempty initial multiset I from P. Let v_t be the
  prime-valuation vector of (t+1)/t, C_P the nonnegative real cone on these
  vectors, and b the sum over I. Allow a positive integer product of currently
  available ratios to be replaced by any equal positive integer product of
  ratios indexed by P, keeping all available factors. Then t is reachable if
  and only if b=sum_{s in P}q_s v_s with rational q_s>=0 and q_t>0,
  equivalently v_t lies in the least face of C_P containing b. Every reachable
  row has a one-operation integer product certificate after taking
  sufficiently many copies of the whole initial family. No completeness of P
  among all supported neighbors is assumed.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T02:33:56Z
updated: 2026-10-28T02:33:56Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9085_positive_factorization_face

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9085_positive_factorization_face/_proof|_proof]]: Proof and precise limitations of L9085.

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
