---
name: theory/g2_divergence/L4921_binary_graph_minimum_acquisition
title: "Original payment for the two-block binary graph language"
desc: "Four binary original cuts remove a time-zero ternary restriction for the GE binary language while leaving its unrestricted exclusion open."
tags: []
sources: []
id: L4921
statement: |
  For the positive shortcut map let M0=1101110 and M1=1110110.
  If a positive integer n has an infinite parity word in {M0,M1}^omega,
  there is a fixed positive integer m with J9(m)<J9(n) whose orbit diverges
  and has d(T^s m)<=5 for all s>=0. In z=n+1 coordinates the four
  formulas for m+1, selected by the first two block labels 00,01,10,11,
  are respectively 459z/512-189/128, 459z/1024-61/256,
  4131z/8192-159/1024, and 459z/1024-39/128.
  Their initial depths are 2,5,at least 3,5, while the respective input
  depths are 2,2,3,3. Thus a global J9 minimum among divergent positive H2
  sources cannot have this binary block word. This does not exclude every
  positive ordinary orbit in that language: the constructed source need not
  remain in the language.
status: proved
tier: 0
depends_on: ["L4506", "L4920"]
created: 2026-10-28T18:20:16Z
updated: 2026-10-28T18:30:36Z
---

# Original payment for the two-block binary graph language

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4921_binary_graph_minimum_acquisition/_proof|_proof]]: Four binary original cuts remove a time-zero ternary restriction for the GE binary language while leaving its unrestricted exclusion open.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent review or
formal verification is asserted. The global-minimum case is closed; GE_bin itself remains open.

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
