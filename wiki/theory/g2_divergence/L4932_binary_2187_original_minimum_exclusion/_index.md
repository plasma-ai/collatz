---
name: theory/g2_divergence/L4932_binary_2187_original_minimum_exclusion
title: "An originally paid graph for the two 2187/2048 blocks"
desc: "A literal slope-one-thirty-second graph supplies a cheaper divergent H2 original on the entire two-block language, excluding a global J9 minimum there but not all ordinary realizations."
tags: []
sources: []
id: L4932
statement: |
  Let T be the positive ternary shortcut map, d(n)=v2(n+1),
  J9(n)=(n+1)^9/2^(8d(n)), and D(n)=sup_s(3d(T^s n)-2s).
  Suppose one positive ordinary n has its whole parity sequence in
  {11110111000,11110110100}^infinity. Then m=(n-783)/32 is a positive
  ordinary integer whose whole parity sequence is obtained by the block
  substitutions 11110111000 -> 11101110001 and
  11110110100 -> 11011101010. It satisfies J9(m)<2^(-29) J9(n),
  T^s m tends to infinity, and D(T^s m)<=12 for every s.
  Consequently a global J9 minimum among divergent H2 sources cannot
  have that whole input language. Unrestricted nonexistence of positive
  ordinary realizations of the language is not asserted.
status: proved
tier: 0
depends_on: ["L4523"]
created: 2026-10-28T23:00:00Z
updated: 2026-10-28T23:09:12Z
---

# An originally paid graph for the two 2187/2048 blocks

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4932_binary_2187_original_minimum_exclusion/_proof|_proof]]: A literal slope-one-thirty-second graph supplies a cheaper divergent H2 original on the entire two-block language, excluding a global J9 minimum there but not all ordinary realizations.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent review or
formal verification is asserted. Its dependency roles are stated in the proof.

**Dependency roles.** [[theory/g2_divergence/L4523_depth_weighted_source_minimum/_index|L4523]] supplies the proper global minimum used only in the exclusion consequence.

## How to verify

Read the proof and run the [[research/g2_original_source_carry/primitive_carry_bank/evidence/_index|retained exact evidence]]
from the repository root:

```sh
uv run --no-sync python -O wiki/research/g2_original_source_carry/primitive_carry_bank/evidence/main.py
```

The finite checks support the written proof and do not supply an ordinary
infinite trajectory or a missing minimum-conditioned estimate.

## Roadmap

The paid graph closes an additional guarded global-minimum case. To exclude
all positive realizations, a continuation after the output leaves its input
alphabet is still needed. Arbitrary-H2 acquisition and the whole L528 target
remain open.
