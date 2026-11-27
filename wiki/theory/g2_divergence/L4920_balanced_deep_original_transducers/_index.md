---
name: theory/g2_divergence/L4920_balanced_deep_original_transducers
title: "Originally paid transducers with balanced unbounded-depth tiles"
desc: "Two guarded languages admit a fixed positive cheaper original source and a complete future-depth envelope, even when their input depths are unbounded."
tags: []
sources: []
id: L4920
statement: |
  For the positive shortcut Collatz map T put d(n)=v2(n+1),
  J9(n)=(n+1)^9/2^(8d(n)), D(n)=max_{s>=0}(3d(T^s n)-2s), and I=110,
  where 1 is an odd shortcut step. Let n be a positive integer whose whole
  parity word has either form (a) U followed by a concatenation of I and
  R_d, where U=I^4 0 I^2 and R_d=1^d 0^8 I^2 for d>=7; or (b) I^3
  followed by a concatenation of I, W_r=I^r0 for r>=3, and
  V_d=I^2 1^d 0^10 1 I^2 for d>=7. In case (a) the fixed original
  m=(5913n+893)/16384 is a positive integer, has d(m)=3 and d(n)=2,
  and satisfies J9(m)<J9(n). For every t>=0,
  D(T^(5+t)m)<=max(15,D(T^(19+t)n)). In case (b) the fixed original
  m=(119n-45)/128 is a positive integer with d(m)=d(n)=2 and J9(m)<J9(n),
  and D(T^t m)<=max(15,D(T^t n)) for every t>=0.
  In either case divergence and H2 of n imply divergence and H2 of m.
  H2 means cofinal pd times of bounded depth, with pd defined by D=3d.
  No arbitrary-H2 acquisition or continuation outside these whole languages
  is asserted.
status: proved
tier: 0
depends_on: ["L4506"]
created: 2026-10-28T18:20:16Z
updated: 2026-10-28T18:30:36Z
---

# Originally paid transducers with balanced unbounded-depth tiles

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4920_balanced_deep_original_transducers/_proof|_proof]]: Two guarded languages admit a fixed positive cheaper original source and a complete future-depth envelope, even when their input depths are unbounded.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent review or
formal verification is asserted. This is a whole-future theorem on two specified languages; it does not settle L528.

## How to verify

Read the proof and run, from the repository root:

```sh
uv run --no-sync python -O wiki/research/g2_original_source_carry/primitive_carry_bank/evidence/main.py
```

The [[research/g2_original_source_carry/primitive_carry_bank/evidence/_index|exact evidence]] checks the displayed identities,
original guards and finite witnesses with optimization-immune obligations.
Its finite replays do not prove an infinite supplier.

## Roadmap

The stated proposition is complete at author standing.
[[research/g2_original_source_carry/primitive_carry_bank/_index|The whole descent sketch]] keeps arbitrary-H2 acquisition,
a same-original carry bound and cofinal full-depth coverage open.
