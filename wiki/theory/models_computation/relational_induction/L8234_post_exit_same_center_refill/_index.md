---
name: theory/models_computation/relational_induction/L8234_post_exit_same_center_refill
title: "A native post-exit continuation can refill the same run to arbitrary length"
desc: "Positive CRT families follow OOE V^r EO V^s above their unchanged original integer for every r>=15 and s>=1, so the next run length need not decrease."
tags: []
sources: []
id: L8234
statement: >-
  Let T be the shortcut 3x+1 map and V=OOOOEOOOEEE. For every r>=15 and s>=1 there are infinitely many positive odd w satisfying 2^(11r+3)w=47 mod 9 and 3^(7r+2)w=2^(11s+2)-19 mod 2^(11s+3). Set n=(2^(11r+3)w-47)/3 and u=[3^(7r+2)w+19]/2^(11s+2). Then n is a positive odd multiple of 3, u is positive odd, and the native word OOE V^r EO V^s sends n to 3^(7s)u-17. After OOE V^r EO the value is 2^(11s)u-17. Every nonempty prefix of this whole word exceeds n. Thus the same center's next binary run budget can be 11s with s>r; the witnesses vary with r,s and do not assert an infinite orbit.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T17:33:05Z
updated: 2026-10-27T17:33:05Z
---

# A native post-exit continuation can refill the same run to arbitrary length

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8234_post_exit_same_center_refill/_proof|_proof]]: Proof of L8234, with exact native guards and its stated scope.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent
verification or formalization is claimed.

**Scope.** This refutes descent of the active run length even across a literal exit and two further steps. It neither excludes earlier smaller co-orbit donors nor refutes a measure using the full source and carry.

**Consumer.** [[research/models_computation/relational_induction/_index|The relational induction sketch]]
uses this result at its stated scope and leaves complete positive coverage open.

## Evidence

From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/relational_induction/evidence/main.py
```

[[research/models_computation/relational_induction/evidence/_index|The shared exact evidence]]
states its finite domains and distinguishes calibration from the universal
arguments. L8235 additionally uses its exhaustive finite source check as part
of the proof.

## Roadmap

The stated result is complete at author standing. Its broader consumer still
needs a source-priced trace condition across arbitrary later meetings.
